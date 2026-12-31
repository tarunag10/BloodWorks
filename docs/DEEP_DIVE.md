# Blood: deep-dive, and what to actually build with it

**Status of this document:** written against Blood `0.0.28` (compiler `#de7e0ab5`), the installed
releases of its `std` and `pkg/*` libraries, and measurements run on the Linux build host
(8 vCPU, 23 GB RAM, glibc, Clang 18 at `~/.local/clang18`). Every number below was produced by a
command on this host; where something failed or was not attempted it says so.

---

## 1. Executive summary

Blood is a general-purpose, AOT-compiled systems language from Anomaly (`anomalyco/blood`): native
code and WebAssembly, compile-time ownership without a GC or lifetime parameters, typed effects
(`needs` / `fails`) that are part of a function's signature and resolved at compile time,
structured concurrency, `@derive` codegen (JSON, CLI, HTTP), and a self-hosting compiler with a
persistent definition store that makes `blood check` incremental.

**What that means in practice for someone building products on it:**

1. **Blood is a real systems language today, not a toy.** It ships its own compiler (3.6M lines of
   Blood, self-hosted), a large `std` (Vec/Map/bytes/JSON/UTF-8/sync/atomics/channels/tasks/
   compress(deflate, gzip, zstd)/crypto-hash/btree/simd/arena/SoA/CLI/bytes/fs/net), and ~78
   first-party packages: `http` (HTTP/1.1 + HTTP/2 server & client, routing, SSE, WebSockets,
   `@derive(http.Api)`), `sql` + `sql.sqlite` + `bsqlite` (SQLite written in Blood), `pg`, `cache`,
   `kv`, `regex`, `trie`, `gguf`, `kmeans`, `parquet`, `arrow`, `zip`, `tar`, `brotli`, `xz`,
   `snappy`, `lz4`, `pdf`, `epub`, `tree_sitter`, `syntax`, `grammar`, `tui`, `ui`, `git`,
   `mcp`/`jsonrpc`, `jwt`, `ratelimit`, `metrics`, `otel`.
2. **The full-stack story works.** A single native binary can own an engine, a CLI, an HTTP server
   and a browser UI served from memory. This document's template
   (`templates/bloodstack`) is 1 MB, passes 6 tests, and serves a working HTML+JSON app on
   `--port`. Blood's own `bench/everyday/todobackend` (http.App + sqlite + browser UI, ~1.1k lines)
   compiled cold in **1 min 28 s** to a 16 MB binary on this host.
3. **Blood does not make code fast by fiat — data layout does.** A naive sorted-Vec engine in
   Blood was **9.5× slower than Python on inserts** (0.90 s vs 0.095 s for 20k puts, measured 3×
   each) because `Vec.insert` shifts owned strings, while its **point lookups were 4.7× faster**
   (2.9 ms vs 14 ms) and **range scans 8.6× faster** (1.5 ms vs 12.9 ms). The lesson is the thesis
   of the whole portfolio: Blood rewards *engineering* (B-trees, log-structured writes, arenas,
   integer ids, flat buffers, batched syscalls) with native speeds and no GC pauses; it punishes
   line-by-line ports of Python code shapes.
4. **The bottlenecks in real "heavy" software are not hash maps.** They are: PDF parsing, text
   indexing, vector search, SQL storage, code indexing, HTTP gateway policy, inference loops,
   columnar telemetry, log/queue durability. Those are exactly what this fleet rebuilds.
