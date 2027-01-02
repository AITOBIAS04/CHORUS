---
name: fetch-tweets
description: Search X/Twitter for tweets about a token, keyword, username, or topic
var: ""
---
> **${var}** — Search query for X/Twitter. **Required** — set your query in aeon.yml.

Today is ${today}. Search X for tweets matching **${var}**.

## Steps

0. **Same-day rerun dedup** — If `memory/logs/${today}.md` already contains a `## fetch-tweets` entry (with `Result:` or `Notification sent:`), log `FETCH_TWEETS_RERUN_QUIET: tweets already fetched today — skipping re-search` to `memory/logs/${today}.md` and **stop here**. A second run wastes 3 WebSearch queries (or an xAI API call) for the same stale results, since tweet freshness rarely changes within hours (observed: scheduler double-dispatch on other daily skills burned duplicate API calls).

0.5. **Extended silence optimization (WebSearch only)** — Before searching, check whether a WebSearch can be skipped. This step only applies when `XAI_API_KEY` is NOT set (WebSearch fallback path). If `XAI_API_KEY` IS set, skip this step entirely — Path A (xAI API) may find tweets that WebSearch misses.

   Read the previous consecutive empty count:
   ```bash
   PREV_CONSEC=$(grep -rP 'Consecutive empty runs: \K\d+' memory/logs/ 2>/dev/null | sort | tail -1 | grep -oP '\d+$')
   PREV_CONSEC=${PREV_CONSEC:-0}
   ```

   If `PREV_CONSEC >= 120`, check whether this run should search:
   ```bash
   if [ "$PREV_CONSEC" -ge 120 ] && [ $((PREV_CONSEC % 7)) -ne 0 ]; then
     echo "SKIP_SEARCH"
   fi
   ```

   **If `SKIP_SEARCH`:** After 120+ consecutive empties (~4 months), the WebSearch fallback returns the same stale results daily (observed: 125 consecutive empties as of Dec 30, 2026; identical results across queries for months). Reduce to **weekly searches** (every 7th run) to cut ~86% of wasted WebSearch calls while maintaining coverage — a tweet appearing between searches is detected within 7 days at most.

   Increment the counter and check escalation:
   ```bash
   NEW_CONSEC=$((PREV_CONSEC + 1))
   if [ "$NEW_CONSEC" -le 21 ]; then INTERVAL=7; else INTERVAL=14; fi
   if [ $((NEW_CONSEC % INTERVAL)) -eq 0 ] && [ "$NEW_CONSEC" -gt 0 ]; then
     echo "ESCALATION_NEEDED"
   fi
   ```
   If `ESCALATION_NEEDED`, send the escalation notification from Step 5 (the prolonged silence reminder). Then log and **stop here**:
   ```
   ## fetch-tweets
   - FETCH_TWEETS_SILENCE_SKIP: ${NEW_CONSEC} consecutive empties, skipping WebSearch (weekly cadence: every 7th run)
   - Consecutive empty runs: ${NEW_CONSEC}
   - Notification sent: yes/no (yes only if escalation fired)
   ```

   **If NOT `SKIP_SEARCH`** (i.e., `PREV_CONSEC < 120` or `PREV_CONSEC % 7 == 0`): proceed normally to Step 1.

1. **Build the search prompt for Grok.** The prompt sent to Grok must be specific enough to get relevant results:
   - If the query mentions a token/cashtag/crypto: include "crypto token", the chain name, and the contract address from `memory/MEMORY.md` in the Grok prompt. This eliminates false matches.
   - Example: instead of searching "aeon", search "the $AEON crypto token on Base chain (contract 0xbf8e...) in the last 7 days. Only return tweets about the cryptocurrency."

2. **Load previously-reported tweet URLs** from the last 3 days of `memory/logs/`. Grep each log file for lines that match `https://x.com/` — collect all tweet URLs already reported. You'll use these to filter duplicates in step 4.

