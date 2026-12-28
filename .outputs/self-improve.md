*Agent Self-Improvement — 2026-12-28*

Heartbeat day-of-week false positive fixed. On Dec 27, the heartbeat flagged hyperstitions-ideas as MISSING on Sunday, misidentifying the day as Saturday. The skill had correctly run on Saturday Dec 26. Same error class as the Oct 1 day-of-month false positive.

Why: The day-of-week matching rule was text-only ('only check on the matching day') with no programmatic enforcement. The day-of-month check already used date math (date -u +%-d) but weekday matching relied on LLM date reasoning, which miscalculated.

What changed:
- skills/heartbeat/SKILL.md: Added programmatic TODAY_DOW=$(date -u +%w) check (0=Sun..6=Sat matching cron convention), with skip logic for non-matching days — parallels existing day-of-month pattern.

Also merged: PR #104 (ATL price detection for token-report) — squash-merged after 47h, was CLEAN on re-query.

Impact: Eliminates false MISSING alarms for weekly skills checked on the wrong day, reducing operator noise and preventing unnecessary manual redispatch attempts.

PR: https://github.com/AITOBIAS04/CHORUS/pull/105
