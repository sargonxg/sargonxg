# TACITUS: 50-point engineering program

Baseline: 9 December 2026. Owner: repository maintainer. Teams below are functional workstreams, not claims of assigned human staff or autonomous agents. This program supersedes the broad checklist in [issue #12](https://github.com/sargonxg/sargonxg/issues/12), while preserving its evidence trail.

**Release rule:** verified = evidence for stated scope, not production certification. In progress = some concrete work, not complete. Open = unverified. Admin blocked = account-level permission needed. No disabling checks, ignoring advisories, invented metrics, unapproved deployments, or license changes. Review each main SHA and exact CI evidence before closing an item. P0: sections 1–2; P1: sections 3–4; P2: section 5. Research targets depend on rights and independent review capacity.

## Release control and reliability

| # | Task | Acceptance criterion | Status |
| --- | --- | --- | --- |
| 1 | Inventory all supported repositories and default branches | Maintain exact SHAs, owners, visibility and support tier; historical repos excluded from release guarantees. | In progress |
| 2 | Require pull requests and passing checks | Configure main rulesets with no force pushes or deletion; verify actual required check names. | Admin blocked |
| 3 | Repair KAIROS native CI | Pass locked native tests and format checks on main; security separately gated. | Verified |
| 4 | Repair Workbench interface CI | Pass browser, TypeScript, build and integrity checks on main. | Verified |
| 5 | Repair Syria toolkit CI | Pass Linux/Windows, browser and container jobs on main. | Verified |
| 6 | Repair TCGC benchmark CI | Pass both Python versions, strict docs and existing coverage gate after integrating concurrent changes. | Verified |
| 7 | Enforce Knowledge Pipeline golden replay | Fail on artifact or checksum drift, incorrect recorded steps and review-state changes. | Verified |
| 8 | Establish CI freshness and failure ownership | Record weekly current-main smoke runs and triage failures with exact logs; no green-by-skip. | Open |
| 9 | Make clean checkout commands reliable | Every maintained project's documented start command runs in a clean runner without undocumented prerequisites. | In progress |
| 10 | Keep portfolio evidence current | Publish commit-linked verified scopes; distinguish recorded, native, live and hosted readiness. | Verified |

## Security and supply chain

| # | Task | Acceptance criterion | Status |
| --- | --- | --- | --- |
| 11 | AGON patch-level vulnerabilities | Verify Cargo-resolved updates and cargo audit; land once existing policy gate passes. | In progress |
| 12 | AGON maintenance migration | Replace or safely migrate chrono across time types, serialization and SQLx compatibility; cargo deny passes. | Open |
| 13 | KAIROS patch-level vulnerabilities | Resolve JSON, Tokio, URL, TLS and applicable library advisories; native and audit gates green. | In progress |
| 14 | KAIROS transitive graph dependencies | Trace Cozo/graph_builder/minreq pins; upgrade without losing graph behavior or trust-store safety. | Open |
| 15 | DIALECTICA compatible security patches | Verify actual resolver patch and full workspace/native tests; disclose remaining advisories. | In progress |
| 16 | DIALECTICA native dependency migration | Upgrade Ladybug/CXX safely; verify canonical native fixture, file-format compatibility and graph counts. | Open |
| 17 | DIALECTICA crypto migration | Use maintained patched curve implementation; known-vector signature and backward-compatibility tests. | Open |
| 18 | PRAXIS vulnerability inventory | Triage actual lockfile/runtime findings by reachable production paths; avoid blind major upgrades. | Open |
| 19 | TCGC, DOXA and remaining dependency scans | Audit runtime and optional ML/JS dependencies separately; document platform and version scope. | Open |
| 20 | Supply-chain baseline | Lock dependencies, verify artifact hashes, add SBOMs, least-privilege workflows, secret scans and SECURITY.md. | Open |

## Architecture and interoperability

| # | Task | Acceptance criterion | Status |
| --- | --- | --- | --- |
| 21 | Version format registry | Identify canonical schema IDs, owners, compatibility policy and explicit non-equivalent formats. | Open |
| 22 | Knowledge Pipeline to Workbench | Recompile context, replay committed steps, exact-byte import and rejection checks on current mains. | Verified |
| 23 | Syria Atlas to Workbench | Generate real bounded exports from clean snapshots and validate exact consumer export plus tampering checks. | Verified |
| 24 | Native capsule authoring to inspection | Build pinned Rust helpers; create archive, validate, reimport and reuse it; compare hashes. | Open |
| 25 | Prepared collection acceptance | Generate real 128/256 and FRUS collections with rights/provenance and run required browser suite. | Open |
| 26 | DIALECTICA to PRAXIS import | Build real local capsule, inspect, validate versioned import and round trip without silent loss. | Open |
| 27 | AGON to canonical claim representation | Map evidence, speaker, negation and qualifications without assuming semantic correctness. | Open |
| 28 | KAIROS to canonical time representation | Round-trip known/unknown time, interval boundaries, source dates and validity without fabricated timestamps. | Open |
| 29 | DOXA annotation interoperability | Export source-linked evidence and criterion versions; verify mapping without promoting judgments into facts. | Open |
| 30 | Migration and schema conformance | Add shared fixtures for valid, invalid, older and forward-unknown data; deterministic rejection or migration. | Open |

## Product completion and quality

| # | Task | Acceptance criterion | Status |
| --- | --- | --- | --- |
| 31 | Workbench native acceptance lane | Make TACITUS_ACCEPTANCE=1 run mandatory in its own configured job; keep current default suite intact. | Open |
| 32 | Policy Second Brain full stack | Clean build, local DB/service startup, ingest, query, cite, export, reimport; distinguish capsule-only scope. | Open |
| 33 | PRAXIS full local acceptance | Build and start isolated local workspace, authenticate test user, ingest and review synthetic content, export/reimport. | Open |
| 34 | PRAXIS production verification | Only authorized isolated test accounts; record deployed SHA, provider isolation and rollback evidence. | Open |
| 35 | DOXA release install | Build wheel, install in fresh env, doctor, UI smoke, export worked example, verify release hashes. | Open |
| 36 | Syria clean install and historical data | Build documented atlas and source snapshots, validate exports and container startup. | Verified |
| 37 | KAIROS and AGON CLI/server smoke | Credential-free doctor and fixtures, explicit health/readiness checks and graceful startup failure. | In progress |
| 38 | Malicious/malformed input suite | Test oversized input, traversal, archive bombs, broken UTF-8, invalid graph edges, injection and stale state. | In progress |
| 39 | Accessibility and responsive UX | Automated desktop/mobile accessibility; keyboard flows, visible failures, readable status and export affordances. | Open |
| 40 | Operational resilience and budgets | Timeouts, cancellation, concurrency, retry limits, resource caps, structured errors, reproducible performance receipts. | Open |

## Research integrity, releases and governance

| # | Task | Acceptance criterion | Status |
| --- | --- | --- | --- |
| 41 | Source rights and attribution | File-level license register, source citations and version/hash receipts; no automatic redistributions. | In progress |
| 42 | Data partition integrity | Group held-out sources, quarantine unreviewed records, prevent duplicate leakage and preserve original bytes. | In progress |
| 43 | Corpus scale with review boundaries | Aim for 10k provenance-linked examples; distinguish nominations, model proposals and genuinely reviewed examples. | In progress |
| 44 | Independent annotation and adjudication | Target 1k independently reviewed items only with qualified reviewer capacity; measure agreement and adjudicate. | Open |
| 45 | Baseline and ablation experiments | Compare raw LLM and typed workflow under identical evidence, model and budgets; report negative results. | Open |
| 46 | Calibration and uncertainty | Evaluate confidence, abstention, false citation and contradiction rates on held-out sources. | Open |
| 47 | Reproducible research release | Pin code/data/model versions, environment, seeds, licenses and results; publish reproducible receipts. | Open |
| 48 | README, package and release consistency | Accurate quickstart, supported platforms, semantic versions, SPDX metadata, citations and non-production limits. | In progress |
| 49 | Independent engineering and policy review | Obtain clean-host reproduction and expert review; track feedback, security escalation and resolved defects. | Open |
| 50 | Final release acceptance | All supported main branches meet documented gates; unresolved vulnerabilities, skipped acceptance or unavailable credentials block corresponding readiness claim. | Open |

## Evidence and execution cadence

- [Public verification status](project-status.md) and [cross-repository checks](CROSS_REPO_VERIFICATION.md).
- [Engineering issue tracker](https://github.com/sargonxg/sargonxg/issues/12), including prior CI evidence and blockers.
- [AGON security](https://github.com/sargonxg/AGON/issues/13), [DIALECTICA security](https://github.com/sargonxg/A3_DIALECTICAbyTACITUS_v3/issues/10), [KAIROS security repair](https://github.com/sargonxg/KAIROS-temporal-vision-TACITUS/pull/11).

Use short reviewed branches, clean builds, adversarial regressions and commit-specific receipts. Weekly cross-repo workflows already exist; other recurring gates must be added and verified before claiming they operate. Parallel dataset development must not be overwritten. Admin, private credentials, human adjudication and production deployment remain separate authorization gates.
