# Inspectable advantage · what an engineering team should verify

This page is the portfolio’s “why these repos matter” checklist for TACITUS.me. It maps each public surface to a concrete inspectable advantage: exact evidence, bounded context, reviewability, and honest status.

## Start here (30–90 minutes)

| Order | Open this | Advantage you can verify | Status |
| --- | --- | --- | --- |
| 1 | [Knowledge Pipeline](https://github.com/sargonxg/TACITUS-Knowledge-Pipeline-open) | Offline build produces `brief.md`, `capsule.json`, and a receipt with `model_calls: 0` | Reference, CI-tested |
| 2 | [Workbench](https://github.com/sargonxg/tacitus-workbench) | Recorded Syria/July-1914 examples keep citations beside source text; imports stay in memory | Local tool |
| 3 | [DOXA](https://github.com/sargonxg/DOXA-by-TACITUS) | Worked scorecard ties findings to exact passages/timestamps | Runnable release |
| 4 | [Middle East atlas](https://github.com/sargonxg/Syria-political-analysis) | Policy-case HTML + research selections preserve provider fields and omissions | Runnable research kit |
| 5 | [TCGC](https://github.com/sargonxg/TCGC_TACITUS-Conflict-Grammar-Corpus_BENCHMARK) | Sample items validate with typed conflict-grammar schema | Alpha benchmark |

## Capability matrix

| Capability | Where to inspect it | What “good” looks like | Not claimed |
| --- | --- | --- | --- |
| Exact source retention | KP `brief.md` / Workbench citation pane / DOXA scorecard | Quoted spans match source bytes or timestamps | Truth of the underlying politics |
| Bounded context packets | KP `capsule.json` + receipt | Required statements retained; omissions explicit; byte budget enforced | Optimal summarization quality |
| Human review states | KP / DIALECTICA / second-brain docs | Proposals ≠ approvals; review receipts are separate objects | Automated adjudication |
| Historical observation atlas | Syria kit | UCDP/World Bank fields stay provider-qualified | Causal inference |
| Framing / prejudice evidence | DOXA | Criteria, uncertainty, and passage links are visible | Legal or HR findings |
| Temporal structure | KAIROS mock server | Events/relations inspectable without live LLM | Live extraction accuracy |
| Conflict perception objects | AGON fixtures/tests | Actors/claims/commitments are typed and test-backed | Production analyst replacement |
| Evaluation surface | TCGC sample validate | Schema/corpus path is reproducible | Published leaderboard superiority |
| Hosted policy workspace | PRAXIS / App | Status and pause boundaries are explicit | Always-on hosted generation |

## Research-engine demos (<10 minutes)

| Engine | Command | Advantage shown |
| --- | --- | --- |
| KAIROS | `bash scripts/demo_mock.sh` | Dated events/commitments/Allen relations retained |
| AGON | `bash scripts/demo_advantage.sh` | Exact quote spans pass; forged quotes fail |
| DIALECTICA | `bash scripts/demo_welcome.sh` | Portable capsule with review gates + temporal ledger |
| TCGC | `bash scripts/demo_validate.sh` | Typed sample items validate before trusting prose |

Also: Knowledge Pipeline `bash reference-pipeline/scripts/golden_path_syria.sh` → Workbench Policy briefing.

## Cross-repo golden paths

1. **Pipeline → Workbench (recorded)**  
   Build or open the Syria negotiation workflow result in KP, then inspect it in Workbench policy mode (`?mode=workflow` / Policy briefing). See [Workbench policy workflow](https://github.com/sargonxg/tacitus-workbench/blob/main/apps/workbench/docs/policy-workflow.md).

2. **Atlas → research selection → Workbench reader**  
   Export a bounded Syria selection, reopen it in the research-selection reader. No native capsule is implied.

3. **Capsule-only developer path**  
   Second-brain `scripts/check-capsule-release.py` proves portable capsule tooling without claiming full EdgeQuake MVP.

## How this supports tacitus.me

- **App / PRAXIS:** portable context, review, and evidence packets are the open substrate while hosted generation remains paused.
- **Wind Tunnel / DOXA:** separate products for audience rehearsal and framing evidence; public code shows the measurement posture.
- **Research engines (DIALECTICA, AGON, KAIROS, TCGC):** deepen structure, time, conflict grammar, and evaluation without overstating product readiness.

## Status vocabulary (short)

- **Runnable:** documented local commands pass within stated scope.
- **Reference:** educational/reproducible compiler or notebooks, not the production stack.
- **Experimental:** active research; interfaces may change.
- **Historical:** retained for provenance; not a current product commitment.

Repository READMEs and licenses remain authoritative for reuse terms.

## Portfolio hygiene script

From this profile repository:

```sh
python3 scripts/verify_inspectable_portfolio.py --repos-root /path/to/sibling/clones
```

It checks that ADVANTAGE/GOLDEN_PATH/demo entrypoints exist across the public product and research surfaces.
