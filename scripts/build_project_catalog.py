#!/usr/bin/env python3
"""Render the public project map from data/public-projects.json.

Only repositories explicitly marked public, and owned by sargonxg or TACITUS-me, are rendered.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OWNERS = {'sargonxg', 'TACITUS-me'}
GROUPS = [
    ('maintained', 'Maintained TACITUS projects'),
    ('other', 'Other publicly visible experiments and historical projects'),
    ('profile', 'Founder profile'),
    ('personal', 'Independent personal projects'),
]


def render(data):
    projects = data['projects']
    names = [row['repository'] for row in projects]
    selection = [p for p in projects if p.get('group') == 'maintained']
    if len(selection) > 7 or 'TACITUS-me/.github' not in {p['repository'] for p in selection}:
        raise ValueError('The seven-project limit includes the organization profile')
    if len(names) != len({name.casefold() for name in names}):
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
        f"The [organization directory](https://github.com/TACITUS-me/.github/blob/main/docs/ECOSYSTEM.md) "
        f"features {len(selection)} maintained TACITUS repositories. "
        "The inventory here also includes independent projects and other repositories that remain visible on GitHub.", '',
        "Start with the [briefing replay](https://github.com/TACITUS-me/Open_Starting_Kpipeline_TACITUS) "
        "or the [reviewer's guide](https://github.com/TACITUS-me/.github/blob/main/docs/ADVANTAGE.md). "
        "Each project retains its own code and source terms.", '',
    ]

    def safe(value):
        return str(value).replace('|', '\\|').replace('\n', ' ')

    for key, title in GROUPS:
        rows = [row for row in projects if row['group'] == key]
        if not rows:
            continue
        if key == 'other':
            lines += ['<details>', '<summary>' + title + f' ({len(rows)})</summary>', '',
                      '| Repository | Role | License |', '| --- | --- | --- |']
            for row in rows:
                lines.append(f"| [{row['repository']}]({row['source_url']}) | {safe(row['role'])} | {safe(row['license'])} |")
            lines += ['', '</details>', '']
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
