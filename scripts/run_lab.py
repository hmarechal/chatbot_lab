"""One launcher, no activation or shell quoting required."""
import argparse
from pathlib import Path
import subprocess
import sys
ROOT = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser()
parser.add_argument('lab', type=int, choices=[3, 4, 5, 8, 9])
parser.add_argument('--solution', action='store_true')
args = parser.parse_args()
folder = ROOT / f'lab_{args.lab}'
command = [sys.executable, '-m', 'uvicorn', 'app:app', '--host', '127.0.0.1', '--port', '8001']
import os
env = dict(os.environ)
if args.solution:
    env['LAB_SOLUTION'] = '1'
try:
    raise SystemExit(subprocess.call(command, cwd=folder, env=env))
except KeyboardInterrupt:
    pass
