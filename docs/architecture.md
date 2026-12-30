# Architecture

BloodWorks is the package owner and integration registry. Each app owns its domain logic and UI, CLI or host adapter, and consumes shared packages at immutable revisions. Do not duplicate storage, indexing or scheduling implementations in independent apps; prefer upstream packages after checking their capabilities. A release requires native and VM tests, lint, build where applicable, API compatibility checks and recorded benchmark environment.

## Boundaries
- BloodBrowser: original browser shell with a CEF/native host boundary. Chromium owns rendering, TLS, browser sandbox and security patching. Do not claim web rendering is implemented by Blood.
- BloodCode: editor, LSP/terminal adapters, ContextForge, Git and agent sessions.
- BloodAgentOS: explicit task lifecycle, checkpointing, approval gates, isolated processes; no credential storage in the experimental kernel.
- BloodFlow: DAG validation, execution state, durable scheduling, retries and adapters.
- BloodStudio: timeline, composition, motion, media assets and FFmpeg integration; never claim codecs are implemented until verified.
- BloodDrive: read-only indexing first, preview and duplicate reporting, explicit approvals before writes or deletion.
- BloodGit: read-only Git object inspection and repository analysis first.
- BloodTest: deterministic runner and result aggregation.

## Release gates
Pin toolchain, dependency revision and lockfiles. Report cold/warm timings and hardware metadata. Test malformed input, numeric bounds, cancellation, storage errors and integration failures. Native/C boundaries require ASan and platform smoke tests. Do not merge unverified executable implementations. Never store tokens or personal files in these public repositories.
