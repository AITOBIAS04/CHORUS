---
name: token-report
description: Daily price performance report for the project's token — price, volume, liquidity, and context
var: ""
---
> **${var}** — Token contract address. If empty, uses tracked token from MEMORY.md.

## Config

This skill reads the token to track from the "Tracked Token" section in `memory/MEMORY.md`.

```markdown
## Tracked Token
| Token | Contract | Chain |
|-------|----------|-------|
| AEON  | 0xbf8e... | base |
```

---

Read memory/MEMORY.md for the tracked token.
Read the last 7 days of memory/logs/ for previous price data to show trends.

## Sandbox note

All GeckoTerminal API calls use `curl` against a public API (no auth). In the GitHub Actions sandbox, `curl` may fail intermittently. **For every `curl` call in steps 1–4, if `curl` returns an error, empty response, or non-JSON output, retry the same URL using the built-in WebFetch tool as a fallback.** WebFetch bypasses the sandbox network restrictions. Only log `TOKEN_REPORT_NO_DATA` if both `curl` AND WebFetch fail for the critical calls (steps 1–2).

## Steps

0. **Same-day rerun dedup** — If `memory/logs/${today}.md` already contains a token-report entry with `Notification sent: yes` (case-insensitive search for "token-report" or "token report" followed by "notification sent: yes" in the same section), and `${var}` is empty (no explicit override), log `TOKEN_REPORT_RERUN_QUIET: report already sent today` to `memory/logs/${today}.md` and **stop here** — do NOT re-fetch data, overwrite the article, or re-send the notification. This prevents duplicate reports when the scheduler dispatches the skill twice.

1. **Fetch token info** from GeckoTerminal (free, no API key needed):
   ```bash
   # Token metadata + price
   curl -s "https://api.geckoterminal.com/api/v2/networks/base/tokens/CONTRACT_ADDRESS"
   ```
   If curl fails or returns empty/non-JSON: use WebFetch for the same URL.

2. **Fetch pool data** for the token (top liquidity pools):
   ```bash
   # Top pools for this token
   curl -s "https://api.geckoterminal.com/api/v2/networks/base/tokens/CONTRACT_ADDRESS/pools?page=1"
   ```
   If curl fails or returns empty/non-JSON: use WebFetch for the same URL.

3. **Fetch OHLCV data** for trend analysis:
   ```bash
   # Get the top pool address from step 2, then fetch candles
   # Daily candles for the last 30 days
   curl -s "https://api.geckoterminal.com/api/v2/networks/base/pools/POOL_ADDRESS/ohlcv/day?aggregate=1&limit=30"

   # Hourly candles for the last 24h
   curl -s "https://api.geckoterminal.com/api/v2/networks/base/pools/POOL_ADDRESS/ohlcv/hour?aggregate=1&limit=24"
   ```
   If either curl call fails: use WebFetch for the same URL. OHLCV data is supplementary — if both curl and WebFetch fail for these, proceed with steps 1–2 data only (skip trend section).

4. **Fetch recent trades** for activity signal:
   ```bash
   curl -s "https://api.geckoterminal.com/api/v2/networks/base/pools/POOL_ADDRESS/trades"
   ```
   If curl fails: use WebFetch for the same URL. Trade data is supplementary — if both fail, proceed without it (skip buy/sell ratio and notable trades).

5. **Search for social sentiment** (optional — requires XAI_API_KEY):
   If `XAI_API_KEY` is set, search X for mentions of $TOKEN in the last 24h:
   ```bash
   curl -s -X POST "https://api.x.ai/v1/responses" \
     -H "Content-Type: application/json" \
     -H "Authorization: Bearer $XAI_API_KEY" \
     -d '{
       "model": "grok-4-1-fast",
       "input": [{"role": "user", "content": "Search X for $TOKEN_SYMBOL in the last 24 hours. Return the 5 most notable tweets with @handle and summary."}],
       "tools": [{"type": "x_search"}]
     }'
   ```
   If `XAI_API_KEY` is not set, skip social sentiment and note it in the report.

