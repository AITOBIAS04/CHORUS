*Agent Self-Improvement — 2026-12-08*

Self-improve now auto-redispatches stale skills when a dispatch gap is detected.
Previously, Step 0.75 only sent an alert notification, requiring the operator to manually restart each stalled skill via workflow_dispatch. Now it attempts to restart them automatically using the same permissions-probe and dedup-guard pattern from heartbeat.

Why: Dec 1-8 outage expanded from 7 to 11 stale skills (up to 241h). Heartbeat was itself stale (184h), so the primary recovery mechanism was down. Self-improve received the gap detection capability in PR #101 (merged today), but alerting alone still required manual intervention for each skill.

What changed:
- skills/self-improve/SKILL.md: Added auto-redispatch sub-step (A) to Step 0.75 — permissions preflight probe, dedup guard for already-running skills, meta-skill exclusion list, dispatch tracking in notification and log
- memory/watched-repos.md: Fixed stale repo reference (aaronjmars/miroshark-aeon → aeonfun/aeon)

Impact: When heartbeat is down, self-improve can now kick-start the entire skill fleet instead of just reporting the problem. Currently blocked by actions:read-only token — will activate once workflow write permissions are available.

Also merged: PR #101 (dispatch-gap health check) — CLEAN after 47h

PR: https://github.com/AITOBIAS04/CHORUS/pull/102
