"""Instructor checks: real boundaries, fake model servers, no weights required."""
import asyncio
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import base64
import httpx
import pytest
from fastapi.testclient import TestClient

ROOT = Path(__file__).resolve().parents[1]
PNG = base64.b64encode(b'\x89PNG\r\n\x1a\n' + b'test-png').decode()


def load(n, monkeypatch, solution=True):
    folder = ROOT / f'lab_{n}'
    monkeypatch.syspath_prepend(str(folder))
    for name in ['exercise', 'solution', 'solution.exercise', 'image_tool']:
        monkeypatch.delitem(sys.modules, name, raising=False)
    if solution:
        monkeypatch.setenv('LAB_SOLUTION', '1')
    else:
        monkeypatch.delenv('LAB_SOLUTION', raising=False)
    spec = importlib.util.spec_from_file_location('app_' + str(n), folder / 'app.py')
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def model_response(content='42', call=None, reasoning=None):
    delta = {'content': content}
    if reasoning:
        delta['reasoning_content'] = reasoning
    if call:
        # Deliberately split both the function name and its JSON arguments.
        fragments = [
            {'tool_calls': [{'index': 0, 'id': 'call_1', 'function': {'name': 'generate_', 'arguments': '{"pro'}}]},
            {'tool_calls': [{'index': 0, 'function': {'name': 'image', 'arguments': 'mpt":"a robot"}'}}]},
        ]
    else:
        fragments = [delta]
    body = ''.join('data: ' + json.dumps({'choices': [{'delta': d}]}) + '\n\n' for d in fragments)
    return httpx.Response(200, text=body + 'data: [DONE]\n\n')


@pytest.mark.parametrize('n', [3, 4, 5, 8, 9])
def test_solution_learning_goals(n):
    result = subprocess.run([sys.executable, str(ROOT/'scripts/check_exercise.py'), str(n), '--solution'], capture_output=True, text=True)
    assert result.returncode == 0, result.stdout + result.stderr


@pytest.mark.parametrize('n', [3, 4, 5, 8])
def test_starter_has_only_current_missing_goal(n):
    result = subprocess.run([sys.executable, str(ROOT/'scripts/check_exercise.py'), str(n)], capture_output=True, text=True)
    assert result.returncode == 1
    assert 'Not yet' in result.stderr


@pytest.mark.parametrize('n', [3, 4, 5, 9])
def test_web_assets_and_session(n, monkeypatch):
    module = load(n, monkeypatch)
    with TestClient(module.app) as client:
        state = client.get('/api/state')
        assert state.status_code == 200
        assert client.cookies.get('workshop_chat')
        html = client.get('/').text
        import re
        for path in re.findall(r'(?:src|href)="([^"]+)"', html):
            assert client.get(path).status_code == 200, path
        assert 'image.src = url' in client.get('/exercise.js').text


@pytest.mark.parametrize('n', [3, 4, 5])
def test_chat_route_and_memory(n, monkeypatch):
    module = load(n, monkeypatch)
    seen = []
    real_client = httpx.AsyncClient
    def handle(request):
        seen.append(json.loads(request.content))
        return model_response('Bonjour', reasoning='Vérifions.' if n == 5 else None)
    monkeypatch.setattr(module.httpx, 'AsyncClient', lambda **kw: real_client(transport=httpx.MockTransport(handle)))
    with TestClient(module.app) as client:
        for question in ['Pixel', 'Quel nom ?']:
            response = client.post('/api/chat', json={'message': question, 'memory_enabled': True, 'thinking_enabled': True})
            assert response.status_code == 200
            events = [json.loads(line) for line in response.text.splitlines()]
            assert events[-1]['type'] == 'done', events
        assert len(seen[1]['messages']) == (2 if n == 3 else 4)
        assert seen[0]['chat_template_kwargs']['enable_thinking'] == (n == 5)
        state = client.get('/api/state').json()
        assert len(state['messages']) == 2
        client.post('/api/new-chat')
        assert client.get('/api/state').json()['messages'] == []


def tool_transport(seen):
    calls = {'model': 0, 'poll': 0}
    def handle(request):
        path = request.url.path
        data = json.loads(request.content) if request.content else None
        seen.append((request.method, path, data))
        if path == '/v1/chat/completions':
            calls['model'] += 1
            return model_response(call=True) if calls['model'] == 1 else model_response('Image créée.')
        if path == '/sdcpp/v1/img_gen':
            return httpx.Response(202, json={'id': 'job_test'})
        if path == '/sdcpp/v1/jobs/job_test':
            calls['poll'] += 1
            return httpx.Response(200, json={'status': 'completed', 'progress': {'stage': 'encoding'}, 'result': {'images': [{'b64_json': PNG}]}})
        raise AssertionError(path)
    return handle