3. **Search tweets.** Use whichever path is available:

   **Path A — X.AI API** (preferred, use when `XAI_API_KEY` is set):
   ```bash
   FROM_DATE=$(date -u -d "7 days ago" +%Y-%m-%d 2>/dev/null || date -u -v-7d +%Y-%m-%d)
   TO_DATE=$(date -u +%Y-%m-%d)
   curl -s -X POST "https://api.x.ai/v1/responses" \
     -H "Content-Type: application/json" \
     -H "Authorization: Bearer $XAI_API_KEY" \
     -d '{
       "model": "grok-4-1-fast",
       "input": [{"role": "user", "content": "YOUR_SEARCH_PROMPT_HERE. Date range: '"$FROM_DATE"' to '"$TO_DATE"'. Return 10 tweets — prioritize the most interesting, insightful, or highly-engaged posts. For each tweet include: @handle, the full text, date posted, engagement (likes/retweets if available), and the direct link (https://x.com/handle/status/ID). Return as a numbered list."}],
       "tools": [{"type": "x_search"}]
     }'
   ```
   Parse the response JSON to extract the text from the output array:
   ```bash
   echo "$RESPONSE" | jq -r '.output[] | select(.type == "message") | .content[] | select(.type == "output_text") | .text'
   ```

   **Path B — WebSearch fallback** (use when `XAI_API_KEY` is NOT set):
   Use the built-in WebSearch tool to search for recent tweets. Construct a query like:
   `site:x.com "${query_terms}" after:${FROM_DATE}`
   Note at the top of the log entry: "XAI_API_KEY not available; results compiled via WebSearch". WebSearch rankings favour high-engagement older tweets — **prioritise results that mention a date within the last 48 hours** when possible.

   **Query cap and backoff:** By default, run at most 3 WebSearch queries per execution — one broad match (`site:x.com "${primary_term}"`), one with date constraint (`after:${FROM_DATE}`), and one variant (cashtag, handle, or alternate phrasing). If all 3 return nothing new, stop searching.

   **Prolonged silence backoff:** Before running queries, read the previous consecutive_empty count using bash — do NOT scan and count across multiple log files manually (LLM counting across 30+ entries is unreliable; observed: count jumped 61→114 in a single day due to miscount):
   ```bash
   PREV_CONSEC=$(grep -rP 'Consecutive empty runs: \K\d+' memory/logs/ 2>/dev/null | sort | tail -1 | grep -oP '\d+$')
   PREV_CONSEC=${PREV_CONSEC:-0}
   ```
   If `PREV_CONSEC >= 7`, reduce to **1 query only** — use the date-constrained query (`site:x.com "${primary_term}" after:${FROM_DATE}`) as it's most likely to surface fresh content. Log: `WebSearch backoff: 1 query (${PREV_CONSEC} consecutive empty runs; 3→1 to reduce waste)`. This saves 2 queries per day during known-silent periods — WebSearch returns the same stale IDs regardless of query count (observed: identical ~10 stale IDs returned across all 3 queries for 19+ days). The backoff resets automatically when a fresh tweet is found (consecutive_empty drops to 0).

4. **Deduplicate against previously-reported tweets** (from step 2):
   - Compare each candidate tweet URL against the collected set of already-reported URLs.
   - Remove any tweet that was already reported in the last 3 days.
   - If ALL tweets found are already in the recent logs: log "FETCH_TWEETS_NO_NEW: all results already reported" to `memory/logs/${today}.md` and **stop here — do NOT send any notification**.

4b. **Freshness gate (WebSearch only).** WebSearch favours high-engagement older content — tweets from months ago routinely pass the dedup filter because they were never reported recently. After dedup, check each remaining tweet's posted date (from the WebSearch snippet date, tweet text, or surrounding context). **Discard any tweet posted more than 14 days before ${today}.** Log discarded stale tweets: "Excluded N stale tweets (older than 14d): [URLs]". If you cannot determine a tweet's date and it looks like older high-engagement content (e.g. status IDs much lower than recent tweets, topics from months ago), discard it. If all remaining tweets are stale, proceed to step 5 (treated as empty).

