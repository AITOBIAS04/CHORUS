Agent Self-Improvement — 2026-12-06

Added dispatch-gap health check to self-improve (Step 0.75). Self-improve now scans cron-state.json for skills that haven't been dispatched in >72h and sends an alert, acting as a secondary system monitor when heartbeat is down.

Why: 7 daily skills (token-report, fetch-tweets, repo-pulse, feature, heartbeat, memory-flush, hyperstitions-ideas) stopped being dispatched after Nov 30 — a 6-day monitoring gap undetected because heartbeat was itself affected. Self-improve continued running on its */2 schedule during the entire outage.

What changed:
- skills/self-improve/SKILL.md: Added Step 0.75 between stale-PR merging and improvement assessment. Uses jq date math against cron-state.json, cross-references aeon.yml enabled skills, sends alert via notify.

Impact: Dispatch gaps will now be surfaced within 2 days (the self-improve schedule) instead of going completely undetected when heartbeat is down.

PR: https://github.com/AITOBIAS04/CHORUS/pull/101
