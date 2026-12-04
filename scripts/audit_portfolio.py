#!/usr/bin/env python3
"""Compare the public project catalog with live GitHub metadata. Read-only.

Uses the public GitHub REST API (no token needed; set GITHUB_TOKEN to raise the rate limit).
Exit code 1 means the catalog has drifted from GitHub or a public repository lacks basic hygiene.
"""
import argparse
import json
import os
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OWNERS = {'sargonxg': 'users', 'TACITUS-me': 'orgs'}


def fetch(url):
    headers = {'Accept': 'application/vnd.github+json', 'User-Agent': 'profile-audit'}
    if os.environ.get('GITHUB_TOKEN'):
        headers['Authorization'] = 'Bearer ' + os.environ['GITHUB_TOKEN']
    with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=30) as response:
        return json.load(response)


def live_public_repositories():
    repos = {}
    for owner, kind in OWNERS.items():
        page = 1
        while True:
            batch = fetch(f'https://api.github.com/{kind}/{owner}/repos?type=public&per_page=100&page={page}')
            for repo in batch:
                repos[repo['full_name']] = repo
            if len(batch) < 100:
                break
            page += 1
    return repos


def hygiene(repo):
    problems = []
    if not repo['description']:
        problems.append('no description')
    if not repo['topics']:
        problems.append('no topics')
    if not repo['license']:
        problems.append('no license detected (fine if the README states the terms)')
    if repo['archived']:
        problems.append('archived')
    return problems


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--catalog', type=Path, default=ROOT / 'data/public-projects.json')
    args = parser.parse_args()
    catalog = {row['repository'] for row in json.loads(args.catalog.read_text(encoding='utf-8'))['projects']}
    live = live_public_repositories()
    failed = False
    for name in sorted(catalog - set(live)):
        print(f'DRIFT  {name}: in the catalog but not public on GitHub')
        failed = True
    for name in sorted(set(live) - catalog):
        print(f'DRIFT  {name}: public on GitHub but missing from the catalog')
        failed = True
    for name, repo in sorted(live.items(), key=lambda item: item[0].casefold()):
        problems = hygiene(repo)
        hard = [p for p in problems if not p.startswith('no license') and p != 'archived']
        if hard:
            failed = True
        print(f"{'WARN' if problems else 'OK  '}  {name}" + (': ' + '; '.join(problems) if problems else ''))
    print(f'{len(live)} public repositories checked; {len(catalog)} in the catalog.')
    return 1 if failed else 0


if __name__ == '__main__':
    sys.exit(main())
