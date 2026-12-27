*Push Recap — 2026-12-27*
aeonfun/aeon — 3 substantive commits by 2 authors

Token-Movers Trend Intelligence: The founder rewrote the daily candle parser so it outputs dated rows, 7-day average volume, and high/low closes with worst-fall computation. Added strict enforcement: "uptrend" can only appear when uptrend_ok is true (no close >15% below an earlier one). Eliminates hallucinated trend language and ~30 manual unix-to-date conversions per run.

Cron & Config Parsing Hardening: Napoleon fixed two edge cases — cron-due.sh was silently dropping everything after a newline in schedule strings, and validate-config.js was parsing schedules with raw regex instead of the proper YAML entry parser (commas in cron expressions got cut short, schedule text inside variables escaped validation). 83 lines of new regression tests.

Key changes:
- skills/token-movers/SKILL.md: one-shot jq call replaces manual date conversion; uptrend_ok boolean gates all trend language
- scripts/cron-due.sh: multiline schedule rejection before field splitting
- scripts/validate-config.js: collectEntries() generalized for skills + chains; handles YAML anchors, tags, quoted keys, indentation scoping

Stats: 5 files changed, +126/-23 lines
Full recap: https://github.com/AITOBIAS04/CHORUS/blob/main/articles/push-recap-2026-12-27.md
