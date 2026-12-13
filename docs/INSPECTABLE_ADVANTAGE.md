# A reviewer's guide to TACITUS

[Maintained directory and checks](https://github.com/TACITUS-me/.github/blob/main/docs/ECOSYSTEM.md) · [System design](https://github.com/TACITUS-me/.github/blob/main/docs/SYSTEM.md)

| Check | Evidence to inspect | Limit |
| --- | --- | --- |
| Does the brief preserve the terms of the mandate? | [Resolution 2254 exercise](https://github.com/TACITUS-me/.github/blob/main/docs/ADVANTAGE.md) | A citation can resolve even if a material condition is absent. |
| Can a colleague recover the source edition? | [NIST comparison](https://github.com/sargonxg/TACITUS-Knowledge-Pipeline-open/tree/main/reference-pipeline/examples/citation-guidance) | An identifier can move between editions. |
| Can Workbench read the same evidence bytes? | [Policy and research handoff checks](CROSS_REPO_VERIFICATION.md) | Import tests measure compatibility. A reader must still judge the analysis. |
| Can a reader verify a comparison of language? | [DOXA scorecard](https://github.com/sargonxg/DOXA-by-TACITUS#worked-scorecard) | A proposed interpretation may be disputed. |
| Can a team test a survey question before fieldwork? | [Wind Tunnel lab](https://huggingface.co/spaces/Giuliocc/windtunnel-lab) | Simulations cannot establish public opinion. |

## Format compatibility

[Active format identities](format-registry.json) are checked against the current public examples. The native schema is part of [Workbench](https://github.com/sargonxg/tacitus-workbench/tree/main/vendor/capsule-core). Older [format descriptions](historical-format-registry.json) are retained for interpreting prior exports. Matching a marker does not prove full payload validity or authorize automatic conversion.
