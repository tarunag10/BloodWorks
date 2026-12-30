# Second individual-repository implementation milestone (2026-12-30 UTC)

All eight independent repositories were implemented and verified before this central record was updated. All listed main heads have been checked against the merge results. The common core remains BloodWorks 0.1.1.

## Verified workflows

- Browser: workspace/tab planning, pinned and selected tab reservation; no browser renderer.
- Code: UTF-8 batch editing and read-only real-file editing.
- AgentOS: approval-aware priority dispatch planning; no real agent process launch/durable queue.
- Flow: deterministic DAG planning and actual built-in arithmetic workflow execution; no external shell/network adapters.
- Studio: multiple track timeline constraints, overlap rejection and timeline extent; no media rendering.
- Drive: supplied duplicate-candidate inventory and actual bounded directory metadata scanning. Does not read content or delete files; not a strong sandbox against concurrent path substitution.
- Git: validates supplied object metadata and reads a real Git index using the upstream Blood library. FFI callback grants for transitive official packages are explicit; no arbitrary subprocess invocation.
- Test: structured test-case result aggregation; not a full runner.

## CI and sample workflows

All latest runs pass static checks, zero lint findings, VM and native unit tests, native CLI build, legacy CLI smoke test, structured JSON success/domain-rejection cases and malformed-input handling. v0.3 integrations also validate actual host fixtures or deterministic execution. Logs are linked below.

| Application | Version | Main merge commit | VM + native tests | JSON workflow median ns | p95 ns | Peak RSS MiB | CI |
|---|---|---|---:|---:|---:|---:|---|
| [BloodBrowser](https://github.com/tarunag10/BloodBrowser) | 0.2.0 | [822ddea](https://github.com/tarunag10/BloodBrowser/commit/822ddea1a6c4f0e8cdfd99b2bac26a4a73e5f810) | 6 + 6 | 186.4 | 189.8 | 2.0 | [CI](https://github.com/tarunag10/BloodBrowser/actions/runs/52843062761) |
| [BloodCode](https://github.com/tarunag10/BloodCode) | 0.3.0 | [df4f7b4](https://github.com/tarunag10/BloodCode/commit/df4f7b4b88c000b7aae1a7ccfc9c963ddf1f0499) | 6 + 6 | 142.9 | 157.7 | 2.0 | [CI](https://github.com/tarunag10/BloodCode/actions/runs/52843818039) |
| [BloodAgentOS](https://github.com/tarunag10/BloodAgentOS) | 0.2.0 | [ac2bef4](https://github.com/tarunag10/BloodAgentOS/commit/ac2bef4835560f69cb8ce4e3c24f0453925d1c57) | 7 + 7 | 236.6 | 241.2 | 2.0 | [CI](https://github.com/tarunag10/BloodAgentOS/actions/runs/52843360394) |
| [BloodFlow](https://github.com/tarunag10/BloodFlow) | 0.3.0 | [593dd71](https://github.com/tarunag10/BloodFlow/commit/593dd71b063f3779e05186e33c3e041ded16fcad) | 7 + 7 | 177.3 | 180.7 | 1.9 | [CI](https://github.com/tarunag10/BloodFlow/actions/runs/52843832117) |
| [BloodStudio](https://github.com/tarunag10/BloodStudio) | 0.2.0 | [ee206dc](https://github.com/tarunag10/BloodStudio/commit/ee206dcde3cdc7e1da49ddf67801f6d5caf1a355) | 7 + 7 | 83.74 | 84.91 | 2.0 | [CI](https://github.com/tarunag10/BloodStudio/actions/runs/52843362553) |
| [BloodDrive](https://github.com/tarunag10/BloodDrive) | 0.3.0 | [ba21cc6](https://github.com/tarunag10/BloodDrive/commit/ba21cc603a5f2fafd5d2cf28e87fcdd558e7f897) | 6 + 6 | 187.0 | 188.9 | 2.0 | [CI](https://github.com/tarunag10/BloodDrive/actions/runs/52844121806) |
| [BloodGit](https://github.com/tarunag10/BloodGit) | 0.3.0 | [58637c9](https://github.com/tarunag10/BloodGit/commit/58637c98f127f74036b55972a75dea490c4a4292) | 6 + 6 | 244.9 | 327.1 | 2.0 | [CI](https://github.com/tarunag10/BloodGit/actions/runs/52844124541) |
| [BloodTest](https://github.com/tarunag10/BloodTest) | 0.2.0 | [119be43](https://github.com/tarunag10/BloodTest/commit/119be43608bbbd691fefe528f3aaf3e973233299) | 6 + 6 | 151.7 | 154.1 | 2.0 | [CI](https://github.com/tarunag10/BloodTest/actions/runs/52843102454) |

The benchmark processes a tiny representative JSON request, including parsing, the bounded domain operation, and serialization, in an optimized native executable on the GitHub Ubuntu runner. It does not benchmark filesystem I/O, browser rendering, codecs, agent network calls or full workloads. No comparison against existing applications is claimed. All execution evidence is Linux x86_64 only.

## Still outstanding

Complete application frontends, persistent stores, native browser host, model and agent integrations, distributed scheduling, video rendering, advanced Git features, test execution, platform coverage and comprehensive application-scale performance testing. The 24 additional planned repos were not created in this milestone. These are usable small command-line functions and foundations, not complete flagship applications.
