*Push Recap — 2026-12-20*
aeonfun/aeon — 3 substantive commits by 3 authors

twitterapi.io Shutdown Response: The API returned HTTP 410 on Dec 19 and every X-reading skill was dead. PR #1497 rewired all five — fetch-tweets, mention-radar, reply-maker, shiplog, write-tweet — to xAI Grok x_search as the sole X data source. The idle pre-check script and its 342-line test suite were deleted. Net result: −871 lines, XAI_API_KEY now mandatory for any X functionality.

Community Ecosystem — Keldrin Pack: New community skill pack from danbuildss adds tokenized stock monitoring on Base chain. Five skills covering asset checks, dividends with SEC filings, NAV staleness, DEX-NAV gaps, and new listings. Free, keyless, read-only.

Security Tooling — Egress Baselines: verify-secret-egress.py gains a reviewed-baseline ratchet. Pack authors record accepted findings in .egress-baseline.json; only new lines break --strict. Keys on SHA-256 of full source line so edits void the waiver but code reordering stays valid.

Key changes:
- 5 X skills migrated from twitterapi.io to Grok x_search (XAI_API_KEY required)
- scripts/fetch_tweets_idle.py + tests deleted (−687 lines)
- .egress-baseline.json support in verify-secret-egress.py (+174 lines, 94 test lines)

Stats: 22 files changed, +483/−993 lines
Full recap: https://github.com/AITOBIAS04/CHORUS/blob/main/articles/push-recap-2026-12-20.md
