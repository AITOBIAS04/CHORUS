# Push Recap — 2026-12-24

## Overview
5 substantive commits by 2 authors (0 automation commits filtered). Christmas Eve brought a focused hardening pass on aeonfun/aeon's orchestration layer — the chain runner, scheduler dispatcher, reactive condition evaluator, and config validator all received bug fixes that close silent-misfire and misordering gaps. A separate fix prevents secretcurl from burning its Bash timeout budget on retried xAI search calls.

**Stats:** 16 files changed, +496/-109 lines across 5 substantive commits

---

## aeonfun/aeon

### Chain Runner YAML Overhaul
**Summary:** The chain-runner workflow was parsing step definitions with regex and awk line-scanning, which silently dropped `when:`, `consume:`, and `var:` fields written on their own lines or in block-list form. The runner now decodes the selected chain through yq (mikefarah v4) and jq, validates every step's shape before dispatching anything, and normalizes loose-but-clear spellings (a single name for `parallel:`, a number for `var:`, an empty `consume:`) instead of silently ignoring them. The config validator was separately updated to stop counting `consume:` references as dispatch triggers — consuming an output is not a reason to schedule its producer.

**Commits:**
- `e0a7aa6` — fix(chains): read step conditions and inputs from YAML (#1499)
  - Rewrote `.github/workflows/chain-runner.yml`: replaced the awk `CHAIN_BLOCK` extraction + bash regex loop with `yq -o=json` decoding and `jq` normalization (+61/-62 lines). Steps are now validated upfront — an invalid step stops the chain before any dispatch fires. Added a yq version check (must be mikefarah v4). Loose settings (`on_error: stop`, `max_dispatches: lots`) fall back to their stricter defaults with a warning instead of silently misbehaving.
  - Updated `AGENTS.md` and `CLAUDE.md`: removed the stale claim that splitting `consume:` onto its own line "silently drops it" — the runner now handles it correctly (+1/-1 each)
  - Added to `CHANGELOG.md`: documented the YAML-aware chain step parsing and the yq requirement for custom runner images (+5 lines)
  - Expanded `scripts/tests/test_chain_runner.sh`: 8 new test cases covering block-form `parallel:` lists, `when:` guards on separate lines, quoted `var:` with special characters, dispatch budget enforcement, loose settings normalization, invalid step detection, consumed-input context file generation, and wrong-yq detection (+104/-4 lines)

- `bb167e2` — fix(config): distinguish chain inputs from dispatched steps (#1505)
  - Rewrote `collectChainRefs()` in `scripts/validate-config.js`: the old version used simple regex matching that couldn't handle multiline `parallel:` or `consume:` lists, flow-brace forms with `var:` text containing "skill:", or block-form YAML. The new parser tracks list continuation state across lines, uses `walkFlow()` to skip quoted text, and tags each reference with `dispatches: true/false` so consumed inputs don't count as triggers (+48/-15 lines)
  - In `analyzeSkillKeys()`, filtered chain refs to only count `dispatches: true` entries when checking for unscheduled skills — a consumed input that has no schedule/trigger of its own is now correctly flagged (+1/-1 line)
  - Added 4 test cases in `scripts/validate-config.test.js`: consumed input still needs its own trigger, parallel steps dispatch every member while ignoring comments and quoted variable text, next-line lists and single names count as parallel steps, and multiline consumed inputs report their own line number (+75 lines)

**Impact:** Chains with block-form YAML (the natural way to write multi-line steps) now work correctly instead of silently losing their conditions and inputs. The validator catches the same class of issues at lint time. Custom runner images need mikefarah yq v4 installed.

### Scheduler Dispatch Ordering & Reactive Condition Safety
**Summary:** Two complementary fixes to the scheduler's dispatch logic. The dependency ordering was a simple two-bucket sort (no-deps first, has-deps second) that couldn't handle transitive dependencies or renamed skill keys — a final report could be dispatched before the intermediate skill it reads from. The reactive condition evaluator accepted partial matches of unsupported expressions (e.g. a true prefix of a compound `and` condition), potentially dispatching handlers the operator meant to skip.

**Commits:**
- `1fa1f8c` — fix(scheduler): order dispatches across nested dependencies (#1503)
  - Rewrote the dispatch ordering in `.github/workflows/scheduler.yml`: replaced the two-bucket `DEPS_FIRST`/`DEPS_LAST` split with a topological drain loop. Each pass emits skills whose dependencies are all already dispatched (or not due this tick), comparing names as the skill that runs so old config keys and new `depends_on` names still match. Detects cycles and emits a `::warning::` instead of hanging (+34/-10 lines)
  - Added 6 test assertions in `scripts/tests/test_scheduler_tick.sh`: nested dependency ordering (final-report after after-solo), old-key/new-name matching (weekly-aeoncard before card-post), dependency on an unscheduled skill doesn't force a run, cycle detection and warning, and cyclic skills still dispatch exactly once (+25 lines)

- `ce8fc8a` — fix(scheduler): reject partial matches in reactive conditions (#1504)
  - Anchored all three regex patterns in `scripts/reactive_when.sh` with `^...$` so a true prefix of an unsupported expression (like `consecutive_failures >= 3 and last_status = success`) can't match the first comparison and fire the handler. The `success_rate` pattern now also validates that the threshold is between 0 and 1, rejecting raw percentages like `80` (+6/-3 lines)
  - Added 6 boundary tests in `scripts/tests/test_reactive_when.sh`: unsupported conjunction, unknown field prefix, partial status value, percentage-as-fraction rejection, and the 0/1 endpoints (+9 lines)
  - Updated `validateWhen()` in `scripts/validate-config.js` to match the runtime's stricter grammar, added `readFoldedValue()` to read block-form `when:` conditions written below their key (YAML `>-` or bare), and rewrote `collectReactiveRefs()` to use `walkFlow()` for multi-rule lines and folded values (+29/-4 lines)
  - Added 3 test groups in `scripts/validate-config.test.js`: multi-rule lines with quoted and unquoted conditions, folded block-form values below their key, and `success_rate` fraction validation (+42 lines)

**Impact:** Skills with transitive dependencies now dispatch in correct order on the first tick instead of requiring extra cycles. Reactive handlers can no longer fire on a prefix match of an unsupported condition — the evaluator and validator are now in sync on what constitutes a valid expression.

### secretcurl Timeout Budget Fix
**Summary:** The xAI search retry loop in secretcurl didn't track how long each attempt took relative to its `--max-time`. A 150-second search attempt that timed out would be retried up to 3 times, but skills set their Bash timeout for only one such attempt plus margin — the retries would outlive the Bash timeout and get killed mid-flight.

**Commits:**
- `57c5d34` — fix(secretcurl): do not retry an x_search that used up its --max-time (#1511)
  - Modified `scripts/secretcurl.sh`: now parses `-m`/`--max-time` from the argument list and compares elapsed time against 80% of the budget. A timeout that consumed most of its `--max-time` (a real search timeout) is not retried; a quick timeout (failed connect, well under the budget) still retries. 429 and 5xx responses continue to retry as before (+16/-5 lines)
  - Updated the fake curl test fixture in `scripts/tests/fixtures/curl`: added `fake-curl-timeout` support — the first attempt sleeps for the specified duration and exits 28 (+6 lines)
  - Added 2 test cases in `scripts/tests/test_secretcurl_xai_retry.sh`: full `--max-time` timeout is not retried (checked for both `-m` and `--max-time` flags), quick timeout retries normally (+31/-1 lines)
  - Updated `skills/shiplog/SKILL.md`: documented that secretcurl doesn't retry a timeout, so the skill shouldn't resend it either — and that a timeout on one source doesn't affect other sources (+1/-1 lines)
  - Updated `eyebrowlock.json`: content hash for the shiplog skill file (+2/-2 lines)

**Impact:** xAI search calls that genuinely time out no longer burn the entire Bash timeout budget on futile retries. The shiplog skill is updated to match — after one source times out, it moves on to the next source instead of retrying or aborting.

---

## Developer Notes
- **New dependencies:** yq (mikefarah v4) is now required on custom `DIELCLOUD_RUNNER` images for chain execution
- **Breaking changes:** Chain steps that previously appeared to work (but silently lost their `when:`/`consume:`/`var:` fields) will now execute correctly — operators should verify their chain definitions produce the intended behavior
- **Architecture shifts:** Chain runner moved from regex/awk line scanning to structured YAML parsing (yq+jq); scheduler moved from two-bucket to topological dispatch ordering
- **Tech debt:** None introduced; several long-standing silent-failure modes closed

## What's Next
- These fixes close gaps that became visible as chains grew more complex (block-form steps, nested dependencies, multi-rule reactive triggers) — the next likely step is real-world validation as the morning chain runs with the corrected parsing
- The secretcurl timeout fix unblocks shiplog from the 450-second timeout wall that was hitting when xAI search was slow — expect cleaner shiplog runs going forward
- PR #1511 (secretcurl) was merged Dec 24; PRs #1499, #1503, #1504, #1505 were merged Dec 23 — all are on main
