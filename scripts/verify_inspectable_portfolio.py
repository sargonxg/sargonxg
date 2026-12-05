#!/usr/bin/env python3
"""Verify that public TACITUS portfolio repos expose inspectable entry docs/scripts."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

REQUIRED_PROFILE = (
    "docs/INSPECTABLE_ADVANTAGE.md",
    "docs/PUBLIC_PROJECT_MAP.md",
    "docs/project-status.md",
    "README.md",
)

EXPECTED = {
    "TACITUS-Knowledge-Pipeline-open": [
        "docs/ADVANTAGE.md",
        "docs/GOLDEN_PATH.md",
        "reference-pipeline/scripts/golden_path_syria.sh",
        "docs/TOUR.md",
    ],
    "tacitus-workbench": [
        "docs/ADVANTAGE.md",
        "docs/GOLDEN_PATH.md",
        "docs/TOUR.md",
    ],
    "DOXA-by-TACITUS": [
        "docs/ADVANTAGE.md",
        "docs/GOLDEN_PATH.md",
        "docs/TOUR.md",
        "scripts/demo_worked_example.sh",
    ],
    "Syria-political-analysis": [
        "docs/ADVANTAGE.md",
        "docs/GOLDEN_PATH.md",
        "docs/TOUR.md",
        "scripts/smoke_policy_case.py",
        "scripts/ensure_policy_case.py",
        "scripts/demo_policy_case.sh",
    ],
    "AGON": [
        "docs/ADVANTAGE.md",
        "docs/GOLDEN_PATH.md",
        "scripts/demo_advantage.sh",
        "scripts/doctor.sh",
    ],
    "KAIROS-temporal-vision-TACITUS": [
        "docs/ADVANTAGE.md",
        "docs/GOLDEN_PATH.md",
        "scripts/demo_mock.sh",
        "scripts/doctor.sh",
    ],
    "A3_DIALECTICAbyTACITUS_v3": [
        "docs/ADVANTAGE.md",
        "docs/GOLDEN_PATH.md",
        "scripts/demo_welcome.sh",
        "scripts/doctor.sh",
    ],
    "TCGC_TACITUS-Conflict-Grammar-Corpus_BENCHMARK": [
        "docs/ADVANTAGE.md",
        "docs/GOLDEN_PATH.md",
        "scripts/demo_validate.sh",
    ],
    "A4_PRAXIS_CLOUD_Work": [
        "docs/ADVANTAGE.md",
        "docs/GOLDEN_PATH.md",
        "docs/TOUR.md",
    ],
    "tacitus-political-policy-second-brain": [
        "docs/ADVANTAGE.md",
        "docs/GOLDEN_PATH.md",
        "docs/TOUR.md",
        "scripts/demo_capsule.sh",
    ],
    "Baroque-music-room": [
        "docs/ADVANTAGE.md",
        "docs/GOLDEN_PATH.md",
        "scripts/smoke.mjs",
        "scripts/preview.sh",
    ],
    "Poetry-I-Like": [
        "docs/ADVANTAGE.md",
        "docs/GOLDEN_PATH.md",
        "scripts/smoke.mjs",
        "scripts/preview.sh",
    ],
    "cc-graph-TACITUS-upgrade": [
        "docs/ADVANTAGE.md",
        "docs/GOLDEN_PATH.md",
        "scripts/check_docs_links.py",
    ],
    "osk": [
        "docs/ADVANTAGE.md",
        "docs/GOLDEN_PATH.md",
        "docs/TOUR.md",
    ],
}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--repos-root",
        type=Path,
        help="Directory containing sibling clones (e.g. .../work/repos)",
    )
    args = parser.parse_args(argv)

    missing_profile = [rel for rel in REQUIRED_PROFILE if not (ROOT / rel).is_file()]
    report = {
        "profile_root": str(ROOT),
        "profile_missing": missing_profile,
        "repos_checked": 0,
        "repo_gaps": {},
    }

    if args.repos_root:
        root = args.repos_root.expanduser().resolve()
        for name, paths in EXPECTED.items():
            report["repos_checked"] += 1
            repo = root / name
            if not repo.is_dir():
                report["repo_gaps"][name] = ["<repo directory missing>"]
                continue
            gaps = [rel for rel in paths if not (repo / rel).is_file()]
            if gaps:
                report["repo_gaps"][name] = gaps

    ok = not report["profile_missing"] and not report["repo_gaps"]
    report["ok"] = ok
    print(json.dumps(report, indent=2))
    return 0 if ok else 2


if __name__ == "__main__":
    raise SystemExit(main())
