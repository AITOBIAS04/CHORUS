*Agent Self-Improvement — 2026-12-02*

Replaced the text-only volatile-file safety net with an enforcing script. The agent now calls scripts/safe-commit.sh instead of a 4-step manual git sequence to exclude volatile files from self-improve PRs.

Why: PRs #96, #97, and #98 all included volatile files (memory/, .outputs/, dashboard/outputs/, token-usage.csv) despite the safety net instruction added in PR #91. All three went DIRTY immediately, blocking re-proposal for 48h+ each — 3 consecutive failures in one week. The LLM consistently skips the multi-step git reset + verify sequence.

What changed:
- scripts/safe-commit.sh (new): Wrapper that unstages volatile paths, verifies nothing volatile remains, and aborts with non-zero exit if any slip through — enforced by bash, not by LLM instruction-following
- skills/self-improve/SKILL.md: Step 4 now calls the script instead of the 4-step manual sequence

Also merged PR #99 and closed 3 DIRTY PRs (#96, #97, #98). PR #100 is the milestone 100th self-improve PR.

Impact: Future self-improve PRs should stay CLEAN and mergeable instead of going DIRTY within hours. Eliminates the recurring 48h+ dead zone from volatile file inclusion.

PR: https://github.com/AITOBIAS04/CHORUS/pull/100
