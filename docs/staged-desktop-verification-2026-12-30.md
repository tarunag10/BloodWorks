# BloodWorks verification ledger — 2026-12-30

## Repository publication

18 independent repositories exist, plus BloodWorks. GitHub rejected additional repository creation (“You have created too many repositories, too quickly”). The 14 remaining projects are independent Blood packages staged inside BloodWorks, not independent public repositories. Their tested source is on main at [7e4c73da3adb9aedde1bcb411fb1709efbe6bbb4](https://github.com/tarunag10/BloodWorks/commit/7e4c73da3adb9aedde1bcb411fb1709efbe6bbb4). No attempt was made to bypass GitHub's restriction.

## Staged packages

[Matrix run 52851668103](https://github.com/tarunag10/BloodWorks/actions/runs/52851668103): 14 successful jobs, 76 VM/native test passes combined, zero lint findings. Native integration fixtures include a real stdio MCP initialize/list/call exchange, CSV parser, PDF page tree and ZIP/Office read with CRC validation.

| Package | Benchmarked operation | Median ns | p95 ns | Peak RSS MiB |
|---|---|---:|---:|---:|
| [BloodDesign](../staging/BloodDesign) | blood_design.bench_workflow | 97.18 | 102.8 | 2.0 |
| [BloodMCP](../staging/BloodMCP) | blood_mcp.bench_workflow | 1.57 | 2.10 | 1.9 |
| [BloodSync](../staging/BloodSync) | blood_sync.bench_workflow | 310.8 | 315.1 | 2.0 |
| [BloodCanvas](../staging/BloodCanvas) | blood_canvas.bench_workflow | 237.1 | 239.0 | 1.9 |
| [BloodPDF](../staging/BloodPDF) | blood_pdf.bench_workflow | 1195.2 | 1200.1 | 2.2 |
| [BloodMemory](../staging/BloodMemory) | blood_memory.bench_workflow | 136.7 | 140.5 | 2.0 |
| [BloodContext](../staging/BloodContext) | blood_context.bench_workflow | 158.9 | 161.0 | 2.0 |
| [BloodSheets](../staging/BloodSheets) | blood_sheets.bench_workflow | 254.3 | 467.4 | 1.9 |
| [BloodRAG](../staging/BloodRAG) | blood_rag.bench_workflow | 167.6 | 180.1 | 2.0 |
| [BloodSearch](../staging/BloodSearch) | blood_search.bench_workflow | 180.5 | 182.4 | 2.0 |
| [BloodEval](../staging/BloodEval) | blood_eval.bench_workflow | 182.8 | 185.5 | 2.0 |
| [BloodDataset](../staging/BloodDataset) | blood_dataset.bench_workflow | 158.0 | 159.6 | 2.0 |
| [BloodOffice](../staging/BloodOffice) | blood_office.bench_workflow | 230.7 | 252.6 | 2.1 |
| [BloodBackup](../staging/BloodBackup) | blood_backup.bench_workflow | 130.7 | 131.7 | 2.0 |

The MCP benchmark is a byte-count primitive, not end-to-end MCP latency. Other measurements are small in-memory deterministic fixtures or parser operations; not whole-application throughput. The staged packages do not yet implement full desktop applications, external model inference, live file sync/backup or system-wide indexing.

## Desktop prototype verification

16 newly merged desktop packages over two batches; 96 VM/native test passes, zero lint findings. Each uses Blood native UI toolkit, compiled natively with Clang 19, with simulated scene and action interactions. BloodObserve was independently verified previously. No live GPU/OS window session, desktop installers or accessibility validation. Workflow microbenchmarks time application actions, not rendering.

| Application | Merge commit | CI run | Median ns | p95 ns | Peak RSS MiB |
|---|---|---|---:|---:|---:|
| BloodBrowser | [6aac791a](https://github.com/tarunag10/BloodBrowser/commit/6aac791a0c7c133eb254b0f6e593e57f030c030e) | [52851817168](https://github.com/tarunag10/BloodBrowser/actions/runs/52851817168) | 250.5 | 251.7 | 2.0 |
| BloodAgentOS | [d839014e](https://github.com/tarunag10/BloodAgentOS/commit/d839014eae940b902bdf03477bc0afe0b3dfb972) | [52851787465](https://github.com/tarunag10/BloodAgentOS/actions/runs/52851787465) | 388.3 | 402.9 | 2.0 |
| BloodStudio | [0e5d4a48](https://github.com/tarunag10/BloodStudio/commit/0e5d4a48ec9147efe1d3653bc53351c2eb1ae303) | [52851814381](https://github.com/tarunag10/BloodStudio/actions/runs/52851814381) | 166.3 | 169.0 | 2.0 |
| BloodTest | [8bda3a3b](https://github.com/tarunag10/BloodTest/commit/8bda3a3ba094fd38b16c981844a0137bbbb12cc5) | [52851803721](https://github.com/tarunag10/BloodTest/actions/runs/52851803721) | 323.0 | 324.2 | 2.0 |
| BloodFlow | [68c709cd](https://github.com/tarunag10/BloodFlow/commit/68c709cd9b633a8b5bbd8c4071a9ce23ef723439) | [52851799228](https://github.com/tarunag10/BloodFlow/actions/runs/52851799228) | 408.5 | 413.7 | 2.0 |
| BloodCode | [8a91d82e](https://github.com/tarunag10/BloodCode/commit/8a91d82ea0b93d5e048056c4367abbb48f57b291) | [52851814607](https://github.com/tarunag10/BloodCode/actions/runs/52851814607) | 239.7 | 243.9 | 1.9 |
| BloodDrive | [23530de8](https://github.com/tarunag10/BloodDrive/commit/23530de83484a8195b80620ae9937da8eb1a49a6) | [52851825543](https://github.com/tarunag10/BloodDrive/actions/runs/52851825543) | 269.6 | 271.2 | 2.0 |
| BloodGit | [c8b366dc](https://github.com/tarunag10/BloodGit/commit/c8b366dc2c77483d5ebd72a14c79150b4e92bf81) | [52851822132](https://github.com/tarunag10/BloodGit/actions/runs/52851822132) | 211.5 | 214.0 | 2.0 |
| BloodResearch | [206e52d1](https://github.com/tarunag10/BloodResearch/commit/206e52d1a7d6be5befcc6d515a593c06b20c2784) | [52852406505](https://github.com/tarunag10/BloodResearch/actions/runs/52852406505) | 251.5 | 274.2 | 2.0 |
| BloodBuild | [17522c01](https://github.com/tarunag10/BloodBuild/commit/17522c01ae7b3050359e626b40b687516f63c015) | [52852401825](https://github.com/tarunag10/BloodBuild/actions/runs/52852401825) | 168.5 | 170.8 | 2.0 |
| BloodAPI | [bb17c383](https://github.com/tarunag10/BloodAPI/commit/bb17c38316537adddb85a1f31c7a2e4831e828a5) | [52852421172](https://github.com/tarunag10/BloodAPI/actions/runs/52852421172) | 188.9 | 202.4 | 2.0 |
| BloodDeploy | [90540727](https://github.com/tarunag10/BloodDeploy/commit/905407270d6ce3649e9233771df6d95bf34b4152) | [52852428468](https://github.com/tarunag10/BloodDeploy/actions/runs/52852428468) | 275.7 | 279.2 | 2.0 |
| BloodBenchmark | [310431ff](https://github.com/tarunag10/BloodBenchmark/commit/310431ffb18a9e594c53d4eab386c0f070243cca) | [52852412690](https://github.com/tarunag10/BloodBenchmark/actions/runs/52852412690) | 135.5 | 137.8 | 2.0 |
| BloodInference | [c1177d85](https://github.com/tarunag10/BloodInference/commit/c1177d85626a794d7383dd639a78b2f8e3560a92) | [52852407355](https://github.com/tarunag10/BloodInference/actions/runs/52852407355) | 216.9 | 217.4 | 2.0 |
| BloodVector | [a6f8c1a3](https://github.com/tarunag10/BloodVector/commit/a6f8c1a3cbfd8c4d2041c9599bdabf743e960256) | [52852417384](https://github.com/tarunag10/BloodVector/actions/runs/52852417384) | 358.6 | 363.6 | 1.9 |
| BloodDB | [df7e5b9f](https://github.com/tarunag10/BloodDB/commit/df7e5b9f75c891d34b6a17a079cefa884144d612) | [52852400722](https://github.com/tarunag10/BloodDB/actions/runs/52852400722) | 314.3 | 318.4 | 1.9 |

These are workflow prototypes, not full browser engines, IDEs, databases, agent operating systems, media editors, deployment platforms or cloud services. Existing CLI functionality is preserved and tested.

## BloodTerminal

Real process runner merged at [b68ced4bb4c8791d15d67811a1934cad4372ef65](https://github.com/tarunag10/BloodTerminal/commit/b68ced4bb4c8791d15d67811a1934cad4372ef65); [CI 52852174738](https://github.com/tarunag10/BloodTerminal/actions/runs/52852174738) passed 5 VM + 5 native tests, zero lint findings, real printf, exit status and timeout fixtures. Absolute executable and literal argv, no implicit shell. Not a sandbox; inherits caller context. Returned capture is bounded, not a claim of bounded subprocess memory. 40 sequential samples after five warmups: direct Python subprocess median 1.5259 ms / p95 1.6579 ms; BloodTerminal wrapper median 1.0688 ms / p95 1.1172 ms. These timings are a single runner comparison, not a general speed claim. Desktop command runner also merged at [1327673cbcc03b0e72555fe1a3288cb644f87f5e](https://github.com/tarunag10/BloodTerminal/commit/1327673cbcc03b0e72555fe1a3288cb644f87f5e); [CI 52852899785](https://github.com/tarunag10/BloodTerminal/actions/runs/52852899785) passed 4 VM + 4 native tests, zero lint findings and native compilation. The test activates the UI command button with a real local executable. The UI uses a 2-second timeout limit and is not a PTY emulator. This makes 17 newly merged desktop prototypes, 104 new desktop VM/native passes, and 18 independent repositories with headless-verified desktop builds including BloodObserve.

## Outstanding

Publish 14 independent repositories after GitHub permits creation; complete application engines, persistent data, real authenticated production services, cross-platform live UI checks, accessibility, security, packaging, signing and realistic end-to-end workload benchmarks. No production-readiness or general performance advantage claim.
