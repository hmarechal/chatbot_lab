"""Provided infrastructure: FLUX HTTP jobs, real progress, cancellation and PNG storage."""
import asyncio
import anyio
import base64
import json
from pathlib import Path
import time
import uuid
import httpx

IMAGE_TOOL = {"type": "function", "function": {
    "name": "generate_image",
    "description": "Generate an image only when the user asks to create or draw one. Write a descriptive prompt.",
    "parameters": {"type": "object", "properties": {"prompt": {"type": "string"}},
                   "required": ["prompt"], "additionalProperties": False}}}


def arguments(call):
    data = json.loads(call['function']['arguments'])
    if not isinstance(data, dict) or set(data) != {'prompt'}:
        raise ValueError('Tool accepts only prompt.')
    prompt = data['prompt']
    if not isinstance(prompt, str) or not 1 <= len(prompt.strip()) <= 2000:
        raise ValueError('Invalid image prompt (1–2000 characters).')
    return prompt.strip()


def image_payload(prompt, resolution=256, preview=False, seed=42):
    if resolution not in [128, 256, 512, 768, 1024]:
        raise ValueError('Unsupported resolution')
    return {'prompt': prompt, 'width': resolution, 'height': resolution, 'seed': seed,
            'batch_count': 1, 'sample_params': {'sample_method': 'euler', 'sample_steps': 4,
            'guidance': {'txt_cfg': 1.0}}, 'preview': 'vae' if preview else 'none',
            'preview_interval': 1, 'output_format': 'png'}


async def cancel_job(client, base, job_id):
    # A cancellation request is an acknowledgement, not necessarily completion.
    response = await client.post(f'{base}/sdcpp/v1/jobs/{job_id}/cancel')
    response.raise_for_status()
    deadline = time.monotonic() + 120
    while time.monotonic() < deadline:
        response = await client.get(f'{base}/sdcpp/v1/jobs/{job_id}')
        response.raise_for_status()
        if response.json()['status'] in ['cancelled', 'completed', 'failed']:
            return
        await asyncio.sleep(.5)
    raise RuntimeError('FLUX is still stopping. Check its terminal before generating again.')


async def generate_image(base, prompt, cancelled, outputs, resolution=256, preview=False, seed=42):
    payload = image_payload(prompt, resolution, preview, seed)
    yield {'type': 'request', 'server': 'FLUX', 'payload': payload}
    job_id = None
    finished = False
    async with httpx.AsyncClient(timeout=30, trust_env=False) as client:
        try:
            response = await client.post(base + '/sdcpp/v1/img_gen', json=payload)
            response.raise_for_status()
            job_id = response.json()['id']
            yield {'type': 'tool_start', 'prompt': prompt, 'job_id': job_id}
            started = time.monotonic()
            last_preview = None
            while True:
                if cancelled.is_set():
                    raise asyncio.CancelledError
                if time.monotonic() - started > 1800:
                    raise TimeoutError('Image generation exceeded 30 minutes.')
                response = await client.get(f'{base}/sdcpp/v1/jobs/{job_id}')
                response.raise_for_status()
                job = response.json()
                yield {'type': 'progress', 'status': job['status'], **job.get('progress', {})}
                frame = job.get('preview')
                if preview and frame and frame.get('b64_json') and frame['b64_json'] != last_preview:
                    last_preview = frame['b64_json']
                    yield {'type': 'preview', 'url': 'data:image/png;base64,' + last_preview}
                if job['status'] == 'completed':
                    raw = base64.b64decode(job['result']['images'][0]['b64_json'], validate=True)
                    if not raw.startswith(b'\x89PNG\r\n\x1a\n'):
                        raise ValueError('FLUX returned an invalid PNG.')
                    outputs.mkdir(exist_ok=True)
                    filename = uuid.uuid4().hex + '.png'
                    (outputs / filename).write_bytes(raw)
                    finished = True
                    yield {'type': 'image', 'url': '/outputs/' + filename, 'prompt': prompt}
                    return
                if job['status'] in ['failed', 'cancelled']:
                    finished = True
                    raise RuntimeError(str(job.get('error') or job['status']))
                try:
                    await asyncio.wait_for(cancelled.wait(), timeout=.5)
                except asyncio.TimeoutError:
                    pass
        finally:
            if job_id and not finished:
                # Shield cleanup from ASGI disconnect cancellation, too.
                with anyio.CancelScope(shield=True):
                    await cancel_job(client, base, job_id)
