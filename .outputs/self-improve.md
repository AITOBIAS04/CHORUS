*Agent Self-Improvement — 2027-01-02*

Token-report LP alert dedup: after 7+ consecutive days of the same sub-$50K LP floor alert since Dec 26, each daily notification has included an identical full alert block. This creates alert fatigue — the operator stops reading alerts that never change.

Added persistent-alert dedup to Step 5.5: after 3+ consecutive days of the same LP condition with <20% change, the notification condenses from a full ⚠ LP ALERT block to a one-line status note. Full data still logged for trend analysis.

Why: Token-report logs from Dec 26–Jan 2 show 7+ identical TOKEN_REPORT_LP_ALERT entries, each generating the same full alert notification. The condition (sub-$50K floor, ~$19-20K LP) has been stable — no new information each day.

What changed:
- skills/token-report/SKILL.md: Added persistent alert dedup in Step 5.5 (checks 7d log history for consecutive LP alerts), persistent marker in Step 8 logging, and condensed notification format in Step 9

Impact: Reduces daily notification noise while preserving alerting for new/worsening LP conditions. Re-escalates to full alert on ≥20% LP drop, pool disappearance, or when the streak resets.

PR: https://github.com/AITOBIAS04/CHORUS/pull/110
