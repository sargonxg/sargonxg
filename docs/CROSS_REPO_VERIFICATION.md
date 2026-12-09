# Cross-repository verification

The [policy workflow CI](https://github.com/sargonxg/sargonxg/actions/workflows/cross-repo-policy.yml) checks the current public `main` branches of Knowledge Pipeline and Workbench from fresh checkouts, on a weekly schedule and when this integration test changes.

It builds the historical Syria negotiation context, replays two committed model recordings without calling a provider, compares the regenerated artifact byte-for-byte with the producer and consumer fixtures, checks context hashes and pending human review, and executes the Workbench policy reader tests (including rejection of altered citations, checksums and review states). It then type-checks and builds the consumer. The artifact receipt records both actual commit SHAs and the workflow hash. A passing result requires the entire job, not merely the presence of a receipt.

This is a recorded interoperability check, not a live-model benchmark, native capsule integration, current Syria assessment, browser acceptance run, or verification of PRAXIS deployment. The repository-specific CI suites retain their separate scope. No credentials or paid model calls are needed.

## Historical research selections

The [historical research handoff CI](https://github.com/sargonxg/sargonxg/actions/workflows/cross-repo-research.yml) independently checks current public main branches of the Syria political analysis kit and Workbench. It generates bounded event and GDP selections from the committed provider-data snapshots, validates each on the producer side, imports the actual exported bytes in the consumer, checks byte-exact re-export and rejects tampered counts and dangling dataset references. It records both commit SHAs and per-file hashes, and runs the existing reader contract suite. It is scheduled weekly; no new data collection, live inference, causal claim, native capsule or hosted deployment is tested.
