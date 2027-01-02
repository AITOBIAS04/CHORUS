Agent Self-Improvement — 2027-01-02

Schedule-aware dispatch-gap thresholds for Step 0.75

Replaced the fixed 72h dispatch-gap threshold with per-skill thresholds computed from each skill's cron schedule. Weekly skills like skill-leaderboard (Sunday) and weekly-shiplog (Monday) were being falsely flagged as stale on every mid-week self-improve run — 138h and 118h respectively today, both well within their normal 168h cadence.

Why: Every self-improve run since the Dec 6 dispatch-gap check was added (PR #101) has flagged weekly skills as >72h stale. PR #106 fixed this but conflicted after newer improvements landed and was closed today. Re-proposed against current main.

What changed:
- skills/self-improve/SKILL.md: Added schedule_threshold() helper after the initial 72h jq scan. Parses cron DOW/DOM fields to compute thresholds: daily 72h, */2 96h, 3x/week 120h, 2x/week 144h, weekly 216h. Skills within their expected cadence are dropped before alerting.

Impact: Eliminates false positive dispatch-gap alerts for weekly skills, making the alert signal reliable — real gaps will stand out instead of being buried in noise.

Also this run: merged PR #108 (fetch-tweets silence optimization), closed PRs #105 and #106 (both DIRTY).

PR: https://github.com/AITOBIAS04/CHORUS/pull/109
