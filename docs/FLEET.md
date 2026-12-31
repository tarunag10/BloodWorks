# Fleet map — 30 public Blood repositories

Each repository is independent and public under `github.com/tarunag10`. The first pass created them as small JSON-in/JSON-out CLIs; this engagement rebuilds them as real systems (engine + CLI + HTTP API + browser UI + tests + measured benchmark). `LOC` is Blood source lines at the time of writing (before rebuild, except where noted).

| Repo | Blood LOC | What it is now | What it becomes | Status |
|---|---:|---|---|---|
| [BloodAPI](https://github.com/tarunag10/BloodAPI) | 861 | shallow JSON CLI (v1 demo) | HTTP edge gateway: router, JWT HS256, token bucket, LRU+TTL cache, single-flight, breaker, dashboard | wave 2 — queued |
| [BloodAgentOS](https://github.com/tarunag10/BloodAgentOS) | 778 | shallow JSON CLI (v1 demo) | Agent runtime: tool registry, MCP server, durable queue, budgets, approvals, SSE timeline | wave 3+ — designed |
| [BloodBenchmark](https://github.com/tarunag10/BloodBenchmark) | 790 | shallow JSON CLI (v1 demo) | Benchmark runner for the fleet: runs Blood vs baselines, medians, JSON + markdown report | wave 3+ — designed |
| [BloodBrowser](https://github.com/tarunag10/BloodBrowser) | 998 | shallow JSON CLI (v1 demo) | Headless HTML parser + DOM + CSS cascade + layout engine (engine first, rendering later) | wave 3+ — designed |
| [BloodBuild](https://github.com/tarunag10/BloodBuild) | 830 | shallow JSON CLI (v1 demo) | Content-addressed build cache (BLAKE3) + DAG scheduler + remote cache | wave 3+ — designed |
| [BloodCache](https://github.com/tarunag10/BloodCache) | 0 | shallow JSON CLI (v1 demo) | Redis-class store: RESP server, TTL, LRU, AOF + rewrite, pub/sub, MULTI/EXEC, HTTP API, dashboard | wave 3 — new repo, queued |
| [BloodCode](https://github.com/tarunag10/BloodCode) | 840 | shallow JSON CLI (v1 demo) | Code search + symbol index: trigram postings, lexer, symbol/import graph, query language, UI | wave 2 — queued |
| [BloodContextForge](https://github.com/tarunag10/BloodContextForge) | 301 | shallow JSON CLI (v1 demo) | Context pack builder: retrieval, dedupe, budgeted packing, provenance | wave 3+ — designed |
| [BloodContract](https://github.com/tarunag10/BloodContract) | 566 | shallow JSON CLI (v1 demo) | Contract intelligence: clause records, relationships, obligation extraction | wave 3+ — designed |
| [BloodDB](https://github.com/tarunag10/BloodDB) | 4171 | rebuilt: pager+B+tree+WAL+snapshot txn+SQL subset+console | Embedded transactional DB: B+tree pages, WAL+CRC32 recovery, snapshot txn, SQL subset, SQL console UI | **rebuilt & verified** (16/16 tests; 4–9× vs Python engine, loses WAL replay to zlib CRC32)
| [BloodDeploy](https://github.com/tarunag10/BloodDeploy) | 754 | shallow JSON CLI (v1 demo) | Deploy daemon: artifact store, process supervisor, health checks, zero-downtime swap, rollback | wave 3+ — designed |
| [BloodDocument](https://github.com/tarunag10/BloodDocument) | 4531 | rebuilt: PDF parser (xref/xref-stream/ObjStm/Flate/CMaps) + BM25 index + search UI | PDF extraction (xref/xref streams/ObjStm/Flate/CMaps) + BM25 index, search UI | **rebuilt & verified** (34/34 tests; 28.8× vs pypdf extraction, 60× vs rank_bm25 query p50) |
| [BloodDrive](https://github.com/tarunag10/BloodDrive) | 1085 | shallow JSON CLI (v1 demo) | Content-addressed sync/backup: CDC chunking, dedupe, manifests, delta transfer | wave 3+ — designed |
| [BloodEvidence](https://github.com/tarunag10/BloodEvidence) | 386 | shallow JSON CLI (v1 demo) | Evidence store: quotation verification, source revisions, provenance graph | wave 3+ — designed |
| [BloodFlow](https://github.com/tarunag10/BloodFlow) | 826 | shallow JSON CLI (v1 demo) | Durable workflow engine: step journal, retries, timers, resumability | wave 3+ — designed |
| [BloodGit](https://github.com/tarunag10/BloodGit) | 475 | shallow JSON CLI (v1 demo) | Git packfile v2 reader, delta resolution, commit graph, blame, diff, smart-HTTP server | wave 3+ — designed |
| [BloodInference](https://github.com/tarunag10/BloodInference) | 2426 | rebuilt: GGUF + GPT-2 BPE + transformer forward over Q4_0/Q8_0 + sampling + SSE chat UI | GGUF v3 + GPT-2 BPE + transformer forward (RMSNorm/RoPE/GQA/KV/SwiGLU) over Q4_0/Q8_0, sampling, SSE chat UI | **rebuilt & verified** (20/20 tests; runs Qwen2.5-0.5B-Instruct Q4_0, coherent output, 1.39 tok/s vs numpy 6.91 — scalar matvec, no SIMD yet) |
| [BloodLegalLint](https://github.com/tarunag10/BloodLegalLint) | 662 | shallow JSON CLI (v1 demo) | Legal document linter: rule packs, clause structure, findings with locations | wave 3+ — designed |
| [BloodObserve](https://github.com/tarunag10/BloodObserve) | 1298 | shallow JSON CLI (v1 demo) | Columnar log/metric store: delta-of-delta timestamps, dictionary encoding, inverted terms, query + dashboards | wave 3+ — designed |
| [BloodQueue](https://github.com/tarunag10/BloodQueue) | 0 | shallow JSON CLI (v1 demo) | Durable job queue: WAL segments, priorities, delayed jobs, leases, retries/backoff, worker pool, dashboard | wave 3 — new repo, queued |
| [BloodReason](https://github.com/tarunag10/BloodReason) | 491 | shallow JSON CLI (v1 demo) | Rule/decision engine: three-valued evaluation, explanation traces, policy packs | wave 3+ — designed |
| [BloodRegulatory](https://github.com/tarunag10/BloodRegulatory) | 374 | shallow JSON CLI (v1 demo) | Regulatory provision diff + control-impact screening over versioned corpora | wave 3+ — designed |
| [BloodResearch](https://github.com/tarunag10/BloodResearch) | 232 | shallow JSON CLI (v1 demo) | Source-grounded research engine: excerpt retrieval + citation graph over the document index | wave 3+ — designed |
| [BloodStudio](https://github.com/tarunag10/BloodStudio) | 286 | shallow JSON CLI (v1 demo) | Media/project library: asset tree index, thumbnails, sidecars, search | wave 3+ — designed |
| [BloodTerminal](https://github.com/tarunag10/BloodTerminal) | 299 | shallow JSON CLI (v1 demo) | Terminal workspace on pkg/tui: tabs, PTY, scrollback, retained-frame rendering | wave 3+ — designed |
| [BloodTest](https://github.com/tarunag10/BloodTest) | 298 | shallow JSON CLI (v1 demo) | Test runner + dashboard (pkg/tui): discovery, filtering, timings, failure view | wave 3+ — designed |
| [BloodTransaction](https://github.com/tarunag10/BloodTransaction) | 441 | shallow JSON CLI (v1 demo) | Double-entry ledger with invariants, snapshots, replay and audit log | wave 3+ — designed |
| [BloodVector](https://github.com/tarunag10/BloodVector) | 2766 | rebuilt: HNSW (M=16, efC=200) + int8 SQ rerank + PCA scatter UI | HNSW vector index: f32 graph, int8 SQ+rerank, group filters, persistence, search+PCA UI | **rebuilt & verified** (21/21 tests; recall@10 1.000; 3,791 QPS @20k×64 vs numpy 1,323; numpy wins <2k) |
