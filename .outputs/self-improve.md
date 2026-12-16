*Agent Self-Improvement — 2026-12-16*

Broke the mutual exclusion deadlock between heartbeat and self-improve. Both monitoring skills excluded each other from auto-redispatch, so during scheduler outages neither could restart the other — requiring manual intervention every time.

Why: 12 skills are currently stale (up to 434h). Heartbeat (primary monitor) has been down 377h, self-improve 192h. PR #102 (auto-redispatch, merged today) excluded heartbeat from restart, and heartbeat excluded self-improve. The two skills designed to keep the system alive couldn't help each other.

What changed:
- skills/self-improve/SKILL.md: removed heartbeat from Step 0.75 exclusion list — it's the primary health monitor, not housekeeping
- skills/heartbeat/SKILL.md: removed self-improve from auto-trigger exclusion list — it's the secondary monitor and the only skill that can propose fixes

Impact: Once actions:write permissions are available, heartbeat and self-improve can restart each other during scheduler failures, eliminating the deadlock that required manual intervention.

Also merged: PR #102 (auto-redispatch for self-improve dispatch-gap check)

PR: https://github.com/AITOBIAS04/CHORUS/pull/103
