# Public project map

Reviewed 2026-12-13. 19 public repositories across [sargonxg](https://github.com/sargonxg) and [TACITUS-me](https://github.com/TACITUS-me). Private repositories are excluded.

The [organization directory](https://github.com/TACITUS-me/.github/blob/main/docs/ECOSYSTEM.md) features 7 maintained TACITUS repositories. The inventory here also includes independent projects and other repositories that remain visible on GitHub.

Start with the [briefing replay](https://github.com/TACITUS-me/Open_Starting_Kpipeline_TACITUS) or the [reviewer's guide](https://github.com/TACITUS-me/.github/blob/main/docs/ADVANTAGE.md). Each project retains its own code and source terms.

## Maintained TACITUS projects

| Repository | What it is | Kind | License | Next useful step |
| --- | --- | --- | --- | --- |
| [sargonxg/TACITUS-Knowledge-Pipeline-open](https://github.com/sargonxg/TACITUS-Knowledge-Pipeline-open) | Runnable policy-data pipeline with exact sources, ontology validation, bounded context, explicit model adapters and a tested two-step evidence-inspection agent. Real Cloudflare recordings; general quality gains remain unproven. | Reference implementation | Apache-2.0 | Replay the two recorded responses and compare the result with the Workbench fixture. |
| [sargonxg/DOXA-by-TACITUS](https://github.com/sargonxg/DOXA-by-TACITUS) | Local tool for comparing political framing and evidence of prejudice in documents and speech transcripts, with every scorecard finding traced to an exact passage. | Local tool | Apache-2.0 | Add a second worked study and a hosted-free sample dataset. |
| [sargonxg/tacitus-workbench](https://github.com/sargonxg/tacitus-workbench) | Review a policy draft against exact quotations. Unmatched time intervals are highlighted. Native builds include the pinned Rust libraries. | Local tool | None declared | Select the third item of the Syria example and inspect the missing election timetable. |
| [sargonxg/Syria-political-analysis](https://github.com/sargonxg/Syria-political-analysis) | Historical Middle East research atlas and source toolkit. Exports curated semantic-document records and required context to the separate policy drafting pipeline; no current situation assessment. | Research toolkit | MIT | Export a dated selection and reopen it in Workbench. |
| [sargonxg/TCGC_TACITUS-Conflict-Grammar-Corpus_BENCHMARK](https://github.com/sargonxg/TCGC_TACITUS-Conflict-Grammar-Corpus_BENCHMARK) | Alpha conflict-grammar corpus and scorer; separate inspector for actual policy-workflow recordings. CC BY-NC-SA 4.0. Reference integrity is not a semantic-quality benchmark. | Benchmark (alpha) | NOASSERTION | Add expert-adjudicated held-out tasks and explicitly report reviewer agreement. |
| [TACITUS-me/Open_Starting_Kpipeline_TACITUS](https://github.com/TACITUS-me/Open_Starting_Kpipeline_TACITUS) | Reproduce a historical briefing, a team handoff and a source-edition comparison with the tested Pipeline revision. | Pinned starter | Apache-2.0 | Compare the third item in the recorded Syria draft with paragraph 4. |
| [TACITUS-me/.github](https://github.com/TACITUS-me/.github) | Directory, worked examples, community guidance and public visibility check. | Organization profile | None declared | Read the review exercise and follow the links to the latest checks. |

<details>
<summary>Other publicly visible experiments and historical projects (9)</summary>

| Repository | Role | License |
| --- | --- | --- |
| [sargonxg/A3_DIALECTICAbyTACITUS_v3](https://github.com/sargonxg/A3_DIALECTICAbyTACITUS_v3) | Research engine | Apache-2.0 |
| [sargonxg/AGON](https://github.com/sargonxg/AGON) | Research engine | Apache-2.0 |
| [sargonxg/KAIROS-temporal-vision-TACITUS](https://github.com/sargonxg/KAIROS-temporal-vision-TACITUS) | Research prototype | NOASSERTION |
| [sargonxg/tacitus-political-policy-second-brain](https://github.com/sargonxg/tacitus-political-policy-second-brain) | Integration lab | Apache-2.0 |
| [sargonxg/worldmonitor_TACITUS](https://github.com/sargonxg/worldmonitor_TACITUS) | Integration lab | AGPL-3.0 |
| [sargonxg/A4_PRAXIS_CLOUD_Work](https://github.com/sargonxg/A4_PRAXIS_CLOUD_Work) | Paused product source | NOASSERTION |
| [TACITUS-me/DIALECTICA_by_TACITUS_A2](https://github.com/TACITUS-me/DIALECTICA_by_TACITUS_A2) | Earlier prototype (archived) | NOASSERTION |
| [sargonxg/cc-graph-TACITUS-upgrade](https://github.com/sargonxg/cc-graph-TACITUS-upgrade) | Superseded experiment | Apache-2.0 |
| [sargonxg/H2_CONCORDIA_GHACK_SUBMISSION](https://github.com/sargonxg/H2_CONCORDIA_GHACK_SUBMISSION) | Completed hackathon prototype | None declared |

</details>

## Founder profile

| Repository | What it is | Kind | License | Next useful step |
| --- | --- | --- | --- | --- |
| [sargonxg/sargonxg](https://github.com/sargonxg/sargonxg) | Giulio Catanzariti: diplomacy, political analysis and source-linked AI research tools. Public project map, runnable examples and engineering review. | Profile | None declared | Keep the task selector, public-only readiness and original visual policy synchronized. |

## Independent personal projects

| Repository | What it is | Kind | License | Next useful step |
| --- | --- | --- | --- | --- |
| [sargonxg/Poetry-I-Like](https://github.com/sargonxg/Poetry-I-Like) | Browser reading room with 145 complete poems by 126 poets, including Italian, French and Polish originals with English translations. | Personal project | NOASSERTION | Independent personal project; no TACITUS roadmap. |
| [sargonxg/Baroque-music-room](https://github.com/sargonxg/Baroque-music-room) | Listening atlas of 102 Baroque composers with a curated keyboard desk, scores and MIDI. | Personal project | NOASSERTION | Independent personal project; no TACITUS roadmap. |

## Maintain this map

The source is [data/public-projects.json](../data/public-projects.json). Run `python scripts/audit_portfolio.py` to compare it with live GitHub metadata, edit the JSON, then run `python scripts/build_project_catalog.py` and `python scripts/test_project_catalog.py`.
