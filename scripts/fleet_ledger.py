#!/usr/bin/env python3
"""Generate BloodWorks fleet verification ledger and refresh catalog.json from GitHub state."""
import json, os, re, subprocess, time

BASE = os.environ.get("BLOOD_FLEET", os.path.expanduser("~/work/blood-fleet"))
WS = os.path.join(BASE, "work", "BloodWorks")
repos = json.load(open(os.path.join(BASE, "repos.json")))["owned"]

def sh(cmd, cwd=None):
    p = subprocess.run(cmd, shell=True, cwd=cwd, capture_output=True, text=True)
    return p.stdout.strip()

rows = []
for repo in repos:
    d = os.path.join(BASE, "work", repo)
    sh(f"git -C {d} fetch -q origin")
    head = sh(f"git -C {d} rev-parse origin/main")
    pkg = sh(f"git -C {d} show origin/main:package.blood")
    ver = re.search(r'version:\s*"([^"]+)"', pkg)
    tc = re.search(r'toolchain:\s*"([^"]+)"', pkg)
    runs_raw = sh(f"gh api 'repos/tarunag10/{repo}/actions/runs?head_sha={head}&per_page=20' --jq '[.workflow_runs[]|{{name: .name, conclusion: (.conclusion // .status), url: .html_url, wf: .path}}]'") or "[]"
    try:
        runs = json.loads(runs_raw)
    except Exception:
        runs = []
    ci_runs = [r for r in runs if r.get("wf", "").startswith(".github/workflows/ci")]
    statuses = sorted({r["conclusion"] for r in runs})
    ci_status = "no-ci-run" if not runs else ("green" if all(s == "success" for s in statuses) else "/".join(statuses))
    ci_url = next((r["url"] for r in ci_runs if r["conclusion"] == "success"), "")
    rows.append({"repo": repo, "head": head, "version": ver.group(1) if ver else None,
                 "toolchain": tc.group(1) if tc else None, "ci": ci_status, "ci_url": ci_url})

# ledger markdown
now = time.strftime("%Y-%m-%d")
lines = [f"# Fleet verification ledger — {now} (30 owned repositories)", "",
         "Fully generated from the pushed `main` HEAD of each owned repository: package",
         "version/toolchain from `package.blood`, and the GitHub Actions conclusion of",
         "every workflow run for that exact commit. Regenerate with",
         "`scripts/fleet_ledger.py`.", "",
         "| Repo | Version | Toolchain | HEAD | CI for HEAD |", "|---|---:|---:|---|---|"]
for r in rows:
    ci = r["ci"]
    ci_cell = f"[{ci}]({r['ci_url']})" if r["ci_url"] else ci
    lines.append(f"| [{r['repo']}](https://github.com/tarunag10/{r['repo']}) | {r['version'] or '–'} | {r['toolchain'] or '–'} | `{r['head'][:7]}` | {ci_cell} |")
green = sum(1 for r in rows if r["ci"] == "green")
lines += ["", f"**{green}/{len(rows)} repositories have every workflow green for the recorded HEAD.**", ""]
os.makedirs(os.path.join(WS, "scripts"), exist_ok=True)
open(os.path.join(WS, "docs", "FLEET_VERIFICATION.md"), "w").write("\n".join(lines) + "\n")

# catalog update
cat_path = os.path.join(WS, "catalog.json")
cat = json.load(open(cat_path))
by_name = {r["repo"]: r for r in rows}
for app in cat.get("applications", []):
    r = by_name.get(app.get("name"))
    if not r:
        continue
    if r["version"]:
        app["version"] = r["version"]
    if r["toolchain"]:
        app["toolchain"] = r["toolchain"]
    app["headCommit"] = r["head"]
    app["ciStatus"] = r["ci"]
    if r["ci_url"]:
        app["verification"] = r["ci_url"]
    app["lastVerified"] = now

# ensure every owned repo has a catalog entry
existing = {a.get("name") for a in cat.get("applications", [])}
for r in rows:
    if r["repo"] not in existing:
        cat.setdefault("applications", []).append({
            "name": r["repo"],
            "repository": f"https://github.com/tarunag10/{r['repo']}",
            "status": "rebuilt" if r["version"] else "active",
            "version": r["version"],
            "toolchain": r["toolchain"],
            "headCommit": r["head"],
            "ciStatus": r["ci"],
            "verification": r["ci_url"],
            "lastVerified": now,
            "repositoryCreated": True,
        })

json.dump(cat, open(cat_path, "w"), indent=2)
print("green", green, "of", len(rows))
for r in rows:
    if r["ci"] != "green":
        print(" ", r["repo"], r["version"], r["ci"])
