"""Provided FastAPI transport. The guided changes live in exercise.py."""
import asyncio
from contextlib import aclosing
import base64
from dataclasses import dataclass, field
import json
import os
from pathlib import Path
import re
import uuid
import httpx
from fastapi import FastAPI, HTTPException, Request, Response
from fastapi.responses import FileResponse, StreamingResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

ROOT = Path(__file__).resolve().parent
STAGE = 9
if os.environ.get('LAB_SOLUTION') == '1':
    from solution.exercise import build_messages, configure_thinking, configure_tools, allowed_tool
else:
    from exercise import build_messages, configure_thinking, configure_tools, allowed_tool
from image_tool import IMAGE_TOOL, arguments, generate_image
QWEN = os.environ.get('QWEN_URL', 'http://127.0.0.1:8080').rstrip('/')
FLUX = os.environ.get('FLUX_URL', 'http://127.0.0.1:1234').rstrip('/')
app = FastAPI()


@dataclass
class Chat:
    exchanges: list = field(default_factory=list)
    display: list = field(default_factory=list)
    cancelled: asyncio.Event = field(default_factory=asyncio.Event)
    busy: bool = False


chats = {}
image_lock = asyncio.Lock()


class ChatRequest(BaseModel):
    message: str = Field(min_length=1, max_length=12000)
    system_prompt: str = Field(default='Tu es un assistant pédagogique. Réponds clairement en français.', max_length=4000)
    memory_enabled: bool = False
    thinking_enabled: bool = False
    thinking_budget: int = Field(default=512)
    image_generation_enabled: bool = False
    resolution: int = 256
    preview: bool = False
    seed: int = Field(default=42, ge=0, le=2147483647)
    image: str | None = None


def get_chat(request, response):
    key = request.cookies.get('workshop_chat')
    if key not in chats:
        key = uuid.uuid4().hex
        chats[key] = Chat()
        response.set_cookie('workshop_chat', key, httponly=True, samesite='strict')
    return chats[key]


@app.get('/api/state')
async def state(request: Request, response: Response):
    chat = get_chat(request, response)
    return {'stage': STAGE, 'messages': chat.display}


@app.post('/api/new-chat')
async def reset(request: Request, response: Response):
    chat = get_chat(request, response)
    if chat.busy:
        raise HTTPException(409, 'Cancel the active request first.')
    chat.exchanges.clear()
    chat.display.clear()
    return {'ok': True}


@app.post('/api/cancel')
async def cancel(request: Request, response: Response):
    chat = get_chat(request, response)
    chat.cancelled.set()
    return {'cancel_requested': chat.busy}


async def next_or_cancel(iterator, cancelled):
    next_item = asyncio.create_task(anext(iterator))
    stop = asyncio.create_task(cancelled.wait())
    try:
        done, _ = await asyncio.wait([next_item, stop], return_when=asyncio.FIRST_COMPLETED)
        if stop in done:
            raise asyncio.CancelledError
        return next_item.result()
    finally:
        for task in [next_item, stop]:
            if not task.done():
                task.cancel()
        await asyncio.gather(next_item, stop, return_exceptions=True)


async def model_events(client, payload, result, cancelled):
    result.update(content='', reasoning='', tool_calls=[])
    calls = {}
    ended = False
    async with client.stream('POST', QWEN + '/v1/chat/completions', json=payload) as response:
        response.raise_for_status()
        lines = response.aiter_lines()
        while True:
            try:
                line = await next_or_cancel(lines, cancelled)
            except StopAsyncIteration:
                break
            if not line.startswith('data: '):
                continue
            if line == 'data: [DONE]':
                ended = True
                break
            data = json.loads(line[6:])
            if data.get('error'):
                raise ValueError(str(data['error']))
            if not data.get('choices'):
                continue
            delta = data['choices'][0].get('delta', {})
            for field, kind in [('content', 'token'), ('reasoning_content', 'thinking')]:
                text = delta.get(field) or ''
                if text:
                    result['content' if field == 'content' else 'reasoning'] += text
                    yield {'type': kind, 'text': text}
            for fragment in delta.get('tool_calls') or []:
                call = calls.setdefault(fragment['index'], {'id': '', 'type': 'function', 'function': {'name': '', 'arguments': ''}})
                if fragment.get('id'):
                    call['id'] += fragment['id']
                for key in ['name', 'arguments']:
                    call['function'][key] += fragment.get('function', {}).get(key) or ''
    if not ended:
        raise ValueError('Qwen stream ended before completion; the turn was not saved.')
    result['tool_calls'] = [calls[index] for index in sorted(calls)]
    if not result['content'].strip() and not result['tool_calls']:
        raise ValueError('Qwen returned no final answer. Try a larger thinking budget or disable thinking.')


def user_content(body):
    if not body.image:
        return body.message
    if STAGE != 9 or not re.match(r'^data:image/(png|jpeg|webp);base64,', body.image):
        raise HTTPException(400, 'Only PNG/JPEG/WebP data URLs are supported in lab 9.')
    try:
        raw = base64.b64decode(body.image.split(',', 1)[1], validate=True)
    except ValueError:
        raise HTTPException(400, 'Invalid image encoding.')
    if len(raw) > 5 * 1024 * 1024:
        raise HTTPException(400, 'Image exceeds 5 MB.')
    return [{'type': 'text', 'text': body.message}, {'type': 'image_url', 'image_url': {'url': body.image}}]


