# BloodWorks

Independent public Blood applications with shared, versioned packages. **Experimental foundation**; not a release or a claim of production readiness.

The pure package at `packages/core` exposes pure resource-budget and bounds contracts. Applications pin an immutable Git revision and the `packages/core` subdirectory. The benchmark harness is a separate workspace member and is never fetched as a dependency. Native engines remain independently buildable. See [architecture](docs/architecture.md) and [catalog](catalog.json).


## Deep dive and build template

- [`docs/REBUILD_REPORT.md`](docs/REBUILD_REPORT.md) — measured results, verification transcripts and honest losses for the six rebuilt flagships.
- [`docs/FLEET.md`](docs/FLEET.md) — the 30 public repos, what each is now, and what it is being rebuilt into.
- [`docs/VERCEL_DEPLOY.md`](docs/VERCEL_DEPLOY.md) — deploying each landing page on Vercel (dashboard, CLI, token rules).
- [`site/`](site/index.html) — the hub landing page (static; `vercel.json` at the root).
- [`docs/DEEP_DIVE.md`](docs/DEEP_DIVE.md) — honest assessment of Blood 0.0.28, where it is fast, where it is not, and what to build.
- [`docs/FLEET_VERIFICATION.md`](docs/FLEET_VERIFICATION.md) — generated ledger of every repo's pinned version and GitHub Actions result for its pushed HEAD.
- [`templates/bloodstack`](templates/bloodstack) — verified minimal full-stack template: pure engine + CLI + `http.App` server + inline web UI + tests + Python benchmark. `blood check` ok, 6/6 tests, builds a 1.0 MB binary, serves a working console.

## Verify

Requires Blood 0.0.28 and Clang 16+. Run `blood check`, `blood lint`, `blood test --engine native`, and `blood bench`. Benchmarks are measured only by the compiler on the execution host; no superiority claims are made.

<!-- FLEET:START -->
## Blood fleet — all 30 repositories

