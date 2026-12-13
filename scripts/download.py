"""Shared, pinned downloads. Run from chatbot_lab. No model execution here."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import tarfile
import zipfile
import httpx
ROOT = Path(__file__).resolve().parents[1]


def digest(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def fetch(url, target, sha256):
    target.parent.mkdir(parents=True, exist_ok=True)
    if target.exists() and digest(target) == sha256:
        print('Verified:', target.name, flush=True)
        return
    part = target.with_suffix(target.suffix + '.part')
    print('Downloading:', target.name, flush=True)
    with httpx.stream('GET', url, follow_redirects=True, timeout=180) as response:
        response.raise_for_status()
        with part.open('wb') as stream:
            for chunk in response.iter_bytes(1024 * 1024):
                stream.write(chunk)
    if digest(part) != sha256:
        raise RuntimeError('SHA-256 mismatch: ' + target.name)
    part.replace(target)


def install_runtime(kind, platform):
    spec = json.loads((ROOT / 'runtime_manifest.json').read_text())[kind][platform]
    archive = ROOT / 'runtimes' / spec['url'].split('/')[-1]
    fetch(spec['url'], archive, spec['sha256'])
    destination = ROOT / 'runtimes' / kind
    destination.mkdir(exist_ok=True)
    if archive.suffix == '.zip':
        with zipfile.ZipFile(archive) as bundle:
            for item in bundle.infolist():
                if not (destination / item.filename).resolve().is_relative_to(destination.resolve()):
                    raise ValueError('Unsafe archive path')
            bundle.extractall(destination)
        if platform == 'macos':
            for path in destination.rglob('*'):
                if path.is_file() and (path.name == 'sd-server' or path.suffix == '.dylib'):
                    path.chmod(path.stat().st_mode | 0o111)
    else:
        with tarfile.open(archive) as bundle:
            bundle.extractall(destination, filter='data')
    print('Installed:', destination)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('kind', choices=['runtimes', 'qwen', 'flux'])
    parser.add_argument('--platform', choices=['windows', 'macos'], default='windows' if os.name == 'nt' else 'macos')
    parser.add_argument('--reuse', type=Path, help='Existing model directory; verify and hard-link files when possible')
    args = parser.parse_args()
    if args.kind == 'runtimes':
        for kind in ['qwen', 'flux']:
            install_runtime(kind, args.platform)
        return
    for model in json.loads((ROOT / 'model_manifest.json').read_text()):
        if (model['role'] in ['qwen', 'vision']) != (args.kind == 'qwen'):
            continue
        target = ROOT / 'models' / model['local_file']
        if args.reuse:
            source = args.reuse / model['local_file']
            if source.exists() and digest(source) == model['sha256'] and not target.exists():
                target.parent.mkdir(exist_ok=True)
                try:
                    os.link(source, target)
                except OSError:
                    shutil.copyfile(source, target)
        url = f"https://huggingface.co/{model['repository']}/resolve/{model['revision']}/{model['filename']}"
        fetch(url, target, model['sha256'])


if __name__ == '__main__':
    main()
