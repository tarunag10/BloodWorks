# BloodWorks

Independent public Blood applications with shared, versioned packages. **Experimental foundation**; not a release or a claim of production readiness.

The pure package at `packages/core` exposes pure resource-budget and bounds contracts. Applications pin an immutable Git revision and the `packages/core` subdirectory. The benchmark harness is a separate workspace member and is never fetched as a dependency. Native engines remain independently buildable. See [architecture](docs/architecture.md) and [catalog](catalog.json).


## Deep dive and build template

- [`docs/REBUILD_REPORT.md`](docs/REBUILD_REPORT.md) — measured results, verification transcripts and honest losses for the six rebuilt flagships.
- [`docs/FLEET.md`](docs/FLEET.md) — the 30 public repos, what each is now, and what it is being rebuilt into.
- [`docs/DEEP_DIVE.md`](docs/DEEP_DIVE.md) — honest assessment of Blood 0.0.28, where it is fast, where it is not, and what to build.
- [`docs/FLEET_VERIFICATION.md`](docs/FLEET_VERIFICATION.md) — generated ledger of every repo's pinned version and GitHub Actions result for its pushed HEAD.
- [`templates/bloodstack`](templates/bloodstack) — verified minimal full-stack template: pure engine + CLI + `http.App` server + inline web UI + tests + Python benchmark. `blood check` ok, 6/6 tests, builds a 1.0 MB binary, serves a working console.

## Verify

Requires Blood 0.0.28 and Clang 16+. Run `blood check`, `blood lint`, `blood test --engine native`, and `blood bench`. Benchmarks are measured only by the compiler on the execution host; no superiority claims are made.

## Applications (all 30 owned repositories)
- [Blood-AI-Switchboard](https://github.com/tarunag10/Blood-AI-Switchboard)
- [BloodAPI](https://github.com/tarunag10/BloodAPI)
- [BloodAgentOS](https://github.com/tarunag10/BloodAgentOS)
- [BloodBenchmark](https://github.com/tarunag10/BloodBenchmark)
- [BloodBrowser](https://github.com/tarunag10/BloodBrowser)
- [BloodBuild](https://github.com/tarunag10/BloodBuild)
- [BloodCache](https://github.com/tarunag10/BloodCache)
- [BloodCode](https://github.com/tarunag10/BloodCode)
- [BloodContextForge](https://github.com/tarunag10/BloodContextForge)
- [BloodContract](https://github.com/tarunag10/BloodContract)
- [BloodDB](https://github.com/tarunag10/BloodDB)
- [BloodDeploy](https://github.com/tarunag10/BloodDeploy)
- [BloodDocument](https://github.com/tarunag10/BloodDocument)
- [BloodDrive](https://github.com/tarunag10/BloodDrive)
- [BloodEvidence](https://github.com/tarunag10/BloodEvidence)
- [BloodFlow](https://github.com/tarunag10/BloodFlow)
- [BloodGit](https://github.com/tarunag10/BloodGit)
- [BloodInference](https://github.com/tarunag10/BloodInference)
- [BloodLegalLint](https://github.com/tarunag10/BloodLegalLint)
- [BloodObserve](https://github.com/tarunag10/BloodObserve)
- [BloodQueue](https://github.com/tarunag10/BloodQueue)
- [BloodReason](https://github.com/tarunag10/BloodReason)
- [BloodRegulatory](https://github.com/tarunag10/BloodRegulatory)
- [BloodResearch](https://github.com/tarunag10/BloodResearch)
- [BloodStudio](https://github.com/tarunag10/BloodStudio)
- [BloodTerminal](https://github.com/tarunag10/BloodTerminal)
- [BloodTest](https://github.com/tarunag10/BloodTest)
- [BloodTransaction](https://github.com/tarunag10/BloodTransaction)
- [BloodVector](https://github.com/tarunag10/BloodVector)
- [BloodWorks](https://github.com/tarunag10/BloodWorks)

Per-repo version, HEAD and CI status: [`docs/FLEET_VERIFICATION.md`](docs/FLEET_VERIFICATION.md).

Security-sensitive networking, cryptography, sandboxing and credentials must remain behind mature, audited host components. This project is independent of anomalyco.
