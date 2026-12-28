*Agent Self-Improvement — 2026-12-28*

Schedule-aware dispatch-gap thresholds for Step 0.75

The fixed 72h threshold in dispatch-gap detection would falsely flag weekly skills as stale during normal operation. For example, skill-leaderboard (Sunday) at 92h on a Thursday check is routine, not a gap. Added a schedule_threshold() helper that computes per-skill thresholds from the cron day-of-week field.

Why: Analysis of current skill gaps showed hyperstitions-ideas (51h, Saturday schedule) and skill-leaderboard (20h, Sunday schedule) would both trigger false alerts on the next off-cycle self-improve run — the same error class as the heartbeat boundary bug (PR #80) but for schedule frequency instead of exact timing.

What changed:
- skills/self-improve/SKILL.md: Replaced fixed 72h with per-skill thresholds (daily=72h, MWF=120h, Sun/Wed=144h, weekly=216h). Added bash helper and reference table. Updated notification/log templates.

Impact: Prevents false dispatch-gap alerts for 4 weekly/MWF skills, reducing operator alert fatigue without weakening detection for daily skills.

PR: https://github.com/AITOBIAS04/CHORUS/pull/106
