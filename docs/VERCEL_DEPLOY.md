# Deploying the Blood landing pages on Vercel

Everything needed is already in the repositories. No environment variables, no build step, no
serverless functions: each landing page is one static `index.html` (+ `screenshot.png`) and a
root `vercel.json` that sets `outputDirectory` to `site`.

## What is where

| Repository | Landing page | Screenshot |
|---|---|---|
| `tarunag10/BloodDB` | `site/index.html` | `site/screenshot.png` |
| `tarunag10/BloodVector` | `site/index.html` | `site/screenshot.png` |
| `tarunag10/BloodDocument` | `site/index.html` | `site/screenshot.png` |
| `tarunag10/BloodCode` | `site/index.html` | `site/screenshot.png` |
| `tarunag10/BloodObserve` | `site/index.html` | `site/screenshot.png` |
| `tarunag10/BloodCache` | `site/index.html` | `site/screenshot.png` |
| `tarunag10/BloodQueue` | `site/index.html` | `site/screenshot.png` |
| `tarunag10/BloodAPI` | `site/index.html` | `site/screenshot.png` |
| `tarunag10/BloodInference` | `site/index.html` | `site/screenshot.png` |
| `tarunag10/BloodWorks` | `site/index.html` (hub, 9 cards) | `site/shots/*.png` |

Root `vercel.json` in every repository:

```json
{ "version": 2, "outputDirectory": "site", "cleanUrls": true, "headers": [
  { "source": "/screenshot.png", "headers": [{"key":"Cache-Control","value":"public, max-age=86400, immutable"}] },
  { "source": "/(.*)", "headers": [{"key":"X-Content-Type-Options","value":"nosniff"}] } ] }
```

## Option A — dashboard (no CLI, no token to handle)

For each of the ten repositories:

1. vercel.com → **Add New… → Project → Import Git Repository** → pick the repo (authorise the
   Vercel GitHub app for `tarunag10` if asked).
2. On the configure screen: **Framework Preset: Other**, **Root Directory: `./`**,
   **Build Command: leave empty**, **Output Directory: `site`** (it is also read from `vercel.json`).
3. **Deploy**. The page is live at `https://<project>.vercel.app/`.
4. Optional: Project → Settings → Domains to attach a custom domain.

Repeat for `BloodWorks` last — its hub links out to the other nine repos (the hub cards link to
GitHub, not to deployment URLs, so no cross-project configuration is needed).

## Option B — CLI as an agent with a Vercel token

The agent needs a `VERCEL_TOKEN` (Account Settings → Tokens) in its environment; **never write
the token into a repository, a README, or a commit**.

```sh
npm i -g vercel          # or: npx vercel
export VERCEL_TOKEN=...  # provided by the operator, not stored anywhere

for repo in BloodDB BloodVector BloodDocument BloodCode BloodObserve \
            BloodCache BloodQueue BloodAPI BloodInference BloodWorks; do
  git clone --depth 1 "https://github.com/tarunag10/$repo.git" "/tmp/vercel-$repo"
  cd "/tmp/vercel-$repo"
  vercel link --yes --project "$repo" --token "$VERCEL_TOKEN"
  vercel deploy --prod --yes --token "$VERCEL_TOKEN"
  cd - >/dev/null
done
```

`vercel link --yes` creates `.vercel/` (already git-ignored in the repos; do not commit it).
If the CLI asks for a scope, pass `--scope <team-or-username>`.

Equivalent one-liner per repository from a local clone:

```sh
vercel --prod --yes --token "$VERCEL_TOKEN"
```

## Option C — REST API with a token (no CLI)

```sh
# 1. create/find the project (idempotent)
curl -s -X POST https://api.vercel.com/v10/projects \
  -H "Authorization: Bearer $VERCEL_TOKEN" -H 'content-type: application/json' \
  -d '{"name":"BloodDB","framework":null}'

# 2. upload files and deploy — easiest via the CLI (Option B); the raw file-upload API is
#    multiple calls and is not recommended when the CLI is available.
```

## Verify a deployment

```sh
curl -sI https://<project>.vercel.app/ | head -3            # 200, text/html
curl -s  https://<project>.vercel.app/ | grep -o '<title>[^<]*'   # page title
curl -sI https://<project>.vercel.app/screenshot.png | head -1    # 200 image/png
```

Expected titles: `BloodDB — a transactional SQL database written in Blood`,
`BloodVector — HNSW vector search written in Blood`,
`BloodDocument — PDF extraction and BM25 search in Blood`,
`BloodCode — code search and symbol index written in Blood`,
`BloodObserve — columnar logs and metrics store written in Blood`,
`BloodCache — a Redis-class store written in Blood`,
`BloodQueue — durable job queue written in Blood`,
`BloodAPI — HTTP edge gateway written in Blood`,
`BloodInference — a local LLM engine written in Blood`,
`Blood stack — nine native systems in one language` (hub).

## Notes for a deploying agent

- The pages are fully static: no `npm install`, no build command, no environment variables, no
  serverless functions, no redirects. If a deploy asks for a build command, leave it empty.
- Everything is self-contained: inline CSS/JS, system fonts, one PNG. Works offline and behind
  strict CSPs (no external requests).
- The pages mention `127.0.0.1:8111…8121` (loopback ports for local runs) — those are examples in
  the quickstart, not live endpoints.
- Do not add analytics, trackers, or contact/personal details; the repositories currently contain
  none (audited). Do not publish anything from `/home/*` or `~/.cache` — only `site/`.
- Reproducing the pages: the generator lives outside the repos (`sitegen.py` + `apps_spec.py`);
  the repositories hold the generated output. Edit `site/index.html` directly if a one-off change
  is needed.
