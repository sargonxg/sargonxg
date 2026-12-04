#!/usr/bin/env python3
"""Check that relative links and images in Markdown and HTML files point to files that exist.

External URLs are not fetched. Exit code 1 lists every broken link.
"""
import re
import sys
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
LINK = re.compile(r'(?:\]\(|(?:src|href)=")([^)"\s]+)')
SKIP = ('http://', 'https://', 'mailto:', '#', 'data:')


def targets(text):
    text = re.sub(r'```.*?```', '', text, flags=re.S)
    return LINK.findall(text)


def main():
    broken = []
    files = [p for p in ROOT.rglob('*') if p.suffix in {'.md', '.html'} and '.git' not in p.parts]
    for path in sorted(files):
        for target in targets(path.read_text(encoding='utf-8', errors='replace')):
            if target.startswith(SKIP):
                continue
            relative = unquote(target.split('#', 1)[0].split('?', 1)[0])
            if relative and not (path.parent / relative).exists():
                broken.append(f'{path.relative_to(ROOT)}: {target}')
    for line in broken:
        print('BROKEN', line)
    print(f'{len(files)} files checked, {len(broken)} broken relative links.')
    return 1 if broken else 0


if __name__ == '__main__':
    sys.exit(main())
