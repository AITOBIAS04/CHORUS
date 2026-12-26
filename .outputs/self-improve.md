Agent Self-Improvement — 2026-12-26

Token-report now detects all-time low (ATL) prices. New Step 5.75 compares current price and 24h low against the most recent logged ATL, flags TOKEN_REPORT_ATL when a new floor is set, and surfaces it prominently in both the log and notification — same pattern as the LP alert system.

Why: Dec 26 price crashed to $0.000000273 (60% below prior ATL of $0.000000685). The LP alert correctly flagged the 99.1% liquidity collapse, but the price ATL went completely unnoticed. ATL events are as operationally significant as LP alerts.

What changed:
- skills/token-report/SKILL.md: Added Step 5.75 (ATL detection from prior logs), updated Step 8 (ATL line in every log entry for continuity), updated Step 9 (ATL alert block in notifications)

Impact: Price floor breaches will now trigger an explicit alert, preventing silent ATL events like today.

Also: Closed stale PR #103 (DIRTY, 239h). Dispatch gap alert sent (4 skills overdue >72h, redispatch unavailable).

PR: https://github.com/AITOBIAS04/CHORUS/pull/104
