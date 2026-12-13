"""Launch either HTTP server; defaults are CPU on Windows, Metal on Apple Silicon."""
import argparse
import os
from pathlib import Path
import subprocess
import sys
ROOT = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser()
parser.add_argument('server', choices=['qwen', 'flux'])
parser.add_argument('--binary', type=Path, help='Override downloaded executable')
parser.add_argument('--port', type=int, help='Override default HTTP port')
parser.add_argument('--cpu', action='store_true', help='Qwen only: use CPU on macOS too')
args = parser.parse_args()
windows = sys.platform == 'win32'
models = Path(os.environ.get('CHATBOT_MODELS', ROOT / 'models')).resolve()
name = ('llama-server' if args.server == 'qwen' else 'sd-server') + ('.exe' if windows else '')
candidates = list((ROOT / 'runtimes' / args.server).rglob(name))
binary = args.binary.resolve() if args.binary else (candidates[0] if candidates else None)
if not binary or not binary.is_file():
    parser.error('Runtime missing. Run scripts/download.py runtimes, or pass --binary PATH.')
if args.server == 'qwen':
    required = ['Qwen3.5-4B-Q4_K_M.gguf', 'mmproj-BF16.gguf']
    command = [str(binary), '-m', str(models / required[0]), '--mmproj', str(models / required[1]),
               '--alias', 'qwen-local', '--host', '127.0.0.1', '--port', str(args.port or 8080),
               '-c', '8192', '-ngl', '0' if windows or args.cpu else '99', '--jinja']
else:
    required = ['flux-2-klein-4b-Q4_0.gguf', 'Qwen3-4B-Q4_K_M.gguf', 'flux2-vae.safetensors']
    command = [str(binary), '--diffusion-model', str(models / required[0]), '--llm', str(models / required[1]),
               '--vae', str(models / required[2]), '--model-dir', str(models),
               '--listen-ip', '127.0.0.1', '--listen-port', str(args.port or 1234),
               '--steps', '4', '--cfg-scale', '1.0', '--sampling-method', 'euler', '--offload-to-cpu']
    if args.cpu and not windows:
        parser.error('--cpu is for Qwen. For FLUX use a CPU-built --binary instead of the Metal runtime.')
for filename in required:
    if not (models / filename).is_file():
        parser.error('Missing model: ' + filename)
print('Starting', args.server, 'on port', args.port or (8080 if args.server == 'qwen' else 1234), flush=True)
try:
    raise SystemExit(subprocess.call(command, cwd=ROOT))
except KeyboardInterrupt:
    pass
