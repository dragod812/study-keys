#!/usr/bin/env python3
"""Build/install a standalone Study Keys Python zipapp. No Chrome/profile changes."""
import argparse
import os
from pathlib import Path
import shutil
import tempfile
import zipapp
from install_skill import bundled_skill


def build_cli(destination):
    destination = Path(destination).expanduser().absolute()
    destination.parent.mkdir(parents=True, exist_ok=True)
    if destination.is_symlink(): raise ValueError('CLI destination must not be a symlink: ' + str(destination))
    with tempfile.TemporaryDirectory(prefix='.study-keys-cli-', dir=destination.parent) as folder:
        folder = Path(folder); source = folder / 'source'; source.mkdir()
        for name in ('cli.py', 'mcp_server.py', 'host.py', 'bridge.py'):
            shutil.copyfile(Path(__file__).with_name(name), source / name)
        shutil.copyfile(bundled_skill() / 'SKILL.md', source / 'SKILL.md')
        archive = folder / 'study-keys'
        (source / '__main__.py').write_text('import sys\nfrom cli import main\nsys.exit(main())\n')
        zipapp.create_archive(source, archive, interpreter='/usr/bin/env python3', compressed=True)
        archive.chmod(0o755)
        os.replace(archive, destination)
    return destination


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--bin-dir', type=Path, default=Path.home() / '.local/bin')
    parser.add_argument('--output', type=Path, help='Build an artifact at this path instead of installing.')
    args = parser.parse_args()
    try:
        path = build_cli(args.output or args.bin_dir / 'study-keys')
    except (OSError, ValueError) as error: parser.exit(1, str(error) + '\n')
    print('Study Keys CLI: ' + str(path))
    print('Run: ' + str(path) + ' --skill')
    if not args.output and str(path.parent) not in os.environ.get('PATH', '').split(os.pathsep):
        print('Add this directory to PATH: ' + str(path.parent))


if __name__ == '__main__': main()