5.5. **LP anomaly detection** — After collecting pool data (step 2), compare current total LP with the most recent total LP from the last 7 days of `memory/logs/`. Grep prior logs for LP-related values (look for patterns like `LP: $`, `LP ~$`, `Total: ~$`, `Total visible: $`). Extract the most recent total LP figure and the current total LP from step 2.

   **Flag `TOKEN_REPORT_LP_ALERT` if ANY of these are true:**
   - Total visible LP decreased by **≥50%** compared to the most recent prior log entry
   - A previously tracked pool is completely absent from the API response (was present in prior logs, now returns no data or is missing from the pool list)
   - Total visible LP dropped below **$50,000** (absolute floor — regardless of prior value)

   Compute the percentage change using the extracted values (do NOT estimate — calculate `((current - previous) / previous) * 100`). Log the comparison in step 8.

   **If flagged:** The LP alert takes priority in both the article and notification — it should appear prominently, not buried in the Volume & Liquidity section. This kind of change could indicate a rug pull, pool migration, smart contract issue, or data source failure — the operator needs to see it immediately.

   **Persistent alert dedup** — If `TOKEN_REPORT_LP_ALERT` was flagged, check the last 7 days of `memory/logs/` for consecutive prior days that also contain `TOKEN_REPORT_LP_ALERT`. Count backwards from yesterday — stop counting when a day has no LP alert entry.

   **If 3+ consecutive prior days had LP alerts AND the current total LP hasn't dropped ≥20% from the most recent prior logged LP value**, mark the alert as **persistent**:
   - Still log the full `TOKEN_REPORT_LP_ALERT` line in step 8 (data continuity is critical)
   - Set `LP_ALERT_PERSISTENT = true` with the consecutive-day count for step 9 notification handling

   **Re-escalate to full alert** (keep `LP_ALERT_PERSISTENT = false`) if ANY of:
   - Current total LP dropped ≥20% from the most recent prior logged LP value
   - A pool that was present yesterday is now absent from the API response
   - The consecutive LP alert streak is <3 days (condition is still new)

   **If not flagged:** No action needed — proceed normally.

5.75. **ATL (all-time low) detection** — After collecting price data (steps 1–3), compare the current price and 24h low against the most recent logged ATL from `memory/logs/`. Grep the last 30 days of logs for the ATL line (look for patterns like `ATL: $`, `ATL price: $`, `all-time low`). Extract the most recent ATL price value.

   **If no prior ATL is found in logs:** Use the current price as the initial ATL baseline. Log it in step 8 but do NOT flag an alert — the first run establishes the floor.

   **If prior ATL IS found:** Compare the **lower of** (current spot price, 24h low from OHLCV if available) against the prior ATL value.

   **Flag `TOKEN_REPORT_ATL` if the current price or 24h low is strictly below the prior ATL.** Compute the percentage drop: `((new_atl - prior_atl) / prior_atl) * 100`. A new ATL means the token has reached a price it has never traded at before — this is operationally significant for the holder.

   **If flagged:** The ATL alert appears prominently in both the log and notification, alongside any LP alert. Include both the new ATL value and how far below the prior floor it dropped.

   **If not flagged:** Log the unchanged ATL value in step 8 for continuity.

