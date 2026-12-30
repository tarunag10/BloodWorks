# Expansion milestone

Three additional independent public repositories have been created, implemented, verified and merged into main. Each has 3 passing VM tests, 3 passing native tests, zero lint findings, and successful executable integration fixtures.

| Application | CI evidence | Merge commit | Median ns / p95 ns / peak RSS |
| --- | --- | --- | --- |
| BloodObserve | [CI](https://github.com/tarunag10/BloodObserve/actions/runs/52848867515) | 86a2a0feb4cc73ca90e24733279fcccf798901f7 | 135.5        137.1   1.9 MiB |
| BloodResearch | [CI](https://github.com/tarunag10/BloodResearch/actions/runs/52848860489) | 1e910f5e3d2325909595f86cf60106444de24fd6 | 135.5        136.5   2.0 MiB |
| BloodTerminal | [CI](https://github.com/tarunag10/BloodTerminal/actions/runs/52848869985) | 2aa3bc1b7a9799ba3cb2643ef273a8814b177390 | 143.4        144.7   2.0 MiB |

These are tiny JSON-processing microbenchmarks on Ubuntu, not desktop or competitor benchmarks. BloodObserve aggregates supplied telemetry, BloodResearch matches supplied text sources, and BloodTerminal analyzes supplied command history. Production-scale functions and graphical runtime verification remain outstanding. Twenty-one applications remain planned as of this checkpoint.