@pytest.mark.parametrize('n', [8, 9])
def test_complete_tool_loop_and_history(n, monkeypatch, tmp_path):
    module = load(n, monkeypatch)
    seen = []
    real_client = httpx.AsyncClient
    monkeypatch.setattr(module.httpx, 'AsyncClient', lambda **kw: real_client(transport=httpx.MockTransport(tool_transport(seen))))
    # Keep generated images isolated from the lab folders.
    module.ROOT = tmp_path
    with TestClient(module.app) as client:
        response = client.post('/api/chat', json={'message': 'Dessine un robot', 'image_generation_enabled': True, 'memory_enabled': True})
        events = [json.loads(line) for line in response.text.splitlines()]
        assert events[-1]['type'] == 'done', events
        image = next(e for e in events if e['type'] == 'image')
        assert client.get(image['url']).content.startswith(b'\x89PNG')
        assert client.get('/outputs/invalid.png').status_code == 404
        first, flux, poll, last = seen
        assert first[2]['tools'][0]['function']['name'] == 'generate_image'
        assert flux[2]['width'] == 256 and flux[2]['preview'] == 'none'
        assert last[2]['messages'][-1]['tool_call_id'] == 'call_1'
        assert 'tools' not in last[2]
        chat = next(iter(module.chats.values()))
        assert len(chat.exchanges[0]) == 4
        assert chat.exchanges[0][2]['role'] == 'tool'
        remembered = module.build_messages('System', chat.exchanges * 8, 'New', True)
        assert len(remembered) == 26  # system + six whole 4-message exchanges + user


@pytest.mark.parametrize('mode', ['disabled', 'unknown', 'bad_arguments', 'multiple'])
def test_invalid_tool_never_runs_flux(mode, monkeypatch):
    module = load(8, monkeypatch)
    real_client = httpx.AsyncClient
    def handle(request):
        assert request.url.path == '/v1/chat/completions'
        response = model_response(call=True)
        body = response.text
        if mode == 'unknown': body = body.replace('generate_', 'execute_')
        if mode == 'bad_arguments': body = body.replace('a robot', '')
        if mode == 'multiple': body = body.replace('data: [DONE]', 'data: ' + json.dumps({'choices':[{'delta':{'tool_calls':[{'index':1, 'id':'extra','function':{'name':'generate_image','arguments':'{}'}}]}}]}) + '\n\ndata: [DONE]')
        return httpx.Response(200, text=body)
    monkeypatch.setattr(module.httpx, 'AsyncClient', lambda **kw: real_client(transport=httpx.MockTransport(handle)))
    with TestClient(module.app) as client:
        response=client.post('/api/chat', json={'message':'Draw','image_generation_enabled':mode!='disabled'})
        events=[json.loads(line) for line in response.text.splitlines()]
        assert events[-1]['type']=='error',events
        assert next(iter(module.chats.values())).exchanges==[]


def test_cancel_stalled_qwen(monkeypatch):
    module = load(5, monkeypatch)
    async def run():
        stopped=asyncio.Event()
        async def stalled():
            await asyncio.sleep(20)
            yield 'never'
        pending=asyncio.create_task(module.next_or_cancel(stalled(),stopped))
        await asyncio.sleep(.01)
        stopped.set()
        with pytest.raises(asyncio.CancelledError):
            await asyncio.wait_for(pending,.5)
    asyncio.run(run())


def test_flux_cancel_waits_for_terminal_status(monkeypatch,tmp_path):
    module=load(8,monkeypatch)
    import image_tool
    seen=[];cancelled=asyncio.Event()
    real_client=httpx.AsyncClient
    def handle(request):
        seen.append((request.method,request.url.path))
        if request.url.path.endswith('/img_gen'):return httpx.Response(202,json={'id':'job_stop'})
        if request.url.path.endswith('/cancel'):return httpx.Response(200,json={'cancel_requested':True})
        return httpx.Response(200,json={'status':'cancelled'})
    monkeypatch.setattr(image_tool.httpx,'AsyncClient',lambda **kw:real_client(transport=httpx.MockTransport(handle)))
    async def run():
        with pytest.raises(asyncio.CancelledError):
            async for event in image_tool.generate_image('http://flux','robot',cancelled,tmp_path):
                if event['type']=='tool_start':cancelled.set()
    asyncio.run(run())
    assert ('POST','/sdcpp/v1/jobs/job_stop/cancel') in seen
    assert seen[-1]==('GET','/sdcpp/v1/jobs/job_stop')


def test_documentation_and_payloads():
    for n in range(10):
        for lang in ['fr','en']:
            text=(ROOT/f'lab_{n}/README.{lang}.md').read_text()
            assert text.index('Windows')<text.index('macOS')
    for path in ROOT.rglob('README.en.md'):
        if '.venv' not in path.parts:
            assert path.with_name('README.fr.md').exists()
    for n in [2,7,8,9]:
        for path in (ROOT/f'lab_{n}').glob('*.json'):
            assert isinstance(json.loads(path.read_text()),dict)