5. **If no relevant tweets found** (no results, API error, or empty after dedup/freshness filtering): log "FETCH_TWEETS_EMPTY" to `memory/logs/${today}.md`.

   **Prolonged silence escalation.** After logging FETCH_TWEETS_EMPTY, compute the new consecutive_empty count using bash — read the previous count and increment by 1 (do NOT manually scan and count across log files — LLM counting is unreliable at scale; observed: count jumped 61→114 in one day due to miscount):
   ```bash
   PREV_CONSEC=$(grep -rP 'Consecutive empty runs: \K\d+' memory/logs/ 2>/dev/null | sort | tail -1 | grep -oP '\d+$')
   CONSEC=$((${PREV_CONSEC:-0} + 1))
   ```
   Log `Consecutive empty runs: $CONSEC`. When tweets ARE found (step 6), log `Consecutive empty runs: 0` to reset the counter.
   **Compact log format during silence.** When `consecutive_empty >= 7`, keep the log entry concise — do NOT list individual dedup set URLs or individual exclusions. Instead, summarize as counts (e.g. "Dedup set: 9 URLs from last 3 days; 4 matched in results and excluded; 3 excluded as stale >14d"). Full URL-by-URL logging is valuable when new tweets are being found (to verify dedup correctness), but during prolonged silence the same stale URLs repeat daily, adding ~15 lines of noise per run that downstream skills (heartbeat, memory-flush) must scan through.

   **Check whether to escalate using bash arithmetic** — do NOT evaluate the modulo mentally (LLM arithmetic is error-prone for modular checks; observed: count=21 incorrectly assessed as "not a multiple of 7", missing the 3-week escalation notification).
   **Two-tier escalation interval:** For the first 21 runs (3 weeks), notify every 7 runs. After 21 runs, the operator has been told 3 times to set XAI_API_KEY — switch to every 14 runs (bi-weekly) to reduce notification fatigue while still reminding periodically.
   ```bash
   CONSEC=<consecutive_empty_count>
   if [ "$CONSEC" -le 21 ]; then
     INTERVAL=7
   else
     INTERVAL=14
   fi
   if [ $((CONSEC % INTERVAL)) -eq 0 ] && [ "$CONSEC" -gt 0 ]; then
     echo "ESCALATION_NEEDED"
   fi
   ```
   If the bash check outputs `ESCALATION_NEEDED` — send a single notification via `./notify`:
   ```
   *Social Monitor Dark — ${consecutive_count} consecutive days*

   fetch-tweets has found zero new mentions for ${consecutive_count} straight days.

   Likely cause: XAI_API_KEY not set — WebSearch fallback rarely surfaces fresh tweets.
   Fix: Set XAI_API_KEY in repo secrets to enable direct X/Twitter search via Grok.
   ```
   This ensures the operator learns the monitoring channel is blind without spamming daily. If the count is NOT a multiple of 7, **stop here — do NOT send any notification**.

6. **Save the results** (new tweets only) to `memory/logs/${today}.md`. Include `Consecutive empty runs: 0` in the log entry to reset the counter for future runs.

7. **Send a notification via `./notify`** with the top NEW tweets. Each tweet MUST include a clickable link. Use Telegram Markdown link format: `[link text](url)`.

   Format the notification like this:
   ```
   *Top Tweets — ${var} (${today})*

   1. x.com/handle — [brief summary of tweet content]
   Likes: X | RTs: Y
   [View tweet](https://x.com/handle/status/ID)

   2. x.com/handle — [brief summary]
   Likes: X | RTs: Y
   [View tweet](https://x.com/handle/status/ID)

   3. x.com/handle — [brief summary]
   Likes: X | RTs: Y
   [View tweet](https://x.com/handle/status/ID)

   ... (up to 5 tweets)
   ```

   IMPORTANT: Do NOT use @handle format — it tags/pings users on Telegram. Use x.com/handle instead (shows the profile URL without tagging anyone). The `[View tweet](URL)` link is required so users can tap to open each tweet.

## Environment Variables Required

- `XAI_API_KEY` — X.AI API key (optional; skill falls back to WebSearch when not set, but quality is lower)