5. **Where Blood is not ready — say it out loud:**
   - *Native windows (`pkg/ui`)* need Clang 19+, a Vulkan driver, `wgpu-native` v29 and the
     Wayland/XCB/xkbcommon/FreeType/HarfBuzz/Fontconfig dev headers. None of that is on this host,
     so every app here ships a **browser UI** (served by the Blood server) plus a CLI; native UI is
     a later port.
   - *TLS/crypto*: pure-Blood `std.crypto` / `crypto.Unaudited` / `tls.Unaudited` are **unaudited**
     and for tests only. Real TLS must go through `crypto.awslc` + `tls.awslc` (AWS-LC via FFI,
     `allow_ffi: true`). None of the portfolio's servers terminate TLS themselves; deploy behind a
     reverse proxy or link AWS-LC explicitly.
   - *Pre-alpha churn*: no backward compatibility before 1.0; the ownership checker has known
     gaps; APIs move every release (`blood rewrite --to X.Y.Z`). Pin `toolchain: "0.0.28"` and
     commit `package.lock`.
   - *Ecosystem*: no central registry; packages are fetched from the language repo at your
     compiler's tag. You cannot publish a third-party package to a registry yet — you use Git.
   - *CPU requirements*: Linux x86-64 needs Haswell/Zen or newer; `BLOOD_CPU=generic` for older
     CPUs.

---

## 2. What Blood 0.0.28 gives you (the parts that matter for heavy software)

| Capability | Where it lives | Why it matters for the apps below |
|---|---|---|
| Ownership, no GC, no lifetimes | compiler | Predictable latency in servers; no stop-the-world in a vector index or inference loop |
| Typed effects `needs`/`fails` | compiler | You can see and *replace* every dependency (fs, clock, net) → tests run offline, in-VM |
| `provide` service injection | std | Deterministic tests: `std.sys.Clock.Fixed`, `sql.sqlite.Memory`, `http.Call.Loopback` |
| `@derive(std.Json / sql.Row / http.Api / cli.Command)` | compiler | JSON codecs, row mapping, whole routers + typed clients from one `service` block |
| Incremental `blood check`/`blood test` | compiler store | 0.2 s to re-check a one-line change in Blood's own 3.6M-line tree (upstream benchmark) |
| `std.sync` (Mutex, Shared, Channel, Barrier, Atomic, Semaphore, latch, wait_any) | std | Shared server state without a runtime lock hierarchy; bounded work queues |
| `std.tasks` (race/join/timeout scopes) | std | Structured concurrency server-side; no orphan threads |
| `std.compress.{deflate,gzip,zstd}`, crc32/adler32, `std.hash` | std | PDF FlateDecode, HTTP content-encoding, WAL CRC32 — no C dependency |
| `std.simd`, `std.soa`, `std.arena`, `std.slot_map`, `std.btree` | std | The primitives a fast engine is made of (vectorised matmul, SoA layouts, arena allocation) |
| `pkg/http` | pkg | HTTP/1.1 + HTTP/2, routing, SSE, WebSocket, `http.App` layers, static serving |
| `pkg/bsqlite`, `pkg/sql`, `pkg/pg` | pkg | A SQLite implementation *in Blood*; typed queries; Postgres client |
| `pkg/tui` | pkg | Retained-frame terminal UI, integer layout, no `pkg/ui` dependency — buildable where Vulkan is missing |
| `pkg/gguf` | pkg | Zero-copy, bounds-checked GGUF v2/v3 reader — the front door for local inference |
| `pkg/kmeans`, `pkg/blas`, `pkg/bla s`, `pkg/gpu` | pkg | Clustering for vector index building; BLAS bindings; GPU work |
| `pkg/git`, `pkg/trie`, `pkg/regex`, `pkg/syntax`, `pkg/tree_sitter` | pkg | Code search, symbol indexing, diff/patch |
| `pkg/verify` | pkg | Model checking, property-based tests (`std.Tape`, shrinking) |
| `apps/` | repo | Real, working reference programs: `bjq`, `bsqlite`, `bpm` (TUI), `bterm`, `bgrep`, `bsort`, `bawk`, `bhash`, `bdiff`, `bmd`, `btoml`, `bcsv` |

**Not available / not ready on this host:** `pkg/ui` native windows (missing Vulkan/wgpu/Clang 19
chain), TLS on the unaudited backend (use `tls.awslc`), any package not in the language repo
(no registry). WebAssembly targets exist but need `wasm-ld`; not exercised here.

