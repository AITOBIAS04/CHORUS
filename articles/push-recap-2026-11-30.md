# Push Recap — 2026-11-30

## Overview
2 substantive commits by dependabot[bot] on aaronjmars/MiroShark. Today's work is pure automated dependency maintenance — Dependabot filed and auto-merged both a backend Python package update and a frontend JavaScript batch update. No human commits.

**Stats:** 3 files changed, +128/−178 lines across 2 substantive commits

---

## aaronjmars/MiroShark

### Dependency Maintenance: Backend (httpx)
**Summary:** Dependabot bumped the httpx HTTP client from 0.28.1 to 0.29.0 in the backend requirements. httpx is pinned explicitly in the backend because openai 3.0 migrated its transitive dependency to httpx2 — MiroShark keeps classic httpx for compatibility with camel-ai/mcp.

**Commits:**
- `9b104b2` — chore: update httpx requirement in /backend in the backend-weekly group (#374)
  - Changed `backend/requirements.txt`: Updated httpx version floor from `>=0.28.1,<1.0` to `>=0.29.0,<1.0` (+1, −1 lines)
  - httpx 0.29.0 release includes transport-layer improvements and bug fixes from the encode/httpx changelog

**Impact:** Keeps the backend HTTP client current. The `<1.0` upper bound remains, so this is a safe minor bump. oracle_seed.py and any direct httpx usage picks up 0.29.0 fixes automatically.

### Dependency Maintenance: Frontend (4-Package Batch)
**Summary:** Dependabot batch-updated four frontend dependencies in a single PR: a sanitization library, a Markdown parser, the Vue router, and the Vite build tool. The lockfile reflects significant transitive dependency changes — rolldown (Vite's bundler) jumped from 1.2.19 to 1.3.4, and several @emnapi/wasm packages were removed entirely as rolldown dropped its wasm-runtime dependency.

**Commits:**
- `e9f494e` — chore: bump the frontend-weekly group in /frontend with 4 updates (#373)
  - Changed `frontend/package.json`: Updated dompurify ^3.4.18→^3.5.0, marked ^18.2.1→^18.3.0, vue-router ^5.5.1→^5.5.3, vite ^8.3.8→^8.4.0 (+4, −4 lines)
  - Changed `frontend/package-lock.json`: Full lockfile resolution with transitive dependency updates (+123, −173 lines)
    - rolldown 1.2.19 → 1.3.4 (all 16 platform bindings updated)
    - @oxc-project/types 0.156.0 → 0.160.0
    - postcss 8.5.32 → 8.5.34
    - muggle-string 0.4.1 → 1.0.5 (major version bump, pulled in by vue-router)
    - Removed: @emnapi/core, @emnapi/runtime, @emnapi/wasi-threads, @napi-rs/wasm-runtime, @tybys/wasm-util, tslib (all previously optional wasm dependencies of rolldown, now dropped)
    - Added: napi-windows-process-start-time 0.1.0 (new optional dep of vite 8.4.0, Windows-only)

**Impact:** Brings the frontend stack current. Notable updates:
- **dompurify 3.5.0** — the HTML sanitizer used for rendering user-facing Markdown; security-relevant package, worth staying current on
- **vite 8.4.0** — dev/build tooling upgrade with a new rolldown bundler version; the lockfile shrinks as wasm-runtime deps are removed
- **vue-router 5.5.3** — patch release; also widens peer dependency to allow Vue 3.6.0-0 prereleases
- **marked 18.3.0** — Markdown parser minor bump

---

## Developer Notes
- **New dependencies:** napi-windows-process-start-time 0.1.0 (optional, Windows-only, pulled by vite 8.4.0)
- **Removed dependencies:** @emnapi/core, @emnapi/runtime, @emnapi/wasi-threads, @napi-rs/wasm-runtime, @tybys/wasm-util, tslib — all removed as rolldown 1.3.4 dropped its wasm-runtime chain
- **Breaking changes:** None. All updates are minor/patch semver bumps within existing ranges.
- **Architecture shifts:** rolldown's dependency simplification (dropping the emnapi/wasm-runtime chain) suggests the bundler is maturing toward native-only bindings
- **Tech debt:** None introduced

## What's Next
- Both PRs are already merged — no open threads from these changes
- Dependabot will continue weekly batch updates on its regular cadence
- The dompurify update should be verified against any custom sanitization configs if MiroShark has them
- No human commits today; the repo remains in its extended quiet period (last human commit was Aaron's link rewrite on Nov 28)
