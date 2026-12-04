#!/usr/bin/env python3
"""Render the public project map from data/public-projects.json.

Only repositories explicitly marked public, and owned by sargonxg or TACITUS-me, are rendered.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OWNERS = {'sargonxg', 'TACITUS-me'}
GROUPS = [
    ('reference', 'Start here: runnable tools and reference implementations'),
    ('research', 'Research engines and benchmarks (in development)'),
    ('history', 'Earlier work and completed prototypes'),
    ('profile', 'Profiles'),
    ('personal', 'Independent personal projects'),
]


def render(data):
    projects = data['projects']
    names = [row['repository'] for row in projects]
    if len(names) != len(set(names)):
        raise ValueError('Duplicate public project')
    known_groups = {key for key, _ in GROUPS}
    for row in projects:
        if row['source_url'] != 'https://github.com/' + row['repository']:
            raise ValueError('Repository/source URL mismatch')
        if row.get('visibility') != 'public':
            raise ValueError('Only explicitly verified public projects may be rendered')
        if row['repository'].split('/', 1)[0] not in OWNERS:
            raise ValueError('Unexpected project owner')
        if row.get('group') not in known_groups:
            raise ValueError('Every project needs a known group')

    lines = [
        '# Public project map', '',
        f"Reviewed {data['reviewed_on']}. {len(projects)} public repositories across "
        '[sargonxg](https://github.com/sargonxg) and [TACITUS-me](https://github.com/TACITUS-me). '
        'Private repositories are excluded.', '',
        'New here? Start with the [Knowledge Pipeline](https://github.com/sargonxg/TACITUS-Knowledge-Pipeline-open), '
        '[DOXA](https://github.com/sargonxg/DOXA-by-TACITUS), '
        '[Workbench](https://github.com/sargonxg/tacitus-workbench) or the '
        '[Middle East research toolkit](https://github.com/sargonxg/Syria-political-analysis). '
        'Hosted products such as the [TACITUS App](https://app.tacitus.me/) are separate from these repositories.', '',
        'Current source, research prototypes and hosted acceptance are separate claims. '
        'Original upstream licenses and source rights apply where a repository says so.', '',
    ]

    def safe(value):
        return str(value).replace('|', '\\|').replace('\n', ' ')

    for key, title in GROUPS:
        rows = [row for row in projects if row['group'] == key]
        if not rows:
            continue
        lines += ['## ' + title, '', '| Repository | What it is | Kind | License | Next useful step |', '| --- | --- | --- | --- | --- |']
        for row in rows:
            lines.append(f"| [{row['repository']}]({row['source_url']}) | {safe(row['description'])} | {safe(row['role'])} | "
                         f"{safe(row['license'])} | {safe(row['next_useful_action'])} |")
        lines.append('')
    lines += [
        '## Maintain this map', '',
        'The source is [data/public-projects.json](../data/public-projects.json). '
        'Run `python scripts/audit_portfolio.py` to compare it with live GitHub metadata, edit the JSON, '
        'then run `python scripts/build_project_catalog.py` and `python scripts/test_project_catalog.py`.', '',
    ]
    return '\n'.join(lines)


if __name__ == '__main__':
    data = json.loads((ROOT / 'data/public-projects.json').read_text(encoding='utf-8'))
    output = ROOT / 'docs/PUBLIC_PROJECT_MAP.md'
    output.write_text(render(data), encoding='utf-8')
    print(f"Rendered {len(data['projects'])} public projects to {output.relative_to(ROOT)}")
