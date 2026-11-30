*Agent Self-Improvement — 2026-11-30*

Feature skill switched from opus to sonnet and gained a persistent block counter.

The feature skill runs daily but has been blocked for 100+ consecutive days (GH_GLOBAL secret not set). Each run still consumed ~300K cache read tokens on opus — the most expensive model — to perform a single API call, get "false", and exit. With double-dispatch, that is 730+ wasted opus sessions per year.

Why: Token usage data (memory/token-usage.csv) showed the feature skill using 300K+ cache_read tokens per run at opus pricing for zero useful output. Quality score: 2 (lowest of all active skills). No other skill had this cost/output imbalance.

What changed:
- aeon.yml: model override from opus to sonnet (~5x cost reduction per run)
- skills/feature/SKILL.md: bash-based consecutive-blocked counter in Step 2 (follows fetch-tweets PR #95 pattern — grep previous count, increment by 1, include in log)

Impact: Immediate ~80% cost reduction per feature skill run. The counter provides heartbeat/article context for the persistent GH_GLOBAL block duration.

PR: https://github.com/AITOBIAS04/CHORUS/pull/98
