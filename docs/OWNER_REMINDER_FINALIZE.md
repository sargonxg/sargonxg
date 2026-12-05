# Owner reminder · portfolio finalize pass (December 2026)

Agent work completed the inspectable/GOLDEN_PATH/docs/CI hygiene. These items need **your** GitHub UI / credentials:

1. **Revoke the temporary PAT** used for this hygiene session (and delete any local helper that held it).
2. **Pin profile repos** (KP, DOXA, Workbench, Syria, TCGC) on https://github.com/sargonxg  
3. **Pin org repos** (Open starter + `.github`) on https://github.com/TACITUS-me  
4. **Website URLs** after first green Pages deploys:
   - Baroque → `https://sargonxg.github.io/Baroque-music-room/` (confirm Actions → Pages succeeded)
   - Poetry → `https://sargonxg.github.io/Poetry-I-Like/`
5. **Dismiss zombie Actions** / unused workflow runs where UI still shows stale failures.
6. **Dependabot PR reviews:** A4 (75 alerts — see `docs/SECURITY_ADVISORIES.md`; accept heavy ML while AI paused), TCGC optional baselines, A3 zip alerts should clear after `zip 9.9.0` (confirm UI).
7. **License decisions later** if you want SPDX on workbench / profile / H2 — do **not** invent LICENSE files casually; H2 is archived with reserved rights.
8. **H2** is archived (`H2_CONCORDIA_GHACK_SUBMISSION`); leave it archived.
9. **Private** site/store repos were not touched.

Portfolio verifier (green at finalize):

```sh
python3 scripts/verify_inspectable_portfolio.py --repos-root /path/to/clones
```
