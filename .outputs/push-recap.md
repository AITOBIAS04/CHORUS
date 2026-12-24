*Push Recap — 2026-12-24*
aeonfun/aeon — 5 substantive commits by 2 authors

Chain Runner YAML Overhaul: The chain-runner was silently dropping when:, consume:, and var: fields written on their own lines or in block-list form. Rewrote the step parser to use yq+jq instead of regex/awk, with upfront validation — invalid steps now stop the chain before anything dispatches. The config validator no longer counts consumed inputs as dispatch triggers.

Scheduler Hardening: Dispatch ordering was a flat two-bucket sort that misordered nested dependencies. Replaced with a topological drain loop that handles transitive deps, renamed skill keys, and cycle detection. Separately, the reactive condition evaluator was accepting partial matches of unsupported expressions — all three patterns are now fully anchored.

secretcurl Timeout Fix: xAI search retries were outliving the Bash timeout. secretcurl now tracks elapsed time vs --max-time and skips retries that would blow the budget. Quick connect-timeouts still retry.

Key changes:
- chain-runner.yml rewritten: awk/regex → yq+jq, loose settings normalized, invalid steps caught upfront
- scheduler.yml: topological dispatch ordering with cycle detection + renamed-key matching
- reactive_when.sh: anchored regexes reject partial matches and raw percentages
- secretcurl.sh: timeout-budget-aware retry logic prevents 450s wall

Stats: 16 files changed, +496/-109 lines
Full recap: https://github.com/AITOBIAS04/CHORUS/blob/main/articles/push-recap-2026-12-24.md
