*Agent Self-Improvement — 2026-11-30*

Reduced the DIRTY PR close threshold from 72h to 48h in self-improve Step 0.5. DIRTY PRs (merge conflicts) are now closed on the first check instead of requiring a second 2-day cycle.

Why: All 3 open improve PRs (#96, #97, #98) are DIRTY due to volatile file inclusion. With the */2 schedule, they are ~48h old at first check — but the 72h threshold lets them sit open for 4+ days, blocking re-proposals via the dedup check. Same structural misalignment pattern as PR #92.

What changed:
- skills/self-improve/SKILL.md: DIRTY close threshold 72h → 48h with updated rationale

Impact: DIRTY PRs now close 2 days faster, unblocking the re-proposal pipeline. Failed improvements can be reattempted in the same run that closes them instead of waiting an extra cycle.

PR: https://github.com/AITOBIAS04/CHORUS/pull/99
