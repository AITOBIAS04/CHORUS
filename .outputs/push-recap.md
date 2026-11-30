*Push Recap — 2026-11-30*
aaronjmars/MiroShark — 2 substantive commits by dependabot[bot]

Backend dependency update: httpx bumped from 0.28.1 to 0.29.0 in backend/requirements.txt. This is the HTTP client pinned explicitly for camel-ai/mcp compatibility after openai 3.0 migrated to httpx2. Safe minor bump within the existing <1.0 ceiling.

Frontend batch update: 4 packages updated in a single PR — dompurify 3.4.18→3.5.0 (HTML sanitizer, security-relevant), marked 18.2.1→18.3.0 (Markdown parser), vue-router 5.5.1→5.5.3 (patch fix, widens Vue 3.6 prerelease support), vite 8.3.8→8.4.0 (build tool, now ships rolldown 1.3.4 and drops 6 wasm-runtime transitive deps).

Key changes:
- dompurify 3.5.0 — security-relevant sanitizer update, worth verifying against any custom configs
- rolldown 1.2.19→1.3.4 — bundler maturing toward native-only bindings, lockfile shrinks as emnapi/wasm chain removed
- muggle-string 0.4.1→1.0.5 — major version bump pulled in by vue-router, used for string manipulation in route matching

Stats: 3 files changed, +128/−178 lines
Full recap: https://github.com/AITOBIAS04/CHORUS/blob/main/articles/push-recap-2026-11-30.md
