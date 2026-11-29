"""Verify packaged files without CUDA or third-party Python packages."""
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def verify():
    manifest = json.loads((ROOT / 'checksums.json').read_text(encoding='utf-8'))
    for name, expected in manifest['files'].items():
        path = ROOT / name
        if not path.is_file() or path.stat().st_size != expected['bytes']:
            raise SystemExit(f'Missing file or incorrect size: {name}')
        digest = hashlib.sha256()
        with path.open('rb') as stream:
            for chunk in iter(lambda: stream.read(4 * 1024 * 1024), b''):
                digest.update(chunk)
        if digest.hexdigest() != expected['sha256']:
            raise SystemExit(f'SHA256 mismatch: {name}')
    path = ROOT / 'scenes/guju_single_house.json'
    scene = json.loads(path.read_text(encoding='utf-8'))
    for key in ('ply', 'collision_mesh'):
        if not (path.parent / scene[key]).resolve().is_file():
            raise SystemExit(f'Unresolved scene asset: {key}')
    if scene['initial_pose']['position'] != [15.0, -45.0, 13.0]:
        raise SystemExit('Initial position differs from verified clear-face start')
    print(f"Verified {len(manifest['files'])} files and scene asset paths.")
    return scene


if __name__ == '__main__':
    verify()