| Repository | What it is | Version | CI (main) |
|---|---|---:|---|
| [Blood-AI-Switchboard](https://github.com/tarunag10/Blood-AI-Switchboard) | Local-first coding-agent switchboard: Rust/Tauri desktop app, Node CLI, and a Blood-native portable core + headless CLI (206 tests). | – | [![CI](https://github.com/tarunag10/Blood-AI-Switchboard/actions/workflows/ci.yml/badge.svg)](https://github.com/tarunag10/Blood-AI-Switchboard/actions/workflows/ci.yml) |
| [BloodAPI](https://github.com/tarunag10/BloodAPI) | HTTP edge gateway in Blood: longest-prefix routing, HS256 JWT auth, token bucket, LRU+TTL cache, single-flight, breaker, dashboard. | 0.2.0 | [![CI](https://github.com/tarunag10/BloodAPI/actions/workflows/ci.yml/badge.svg)](https://github.com/tarunag10/BloodAPI/actions/workflows/ci.yml) |
| [BloodAgentOS](https://github.com/tarunag10/BloodAgentOS) | Agent runtime kernel: tool registry, MCP server, durable queue, budgets and approvals (JSON CLI + desktop app). | 1.0.0 | [![CI](https://github.com/tarunag10/BloodAgentOS/actions/workflows/ci.yml/badge.svg)](https://github.com/tarunag10/BloodAgentOS/actions/workflows/ci.yml) |
| [BloodBenchmark](https://github.com/tarunag10/BloodBenchmark) | Benchmark summariser: timing samples → medians/percentiles, JSON CLI + desktop app. | 1.0.0 | [![CI](https://github.com/tarunag10/BloodBenchmark/actions/workflows/ci.yml/badge.svg)](https://github.com/tarunag10/BloodBenchmark/actions/workflows/ci.yml) |
| [BloodBrowser](https://github.com/tarunag10/BloodBrowser) | Browser-workspace capacity kernel: tab admission/suspension planning (JSON CLI + desktop app). | 1.0.0 | [![CI](https://github.com/tarunag10/BloodBrowser/actions/workflows/ci.yml/badge.svg)](https://github.com/tarunag10/BloodBrowser/actions/workflows/ci.yml) |
| [BloodBuild](https://github.com/tarunag10/BloodBuild) | Build-target selection from changed inputs against a supplied build manifest (JSON CLI + desktop app). | 1.0.0 | [![CI](https://github.com/tarunag10/BloodBuild/actions/workflows/ci.yml/badge.svg)](https://github.com/tarunag10/BloodBuild/actions/workflows/ci.yml) |
| [BloodCache](https://github.com/tarunag10/BloodCache) | Redis-class in-memory store: RESP2 server, TTL, LRU, AOF + rewrite, pub/sub, MULTI/EXEC, HTTP API, dashboard. | 0.2.0 | [![CI](https://github.com/tarunag10/BloodCache/actions/workflows/ci.yml/badge.svg)](https://github.com/tarunag10/BloodCache/actions/workflows/ci.yml) |
| [BloodCode](https://github.com/tarunag10/BloodCode) | Code search and symbol index: trigram postings, lexer, symbol/import graph, query language, HTTP API, dark search UI. | 0.5.0 | [![CI](https://github.com/tarunag10/BloodCode/actions/workflows/ci.yml/badge.svg)](https://github.com/tarunag10/BloodCode/actions/workflows/ci.yml) |
| [BloodContextForge](https://github.com/tarunag10/BloodContextForge) | Local-first, token-budgeted repository context engine for coding agents (Python host + Blood-native kernel and watcher). | – | [![CI](https://github.com/tarunag10/BloodContextForge/actions/workflows/ci.yml/badge.svg)](https://github.com/tarunag10/BloodContextForge/actions/workflows/ci.yml) |
| [BloodContract](https://github.com/tarunag10/BloodContract) | Contract intelligence: clause graphs, structural diff, obligation extraction, literal playbook checks, amendment impact. | 1.0.0 | [![CI](https://github.com/tarunag10/BloodContract/actions/workflows/ci.yml/badge.svg)](https://github.com/tarunag10/BloodContract/actions/workflows/ci.yml) |
| [BloodDB](https://github.com/tarunag10/BloodDB) | Embedded transactional database: 4 KiB-page B+tree, WAL + CRC32 recovery, snapshot transactions, SQL subset, console UI. | 0.2.0 | [![CI](https://github.com/tarunag10/BloodDB/actions/workflows/ci.yml/badge.svg)](https://github.com/tarunag10/BloodDB/actions/workflows/ci.yml) |
| [BloodDeploy](https://github.com/tarunag10/BloodDeploy) | Deployment readiness gate: evaluates required checks and lists unmet ones (JSON CLI + desktop app). | 1.0.0 | [![CI](https://github.com/tarunag10/BloodDeploy/actions/workflows/ci.yml/badge.svg)](https://github.com/tarunag10/BloodDeploy/actions/workflows/ci.yml) |
| [BloodDocument](https://github.com/tarunag10/BloodDocument) | PDF text extraction + incremental BM25 search index + HTTP API + browser search UI. | 1.0.0 | [![CI](https://github.com/tarunag10/BloodDocument/actions/workflows/ci.yml/badge.svg)](https://github.com/tarunag10/BloodDocument/actions/workflows/ci.yml) |
| [BloodDrive](https://github.com/tarunag10/BloodDrive) | Local file inventory and sync-planning kernel (JSON CLI + desktop app). | 1.0.0 | [![CI](https://github.com/tarunag10/BloodDrive/actions/workflows/ci.yml/badge.svg)](https://github.com/tarunag10/BloodDrive/actions/workflows/ci.yml) |
| [BloodEvidence](https://github.com/tarunag10/BloodEvidence) | Evidence intelligence: exact quotation verification, claim links and explicit source revisions. | 1.0.0 | [![CI](https://github.com/tarunag10/BloodEvidence/actions/workflows/ci.yml/badge.svg)](https://github.com/tarunag10/BloodEvidence/actions/workflows/ci.yml) |
| [BloodFlow](https://github.com/tarunag10/BloodFlow) | Workflow dependency-graph validation and ranking (JSON CLI + desktop app). | 1.0.0 | [![CI](https://github.com/tarunag10/BloodFlow/actions/workflows/ci.yml/badge.svg)](https://github.com/tarunag10/BloodFlow/actions/workflows/ci.yml) |
| [BloodGit](https://github.com/tarunag10/BloodGit) | Git object-inventory validation plus a read-only `tracked` index reader over the upstream Blood git package (JSON CLI + desktop app). | 1.0.0 | [![CI](https://github.com/tarunag10/BloodGit/actions/workflows/ci.yml/badge.svg)](https://github.com/tarunag10/BloodGit/actions/workflows/ci.yml) |
| [BloodInference](https://github.com/tarunag10/BloodInference) | Local LLM inference: GGUF reader, BPE tokenizer, transformer forward pass, sampling and streaming chat UI. | 2.0.0 | [![CI](https://github.com/tarunag10/BloodInference/actions/workflows/ci.yml/badge.svg)](https://github.com/tarunag10/BloodInference/actions/workflows/ci.yml) |
| [BloodLegalLint](https://github.com/tarunag10/BloodLegalLint) | ESLint-style static analyser for legal documents: rule packs, clause structure, findings with locations. | 1.0.0 | [![CI](https://github.com/tarunag10/BloodLegalLint/actions/workflows/ci.yml/badge.svg)](https://github.com/tarunag10/BloodLegalLint/actions/workflows/ci.yml) |
| [BloodObserve](https://github.com/tarunag10/BloodObserve) | Columnar observability store: log/metric ingest, encoded columns, inverted terms, query and dashboards. | 0.2.0 | [![CI](https://github.com/tarunag10/BloodObserve/actions/workflows/ci.yml/badge.svg)](https://github.com/tarunag10/BloodObserve/actions/workflows/ci.yml) |
| [BloodQueue](https://github.com/tarunag10/BloodQueue) | Durable job queue: WAL segments, priorities, delayed jobs, leases, retries/backoff, in-process workers, HTTP API, dashboard. | 0.1.0 | [![CI](https://github.com/tarunag10/BloodQueue/actions/workflows/ci.yml/badge.svg)](https://github.com/tarunag10/BloodQueue/actions/workflows/ci.yml) |
| [BloodReason](https://github.com/tarunag10/BloodReason) | Three-valued deterministic rule/decision evaluation with explanation traces. | 1.0.0 | [![CI](https://github.com/tarunag10/BloodReason/actions/workflows/ci.yml/badge.svg)](https://github.com/tarunag10/BloodReason/actions/workflows/ci.yml) |
| [BloodRegulatory](https://github.com/tarunag10/BloodRegulatory) | Versioned regulatory provision comparison and control-impact screening. | 1.0.0 | [![CI](https://github.com/tarunag10/BloodRegulatory/actions/workflows/ci.yml/badge.svg)](https://github.com/tarunag10/BloodRegulatory/actions/workflows/ci.yml) |
| [BloodResearch](https://github.com/tarunag10/BloodResearch) | Source-excerpt retrieval with citation provenance (JSON CLI + desktop app). | 1.0.0 | [![CI](https://github.com/tarunag10/BloodResearch/actions/workflows/ci.yml/badge.svg)](https://github.com/tarunag10/BloodResearch/actions/workflows/ci.yml) |
| [BloodStudio](https://github.com/tarunag10/BloodStudio) | Multitrack timeline validation kernel: clip spans, enabled tracks, bounded project checks (JSON CLI + desktop app). | 1.0.0 | [![CI](https://github.com/tarunag10/BloodStudio/actions/workflows/ci.yml/badge.svg)](https://github.com/tarunag10/BloodStudio/actions/workflows/ci.yml) |
| [BloodTerminal](https://github.com/tarunag10/BloodTerminal) | Shell command-history analysis and search kernel (JSON CLI + desktop app). | 1.0.0 | [![CI](https://github.com/tarunag10/BloodTerminal/actions/workflows/ci.yml/badge.svg)](https://github.com/tarunag10/BloodTerminal/actions/workflows/ci.yml) |
| [BloodTest](https://github.com/tarunag10/BloodTest) | Test-result validation and summary kernel (JSON CLI + desktop app). | 1.0.0 | [![CI](https://github.com/tarunag10/BloodTest/actions/workflows/ci.yml/badge.svg)](https://github.com/tarunag10/BloodTest/actions/workflows/ci.yml) |
| [BloodTransaction](https://github.com/tarunag10/BloodTransaction) | Transaction engineering: dependency-aware deliverables and closing-readiness screening. | 1.0.0 | [![CI](https://github.com/tarunag10/BloodTransaction/actions/workflows/ci.yml/badge.svg)](https://github.com/tarunag10/BloodTransaction/actions/workflows/ci.yml) |
| [BloodVector](https://github.com/tarunag10/BloodVector) | HNSW approximate nearest-neighbour vector index: f32 vectors, int8 SQ, group filters, persistence, search UI. | 0.2.0 | [![CI](https://github.com/tarunag10/BloodVector/actions/workflows/ci.yml/badge.svg)](https://github.com/tarunag10/BloodVector/actions/workflows/ci.yml) |
| [BloodWorks](https://github.com/tarunag10/BloodWorks) | This hub: shared pure `packages/core`, catalog, fleet verification ledger, templates and benchmarks. | – | [![CI](https://github.com/tarunag10/BloodWorks/actions/workflows/ci.yml/badge.svg)](https://github.com/tarunag10/BloodWorks/actions/workflows/ci.yml) |

Per-repo HEAD and workflow conclusions for the exact pushed commit: [`docs/FLEET_VERIFICATION.md`](docs/FLEET_VERIFICATION.md) · machine-readable: [`catalog.json`](catalog.json).
<!-- FLEET:END -->

Security-sensitive networking, cryptography, sandboxing and credentials must remain behind mature, audited host components. This project is independent of anomalyco.


## Landing page and Vercel deployment

`site/index.html` is a self-contained static landing page for this project (inline CSS/JS, one
`screenshot.png`, no external fonts or CDNs). `vercel.json` at the repo root points at it.

**Vercel dashboard:** import this repository → Framework Preset **Other** → Root Directory `./` →
Build Command *(leave empty)* → Output Directory `site` → Deploy. The page is served at `/`.

**Vercel CLI:**

```sh
npm i -g vercel
vercel login
vercel --prod
```

**From CI or another agent with a token** (never commit the token):

```sh
VERCEL_TOKEN="$VERCEL_TOKEN" npx vercel --prod --yes
```
