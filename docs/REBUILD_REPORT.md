# Rebuild report — heavy systems rebuilt in Blood 0.0.28

The six flagship `Blood*` repositories were rebuilt from "JSON-in/JSON-out demo"
into real systems, each with: a pure native engine, CLI, `http.App` server, inline browser UI,
VM + HTTP tests, a same-algorithm Python baseline benchmark, and a rebuilt README that states what
is partial. Every number below comes from `bench/results.json` in that repo, measured on the build
host (AMD EPYC, 8 vCPU, 23.5 GiB RAM, Linux 6.8.0-163-generic, Blood 0.0.28, Python 3.14.9,
Node v26.15.1) as the median of 3 runs unless noted. Numbers were re-verified where noted by
re-running `blood check` / `blood test` / `blood build` and a live curl session from the fleet
workspace.

| Repo | Blood LOC | Tests | Engine | Headline measured result (vs baseline) | Where Blood loses |
|---|---:|---:|---|---|---|
| **BloodDB** | 4,171 | 16/16 | 4 KB pages, B+tree, WAL+CRC32, snapshot txn, SQL subset + planner | inserts 1 txn **1485 ms vs 12,924 ms** Python = **8.7×** (SQLite 89 ms); point lookups **83 ms vs 713 ms** = 8.6×; range scans **1,348 vs 6,694 ms** = 5.0× | WAL replay **77.8 vs 24.4 ms** Python (C `zlib.crc32` + compact WAL); SQLite wins inserts/updates |
| **BloodDocument** | 4,531 | 34/34 | PDF parser (xref, xref streams, ObjStm, Flate via `std.compress.deflate`, ToUnicode CMaps) + BM25 index | extraction 300 PDFs/900 pages **55.2 ms vs 1,588 ms** pypdf = **28.8×**, identical text (379,760 chars, 300/300 exact); BM25 p50 **5.4 µs vs 323 µs** = **60×** | index build is not like-for-like (Blood row includes PDF extraction); encrypted PDFs/LZW/glyph tables not parsed |
| **BloodVector** | 2,766 | 21/21 | HNSW (M=16, efC=200), int8 SQ + rerank, group filter, PCA projection, binary persist | 20k×64: recall@10 **1.000**; **3,791 QPS vs 90 QPS** Python HNSW = 42×; build **21 s vs 1,085 s**; beats numpy brute force (1,323 QPS) at 20k | numpy brute force **wins below ~2,000 vectors** (20,017 vs 24,648 QPS at n=500); hnswlib not installable so no C++ reference |
| **BloodInference** | 2,426 | 20/20 | GGUF v3 loader (`pkg/gguf`), GPT-2 BPE, transformer (RMSNorm/RoPE/GQA/KV/SwiGLU) over Q4_0/Q8_0, sampler | **runs Qwen2.5-0.5B-Instruct Q4_0** (428 MB): tiny-model logits match numpy oracle ≤1e-4; tokenizer ids 41/41 exact; coherent output; tiny per-token 17.7 µs vs 229 µs numpy | 0.5B decode **1.31 tok/s vs 6.91 tok/s** numpy = **0.19×** (scalar dequantising matvec, no SIMD/threads); SSE is buffered per response, not chunk-flushed |
| **BloodCode** | 4,999 | 44/44 | trigram postings, lexer/symbols/import graph, query language, binary index | 6,805 files / 241 MB indexed in **15.7 s → 34.3 MiB**; **warm p50 3.2–47 ms beats ripgrep 10/10** (rg 48–74 ms, Python 102–159 ms) | **cold p50: rg wins 5/10** (trigram candidates are 3–12× superset of matches); indexing single-threaded |
| **BloodAPI** | 4,198 | 54/54 | JWT HS256 (hand-written SHA-256/HMAC), token bucket, LRU+TTL cache, single-flight, breaker, histogram | in-process pipeline **190,012 req/s vs 45,248** Python = **4.2×**; p99 23 µs vs 94 µs; cache hit ratio 0.99968 | real-socket proxy **378 req/s (8 threads) vs 588** bare Node echo = 0.64×; no TLS backend |
| **BloodCache** (new) | 5,200 | 41/41 | RESP2 codec, binary-safe str/list/hash/set/zset, TTL+LRU eviction, AOF replay+rewrite, pub/sub, MULTI/EXEC, TCP server, HTTP dashboard | TCP pipelined **48,196 ops/s vs 40,754** pure-Python RESP server = **1.18×**; batch p50 883 µs vs 1,038 µs | in-process **468,714 vs 945,846** ops/s Python dict = **0.50×** (RPUSH copies the list, ZADD rescans, eviction scans); AOF fd opened per batch |
| **BloodQueue** (new) | 4,050 | 33/33 | CRC32-framed WAL segments, binary-heap scheduler, leases/reap, retry/backoff/dead-letter, snapshot+compaction | durable 20k enqueue/ack **102,382 ops/s vs 25,649** sqlite3 WAL = **4.0×**; pure 823,700 vs 464,631 = **1.77×** | pure p99 **9.55 vs 7.86 µs** (0.82×); single listener, fsync per record, no clean-shutdown snapshot |
| **BloodObserve** | 3,721 | 32/32 | columnar blocks (delta-of-delta ts, ZigZag varints, dictionaries), segment footer + term index, exact p50/p95/p99 | encode **1.01M ev/s vs 125k Python** = 8.1×, **31.5 B/event** (1.60×); query p95 **15.6 ms vs 197 ms sqlite3**; group_by **23 ms vs 881 ms sqlite3** | sqlite3 wins narrow range count by 1.3 ms; compression modest (no RLE/zstd) |

