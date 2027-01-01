# templates/bloodstack — verified full-stack Blood template

A minimal but complete Blood 0.0.28 application: pure engine + CLI + `http.App` server + inline
browser UI + tests + a same-algorithm Python benchmark. Every fleet app starts from this shape.

| File | Role |
|---|---|
| `engine.blood` | Pure ordered KV store (no effects), unit tests inside |
| `server.blood` | `http.App` layer: `/`, `/api/health`, `/api/keys`, `/api/keys/{key}` |
| `web_ui.blood` | Inline HTML/CSS/JS console served at `/` |
| `server_tests.blood` | HTTP tests through `http.call` (no sockets) |
| `main.blood` | CLI: `get`, `put`, `list`, `bench [n]`, `serve --port N --data PATH` |
| `bench_baseline.py` | Python implementation of the same algorithm for comparison |

## Verify

```sh
export PATH="$HOME/.blood/bin:$PATH"
export BLOOD_CC=$HOME/.local/clang18/bin/clang
blood pkg lock      # 5 verified deps (http, tls, schedule, tls.io)
blood check         # ok
blood test          # picked=6 executed=6 passed=6 failed=0
blood build -o bloodstack
./bloodstack serve --port 8110 --data /tmp/kv.tsv &
curl -s http://127.0.0.1:8110/api/health
curl -s -X POST -H 'content-type: application/json' -d '{"key":"hello","value":"world"}' http://127.0.0.1:8110/api/keys
curl -s http://127.0.0.1:8110/api/keys
./bloodstack bench 20000
python3 bench_baseline.py 20000
```

Measured on the build host (8 vCPU), median of 3 runs at n=20000: the naive sorted-Vec engine
puts in 917 ms in Blood vs 93 ms in Python (Vec::insert shifts owned strings — O(n) per put),
while point lookups take 2.9 ms vs 13.9 ms and the full scan 1.5 ms vs 12.8 ms. Data layout, not
the language, decides. Real engines here use B-trees / log-structured writes.

See `docs/DEEP_DIVE.md` for the design rationale for the Blood 0.0.28 syntax traps this template already avoids; the fleet's measured
results are in `docs/REBUILD_REPORT.md`.
