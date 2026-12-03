# Push Recap — 2026-12-03

## Overview
3 substantive commits by 1 author (Aaron Elijah Mars) across aeonfun/aeon. The main thrust: a new OpenRouter session-ID tracking feature that lets Aeon's own API traffic be distinguished from forks in analytics, plus dependency security fixes clearing 6 open Dependabot alerts, and a CHANGELOG sync tying together the last batch of PRs.

**Stats:** 16 files changed, +101/-41 lines across 3 substantive commits

---

## aeonfun/aeon

### New Feature: OpenRouter Session ID Tracking
**Summary:** Every OpenRouter request now sends an `x-session-id` header (`aeon:<skill>:<run id>` in Actions, `aeon:local` outside), which OpenRouter records as `session_id`. This lets analytics split Aeon's own traffic from other apps (and forks) sharing the same app attribution. Forks can override via `OPENROUTER_SESSION_ID`.

**Commits:**
- `3eb2afe` — feat(openrouter): tag Aeon's own requests with x-session-id (#1415)
  - Changed `.github/workflows/aeon.yml`: Added `SKILL_NAME` env var to the run step, passing the skill name from the workflow's skill-detection output into the OpenRouter attribution function (+3 lines)
  - Changed `harness-adapter/lib/openrouter-attribution.sh`: New `or_attr_session_id()` function that builds `aeon:<skill>:<run_id>` from `AEON_SKILL`/`SKILL_NAME` and `GITHUB_RUN_ID`, falls back to `aeon:local` when both are empty; sanitizes to `[A-Za-z0-9._:-]` and caps at 256 chars; added `x-session-id` to `or_attr_pairs()` output (+22, -1 lines)
  - Changed `CHANGELOG.md`: Added changelog entry for the session tag feature (+4 lines)
  - Changed `docs/harnesses.md`: Documented the `x-session-id` header behavior: how to filter by it, the fork override, character restrictions (+5 lines)
  - Changed `scripts/install-harness.sh`: Updated comment to list `x-session-id` among the baked-in attribution headers (+1, -1 lines)
  - Changed `scripts/llm-gateway.sh`: Updated comment to list `x-session-id` among the forwarded headers (+1, -1 lines)
  - Changed `scripts/tests/harness_cli_smoke.sh`: Smoke test now asserts `x-session-id` starts with `aeon:` on every POST; diagnostic output includes the session header (+3, -2 lines)
  - Changed `scripts/tests/test_hermes_adapter.sh`: Hermes adapter test sets `AEON_SKILL=digest GITHUB_RUN_ID=42` and expects `x-session-id: aeon:digest:42` in the generated config (+4, -2 lines)
  - Changed `scripts/tests/test_install_harness.sh`: Install-harness tests for codex/kimi/vibe and pi now pass session env vars and assert `x-session-id` in the generated configs (+6, -4 lines)
  - Changed `scripts/tests/test_llm_gateway.sh`: Added comprehensive session-id tests: default `aeon:local` fallback, `AEON_SKILL` priority over `SKILL_NAME`, fork override via `OPENROUTER_SESSION_ID`, unsafe character sanitization, 256-char cap (+22, -5 lines)

**Impact:** Aeon operators and fork owners can now query OpenRouter analytics by `session_id` to see per-skill, per-run traffic breakdowns. This is foundational for cost attribution and usage monitoring across the growing harness ecosystem (10 harnesses, all routing through OpenRouter).

---

### Dependency Security Fixes
**Summary:** Cleared all 6 open Dependabot security alerts in a single batch PR, addressing vulnerabilities in minimatch, terser, and ws across three separate app directories.

**Commits:**
- `5fce23b` — fix(deps): clear open Dependabot alerts (minimatch, terser, ws) (#1419)
  - Changed `apps/dashboard/package.json` + `package-lock.json`: Bumped `minimatch` override from 11.0.4 to 11.0.10 (+8, -8 lines)
  - Changed `apps/webhook/package.json` + `package-lock.json`: Same minimatch bump in the webhook app (+8, -8 lines)
  - Changed `skills/remotion/project/package.json`: Added `ws: ^8.23.0` to overrides — `@remotion/renderer` pins `ws` 8.21.0 which has GHSA-37g9-w4hg-h9qr, so the override is the only way to bump it (+2, -1 lines)
  - Changed `skills/remotion/project/package-lock.json`: Resolved `terser` 5.49.2 → 5.51.4 and `ws` 8.21.0 → 8.23.1 (+6, -6 lines)

**Impact:** Zero open Dependabot alerts remaining. The ws vulnerability (GHSA-37g9-w4hg-h9qr) is a WebSocket security issue that couldn't be fixed by Dependabot alone because @remotion/renderer hard-pins ws — the override pattern used here is worth noting for future remotion dependency issues.

---

### Documentation Sync
**Summary:** Updated the CHANGELOG to reference the latest batch of PRs (#1409–#1419), adding missing PR links and a new maintenance section for the Dependabot bundled bumps.

**Commits:**
- `fd41f44` — docs: sync PRs #1409-#1419 to aeon docs (#1420)
  - Changed `CHANGELOG.md`: Added `(#1415)` reference to the OpenRouter session tag entry; expanded the rebrand entry to note plugin/marketplace description updates `(#1409)`; added a new Maintenance bullet documenting the Dependabot bumps and alert clearance `(#1410, #1414, #1419)` (+6, -2 lines)

**Impact:** Keeps the CHANGELOG accurate as the single source of truth for what shipped in each release cycle.

---

## Developer Notes
- **New dependencies:** None added. `minimatch` 11.0.10, `terser` 5.51.4, `ws` 8.23.1 are updates of existing indirect dependencies.
- **Breaking changes:** None. The `x-session-id` header is additive — existing forks without `OPENROUTER_SESSION_ID` get `aeon:local` by default.
- **Architecture shifts:** The session-ID function (`or_attr_session_id()`) in `openrouter-attribution.sh` is a new shared utility. It follows the existing pattern of the attribution library but adds runtime environment detection (`AEON_SKILL` > `SKILL_NAME` > fallback).
- **Tech debt:** None introduced. The ws override in remotion's `package.json` is a known workaround for `@remotion/renderer` pinning an old ws version.

## What's Next
- The session-ID feature opens the door for per-skill cost dashboards — grouping OpenRouter analytics by `session_id` prefix `aeon:` and splitting by skill name.
- All 6 Dependabot alerts are cleared, so the repo should stay green until the next advisory cycle.
- The CHANGELOG sync PR (#1420) covers through #1419; PRs #1416–#1418 presumably landed earlier and are already documented.