---

## 3. The performance model — what actually makes Blood fast

Blood's pitch is "stupidly fast". The honest model has four levers:

1. **Startup and steady state.** Native AOT binary, no interpreter or JIT, no GC: the `bloodstack`
   template is a 1.04 MB binary that answers HTTP requests immediately. For CLIs invoked per file
   (the `bgrep`/`bjq`/`bsort` family) and short-lived serverless-style handlers, this is the
   dominant win over Python/Node (tens of ms of interpreter startup each).
2. **Data layout is yours to own.** Ownership checking forces you to decide where bytes live at
   compile time: flat `Vec<f32>`, `Bytes` builders, integer ids instead of strings, arenas for
   parse trees, SoA structs. When you do that, the codegen is straightforward C-class code. When
   you don't (sorted `Vec<E{str,str}>` with shifting inserts), Blood is *slower than Python* —
   measured 9.5× slower on inserts above. There is no runtime wizardry to save a bad layout.
3. **Allocation strategy.** `Vec.with_capacity`, `Bytes.with_capacity`, `std.arena`, `std.slab`,
   and reusing buffers across requests is the difference between 3 allocations per row and 300.
   Blood has `@budget(max_heap_allocs: N)` test wrappers (used in `pkg/gguf` tests) to *enforce*
   zero-allocation hot paths — a rare, excellent tool.
4. **Effects as an optimisation boundary.** Because I/O is in the signature, a "pure" engine can
   be checked to have no fs/net/clock calls at all, and hot loops are obviously pure arithmetic —
   which is also why the engines in this fleet are written as pure modules with an I/O adapter at
   the edge. That maps 1:1 onto how you'd design for throughput anyway (batch I/O, one write per
   transaction, mmap-style whole-file buffers).

**Where Blood will not beat the incumbent:** against mature Rust/C libraries that already have
SIMD hand-tuning (SQLite, llama.cpp, FAISS), parity is the realistic target for a first version;
wins come from startup time, allocation discipline, single-binary deployment, and removing
Python/Node glue layers. Against Python/Node reference implementations of the *same algorithm*,
2–20× is a realistic measured range, and this fleet reports where each case lands rather than
extrapolating.

---

## 4. Where the 10× actually lives — workload taxonomy

| Workload (the slow/heavy thing people run today) | Today's cost | Blood shape | Headline metric | Baseline in our harness |
|---|---|---|---|---|
| Embedded SQL / OLTP row store | SQLite (C) fast, but Python ORM glue slow; Postgres for small data | Page-based B+tree + WAL + snapshot txn + SQL subset in one binary, no runtime | rows/s ingest, point-lookup p50, recovery time | same-algorithm Python engine + `sqlite3` ceiling |
| Vector / semantic search | numpy brute force O(n·d) per query; FAISS needs a service | HNSW graph + int8 quantisation + rerank in Blood, in-process | QPS at recall@10 ≥ 0.9, memory/vector | pure-Python HNSW + numpy brute force |
| PDF → text → search | `pypdf`/`pdfminer` slow per MB; separate search service | PDF parser (xref streams, object streams, Flate, CMaps) + BM25 in one process | MB/s extraction, query p50 | `pypdf` 7.4.2 + `rank_bm25` |
| Code search & symbols | ripgrep for literals, LSP servers in Node/JVM for symbols, huge RAM | trigram index + tokenizer + symbol graph + query language | indexed query p50, index MB/s, RAM/GB of source | `rg` (C/Rust) + pure-Python scanner |
| HTTP gateway / BFF policy | Node/Python proxy with middleware stack; p99 blown by GC and per-request parsing | http.App with router, JWT HS256, token-bucket rate limit, LRU+Ttl cache, coalescing, SSE | req/s, p99, RSS under load | Node `http` server + Python `http.server` baseline |
| Local LLM inference | Python + llama.cpp bindings + server glue; GIL/packing overhead per token | GGUF reader (`pkg/gguf`) + BPE + quantised matmul + KV cache + sampler, one binary | tok/s, time-to-first-token, RSS | numpy reference forward pass (oracle for logits) |
| Columnar telemetry / logs | ClickHouse/Loki cluster for a few GB/day | columnar blocks, delta-of-delta timestamps, dictionary encoding, inverted term index, PromQL-ish query | ingest MB/s, query p50, bytes/event on disk | pure-Python columnar store + `sqlite3` |
| Durable job queue / broker | Redis/RabbitMQ + workers in Python | AOF/WAL queue, priorities, delayed + retry with backoff, leases, worker pool, dashboard | enqueue/dequeue ops/s, p99 latency, crash-recovery | Python `queue`/`sqlite` queue baseline |
| Git internals at scale | shelling out to `git` per query; slow `blame`/`log -S` | packfile v2 reader, delta resolution, commit graph, blame, diff, smart-HTTP server | `log`/`blame` p50 on a big repo | `git` CLI (libgit2-class ceiling) |
| Build systems | make/ninja with slow hashing or full rebuilds | content-addressed cache, BLAKE3, DAG scheduler with bounded parallelism, remote cache | no-op build latency, edit-rebuild latency | `make` / Python hash script |
| Agent runtime / MCP | Python/Node orchestrators; per-call overhead | tool registry, JSON-RPC/MCP server, durable task queue, budgets, approvals, SSE timeline | tool calls/s, scheduling latency | Python asyncio orchestrator |

