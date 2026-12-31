# BloodWorks

Independent public Blood applications with shared, versioned packages. **Experimental foundation**; not a release or a claim of production readiness.

The pure package at `packages/core` exposes pure resource-budget and bounds contracts. Applications pin an immutable Git revision and the `packages/core` subdirectory. The benchmark harness is a separate workspace member and is never fetched as a dependency. Native engines remain independently buildable. See [architecture](docs/architecture.md) and [catalog](catalog.json).


## Deep dive and build template

- [`docs/REBUILD_REPORT.md`](docs/REBUILD_REPORT.md) — measured results, verification transcripts and honest losses for the six rebuilt flagships.
- [`docs/FLEET.md`](docs/FLEET.md) — the 30 public repos, what each is now, and what it is being rebuilt into.
- [`docs/DEEP_DIVE.md`](docs/DEEP_DIVE.md) — honest assessment of Blood 0.0.28, where it is fast, where it is not, and what to build.
- [`templates/bloodstack`](templates/bloodstack) — verified minimal full-stack template: pure engine + CLI + `http.App` server + inline web UI + tests + Python benchmark. `blood check` ok, 6/6 tests, builds a 1.0 MB binary, serves a working console.

## Verify

Requires Blood 0.0.26 and Clang 16+. Run `blood check`, `blood lint`, `blood test --engine native`, and `blood bench`. Benchmarks are measured only by the compiler on the execution host; no superiority claims are made.

## Applications
- [BloodBrowser](https://github.com/tarunag10/BloodBrowser)
- [BloodCode](https://github.com/tarunag10/BloodCode)
- [BloodAgentOS](https://github.com/tarunag10/BloodAgentOS)
- [BloodFlow](https://github.com/tarunag10/BloodFlow)
- [BloodStudio](https://github.com/tarunag10/BloodStudio)
- [BloodDrive](https://github.com/tarunag10/BloodDrive)
- [BloodGit](https://github.com/tarunag10/BloodGit)
- [BloodTest](https://github.com/tarunag10/BloodTest)

Security-sensitive networking, cryptography, sandboxing and credentials must remain behind mature, audited host components. This project is independent of anomalyco.