## What was actually verified after the builders reported

For each repo the parent agent re-ran from the clone: `git log -1`, `git status` (clean),
`git rev-list --count @{u}..HEAD` (0), `blood check` (ok), `blood test` (pass), `blood build`
(ok), then started the binary on a free port and exercised the live HTTP surface:

- BloodDB (8199): `/api/health`, `CREATE TABLE`, `INSERT`, `SELECT … WHERE id = 1` → `[["ada"]]`.
- BloodDocument (8198): `/` 11.3 KB UI, `POST /api/index`, `GET /api/search` → hit with `<mark>` snippet.
- BloodVector (8197): `/` 18 KB UI with canvas, `GET /api/sample` (PCA points), `POST /api/search` → 3 hits, 0.19 ms.
- BloodInference: `info` on the 428 MB GGUF (layers 24, embd 896, heads 14/2), `tokenize`, `gen` → coherent English at 1.39 tok/s.
- BloodCode (8196): `/api/health` (688 files), `/` 12 KB UI, `/api/search?q=sym:std.text.len` → 1 hit in 1.0 ms.
- BloodAPI (8193/8194): 401 without token → token minted by CLI → 200 `MISS`, 200 `HIT`, remaining 4→3→2; `/` 17.7 KB dashboard with canvas.
- BloodQueue (8192): enqueue 201 `{"id":1}` → reserve 200 (reserved, lease 5047 ms) → stats (reserved 1), `/` 11.1 KB UI.
- BloodCache (8191/8192): RESP PING→`+PONG`, SET EX 60→`+OK`, GET→`$11 hello world`, TTL→`:60`, RPUSH→`:3`, LRANGE→3 items; dashboard 15.0 KB, `/api/health` keys:2.
- BloodObserve (8195): 5,000 seeded events, `/api/agg` group_by service (api 2311, auth 1019, worker 955, billing 715), text query 639 hits in 0.62 ms, canvas dashboard.

## What changed in the fleet

- Two new public repos created: **BloodCache** (Redis-class: RESP, TTL, LRU, AOF, pub/sub, dashboard)
  and **BloodQueue** (durable job queue: WAL segments, priorities, leases, retries, workers,
  dashboard) — both with initial README committed, builds in progress.
- `BloodWorks` gained `docs/DEEP_DIVE.md`, `docs/FLEET.md`, `docs/REBUILD_REPORT.md` and the
  verified `templates/bloodstack` full-stack template.
- BloodDocument's rebuild removed the old toy `desktop/`, `evals/`, `scripts/` (they tested the
  removed JSON contract); the new README documents the replacement. This supersedes the older
  "v1.0.0 JSON-CLI + desktop UI" standard the previous session's goal referenced.

## Honest notes

- Blood wins where a native data structure replaced Python object churn (8–60× on the same
  algorithm) and loses where the baseline is a C library (SQLite WAL, Node's socket loop) or where
  the kernel is scalar (LLM matvec). That is exactly the pattern the deep dive predicts.
- All apps ship **browser UI + CLI**; no native `pkg/ui` window builds on this host (no Vulkan /
  wgpu-native / Clang 19). `pkg/tui` remains an option on a terminal-only host.
- TLS is not terminated by any app (`tls.Disabled` + plain HTTP); deploy behind a proxy or link
  `tls.awslc`.
- Each README has a "Not done yet" / limitations section; `blood lint` advisory counts are recorded
  there (e.g. BloodCode 176, BloodAPI 165) and are not zero.

## Final fleet-wide verification (parent agent, after concurrent lint/CI follow-ups)

Ran `verify_fleet.py` over the nine repos: all working trees clean, all pushed (`ahead=0`),
`blood check` rc=0, `blood test` rc=0, `bench/results.json` present. `blood build` ok for all
(`fleet_verify.json` holds the raw output). Test counts on the current HEADs:
BloodDB 16/16, BloodVector 21/21, BloodDocument 34/34, BloodAPI 54/54, BloodCode 44/44,
BloodInference 20/20, BloodObserve 32/32, BloodQueue 33/33, BloodCache 41/41.
`blood lint`: rc=0 on seven (remaining advice-level notes only); rc=1 on BloodCache and BloodQueue
(advisory `silent_catch` warnings, recorded in their READMEs).

Note: a concurrent process (the previous session's still-active fleet goal) landed small follow-up
commits on top of the rebuilds between 14:49 and 16:14 (lint fixes, `blood-lint.json`, CI runs
native tests). Current HEADs were re-verified after those commits; no rebuild work was reverted.
That earlier goal's "v1.0.0 JSON-CLI + desktop UI" standard is superseded by this rebuild and
should be closed rather than continued.