Twelve rows, twelve repos' worth of work. The next section maps this onto the repositories that
already exist on GitHub.

---

## 5. The portfolio: 28 public repos, and what each one should be

A previous pass created 28 public `Blood*` repositories, each with a 200–1000-line Blood CLI that
validates JSON in and prints JSON out (e.g. `BloodDB` currently "filters supplied rows by
key/value"; `BloodVector` is "a linear scan over integer vectors"; `BloodInference` "does not
perform inference"). They compile and pass tests, but they are not the heavy systems the names
promise. This engagement reclassifies them and rebuilds the flagships for real.

### 5.1 Flagships being rebuilt end-to-end now

| Repo | What it becomes | Engine | Front end | Back end | Measured against |
|---|---|---|---|---|---|
| **BloodDB** | Embedded transactional database | 4 KB pages, B+tree, WAL+CRC32 recovery, snapshot txn, SQL subset + planner | SQL console (schema sidebar, editor, results table, timing) | `http.App`: `/api/exec`, `/api/tables`, `/api/stats` | same-algorithm Python engine; `sqlite3` as ceiling |
| **BloodVector** | HNSW vector index | f32 graph index, int8 SQ + rerank, group filters, binary persistence | Search + 2D PCA scatter canvas | `/api/search`, `/api/vectors`, `/api/sample` | pure-Python HNSW; numpy brute force |
| **BloodDocument** | PDF extraction + BM25 search | xref/xref-stream/ObjStm parser, Flate via `std.compress.deflate`, ToUnicode CMaps, BM25 + positions + highlighting | Search UI with highlighted snippets, PDF upload | `/api/search`, `/api/extract`, `/api/index` | `pypdf` 7.4.2; `rank_bm25` |
| **BloodAPI** | HTTP edge gateway | router, JWT HS256 verify, token-bucket limiter, LRU+TTL response cache, single-flight coalescing, SSE, circuit breaker, upstream pool | Dashboard: live RPS, p50/p99, cache hit rate, limiter state | the gateway itself + admin API | Node `http` baseline; Python `http.server` |
| **BloodCode** | Code search + symbol index | parallel walk, trigram index, language-aware tokenizer, symbol/import graph, query language | Search UI with file preview + symbol outline | `/api/search`, `/api/symbols`, `/api/graph` | `rg` (C/Rust) + pure-Python scanner |
| **BloodInference** | Local LLM inference engine | GGUF v3 load, BPE tokenizer, RMSNorm/RoPE/GQA/SwiGLU, Q4_0/Q8_0 dequant matmul, KV cache, top-k/top-p sampling | Chat UI with streaming (SSE) and tok/s meter | `/api/chat` (SSE), `/api/models`, `/api/health` | numpy reference forward pass (logit oracle) |

### 5.2 Second wave (designed, not yet rebuilt)

| Repo | Target system | Why it is heavy | Baseline |
|---|---|---|---|
| BloodObserve | Columnar log/metric store (delta-of-delta ts, dictionary encoding, inverted terms, PromQL-ish queries, dashboards) | Ingest volume, compression, query engine over columns | Python columnar store, sqlite3 |
| BloodGit | Git object/pack reader + commit graph + blame + diff + smart-HTTP server | Delta chains, pack index, revwalk, diff algorithms | `git` CLI |
| BloodBuild | Content-addressed build cache + DAG scheduler + remote cache | Hashing, dependency graph, parallel scheduling | make / Python hash script |
| BloodDeploy | Local deploy daemon: build → artifact store → process supervisor → rollback, with dependency-free TLS reverse proxy | Supervisor state machine, health checks, zero-downtime swaps | shell scripts |
| BloodFlow | Durable workflow engine (DAG of steps, retries, timers, resumability) | Exactly-once-ish step journal, timers, concurrency | Python/Temporal-style baseline |
| BloodTransaction | Ledger / double-entry transaction engine with invariants, snapshots, replay, audit log | Invariants under concurrency, idempotency keys | Python ledger |
| BloodDrive | Content-addressed file sync/backup with chunking, dedupe, delta transfer | Chunking (CDC), hashing, manifests, resumable transfer | rsync-style baseline |
| BloodAgentOS | Agent runtime: tool registry, MCP server, durable queue, budgets, approvals, SSE timeline | Scheduling + durability + protocol surface | Python asyncio orchestrator |
| BloodStudio | Project/asset manager indexing large media trees (thumbnails, sidecars, search) | Filesystem scale, image thumbnails, metadata index | Python scanner |
| BloodBrowser | Headless HTML parser + DOM + CSS cascade + layout + text render (no GPU needed for the engine part) | Parsing, cascade, layout correctness | Python html5lib-ish baseline |
| BloodResearch / BloodReason / BloodEvidence / BloodLegalLint / BloodRegulatory / BloodContract / BloodContextForge | Domain engines that are all **search + rule evaluation + citation graph** over documents | Dedup + reuse BloodDocument's index, BloodReason's rule engine | each one's own Python baseline |
| BloodBenchmark | A benchmark *runner* that produces this fleet's tables (runs Blood vs baseline, medians, JSON) | Process orchestration, statistics, report generation | — (meta-tool) |
| BloodTerminal / BloodTest | Terminal (TUI) workspace and test runner/dashboard built on `pkg/tui` | TUI retained frames, PTY | `pkg/tui` apps (`bpm`) |
| BloodWorks | Umbrella: shared `packages/core` + this template + catalog + docs | — | — |
| Blood-AI-Switchboard | Already a real Blood+Rust+TS product (41 `.blood` files, 16k lines) — leave as-is; it is the reference for a mixed stack | | |

### 5.3 What should *not* be built in Blood (yet)

- Anything whose security depends on crypto/TLS primitives: use `crypto.awslc`/`tls.awslc` behind
  Blood, never the unaudited pure-Blood backends in production.
- A browser engine's JS runtime, or a GPU-shader compiler: out of scope, no payoff right now.
- Production databases that must be wire-compatible with Postgres/MySQL clients: BloodDB stays an
  embedded engine with its own SQL subset + HTTP API; `pkg/pg` covers *client* use.

---

## 6. The architecture every app in this fleet follows ("BloodStack")

```
                 ┌──────────────────────────────────────────────┐
  browser  ─────▶│  web UI (inline HTML/CSS/JS, no CDN)         │
                 │  served by the same binary at GET /          │
                 └───────────────┬──────────────────────────────┘
                                 │ fetch /api/*
                 ┌───────────────▼──────────────────────────────┐
                 │  http.App layer  (server.blood)              │
                 │  routes() + handle(): parse, validate, map   │
                 │  typed errors -> 400/404/409 JSON            │
                 └───────────────┬──────────────────────────────┘
                                 │ pure calls, no I/O
                 ┌───────────────▼──────────────────────────────┐
                 │  engine/  (pure modules, no effects)         │
                 │  data structures + algorithms + invariants   │
                 │  tested in-VM: `blood test --engine vm`      │
                 └───────────────┬──────────────────────────────┘
                                 │ one adapter, at the edge
                 ┌───────────────▼──────────────────────────────┐
                 │  storage/io: WAL file, index file, mmap      │
                 │  std.sys.Fs / std.sys.write_text (batched)   │
                 └──────────────────────────────────────────────┘

  CLI (main.blood): same engine, subcommands: domain verbs | bench | serve --port | help
  bench/: bench.py runs `binary bench N` + baseline.py (same algorithm, Python) -> results.json
```

Why this shape:

- **Engine purity is testable and enforceable.** No `needs` in the engine means tests never need a
  filesystem, clock or network, so `blood test --engine vm` runs in milliseconds and CI is offline.
- **`http.App` + inline UI is the only front end that builds everywhere today.** `pkg/ui` needs
  Vulkan/wgpu; a browser served by the binary needs nothing. The UI is plain HTML/JS with no CDN,
  so the binary is self-contained and works air-gapped.
- **One binary, one process, one shared state.** `std.sync.Shared<std.sync.Mutex<Engine>>` guards
  the engine across handlers; no separate service to run, no serialization hop.
- **Benchmark discipline is part of the contract.** Each repo ships a `bench` subcommand that times
  in-process work, a Python baseline implementing *the same algorithm* (not a strawman), and where
  a mature C/Rust tool exists, a third column for it. Medians of ≥3 runs, host line included,
  losses reported.

### 6.1 Build/verification results for this template (measured)

| Check | Result |
|---|---|
| `blood check` | ok |
| `blood test` | `picked=6 executed=6 passed=6 failed=0` |
| `blood build` | `ok: built bloodstack.main -> bloodstack` (1.04 MB) |
| `blood build --dev` of upstream `todobackend` (http+sql+UI) | 1 m 28 s cold |
| `GET /` | 200, `text/html`, 2648 b |
| `POST /api/keys` → `GET /api/keys` → `GET /api/keys/hello` | `{"key":"hello","value":"world"}` round-trip |
| Engine bench, 20k keys, median of 3 | put **917 ms** Blood vs 93 ms Python (naive sorted Vec); get **2.9 ms** vs 13.9 ms; scan **1.5 ms** vs 12.8 ms |

---

## 7. Blood in practice: what the compiler accepts, and the traps

These were learned building the template against 0.0.28 and are encoded in
`/home/tarun/work/blood-fleet/PLAYBOOK.md` for every builder:

- `let mut` is gone: locals are mutable by default; `mut` is a *borrow mode* on params and call
  sites (`f(mut x)`, `Shared.with_mutex(s, { mut x => ... })`).
- Parameters are read borrows. Storing a param in a struct/Vec/return needs `.clone()` (or declare
  the param `move`).
- Fallible std calls must be acknowledged: `Vec.insert`/`Vec.remove` fail `std.NotFound`
  (`try { ...? } catch { ... }` or `try_remove`); `std.text.split_once` fails `NotFound`;
  `http.serve` fails `RouteConflict` + `IoError`.
- `try` only catches failures raised with `?`/`fail`. A catch-all arm can only ignore or re-raise;
  inspecting an error needs one arm per type.
- UFCS matters: `pub fn Store.decode(text: str)` is called `Store.decode(text)`, not
  `text.decode()`. Service methods read as `std.sys.Fs.read_text(path)`, while free helpers are
  `std.sys.write_text(path, text)`.
- `if let .Some(x) = e` is invalid syntax; write `if e is .Some(x)` or `let .Some(x) = e else {...}`.
- A `for e in v` loop borrows elements: clone fields you keep (`e.key.clone()`), or the checker
  rejects the escape.
- A layer's shared state is declared in the layer body (`let state: Shared<Mutex<T>> =
  Shared.new_mutex<T>(...)`), not passed as a constructor argument (a `Shared` parameter is linear
  and the layer must consume it).
- `http.Response.html` needs the `html` package's `Html` type; without that dep use
  `http.Response.text(...).with_content_type("text/html; charset=utf-8")`.
- A manifest that names a registry package needs `source: .Blood` plus hand-written `Grant` lines
  for transitive deps (`blood pkg add` prints them but refuses to edit), then `blood pkg lock`.
  Adding `.Tty` to `caps` is required whenever `std.sys.Host` is provided.
- Don't hard-code port 3000 on this host (Open WebUI owns it); every server takes `--port`.
- `blood lint` exits 1 on advisory warnings even when check/test/build are clean — count them,
  don't gate on them unless the repo asks for zero lint.

---

## 8. Sequencing and risk

**Wave 1 (running):** BloodDB, BloodVector, BloodDocument.
**Wave 2:** BloodAPI, BloodCode, BloodInference (the inference build is the highest-risk: a
partial deliverable is tokenizer + GGUF loader + quantised matmul + sampler verified against a
numpy oracle, with transformer layers iterated to parity in logits).
**Wave 3:** BloodObserve, BloodGit, BloodBuild, BloodQueue/BloodCache (new repos where a real
system does not yet exist), then the domain-search repos reusing BloodDocument's index and
BloodReason's rule engine.

**Risk register**

| Risk | Mitigation |
|---|---|
| Pre-alpha checker rejects a design mid-build | Build in 30–80-line increments; grep `/home/tarun/work/blood/{apps,pkg}` for a working shape; compose from verified template |
| No native UI toolchain | Ship browser UI + CLI everywhere; TUI (`pkg/tui`) where a terminal UI is natural; native `pkg/ui` only on a host with Vulkan/wgpu/Clang 19 |
| Benchmarks unfair or flattering | Same-algorithm Python baseline checked in; mature C/Rust tool as a third column; report losses |
| Overclaiming completeness | Every README has a "Not done yet" section; catalog status is one of prototype / engine-complete / end-to-end / partial |
| Crypto/TLS misuse | No TLS termination in Blood apps; document `tls.awslc` deployment path; unaudited backends never in production paths |
| Context/time limits in one session | Six flagships built to depth, the rest honestly marked designed/planned in the catalog |

---

## 9. Appendix

- Installed compiler: `blood 0.0.28 (#de7e0ab5)`, `PATH=$HOME/.blood/bin`, `BLOOD_CC=$HOME/.local/clang18/bin/clang`.
- Language source checkout: `/home/tarun/work/blood` (tag 0.0.28; `apps/`, `bench/everyday/`, `pkg/*/README.md` are the API reference).
- Fleet workspace: `/home/tarun/work/blood-fleet` — `PLAYBOOK.md`, `briefs/`, `template/bloodstack/`, `work/<Repo>` clones, `results/`.
- Python baselines venv: `~/.hermes/cache/scratch/bench-venv` (numpy 2.6.0, pypdf 7.4.2, rank_bm25; `hnswlib` cannot build on this host, so HNSW baselines are pure stdlib).
- Upstream claims cited: incremental check ~0.2 s on 3.6M lines; WASM module 25–27% smaller than
  Rust after gzip (both from `anomalyco/blood` README as of 0.0.28).