async def turn(chat, body, messages):
    events = []
    exchange = [messages[-1]]
    try:
        payload = {'model': 'qwen-local', 'messages': messages, 'stream': True,
                   'max_tokens': 4096 if body.thinking_enabled and STAGE >= 5 else 1024,
                   'temperature': .7, 'reasoning_format': 'deepseek'}
        configure_thinking(payload, body.thinking_enabled and STAGE >= 5, body.thinking_budget)
        configure_tools(payload, body.image_generation_enabled, IMAGE_TOOL)
        yield {'type': 'request', 'server': 'Qwen', 'payload': payload}
        async with httpx.AsyncClient(timeout=httpx.Timeout(600, connect=5), trust_env=False) as client:
            result = {}
            async for item in model_events(client, payload, result, chat.cancelled):
                events.append(item)
                yield item

            if result['tool_calls']:
                if len(result['tool_calls']) != 1:
                    raise ValueError('Only one image tool call is allowed per turn.')
                call = result['tool_calls'][0]
                if not call['id'] or not allowed_tool(call['function']['name'], body.image_generation_enabled):
                    raise ValueError('Tool disabled or unknown. No image was generated.')
                prompt = arguments(call)
                artifact = None
                async with image_lock:
                    async with aclosing(generate_image(FLUX, prompt, chat.cancelled, ROOT / 'outputs', body.resolution, body.preview, body.seed)) as image_events:
                        async for item in image_events:
                            events.append(item)
                            yield item
                            if item['type'] == 'image':
                                artifact = item
                if artifact is None:
                    raise ValueError('No image returned.')
                exchange.extend([
                    {'role': 'assistant', 'content': result['content'] or None, 'tool_calls': [call]},
                    {'role': 'tool', 'tool_call_id': call['id'], 'content': json.dumps({'image_url': artifact['url'], 'prompt': prompt})}])
                followup = {key: value for key, value in payload.items() if key not in ['tools', 'tool_choice', 'parallel_tool_calls']}
                # The UI displays the actual PNG; Qwen receives its URL, not image pixels.
                final_system = dict(messages[0])
                final_system['content'] += '\nThe image is already displayed. Confirm briefly without a URL. Do not call tools.'
                followup['messages'] = [final_system] + messages[1:] + exchange[1:]
                yield {'type': 'request', 'server': 'Qwen', 'payload': followup}
                final = {}
                yield {'type': 'token', 'text': '\n\n'}
                async for item in model_events(client, followup, final, chat.cancelled):
                    events.append(item)
                    yield item
                if final['tool_calls']:
                    raise ValueError('A second tool call was refused.')
                exchange.append({'role': 'assistant', 'content': final['content']})
            else:
                exchange.append({'role': 'assistant', 'content': result['content']})
        if chat.cancelled.is_set():
            raise asyncio.CancelledError
        chat.exchanges.append(exchange)
        chat.display.append({'user': body.message, 'input_image': body.image, 'events': events})
        yield {'type': 'done'}
    except asyncio.CancelledError:
        yield {'type': 'cancelled'}
    except (httpx.HTTPError, ValueError, RuntimeError, KeyError, TypeError, TimeoutError) as error:
        yield {'type': 'error', 'message': str(error)}
    finally:
        chat.busy = False


@app.post('/api/chat')
async def chat_endpoint(body: ChatRequest, request: Request):
    if body.thinking_budget not in [256, 512, 2048] or body.resolution not in [128, 256, 512, 768, 1024]:
        raise HTTPException(400, 'Invalid thinking budget or image resolution.')
    response = Response()
    chat = get_chat(request, response)
    if chat.busy:
        raise HTTPException(409, 'A request is already running.')
    messages = build_messages(body.system_prompt, chat.exchanges, user_content(body), body.memory_enabled and STAGE >= 4)
    chat.cancelled.clear()
    chat.busy = True

    async def stream():
        try:
            async with aclosing(turn(chat, body, messages)) as events:
                async for item in events:
                    yield json.dumps(item, ensure_ascii=False) + '\n'
        finally:
            chat.cancelled.set()
            chat.busy = False
    return StreamingResponse(stream(), media_type='application/x-ndjson', headers={key: value for key, value in response.headers.items() if key.lower() == 'set-cookie'})

@app.get('/outputs/{filename}')
def output(filename: str):
    if not re.fullmatch(r'[0-9a-f]{32}\.png', filename) or not (ROOT / 'outputs' / filename).is_file():
        raise HTTPException(404)
    return FileResponse(ROOT / 'outputs' / filename, media_type='image/png')

@app.get('/')
def index():
    return FileResponse(ROOT / 'static/index.html')

@app.get('/exercise.js')
def frontend_exercise():
    path = ROOT / ('solution/exercise.js' if os.environ.get('LAB_SOLUTION') == '1' else 'static/exercise.js')
    return FileResponse(path, media_type='text/javascript')

app.mount('/static', StaticFiles(directory=ROOT / 'static'), name='static')
app.mount('/vendor', StaticFiles(directory=ROOT.parent / 'assets/vendor'), name='vendor')

