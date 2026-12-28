# Giulio Catanzariti

**Multilateral diplomacy · Political analysis · AI for policy**

I’m a former UN Political Affairs Officer on the Syria desk. I prepared political analysis and briefings for UN leadership and engaged with diplomats and civil society. My work is in diplomacy, the United Nations, and multilateral politics. [Sciences Po interview](https://www.sciencespo.fr/carrieres/en/news/giulio-catanzariti-political-affairs-officer-syria-team-of-the-un-department-of-political-and-peacebuilding-affairs/)

I am currently building [TACITUS](https://tacitus.me/), AI infrastructure for policy, diplomacy and evidence-intensive knowledge work. The tools help teams preserve institutional context, compare sources, test assumptions, and trace conclusions back to evidence.

[**TACITUS GitHub organization**](https://github.com/TACITUS-me) · [System architecture](https://github.com/TACITUS-me/.github/blob/main/docs/SYSTEM.md) · [Maintained projects and Hugging Face research](https://github.com/TACITUS-me/.github/blob/main/docs/ECOSYSTEM.md)

[Review a Syria policy briefing](https://github.com/TACITUS-me/Open_Starting_Kpipeline_TACITUS#check-a-briefing-against-the-evidence) · [Try DOXA Lab](https://giuliocc-doxa-lab.static.hf.space/) · [Explore Wind Tunnel polling research](https://giuliocc-windtunnel-lab.static.hf.space/)

[LinkedIn](https://www.linkedin.com/in/giuliocatanzariti/) · [Published writing](https://concordiadiscors.org/author/giulio/) · [TACITUS](https://tacitus.me/) · [🤗 Hugging Face — personal](https://huggingface.co/Giuliocc) · [🤗 Hugging Face — TACITUS](https://huggingface.co/tacitusme)

![Four diplomats discuss a map around a lamp-lit table overlooking the New York waterfront](assets/multilateral-diplomacy-scene.webp)

[Browse the Baroque listening atlas](https://sargonxg.github.io/Baroque-music-room/) · [Open the poetry reader](https://sargonxg.github.io/Poetry-I-Like/)

## AI research on Hugging Face

[**🤗 Explore models, datasets and demos**](https://huggingface.co/Giuliocc) · [**TACITUS research organization**](https://huggingface.co/tacitusme)

GitHub hosts our software and reproducible workflows; Hugging Face hosts the research artifacts behind them: compact language models, evaluation datasets, experimental results and interactive demonstrations. Our focus is evidence-grounded AI for diplomacy, political analysis and conflict research — preserving the distinction between what a source says, what a model infers, and what a human reviewer can substantiate.

As of December 2026, the personal Hugging Face portfolio contains **10 public model repositories, 19 public datasets and 5 public Spaces**. The TACITUS organization provides a separate research entry point.

| Research area | Selected models and datasets | Interactive demo |
| --- | --- | --- |
| **TACITUS — evidence and conflict structure** | [Evidence classifier](https://huggingface.co/Giuliocc/tacitus-evidence-base), [actor extraction](https://huggingface.co/Giuliocc/tacitus-actors-base), [event extraction](https://huggingface.co/Giuliocc/tacitus-events-base), [Evidence Suite](https://huggingface.co/datasets/Giuliocc/tacitus-evidence-suite) | [Source Lab](https://huggingface.co/spaces/Giuliocc/tacitus-source-lab) · [TACITUS Share](https://huggingface.co/spaces/Giuliocc/TACITUS_Share) |
| **DOXA — political discourse and framing** | [Evidence verifier](https://huggingface.co/Giuliocc/doxa-evidence-verifier), [wording encoder](https://huggingface.co/Giuliocc/doxa-wording-encoder), [wording benchmark](https://huggingface.co/datasets/Giuliocc/doxa-wording-benchmark), [matched coverage](https://huggingface.co/datasets/Giuliocc/doxa-matched-coverage) | [DOXA Lab](https://huggingface.co/spaces/Giuliocc/doxa-lab) · [Scorecard](https://huggingface.co/spaces/Giuliocc/doxa-scorecard) |
| **Wind Tunnel — synthetic audience research** | [Response encoder](https://huggingface.co/Giuliocc/windtunnel-response-encoder), [cross-wave response model](https://huggingface.co/Giuliocc/windtunnel-response-cross-wave), [CES cross-wave benchmark](https://huggingface.co/datasets/Giuliocc/windtunnel-ces-cross-wave), [CiviSphere population data](https://huggingface.co/datasets/Giuliocc/civisphere-population) | [Polling Lab](https://huggingface.co/spaces/Giuliocc/windtunnel-lab) |

**Research principle:** Models are instruments for analysis, not arbiters of political truth. We publish [experiment receipts](https://huggingface.co/datasets/Giuliocc/tacitus-experiment-runs), document provenance and evaluation limits, and distinguish provisional or synthetic annotations from human-reviewed evidence. These are research and development artifacts, not independently validated production systems; synthetic polling is not a substitute for representative surveys. Consult each model or dataset card for licensing, intended use and limitations.

## Try a TACITUS example

A draft on Syria cites the right paragraph of Security Council resolution 2254 and still drops the timetable for elections. [Read the draft beside the source](https://github.com/sargonxg/TACITUS-Knowledge-Pipeline-open/blob/main/reference-pipeline/examples/syria-negotiation/agent-step-2/draft.md) or [reproduce it locally](https://github.com/TACITUS-me/Open_Starting_Kpipeline_TACITUS).

[Maintained projects](https://github.com/TACITUS-me/.github/blob/main/docs/ECOSYSTEM.md) · [Two tests for a reviewer](https://github.com/TACITUS-me/.github/blob/main/docs/ADVANTAGE.md) · [How the tools exchange evidence](docs/CROSS_REPO_VERIFICATION.md)

## What I’m building at TACITUS

[tacitus.me](https://tacitus.me/) is the hub for this work. The public repositories below are the core of the current build.

### TACITUS Knowledge Pipeline

**Turn source documents into evidence-linked knowledge graphs for policy and conflict analysis.** Build a source graph, assemble evidence for a specific policy question, and generate a review worksheet locally.

[Repository](https://github.com/sargonxg/TACITUS-Knowledge-Pipeline-open) · [Five offline policy workflows](https://github.com/sargonxg/TACITUS-Knowledge-Pipeline-open/blob/main/docs/POLITICAL_TASK_WORKFLOWS.md)

### DOXA by TACITUS

![Two researchers compare a highlighted report with a speech transcript and its audio waveform](assets/doxa-scene.webp)

**Compare how texts frame the same issue.** DOXA runs locally on documents and speech transcripts. Set criteria for political framing or evidence of prejudice, see where a reading is uncertain, and trace each scorecard finding to an exact passage or timestamp.

[Repository and setup](https://github.com/sargonxg/DOXA-by-TACITUS) · [Worked scorecard](https://github.com/sargonxg/DOXA-by-TACITUS#worked-scorecard) · [Download DOXA](https://github.com/sargonxg/DOXA-by-TACITUS/releases/latest) · [DOXA Lab demo](https://giuliocc-doxa-lab.static.hf.space/)

### TCGC benchmark

**A benchmark in development for evaluating how AI interprets evidence, actors, and commitments in policy and conflict texts.**

[Repository](https://github.com/sargonxg/TCGC_TACITUS-Conflict-Grammar-Corpus_BENCHMARK) · [Project page](https://www.tacitus.me/research/tcgc)

### Middle East political analysis

**Explore historical conflict observations and country data, inspect the sources, and export a cited selection.** Syria is the first curated country collection in this public-source toolkit.

[Repository](https://github.com/sargonxg/Syria-political-analysis) · [Historical atlas guide](https://github.com/sargonxg/Syria-political-analysis/blob/main/docs/historical-atlas.md)

### Wind Tunnel by TACITUS

![Kite, a teal bird, flies between two paths in a glass tunnel while researchers compare charts](assets/wind-tunnel-scene.webp)

**Rehearse a policy or message before fieldwork.** Wind Tunnel lets you compare alternative proposals or wording with the same modeled audience. Use the simulated responses to spot questions worth taking into interviews or surveys, then compare them with the responses you collect.

[Explore historical survey estimates](https://giuliocc-windtunnel-lab.static.hf.space/) · [Sign in to run a quick simulation](https://windtunnel.tacitus.me/quick-simulation)

### TACITUS App

![An archivist hands a tabbed evidence folder to a colleague in a library with a source graph](assets/tacitus-app-scene.webp)

**Carry the evidence and working context into the next task.** In the TACITUS App pilot, teams save source passages, working assumptions, instructions, and examples. You can select the versions a question needs, preview what will go into the conversation, and share that selection for a teammate to reuse. A context receipt records the selection for review.

[Open the app](https://app.tacitus.me/)

## Other public tools

- **TACITUS Workbench.** Inspect attributed claims and omissions alongside the source passages and reopen a historical research selection. [Repository](https://github.com/sargonxg/tacitus-workbench) · [Syria briefing example](https://github.com/sargonxg/tacitus-workbench/blob/main/apps/workbench/docs/policy-workflow.md)

[Browse the TACITUS organization](https://github.com/TACITUS-me) · [Public project map](docs/PUBLIC_PROJECT_MAP.md) · [Research and design notes](docs/RESEARCH_AND_DESIGN.md)

<details>
<summary>See an evidence-linked Syria brief</summary>

Prepare a historical briefing with the reference pipeline, then inspect the draft beside the source passage in Workbench. The example records which context went into the model run and what the reviewer can check. [Briefing workflow](https://github.com/sargonxg/TACITUS-Knowledge-Pipeline-open/blob/main/reference-pipeline/docs/model-workflows.md)

![Actual Workbench view of a draft briefing alongside its historical source](assets/tacitus-policy-workflow.png)

</details>

<details>
<summary>Play the House of Evidence</summary>

The original 8-bit adventure uses a fictional harbor case to practice attributing a statement, preserving a condition, and checking dates before drafting a brief. Run it locally with Python.

```sh
git clone https://github.com/sargonxg/sargonxg.git
cd sargonxg
python -m http.server 8765 --bind 127.0.0.1 --directory tacitus-demo
```

Open [the local game](http://127.0.0.1:8765/). [Game credits and controls](tacitus-demo/CREDITS.md) · [Project guide](TACITUS_GUIDE.md) · [Visual identity](docs/VISUAL_IDENTITY.md)

</details>

## Writing and background

I edit and write for **Concordia Discors**, a magazine on polarization, pluralism, and civic virtue. [The Conflict Resolution Machine and the Human Remainder](https://concordiadiscors.org/the-conflict-resolution-machine-and-the-human-remainder/) · [The Questioner and the Republic](https://concordiadiscors.org/the-questioner-and-the-republic-on-alexander-karps-moral-vision-of-technology/)

I’m developing **Next Diplomacy**, a publication on diplomacy, AI policy, and international cooperation. [Next Diplomacy](https://nextdiplomacy.substack.com/) · [Age of Abundance](https://x.com/AoAbundance)

I’m based in New York and studied at Columbia SIPA, Sciences Po, and LUISS Guido Carli. I’m open to roles in diplomacy, UN and multilateral affairs, political analysis, and AI governance. [X](https://x.com/CatanzaGi)

<details>
<summary>Project status and verification</summary>

[Current project status](docs/project-status.md) · [Verified workflows](docs/VERIFIED_WORKFLOWS_2026-11-10.md) · [Validation protocol](docs/VALIDATION_PROTOCOL.md) · [Profile presentation](docs/PROFILE-PRESENTATION.md)

This repository checks itself: [CI](.github/workflows/ci.yml) runs the catalog tests, a relative-link check and a [live audit](scripts/audit_portfolio.py) of the public repositories.

</details>

## License

This profile repository does **not** include a LICENSE file and grants **no** reuse rights beyond GitHub’s terms of service viewing. Individual project repositories declare their own licenses or reserved rights.
