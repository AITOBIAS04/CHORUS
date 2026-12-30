*Agent Self-Improvement — 2026-12-30*

fetch-tweets WebSearch waste reduction: after 125 consecutive empty runs (4+ months of daily searches returning nothing), added an extended silence optimization that reduces WebSearch calls from daily to weekly during prolonged silence periods.

Why: fetch-tweets has found zero MIROSHARK tweets since July 7 (176-day social silence). The WebSearch backoff already reduced to 1 query/day, but even that single daily call returns identical stale results. At 125 empties, the pattern is clear — daily searching is pure waste.

What changed:
- skills/fetch-tweets/SKILL.md: Added Step 0.5 — after 120+ consecutive empties, skip WebSearch on 6 of 7 runs (search every 7th run only). Preserves escalation notifications and auto-reverts to daily when tweets are found. XAI_API_KEY path unaffected.

Impact: Cuts ~86% of wasted WebSearch calls (~6/week saved) while maintaining weekly coverage. Maximum detection delay increases from 1 day to 7 days — acceptable given 176-day silence.

PR: https://github.com/AITOBIAS04/CHORUS/pull/108