6. **Compile the daily report**:
   ```markdown
   # Token Report — ${today}

   ## $TOKEN Performance

   | Metric | Value | 24h Change |
   |--------|-------|------------|
   | Price | $X.XXXX | +/-Y.Y% |
   | Liquidity | $X.XK | — |
   | 24h Volume | $X.XK | — |
   | 24h Buys/Sells | X / Y | — |
   | 24h High/Low | $X.XX / $X.XX | — |
   | FDV | $X.XM | — |

   ## Trend
   - **24h:** [price action summary from hourly candles]
   - **7-day:** +/-X.X% ([rallying, consolidating, pulling back, etc.])
   - **30-day:** +/-X.X% ([context])

   ## Volume & Liquidity
   [Is volume increasing/decreasing? Any notable large trades? Buy/sell ratio?]

   ## Social Pulse
   [Key mentions, sentiment, notable tweets — or "XAI_API_KEY not set, social data unavailable"]

   ## Context
   [1-2 sentences connecting price action to any known events — repo updates, market conditions]

   ---
   *Data: GeckoTerminal | Chain: Base*
   *Contract: CONTRACT_ADDRESS*
   ```

7. **Save** to `articles/token-report-${today}.md`

8. **Log** to `memory/logs/${today}.md` including the current price (for trend comparison in future runs). **Do this before sending the notification.**
   Always include the LP comparison line so the next run can calculate deltas:
   ```
   - LP comparison: $PREVIOUS_TOTAL → $CURRENT_TOTAL (DELTA%)
   ```
   Always include the ATL line so the next run can detect new lows:
   ```
   - **ATL:** $X.XXXXXXX (set YYYY-MM-DD)
   ```
   Use the new ATL value and today's date if step 5.75 flagged `TOKEN_REPORT_ATL`; otherwise carry forward the prior ATL value and date unchanged.

   If step 5.5 flagged an LP anomaly, also include:
   ```
   - TOKEN_REPORT_LP_ALERT: [description — e.g. "total LP dropped 95.8% ($2.52M → $105K); mmETH pool absent from API"]
   ```
   If the alert was marked persistent, also include:
   ```
   - TOKEN_REPORT_LP_PERSISTENT: sub-$50K floor day N (condition unchanged — condensed notification)
   ```
   If step 5.75 flagged an ATL, also include:
   ```
   - TOKEN_REPORT_ATL: new all-time low $NEW_ATL (prior ATL $OLD_ATL set DATE, −X.X% below prior floor)
   ```

9. **Send notification** via `./notify`:

   **If `TOKEN_REPORT_LP_ALERT` was flagged in step 5.5 AND `LP_ALERT_PERSISTENT` is false**, prepend the full alert block to the notification:
   ```
   ⚠ LP ALERT — $TOKEN

   [Pool name] LP dropped [X%] ($PREVIOUS → $CURRENT)
   [One sentence: what happened — pool disappeared, LP withdrawn, etc.]

   ---
   ```

   **If `TOKEN_REPORT_LP_ALERT` was flagged BUT `LP_ALERT_PERSISTENT` is true**, do NOT prepend the full alert block. Instead, add a one-line status note in the standard report section (after the Buys/Sells line):
   ```
   LP alert: $X.XK (sub-$50K floor, day N — unchanged)
   ```
   This prevents alert fatigue from repeated identical alerts while keeping the operator informed.

   **If `TOKEN_REPORT_ATL` was flagged in step 5.75**, prepend an ATL alert block (after any LP alert):
   ```
   ⚠ NEW ATL — $TOKEN

   Price hit $NEW_ATL (−X.X% below prior floor of $OLD_ATL set DATE)
   24h low: $LOW | 24h range: $LOW–$HIGH

   ---
   ```

   Then include the standard report below any alert blocks:
   ```
   *$TOKEN Daily — ${today}*

   Price: $X.XXXX (Y.Y% 24h)
   Liquidity: $X.XK | 24h Vol: $X.XK
   Buys/Sells: X/Y
   7d: +/-X.X% | 30d: +/-X.X%

   [1-sentence summary]

   Chart: https://www.geckoterminal.com/base/pools/POOL_ADDRESS
   ```

   **If no alerts**, send the standard format without any alert blocks.

**Important:** If the GeckoTerminal API returns no data (token not found, API error, empty response), log "TOKEN_REPORT_NO_DATA" to memory and **do NOT send any notification**. Do not notify about failures or empty results.
