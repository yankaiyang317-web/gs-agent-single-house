"""Install an independent scene into gs-agent without overwriting assets."""
import argparse
import json
import shutil
from pathlib import Path

from verify_assets import ROOT, verify


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--agent-root', type=Path, required=True)
    args = parser.parse_args()
    scene = verify()
    agent = args.agent_root.resolve()
    if not (agent / 'gs_env').is_dir() or not (agent / 'scenes').is_dir():
        raise SystemExit('--agent-root must point to an existing gs-agent checkout')
    assets = agent / 'test_data/guju_single_house'
    config = agent / 'scenes/guju_single_house.json'
    if assets.exists() or config.exists():
        raise SystemExit('Destination scene already exists; no files were copied')
    assets.parent.mkdir(parents=True, exist_ok=True)
    shutil.copytree(ROOT / 'assets', assets)
    scene['ply'] = '../test_data/guju_single_house/guju_single_house_candidate.ply'
    scene['collision_mesh'] = '../test_data/guju_single_house/guju_single_house.collision.glb'
    with config.open('x', encoding='utf-8') as stream:
        stream.write(json.dumps(scene, indent=2) + '\n')
    print(f'Installed scene: {config}')
    print('Select guju_single_house in your gs-agent runtime.')


if __name__ == '__main__':
    main()
