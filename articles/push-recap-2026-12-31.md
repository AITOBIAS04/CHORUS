# Push Recap — 2026-12-31

## Overview
3 substantive commits by 3 authors (1 automation commit filtered) across aeonfun/diel-cloud. The main thrust: hardening the egress proxy so it actually proves it can reach GitHub before the run proceeds, with enforce mode now failing closed instead of silently running unprotected. Two smaller fixes handle Unicode surrogate pairs in CLI output and CRLF line endings in config validation.

**Stats:** 16 files changed, +325/-31 lines across 3 substantive commits

---

## aeonfun/diel-cloud

### Egress Proxy Hardening: Fail Closed in Enforce Mode
**Summary:** On some GitHub Actions runners, `api.github.com` resolves to a loopback address. iron-proxy refuses to dial loopback (via `upstream_deny_cidrs`), so every GitHub API call through the proxy silently returned a 502. The proxy appeared healthy — it was listening on its port — but couldn't actually reach anything. This commit adds a real probe request through the proxy after startup and makes enforce mode stop the job when the proxy can't reach GitHub, rather than running unprotected.

**Commits:**
- `7e0e55c` — fix(egress): do not use a proxy that cannot reach GitHub, fail closed in enforce (#1525)
  - New file `.github/scripts/iron-probe.sh`: Sends a real `GET /zen` request through iron-proxy after startup (+39 lines). Retries 3 times. Any 2xx-4xx response proves GitHub is reachable (even a 403 rate-limit is an answer). Steady 5xx or connection failures mean the proxy can't reach its targets. On failure, prints the proxy's error message, the DNS resolver output, and `/etc/hosts` entries for diagnostics.
  - Changed `.github/actions/egress-audit/action.yml`: After the proxy health check passes, runs the new probe script (+21, -4 lines). If the probe fails in audit mode, the proxy is killed and the run continues without it (fail-open, same as before). **New behavior in enforce mode:** if the proxy is unavailable, writes an error to `/tmp/skill-error.txt` and exits 1 — the job stops rather than running without egress control.
  - Changed `.github/scripts/iron-report.mjs`: Added a new `egress_error` flag (+25, -3 lines). The report now tracks proxy dial failures separately from allowlist rejections. When the proxy's error includes "denied by upstream_deny_cidrs" (a loopback/metadata IP refusal), it sets `egress_error`. The probe's own `/zen` request is excluded from the report so it doesn't trigger false positives. The JSON output now includes an `errors` array alongside the existing `hosts` array.
  - Changed `.github/workflows/diel-cloud.yml`: Two additions (+27, -2 lines). First, the egress analysis step now reads the `errors` array from iron-report and sets `egress_error` as a health flag when any error has `refused > 0`. Second, the cron-state commit step now detects `diel-cloud-update` runs that ended with `DIELCLOUD_UPDATE_ERROR` in their output and records them as `failed` instead of `success` — previously, the skill could exit cleanly having done nothing because it couldn't read upstream, and that counted as a success.
  - Changed `CHANGELOG.md`: Documented all three fixes in a new "Fixed" section (+6 lines).
  - Changed `scripts/health_triage.py`: Added `egress_error` to the `FAILURE_FLAGS` set and the `MED_FLAGS` (medium severity) set (+4, -3 lines), so the health triage system recognizes and triages the new flag.
  - New file `scripts/tests/test_iron_egress.sh`: Comprehensive test suite (+92 lines) covering the probe (200 passes, 403 is an answer, 502-then-200 recovers, steady 502 fails after 3 tries, dead port fails), the report (refused dial flags `egress_error`, probe row excluded, reset listed but not flagged, reject still wins, no log is clean), and the action's export step (audit+down skips, audit+up exports, enforce+down fails, enforce+up exports).
  - Changed `scripts/tests/ci-lanes.txt`: Registered the new test in CI lane 2 (+1 line).
  - Changed `scripts/tests/test_cron_state_commit.sh`: Added 7 test cases for diel-cloud-update error detection (+19, -1 lines) — error status line, bold status line, error named without a status line, migrate error then synced, in sync, no status at all, and other skill quoting the code.
  - Changed `skills/aeon-update/SKILL.md` and `skills/diel-cloud-update/SKILL.md`: Updated both copies of the update skill to document the new error-on-unreadable-upstream behavior and the exit taxonomy requirement that the last line of the message is `Status: DIELCLOUD_UPDATE_<CODE>` (+5, -1 lines each).
  - Changed `skills/shiplog/SKILL.md`: Improved external merge detection (+20, -13 lines) — the security-flex query now uses merge date instead of open date (catches PRs opened earlier and merged in the window), PR totals come from GitHub's `total_count` instead of counting rows (more than 100 PRs no longer hides them), and the flagship headline numbers use `--paginate` for commits and `search/issues` for merged PRs.

**Impact:** Eliminates a class of silent failures where the egress proxy appeared healthy but couldn't actually proxy anything. In audit mode, the behavior is the same as before (run proceeds without the proxy). In enforce mode, the job now stops — this is the correct security posture, since enforce mode exists specifically to block off-list hosts, and running without the proxy defeats that purpose entirely. The `diel-cloud-update` fix closes a gap where a skill that failed to read upstream was recorded as successful, which could mask outages in monitoring. The shiplog improvements fix undercounting when a window has more than 100 PRs.

### CLI Unicode Fix: Surrogate Pair Handling at Truncation Boundary
**Summary:** The CLI's `truncate()` function sliced strings by UTF-16 code unit count. When the cut point fell between the two code units of a surrogate pair (emoji, CJK extension B, etc.), the output contained a lone high surrogate — an invalid character that could display as a replacement character or corrupt terminal state.

**Commits:**
- `9e3b2d9` — Keep workflow names intact at the CLI truncation boundary (#1520)
  - Changed `apps/cli/src/output.ts`: Rewrote `truncate()` to detect when the last character of the prefix is a high surrogate (0xD800–0xDBFF) and the next character in the original string is a low surrogate (0xDC00–0xDFFF) (+14, -1 lines). When this happens, the prefix is shortened by one to drop the orphaned high surrogate. The ellipsis still fits within the budget.
  - New file `apps/cli/src/output.test.ts`: 3 test groups (+24 lines) covering surrogate pairs at both the synthetic and CLI column budgets, complete pairs preserved at the original UTF-16 limit, and edge cases (1-unit limit, wider column, exact-fit strings).

**Impact:** Workflow names containing emoji or other characters outside the Basic Multilingual Plane now truncate cleanly in CLI table output instead of producing garbled characters.

### Config Validator: CRLF Line Ending Support
**Summary:** The config validator split input on `\n` only. A `diel-cloud.yml` file with Windows-style `\r\n` line endings would leave trailing `\r` characters in each line, causing inline schedule expressions (like `{ schedule: "0 9 * * *" }`) to fail validation even when the cron expression is valid.

**Commits:**
- `a8334f3` — fix(validate-config): check inline schedules in CRLF files (#1521)
  - Changed `scripts/validate-config.js`: Changed `split('\n')` to `split(/\r?\n/)` in the `readConfig()` function (+1, -1 lines). One-character fix.
  - Changed `scripts/validate-config.test.js`: Added a test that writes a CRLF config with intentionally bad schedules and verifies the validator catches them (+22, -1 lines). Also moved the `validatorPath` declaration to the top of the file (was duplicated lower down).

**Impact:** The config validator now works correctly on files with Windows line endings, which can appear when contributors edit on Windows or when git's `core.autocrlf` is set to true.

---

## Developer Notes
- **New dependencies:** None
- **Breaking changes:** `EGRESS_MODE=enforce` now fails closed when the proxy cannot reach GitHub. Previously it ran unprotected. Any workflow relying on enforce mode should verify their runner's DNS resolves `api.github.com` to a public IP, not loopback.
- **Architecture shifts:** The egress system now has three components: the proxy itself (iron-proxy), a health probe (iron-probe.sh), and the audit report (iron-report.mjs). The probe runs between proxy startup and the skill, adding one real network request to the critical path.
- **Tech debt:** None introduced. The test coverage for the egress system went from zero to comprehensive (probe, report, action behavior).

## What's Next
- The two stale `improve:` PRs (#105, #106) flagged as DIRTY on Dec 30 are likely to be closed by self-improve's next run (past the 48h threshold now).
- PR #107 (fix:) was flagged by heartbeat at 47h — still needs manual review.
- PR #108 (fetch-tweets silence optimization) is open and awaiting merge.
- The `egress_error` flag is now detectable by the health triage system — if runners continue hitting loopback DNS for `api.github.com`, this will surface as medium-severity issues rather than silent 502s.
