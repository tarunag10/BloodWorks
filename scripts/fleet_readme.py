#!/usr/bin/env python3
"""Regenerate the README fleet index (every owned Blood repo as a linked row).

Keeps the generated block between <!-- FLEET:START --> and <!-- FLEET:END -->.
"""
import json
import os
import re
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
WS = os.path.dirname(HERE)
CATALOG = os.path.join(WS, "catalog.json")

SUMMARIES = {
    "Blood-AI-Switchboard": "Local-first coding-agent switchboard: Rust/Tauri desktop app, Node CLI, and a Blood-native portable core + headless CLI (206 tests).",
    "BloodAPI": "HTTP edge gateway in Blood: longest-prefix routing, HS256 JWT auth, token bucket, LRU+TTL cache, single-flight, breaker, dashboard.",
    "BloodAgentOS": "Agent runtime kernel: tool registry, MCP server, durable queue, budgets and approvals (JSON CLI + desktop app).",
    "BloodBenchmark": "Benchmark summariser: timing samples → medians/percentiles, JSON CLI + desktop app.",
    "BloodBrowser": "Browser-workspace capacity kernel: tab admission/suspension planning (JSON CLI + desktop app).",
    "BloodBuild": "Build-target selection from changed inputs against a supplied build manifest (JSON CLI + desktop app).",
    "BloodCache": "Redis-class in-memory store: RESP2 server, TTL, LRU, AOF + rewrite, pub/sub, MULTI/EXEC, HTTP API, dashboard.",
    "BloodCode": "Code search and symbol index: trigram postings, lexer, symbol/import graph, query language, HTTP API, dark search UI.",
    "BloodContextForge": "Local-first, token-budgeted repository context engine for coding agents (Python host + Blood-native kernel and watcher).",
    "BloodContract": "Contract intelligence: clause graphs, structural diff, obligation extraction, literal playbook checks, amendment impact.",
    "BloodDB": "Embedded transactional database: 4 KiB-page B+tree, WAL + CRC32 recovery, snapshot transactions, SQL subset, console UI.",
    "BloodDeploy": "Deployment readiness gate: evaluates required checks and lists unmet ones (JSON CLI + desktop app).",
    "BloodDocument": "PDF text extraction + incremental BM25 search index + HTTP API + browser search UI.",
    "BloodDrive": "Local file inventory and sync-planning kernel (JSON CLI + desktop app).",
    "BloodEvidence": "Evidence intelligence: exact quotation verification, claim links and explicit source revisions.",
    "BloodFlow": "Workflow dependency-graph validation and ranking (JSON CLI + desktop app).",
    "BloodGit": "Git object-inventory validation plus a read-only `tracked` index reader over the upstream Blood git package (JSON CLI + desktop app).",
    "BloodInference": "Local LLM inference: GGUF reader, BPE tokenizer, transformer forward pass, sampling and streaming chat UI.",
    "BloodLegalLint": "ESLint-style static analyser for legal documents: rule packs, clause structure, findings with locations.",
    "BloodObserve": "Columnar observability store: log/metric ingest, encoded columns, inverted terms, query and dashboards.",
    "BloodQueue": "Durable job queue: WAL segments, priorities, delayed jobs, leases, retries/backoff, in-process workers, HTTP API, dashboard.",
    "BloodReason": "Three-valued deterministic rule/decision evaluation with explanation traces.",
    "BloodRegulatory": "Versioned regulatory provision comparison and control-impact screening.",
    "BloodResearch": "Source-excerpt retrieval with citation provenance (JSON CLI + desktop app).",
    "BloodStudio": "Multitrack timeline validation kernel: clip spans, enabled tracks, bounded project checks (JSON CLI + desktop app).",
    "BloodTerminal": "Shell command-history analysis and search kernel (JSON CLI + desktop app).",
    "BloodTest": "Test-result validation and summary kernel (JSON CLI + desktop app).",
    "BloodTransaction": "Transaction engineering: dependency-aware deliverables and closing-readiness screening.",
    "BloodVector": "HNSW approximate nearest-neighbour vector index: f32 vectors, int8 SQ, group filters, persistence, search UI.",
    "BloodWorks": "This hub: shared pure `packages/core`, catalog, fleet verification ledger, templates and benchmarks.",
}


def main() -> None:
    catalog = json.load(open(CATALOG))
    by_name = {a.get("name"): a for a in catalog.get("applications", [])}
    names = sorted(SUMMARIES)
    apps = [{"name": n, "version": (by_name.get(n) or {}).get("version")} for n in names]
    rows = ["<!-- FLEET:START -->",
            "## Blood fleet — all 30 repositories", "",
            "| Repository | What it is | Version | CI (main) |",
            "|---|---|---:|---|"]
    for a in apps:
        name = a["name"]
        url = f"https://github.com/tarunag10/{name}"
        ver = a.get("version") or "–"
        badge = f"[![CI](https://github.com/tarunag10/{name}/actions/workflows/ci.yml/badge.svg)]({url}/actions/workflows/ci.yml)"
        rows.append(f"| [{name}]({url}) | {SUMMARIES[name]} | {ver} | {badge} |")
    rows += ["", "Per-repo HEAD and workflow conclusions for the exact pushed commit: "
                 "[`docs/FLEET_VERIFICATION.md`](docs/FLEET_VERIFICATION.md) · machine-readable: [`catalog.json`](catalog.json).",
             "<!-- FLEET:END -->"]
    block = "\n".join(rows)

    readme = os.path.join(WS, "README.md")
    text = open(readme).read()
    if "<!-- FLEET:START -->" in text and "<!-- FLEET:END -->" in text:
        text = re.sub(r"<!-- FLEET:START -->.*?<!-- FLEET:END -->", block, text, count=1, flags=re.S)
    else:
        start = text.index("## Applications")
        end = text.index("Security-sensitive networking")
        text = text[:start] + block + "\n\n" + text[end:]
    open(readme, "w").write(text)
    print(f"fleet table rows: {len(apps)}")


if __name__ == "__main__":
    main()
