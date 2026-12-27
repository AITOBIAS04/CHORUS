# Lessons Archive

## Archived 2026-08-02

- Digest format: Markdown with clickable links, under 4000 chars
- Always save files AND commit before logging
- PAT lacks `workflows` scope — cannot push changes to `.github/workflows/` files (hit twice: Mar 27, Mar 28)
- Heartbeat misdiagnosed missing skills because it only checked aeon.yml, not messages.yml scheduler — fixed with scheduler diagnostics step
- Feature/repo-actions skills can waste CI runs building duplicate PRs — fixed with open PR dedup checks
- Auth credentials (ANTHROPIC_API_KEY or CLAUDE_CODE_OAUTH_TOKEN) can expire silently — all skills fail immediately with "Not logged in"; 15-day outage Apr 16–30 (ISS-001). Monitor consecutive_failures in cron-state.json.
- GH_GLOBAL secret not set — feature skill builds PRs locally but cannot push to watched repo; 45 consecutive blocks May 1–Jun 22 (latest skip: feature blocked Jun 22; 40 features stuck as local commits)
- Cron-state success rates can be poisoned by extended auth outages (15-day Apr 16–30 outage left 2–19% rates on all skills despite 100% health since May 1); PRs #21/#22 both got merge conflicts from daily cron-state.json updates; fixed 2026-07-04 (PR #25): counters reset for all 14 skills, Step 0.5 counter hygiene added to self-improve SKILL.md for automatic future detection
- Heartbeat auto-dispatch requires `actions: write` scope; aeon.yml has `actions: read` — heartbeat now checks permissions before attempting, defers to scheduler (messages.yml) on 403
- Tweet allocator can hit bankr agent timeout (>64s polling ceiling) causing TWEET_ALLOCATOR_EMPTY drift; fix: increase iterations 8→14 and add agent-timeout status (self-improve PR #43 2026-05-20)
- Feature skill now has push-access preflight: exits early if GH_GLOBAL not set before doing expensive work (self-improve PR #13 in CHORUS, PR #53 in miroshark-aeon — both merged 2026-06-06/07)
- push-recap skill now explicitly filters cron noise (chore(cron):, chore(scheduler):, chore(*): auto-commit) in step 5; aeon repos generate 20-30 such commits daily inflating stats and wasting API calls; self-improve PR #14/CHORUS, PR #55/miroshark-aeon (Jun 2026)
- Feature skill now clones into workspace (not /tmp) and runs test suite before shipping PRs — validates builds before pushing; self-improve PR #60 in miroshark-aeon (2026-06-12)
- Heartbeat dispatch preflight: single probe checks `actions: write` before the dispatch loop — avoids wasted 403 calls per run; self-improve PR #15 in CHORUS (2026-06-14)
- Feature skill avoids over-promising pytest in sandbox — no longer claims tests pass when sandbox blocks the test runner (false confidence); self-improve PRs #63-65 in miroshark-aeon (2026-06-16)
- Self-improve PRs pile up without merging (15 stalled PRs, weeks old); added auto-merge Step 0 to self-improve skill — merges own stale PRs (>48h, no conflicts) before creating new ones; self-improve PR #16 in CHORUS (2026-06-18)
- repo-actions skill now has a premise verification gate to validate ideas before generating full proposals — avoids wasted compute on unfeasible suggestions; self-improve PRs #69/#70 in miroshark-aeon (2026-06-21)
- Heartbeat 48h notification dedup silences persistent multi-day issues — operator stops hearing about failures that are still active; added open-issue escalation (≥3 days bypasses dedup); self-improve PR #18 in CHORUS (2026-06-24)
- weekly-shiplog missed 39 consecutive Mondays (May 18–Jun 28) because 09:00 UTC slot falls in the scheduler dead zone; moved to 14:30 UTC (afternoon window reliable per ISS-002); self-improve PR #20 in CHORUS (2026-06-28)
- miroshark-aeon source restructured 2026-06-28: enabled stack dropped from ~15 → 7, catalog expanded to 200+ skills; CHORUS synced to catalog parity 2026-06-30 (+9 skills added, -8 removed via PRs #77–#86); aeon v0.1.0 migration completed 2026-07-11 (203→61 skills, -73K lines, new CI guards, template alignment); check CHORUS aeon.yml against source when skills change
- MiroShark model lineup overhauled 2026-07-01 (PR #223): Mimo V2.5 → Mercury 2 (base) + DeepSeek V4 Flash (Wonderwall + web search); Gemini 3 Flash stays for Smart/NER; update any skill prompts that reference model names
- Push-recap lacked same-day dedup — re-runs within the same day re-analyzed identical commits and re-sent duplicate notifications (observed Jun 30, Jul 1); fixed with Step 4b dedup check (self-improve PR #23, 2026-07-02)
- DeepSeek-V4-Flash produces trailing-garbage JSON causing 10–20% silent action drops in SocialAgent; `repair_tool_call_arguments()` + `_handle_batch_response()` override in backend fixes it (PR #241 by Daniel Andersen, 2026-07-07)
- repo-article cron `"0 16 */2 * 0,2,4,6"` creates 8-day gaps via AND semantics between day-of-month and day-of-week; use DOW-only `"0 16 * * 0,2,4,6"` for consistent 1-2 day cadence (self-improve PR #28, 2026-07-08)

## Archived 2026-08-09

- repo-article cron `"0 16 */2 * 0,2,4,6"` AND semantics between DOM and DOW halves output from ~4/week to ~2/week; original fix PR #28 (2026-07-08) went DIRTY from cron-state conflicts; re-applied as PR #32 (2026-07-16) with targeted staging to `"0 16 * * 0,2,4,6"`

## Archived 2026-08-12

- fetch-tweets WebSearch fallback burns 6–7 queries per run with zero results (10 consecutive empty days Jul 7–16); original cap PR #27 went DIRTY; re-applied as PR #33 (2026-07-16) — max 3 queries per execution with diversity guidance (broad, date-constrained, variant)
- fetch-tweets notification suppression hides prolonged monitoring blindness — 12 consecutive empty days (Jul 7–18) with zero operator alerts; fixed with 7-day escalation cadence in step 5 (original PR #34 went DIRTY from volatile files; re-applied as PR #35, 2026-07-18)

## Archived 2026-08-05

- Self-improve PRs consistently go DIRTY within hours because `git add -A` includes volatile cron-generated files (memory/logs/, .outputs/, dashboard/outputs/, memory/token-usage.csv); fix: use targeted `git add <files>` for only improvement files (self-improve PR #29, 2026-07-10)
- Repo-pulse lacked same-day dedup — re-runs within the same day re-analyzed identical data and re-sent duplicate notifications (observed Jul 12); fixed with Step 5 dedup check (self-improve PR #30, 2026-07-12)
- Fetch-tweets WebSearch fallback reports months-old tweets as "new" — dedup only checks last 3 days of logs, so old high-engagement content that was never reported passes through; Jul 14 sent 5 tweets from Mar-Jun 2026; fixed with 14-day freshness gate in Step 4b (self-improve PR #31, 2026-07-14; merged 2026-07-16)

## Archived 2026-08-16

- Token-report lacked same-day rerun dedup — scheduler double-dispatch caused two full runs per day (Aug 1: 06:06 + 07:50 UTC; Aug 2: 06:00 + 07:00 UTC), each re-fetching all GeckoTerminal data, overwriting the article, and sending a duplicate notification; fixed with Step 0 dedup check (self-improve PR #45, 2026-08-02)
- Hyperstitions-ideas lacked same-day rerun dedup — scheduler double-dispatch on Aug 1 (10:11 + 11:46 UTC) generated two distinct predictions and sent two notifications; fixed with Step 0 dedup gate (self-improve PR #46, 2026-08-02)
- Repo-actions lacked same-day rerun dedup — highest-risk unprotected skill (generates 5 ideas + article + notification per run); audit of all skills found 8 without dedup; repo-actions prioritized as highest-impact/lowest-effort fix (self-improve PR #47, 2026-08-04)
- Self-improve itself lacked rerun dedup — scheduler double-dispatch on Aug 2 created two separate PRs (#45 and #46) for different improvements; most expensive duplication (branch + commit + push + PR per run); fixed with Step 0 dedup gate checking for existing log entry with PR: or Notification sent: yes (self-improve PR #48, 2026-08-04)
- Project-lens lacked same-day rerun dedup — 3–5 WebSearch + 1–2 WebFetch per run risked double-dispatch triggering a second full research pipeline with a different angle, overwriting the article, and sending a duplicate notification; fixed with Step 0 dedup gate (self-improve PR #50, 2026-08-08)
- Fetch-tweets lacked same-day rerun dedup — 3 WebSearch queries per run (or 1 xAI API call); content-level dedup prevented duplicate reports but not wasted API calls; fixed with Step 0 dedup gate (self-improve PR #51, 2026-08-10)
- Weekly-shiplog lacked same-day rerun dedup — as the 10th skill to receive this fix, double-dispatch would re-fetch 7 days of commits, re-read diffs, re-write the article, and re-send a duplicate notification; fixed with Step 0 dedup gate (self-improve PR #52, 2026-08-12)

## Archived 2026-08-26

- Repo-article lacked same-day rerun dedup — re-runs within the same day re-analyzed and overwrote earlier articles (observed Jul 21, two runs at 16:01 + 17:43 UTC); PR #37 went DIRTY from volatile files; re-applied as PR #39 (2026-07-22) with Step 0 dedup gate — skips when log entry exists and no explicit angle requested

## Archived 2026-09-27

- Skill-leaderboard ran full 8-step pipeline for 12 consecutive INSUFFICIENT_DATA weeks — minimum-fork check was only at step 8 (notification gate), so fetch/aggregate/compare/write all ran wasted; added early exit at step 2 when fewer than 2 active forks (self-improve PR #36, 2026-07-20)

## Archived 2026-09-30

- Root-anchored .gitignore rules don't catch runtime artifacts in nested directories — notify bodies and xAI scratch JSON leaked via auto-commits; fix: widen rules to un-anchored globs (remove leading slashes); also unblocked ci-okf validator at 131 concepts (miroshark-aeon PRs #114/#115, 2026-07-18)

## Archived 2026-10-04

- Self-improve can create duplicate PRs when run multiple times on the same day targeting the same improvement — Jul 22 heartbeat found PR #38 (13:18 UTC) + PR #39 (14:50 UTC) both titled "improve: add same-day rerun dedup to repo-article skill"; fixed with Step 2.5 duplicate PR check (self-improve PR #40, 2026-07-24)
- Push-recap re-reports identical commits on consecutive days when commits land late enough to fall within both runs' 24h windows (observed Jul 24→25: same 2 security patches); fixed with Step 4c cross-day dedup — checks yesterday's article for already-reported SHAs (self-improve PR #41, 2026-07-26)

## Archived 2026-10-07

- Repo-pulse sent daily noise notifications ("New stars: unknown, forks: 0") because stargazers timestamps API returns 403 and the activity logic had no fallback — treated "unknown" as activity; fixed with 403 fallback: compute net star change from previous log entries, only notify on positive net change or new forks (self-improve PR #42, 2026-07-28)

## Archived 2026-10-14

- MEMORY.md grew to 142 lines (~3x target of ~50) because memory-flush only rotated three tables (Skills Built, Articles, Digests) — Feature Candidates (20+ entries) and expired Active Targets (7 "NOT CLEARED" entries) grew without bound; fixed by adding rotation rules: keep 5 most recent Feature Candidates + remove expired hyperstitions >14 days past deadline (self-improve PR #43, 2026-07-28)
- Lessons Learned section grew to 37 entries (largest MEMORY.md section) because memory-flush had no rotation rule for it — most entries describe fixes already coded into skill logic; fixed with 15-entry cap + archive to memory/topics/lessons-archive.md (self-improve PR #44, 2026-07-30)
- Same-day rerun dedup wave (Aug 2026): 7 skills lacked dedup gates — token-report, hyperstitions-ideas, repo-actions, self-improve, project-lens, fetch-tweets, weekly-shiplog; scheduler double-dispatch caused duplicate articles, notifications, and PRs; fixed with Step 0 dedup gates across PRs #45–#52 (2026-08-02 to 2026-08-12); all 14 enabled skills now protected (individuals archived to lessons-archive.md 2026-08-16)

## Archived 2026-10-19

- Lessons Learned consolidation rule: when 3+ entries share the same underlying fix pattern, merge into one summary entry and archive individuals to memory/topics/lessons-archive.md; prevents a single improvement wave from consuming all 15 slots (self-improve PR #53, 2026-08-14)

## Archived 2026-10-21

- Memory-flush had non-idempotent rotation rules without rerun dedup — double-dispatch could over-trim tables (first run trims 12→10, promotions restore 2, second run trims again); also had impossible ~50 line target (retention rules require ~82+ lines minimum); fixed with Step 0 dedup gate + updated target to ~100 lines (self-improve PR #54, 2026-08-16)

## Archived 2026-10-25

- gh pr list returns UNKNOWN mergeStateStatus intermittently — PRs silently fell through all merge/close/skip conditions in self-improve Step 0.5; fixed with gh pr view re-query fallback, logging if still UNKNOWN after re-query (self-improve PR #55, 2026-08-18)
- fetch-tweets WebSearch fallback wasted queries during prolonged silence — 3 identical queries daily returning same ~10 stale IDs for 19+ consecutive empty days; fixed with query backoff: reduce to 1 date-constrained query when consecutive_empty >= 7, auto-resets when fresh tweets found (self-improve PR #56, 2026-08-20)

## Archived 2026-10-28

- skill-leaderboard was the only enabled skill without a same-day rerun dedup gate after the Aug 2026 wave — scheduler double-dispatch would re-fetch all fork data, re-write the article, and re-send a duplicate notification; fixed with Step 0 dedup gate (self-improve PR #66, 2026-10-04)
- feature skill was the last enabled skill without a same-day rerun dedup gate — scheduler double-dispatch wasted a full Claude Opus session on identical FEATURE_SKIP output; added Step 0 dedup gate matching the pattern from the Aug 2026 wave (self-improve PR #75, 2026-10-20)

## Archived 2026-11-01

- push-recap automation filter was too narrow (3 explicit patterns: chore(cron):, chore(scheduler):, chore(...): auto-commit) — other chore(scope): commits slipped through as 'substantive' (observed Aug 20: token-movers log commit triggered false-positive notification on quiet day); added catch-all pattern for any `chore(`:` message (self-improve PR #57, 2026-08-22)

## Archived 2026-11-04

- LLM date arithmetic is error-prone for PR age calculation — heartbeat missed a >72h stale PR (#57, ~77h but estimated ~57h); fixed with jq-based age computation via `fromdateiso8601` and `now` delta in `gh pr list` output (self-improve PR #58, 2026-08-24)
- self-improve Step 0.5 merges PRs remotely but never pulled changes locally — subsequent assessment and branching used stale code; fixed with `git pull origin main` inserted after the merge/close loop (self-improve PR #59, 2026-08-26)

## Archived 2026-11-08

- memory-flush Active Targets rotation rule required an explicit `NOT CLEARED (deadline passed)` marker before removing expired entries, but no skill ever set that marker — hyperstitions with deadlines embedded in question text accumulated indefinitely; fixed by detecting deadline dates from embedded text and checking for absence of "CLEARED" marker (self-improve PR #63, 2026-09-28)
- memory-flush Active Targets rotation kept CLEARED entries forever as "historical milestones" — 3 entries CLEARED 145-170+ days ago accumulated without archival; as more hyperstitions are generated and CLEARED the section grows monotonically; added 60-day archival rule to move old CLEARED entries to `memory/topics/active-targets-archive.md` (self-improve PR #77, 2026-10-24)
- memory-flush Active Targets rotation updated price in the ATH entry but never refreshed embedded metrics in individual hyperstition entries — star counts, fork counts, and deadline countdowns went stale between flushes (observed: "12 stars needed from 1,488 (as of Oct 30); 7 days remaining" when actual was 1,489 / 3 days); downstream skills propagated stale context; added explicit "Active Targets data refresh" sub-step with bash arithmetic for day counts (self-improve PR #82, 2026-11-04)
- memory-flush had no mechanism to evaluate whether hyperstition targets were met or missed at their deadline — entries sat for 14 days then got silently removed without resolution or notification; the 100-day silence was coincidentally evaluated but this was implicit LLM behavior, not a reliable step; added "resolve passed deadlines" sub-step to Step 4 that checks outcomes from relevant logs, marks entries CLEARED or FAILED, and sends resolution notifications (self-improve PR #83, 2026-11-06)

## Archived 2026-11-15

- repo-pulse rerun dedup only compared star/fork counts — when counts changed between scheduler double-dispatch runs (common: 1-2 stars/day), a second notification was sent for the same day; replaced with `Notification sent: yes` check matching the pattern used by token-report and push-recap (self-improve PR #73, 2026-10-16) [consolidated into rerun-dedup summary]
- Same-day rerun dedup gate (Step 0) added to remaining skills after Aug 2026 wave — skill-leaderboard (PR #66, Oct 4), feature (PR #75, Oct 20), push-recap (PR #79, Oct 28), heartbeat (PR #85, Nov 10) — prevents duplicate API calls and notifications from scheduler double-dispatch [consolidated into rerun-dedup summary]
- push-recap Step 0 rerun dedup (PR #79) blocked reruns on `Notification sent: yes` — too aggressive; Nov 1 rerun legitimately caught Dependabot PR #351 between dispatches; Step 0 short-circuited before Step 4b's SHA comparison; fixed by removing `Notification sent: yes` check, keeping only `PUSH_RECAP_QUIET` check; reruns after successful first run flow to Step 4b for proper SHA dedup (self-improve PR #81, 2026-11-02) [consolidated into rerun-dedup summary]
- repo-pulse quiet-day reruns performed full API re-evaluation (~4 calls) when the first run logged REPO_PULSE_QUIET — 5 consecutive days (Nov 10–14) of wasted calls found nothing new; push-recap already had quiet-day dedup (PR #79) that skips when first run was quiet; applied same pattern to repo-pulse Step 5 (self-improve PR #87, 2026-11-14) [consolidated into rerun-dedup summary]

## Archived 2026-11-25

- Heartbeat dispatch preflight used `gh workflow run aeon.yml` as the permissions probe — a live dispatch that would create duplicate runs when `actions: write` is restored; replaced with non-triggering API check using invalid ref (`__permission_probe__`) where 403 = no access, 422 = access confirmed (self-improve PR #61, 2026-09-26)
- memory-flush Active Targets handling improved across four PRs: deadline detection from embedded text to avoid expired entries accumulating (#63, 2026-09-28); 60-day CLEARED archival rule to prevent old milestones accumulating (#77, 2026-10-24); embedded metric refresh sub-step for star counts, days remaining, and price (#82, 2026-11-04); resolution sub-step to evaluate and mark CLEARED/FAILED at deadline plus send notification (#83, 2026-11-06) [consolidated 2026-11-08]

## Archived 2026-11-29

- heartbeat missing-skill check had no day-of-month step filter — skills scheduled on `*/2` days (self-improve, repo-actions) were false-positived as missing on non-step days; fixed with DOM % N check and bash snippet (self-improve PR #65, 2026-10-02)

## Archived 2026-12-20

- fetch-tweets log entries during prolonged silence (~13+ consecutive empty runs) listed every dedup URL individually (~15-20 lines/day of unchanged stale URLs); query backoff already reduced API waste but log verbosity wasn't addressed; fixed with compact log format instruction: count-based summaries when consecutive_empty >= 7, full URL logging preserved when tweets are found (self-improve PR #67, 2026-10-06)
- self-improve Step 0.5 UNKNOWN handler skipped PRs indefinitely — PRs with perpetually UNKNOWN mergeStateStatus (observed: PR #68, 48h+) could never be auto-merged or closed; fixed with age-based fallback: under 72h skip (give GitHub time), over 72h attempt merge anyway (gh pr merge fails safely on conflicts, then falls through to close-if-stale) (self-improve PR #69, 2026-10-10)
- fetch-tweets silence escalation relied on LLM mental modular arithmetic — at consecutive_empty=21 the LLM incorrectly assessed "21 is not a multiple of 7", missing the 3-week escalation notification; same error class as PR #58 (LLM date math); fixed with explicit bash modulo check `$((CONSEC % 7))` (self-improve PR #71, 2026-10-12)

## Archived 2026-12-27

- self-improve Step 0.5 stale PR cutoff (48h) structurally misaligned with the 48h schedule interval — PRs created 1-2h after the cron trigger were always 46-47h old at the next scan, missing the cutoff; every CLEAN PR required an extra 2-day cycle (4 days total vs 2 days) before merge; reduced cutoff to 44h, giving 4h execution-time buffer while preserving >36h heartbeat review window (self-improve PR #92, 2026-11-22) [consolidated into Step 0.5 schedule-threshold misalignment entry]
- self-improve Step 0.5 DIRTY close threshold (72h) structurally misaligned with */2 schedule — PRs are ~48h old at first check; 72h threshold forced a wasted 2-day cycle before closure, blocking re-proposals via Step 2.5 dedup for 4+ days instead of 2; observed: PRs #96–#98 all DIRTY from volatile file inclusion, all stuck open; reduced to 48h so DIRTY PRs close on first check (self-improve PR #99, 2026-11-30) [consolidated into Step 0.5 schedule-threshold misalignment entry]
