# Cross-repository verification

The [policy workflow CI](https://github.com/sargonxg/sargonxg/actions/workflows/cross-repo-policy.yml) checks the current public `main` branches of Knowledge Pipeline and Workbench from fresh checkouts, on a weekly schedule and when this integration test changes.

It builds the historical Syria negotiation context, replays two committed model recordings without calling a provider, compares the regenerated artifact byte-for-byte with the producer and consumer fixtures, checks context hashes and pending human review, and executes the Workbench policy reader tests (including rejection of altered citations, checksums and review states). It then type-checks and builds the consumer. The artifact receipt records both actual commit SHAs and the workflow hash. A passing result requires the entire job, not merely the presence of a receipt.

This is a recorded interoperability check, not a live-model benchmark, native capsule integration, current Syria assessment, browser acceptance run, or verification of PRAXIS deployment. The repository-specific CI suites retain their separate scope. No credentials or paid model calls are needed.
