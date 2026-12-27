# Push Recap — 2026-12-27

## Overview
3 substantive commits by 2 authors across aeonfun/aeon (0 automation commits filtered). Today's work splits cleanly into two threads: the founder hardened the token-movers skill so trend language matches what the data actually shows, and an external contributor (Napoleon) locked down cron schedule parsing against malformed and multiline input.

**Stats:** 5 files changed, +126/-23 lines across 3 substantive commits

---

## aeonfun/aeon

### Token-Movers: Data-Driven Trend Language
**Summary:** The daily candle parser was printing bare unix timestamps, forcing the LLM to manually convert ~30 of them into dates and pick trend phrases from the endpoints. This rewrite makes the jq call do the heavy lifting — dated rows, 7-day average volume, high/low closes with dates, worst-fall computation, and an `uptrend_ok` boolean — then adds strict rules so the word "uptrend" can only appear when the data backs it.

**Commits:**
- `25c9b8d` — token-movers: dated daily candles, trend words only when the closes back them (#1519)
  - Changed `skills/token-movers/SKILL.md`: Replaced the minimal `jq` daily candle parser (3 fields: unix time, close, volume) with a comprehensive one-shot call that outputs `days` (dated rows), `avg_vol_7d` (mean of last 7 full days excluding today's unfinished candle), and `trend` with `span_7d`/`span_30d` sub-objects containing first/last close, high/low close with dates, `worst_fall` (worst peak-to-trough within the span), and `uptrend_ok` (+12, -5 lines)
  - Updated vol ratio to reference `avg_vol_7d` from the daily read instead of a separate computation
  - Updated 30d-ago price fallback to use `trend.span_30d.first` with its own date
  - Added "Trend rules" enforcement block: `uptrend_ok` must be `true` AND the percentage must be positive before writing "uptrend", "up-only", "steady climb", or similar; when `false` but still up overall, must cite the `worst_fall` numbers; missing data means no trend word at all
  - 30d trend line in the article template now names the high and low closes with dates

**Impact:** Eliminates a class of hallucinated trend language. The LLM was free to call a -15% drawdown period an "uptrend" if the endpoints happened to be positive. Now the data pipeline enforces the constraint: no trend word without `uptrend_ok: true`. This also removes ~30 manual unix-to-date conversions per run, reducing both latency and error surface.

---

### Cron & Config Parsing Hardening
**Summary:** Two related fixes to the schedule parsing pipeline. The cron-due shell script silently dropped everything after a newline in a schedule string, and the config validator was parsing schedules with raw regex instead of using the proper YAML entry parser — causing commas in cron expressions to get cut short and schedule values hidden inside variables to escape validation.

**Commits:**
- `5164be2` — fix(cron-due): reject multiline schedules before splitting fields (#1516)
  - Changed `scripts/cron-due.sh`: Moved the `invalid()` function definition before the multiline check; added explicit rejection of schedules containing `\n` or `\r` before the `read` command splits fields — previously `read` consumed only the first line and silently ignored the rest (+3, -1 lines)
  - Changed `scripts/tests/test_cron_due.sh`: Added 3 test cases for multiline schedules (embedded newline with invalid second line, two valid schedules on separate lines, trailing newline) (+2, -1 lines)

- `61b6066` — fix(validate-config): check complete schedules in skills and chains (#1506)
  - Changed `scripts/validate-config.js`: Generalized `collectSkillEntries()` into `collectEntries(lines, header)` so it works for both `skills:` and `chains:` blocks; updated `collectSchedules()` to use the entry parser instead of raw regex; now handles YAML anchors (`&d`), tags (`!!map`), quoted keys (`"daily.report"`), and uses entry indentation to properly scope nested vs sibling keys; flow-depth tracking now operates on comment-stripped text; added cursor advancement (`r = k - 1`) to prevent re-parsing nested keys as sibling entries (+26, -16 lines)
  - Changed `scripts/validate-config.test.js`: Added 83 lines of regression tests covering empty schedules (block and flow), YAML anchors, four-space indented entries, block cron lists with inline comments, flow maps with quoted variable values containing "schedule:", and multi-line flow maps (+83, -0 lines)

**Impact:** Closes two parsing gaps that could let invalid schedules pass validation silently. A multiline schedule string (from YAML block scalars or malformed input) no longer half-executes, and the config validator now catches bad schedules in chains — not just skills — while correctly ignoring "schedule:" text that appears inside variable values or nested step definitions.

---

## Developer Notes
- **New dependencies:** none
- **Breaking changes:** none — `collectSkillEntries()` still exists as a wrapper around the new `collectEntries(lines, 'skills')`
- **Architecture shifts:** The generalization of `collectSkillEntries` → `collectEntries` means any future top-level YAML block (not just skills/chains) can reuse the same entry parser
- **Tech debt:** The token-movers jq one-liner is now a dense single expression; a future split into a jq filter file might improve readability

## What's Next
- The token-movers trend rules will apply to the next token-report run — worth watching whether the stricter `uptrend_ok` gate changes the language in tomorrow's report
- Napoleon's two PRs (#1506, #1516) suggest ongoing attention to edge cases in the cron/config pipeline — more hardening PRs may follow
- No branches created but not merged visible in today's commits
