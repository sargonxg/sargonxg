#!/usr/bin/env python3
"""Verify the declared registry against local checkouts of producer fixtures."""
import argparse
import hashlib
import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def verify(registry, checkouts):
    if registry.get("registry_version") != 1:
        raise ValueError("Unsupported registry version")
    entries = registry["entries"]
    if not entries:
        raise ValueError("Empty registry")
    seen = set()
    receipts = []
    for entry in entries:
        identity = entry["id"]
        if not isinstance(identity, str) or not identity or identity in seen:
            raise ValueError("Duplicate or empty format identity")
        seen.add(identity)
        if entry["conversion"] != "none":
            raise ValueError("No implicit cross-format conversion is authorized")
        repo = entry["producer"]
        if not re.fullmatch(r"[A-Za-z0-9_.-]+", repo) or repo in {".", ".."}:
            raise ValueError("Invalid repository identity")
        producer = (checkouts / repo).resolve()
        if producer.parent != checkouts.resolve():
            raise ValueError("Repository outside checkouts")
        fixture = (producer / entry["fixture"]).resolve()
        if not fixture.is_relative_to(producer):
            raise ValueError("Fixture outside producer")
        raw = fixture.read_bytes()
        value = json.loads(raw)
        for key in entry["selector"]:
            value = value[key]
        if type(value) is not str or value != entry["marker"]:
            raise ValueError(f"{identity}: format marker drift")
        commit = subprocess.check_output(
            ["git", "-C", str(producer), "rev-parse", "HEAD"], text=True
        ).strip()
        receipts.append({"id": identity, "repository": repo, "commit": commit,
                         "fixture": entry["fixture"], "sha256": hashlib.sha256(raw).hexdigest()})
    return receipts

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--checkouts", required=True, type=Path)
    parser.add_argument("--receipt", required=True, type=Path)
    args = parser.parse_args()
    registry = json.loads((ROOT / "docs/format-registry.json").read_text())
    receipts = verify(registry, args.checkouts)
    args.receipt.parent.mkdir(parents=True, exist_ok=True)
    args.receipt.write_text(json.dumps({"scope": registry["scope"], "verified": receipts}, indent=2) + "\n")
    print(f"Verified {len(receipts)} declared format identities; no conversion implied.")

if __name__ == "__main__":
    main()
