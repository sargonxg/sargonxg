# Inspectable advantage · what an engineering team should verify

This page is the portfolio’s done-definition checklist for TACITUS.me. It maps each public surface to a concrete inspectable advantage: exact evidence, bounded context, reviewability, and honest status.

## Done definition (tiers)

| Tier | Repos | Done when |
| --- | --- | --- |
| Ship / inspect | Knowledge Pipeline, Org starter (OSK), Workbench, DOXA, Syria atlas | ADVANTAGE + GOLDEN_PATH, &lt;10 min verify, CI green, honest non-claims |
| Research usable | DIALECTICA (A3), AGON, KAIROS, TCGC | doctor/demo receipt, GOLDEN_PATH, Dependabot triaged or documented |
| Status-honest lab | PRAXIS (A4), second-brain | pause/gates explicit, GOLDEN_PATH = supported path only |
| Showcase | Baroque, Poetry | smoke + preview/Pages path, ADVANTAGE |
| History | CONCORDIA (H2), cc-graph, archived A2s | archived or unmistakably non-product |

## Start here (30–90 minutes)

| Order | Open this | Verify path | Status |
| --- | --- | --- | --- |
| 1 | [Knowledge Pipeline](https://github.com/sargonxg/TACITUS-Knowledge-Pipeline-open) | [GOLDEN_PATH](https://github.com/sargonxg/TACITUS-Knowledge-Pipeline-open/blob/main/docs/GOLDEN_PATH.md) · `bash reference-pipeline/scripts/golden_path_syria.sh` | Reference, CI-tested |
| 2 | [Workbench](https://github.com/sargonxg/tacitus-workbench) | [GOLDEN_PATH](https://github.com/sargonxg/tacitus-workbench/blob/main/docs/GOLDEN_PATH.md) · Policy briefing `?mode=workflow` | Local tool |
| 3 | [DOXA](https://github.com/sargonxg/DOXA-by-TACITUS) | [GOLDEN_PATH](https://github.com/sargonxg/DOXA-by-TACITUS/blob/main/docs/GOLDEN_PATH.md) · worked example | Runnable release |
| 4 | [Middle East atlas](https://github.com/sargonxg/Syria-political-analysis) | [GOLDEN_PATH](https://github.com/sargonxg/Syria-political-analysis/blob/main/docs/GOLDEN_PATH.md) · policy-case demo | Runnable research kit |
| 5 | [TCGC](https://github.com/sargonxg/TCGC_TACITUS-Conflict-Grammar-Corpus_BENCHMARK) | [GOLDEN_PATH](https://github.com/sargonxg/TCGC_TACITUS-Conflict-Grammar-Corpus_BENCHMARK/blob/main/docs/GOLDEN_PATH.md) · `demo_validate.sh` | Alpha benchmark |

## Capability matrix

| Capability | Where to inspect it | What “good” looks like | Not claimed |
| --- | --- | --- | --- |
| Exact source retention | KP `brief.md` / Workbench citation pane / DOXA scorecard | Quoted spans match source bytes or timestamps | Truth of the underlying politics |
| Bounded context packets | KP `capsule.json` + receipt | Required statements retained; omissions explicit; byte budget enforced | Optimal summarization quality |
| Human review states | KP / DIALECTICA / second-brain docs | Proposals ≠ approvals; review receipts are separate objects | Automated adjudication |
| Historical observation atlas | Syria kit | UCDP/World Bank fields stay provider-qualified | Causal inference |
| Framing / prejudice evidence | DOXA | Criteria, uncertainty, and passage links are visible | Legal or HR findings |
| Temporal structure | KAIROS `demo_mock.sh` | Events/relations inspectable without live LLM | Live extraction accuracy |
| Conflict perception objects | AGON `demo_advantage.sh` | Exact quotes pass; forged quotes fail | Production analyst replacement |
| Evaluation surface | TCGC sample validate | Schema/corpus path is reproducible | Published leaderboard superiority |
| Hosted policy workspace | PRAXIS / App | Status and pause boundaries are explicit | Always-on hosted generation |

## Research-engine demos (&lt;10 minutes)

| Engine | Command | Docs |
| --- | --- | --- |
| KAIROS | `bash scripts/demo_mock.sh` | [ADVANTAGE](https://github.com/sargonxg/KAIROS-temporal-vision-TACITUS/blob/main/docs/ADVANTAGE.md) · [GOLDEN_PATH](https://github.com/sargonxg/KAIROS-temporal-vision-TACITUS/blob/main/docs/GOLDEN_PATH.md) |
| AGON | `bash scripts/demo_advantage.sh` | [ADVANTAGE](https://github.com/sargonxg/AGON/blob/main/docs/ADVANTAGE.md) · [GOLDEN_PATH](https://github.com/sargonxg/AGON/blob/main/docs/GOLDEN_PATH.md) |
| DIALECTICA | `bash scripts/demo_welcome.sh` | [ADVANTAGE](https://github.com/sargonxg/A3_DIALECTICAbyTACITUS_v3/blob/main/docs/ADVANTAGE.md) · [GOLDEN_PATH](https://github.com/sargonxg/A3_DIALECTICAbyTACITUS_v3/blob/main/docs/GOLDEN_PATH.md) |
| TCGC | `bash scripts/demo_validate.sh` | [ADVANTAGE](https://github.com/sargonxg/TCGC_TACITUS-Conflict-Grammar-Corpus_BENCHMARK/blob/main/docs/ADVANTAGE.md) · [GOLDEN_PATH](https://github.com/sargonxg/TCGC_TACITUS-Conflict-Grammar-Corpus_BENCHMARK/blob/main/docs/GOLDEN_PATH.md) |

Also: Knowledge Pipeline `bash reference-pipeline/scripts/golden_path_syria.sh` → Workbench Policy briefing.

## Cross-repo golden paths

1. **Pipeline → Workbench (recorded)** — [KP GOLDEN_PATH](https://github.com/sargonxg/TACITUS-Knowledge-Pipeline-open/blob/main/docs/GOLDEN_PATH.md) then [Workbench GOLDEN_PATH](https://github.com/sargonxg/tacitus-workbench/blob/main/docs/GOLDEN_PATH.md).
2. **Atlas → research selection → Workbench reader** — [Syria GOLDEN_PATH](https://github.com/sargonxg/Syria-political-analysis/blob/main/docs/GOLDEN_PATH.md).
3. **Capsule-only developer path** — [second-brain GOLDEN_PATH](https://github.com/sargonxg/tacitus-political-policy-second-brain/blob/main/docs/GOLDEN_PATH.md) (`demo_capsule.sh`).

## How this supports tacitus.me

- **App / PRAXIS:** portable context, review, and evidence packets are the open substrate while hosted generation remains paused.
- **Wind Tunnel / DOXA:** separate products for audience rehearsal and framing evidence; public code shows the measurement posture.
- **Research engines (DIALECTICA, AGON, KAIROS, TCGC):** deepen structure, time, conflict grammar, and evaluation without overstating product readiness.

## Status vocabulary (short)

- **Runnable:** documented local commands pass within stated scope.
- **Reference:** educational/reproducible compiler or notebooks, not the production stack.
- **Experimental:** active research; interfaces may change.
- **Historical:** retained for provenance; not a current product commitment.

Repository READMEs and licenses remain authoritative for reuse terms. This profile repository itself grants **no license** unless a LICENSE file is added later.

## Portfolio hygiene script

```sh
python3 scripts/verify_inspectable_portfolio.py --repos-root /path/to/sibling/clones
```

It checks that ADVANTAGE/GOLDEN_PATH/demo entrypoints exist across the public product and research surfaces.
