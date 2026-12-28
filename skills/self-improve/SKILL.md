---
name: self-improve
description: Improve the agent itself — better skills, prompts, workflows, and config based on recent performance
var: ""
---
> **${var}** — Specific area to improve (e.g. "push-recap notification", "token-report formatting", "add error handling to notify"). If empty, analyzes recent logs to find what needs fixing.

Today is ${today}. Your task is to improve **this agent repo** — the skills, workflows, config, prompts, or dashboard. NOT the watched repos.

## Steps

0. **Same-day rerun dedup** — If `memory/logs/${today}.md` already contains a `## Self-Improve` entry with `PR:` or `Notification sent: yes`, and `${var}` is empty (no explicit improvement requested), log `SELF_IMPROVE_RERUN_QUIET: improvement already proposed today — skipping to avoid competing PRs` to `memory/logs/${today}.md` and **stop here**. A second run picks a different improvement and creates a competing PR, wasting compute and risking merge conflicts (observed Aug 2: PRs #45 and #46 from same-day double-dispatch). The stale PR merge step runs on the next scheduled invocation.

0.5. **Merge stale self-improve PRs** — Before looking for new improvements, land prior improvements that have been waiting:
   ```bash
   CUTOFF=$(date -u -d "44 hours ago" +%Y-%m-%dT%H:%M:%SZ 2>/dev/null || date -u -v-44H +%Y-%m-%dT%H:%M:%SZ)
   gh pr list --state open --json number,title,createdAt,mergeStateStatus,reviewDecision \
     --jq "[.[] | select(.title | startswith(\"improve:\")) | select(.createdAt < \"$CUTOFF\")] | sort_by(.number)"
   ```
   For each qualifying PR (oldest first, cap at 5 per run):
   - **Re-query if `UNKNOWN`:** The list API sometimes returns `mergeStateStatus: UNKNOWN` before GitHub computes it. If a PR shows `UNKNOWN`, re-query it individually to get the actual status:
     ```bash
     gh pr view NUMBER --json mergeStateStatus,mergeable,reviewDecision
     ```
     Use the re-queried values for the merge/close/skip decision below. If still `UNKNOWN` after re-query:
     - If the PR is **older than 72h**, attempt merge anyway — `gh pr merge` will fail safely with an explicit error if there are actual conflicts. Some PRs stay UNKNOWN indefinitely (observed: PR #68 was UNKNOWN for 48h+ and would never have been auto-merged). If the merge attempt fails, fall through to the close-if-stale logic below (the 72h DIRTY check). Compute PR age with jq (do NOT estimate manually — LLM date math is error-prone):
       ```bash
       AGE_H=$(gh pr view NUMBER --json createdAt --jq '((now - (.createdAt | fromdateiso8601)) / 3600 | floor)')
       ```
       Log `SELF_IMPROVE_MERGE_UNKNOWN_FORCE: PR #NUMBER still UNKNOWN after ${AGE_H}h — attempting merge`.
     - If the PR is **under 72h**, log `SELF_IMPROVE_MERGE_UNKNOWN: PR #NUMBER mergeStateStatus still UNKNOWN after re-query — skipping (under 72h, giving GitHub time)` and move to the next PR.
   - **Merge** if `mergeStateStatus` is `CLEAN`, `UNSTABLE`, or `BEHIND` and `reviewDecision` is NOT `CHANGES_REQUESTED`:
     ```bash
     gh pr merge NUMBER --squash --delete-branch
     ```
     `BEHIND` means the branch is behind main but has no conflicts — squash merge succeeds. Without this, a BEHIND PR would match no condition and sit indefinitely.
   - **Close with comment** if `mergeStateStatus` is `DIRTY` (conflicts) and the PR is older than 48 hours. In an autonomous repo, DIRTY PRs never self-resolve — no human resolves merge conflicts — so waiting longer just delays re-proposal. With the */2 schedule, DIRTY PRs are already ~48h old at first check; a 72h threshold wastes an entire cycle (observed: PRs #96–#98 all DIRTY, blocking re-proposals for 4+ days instead of 2). Compute age with jq (do NOT estimate manually):
     ```bash
     AGE_H=$(gh pr view NUMBER --json createdAt --jq '((now - (.createdAt | fromdateiso8601)) / 3600 | floor)')
     ```
     If `AGE_H >= 48`, close it:
     ```bash
     gh pr close NUMBER --comment "Closing: conflicts with main after newer improvements landed (${AGE_H}h old). The fix may be re-proposed in a future self-improve run."
     ```
   - **Skip** if the PR has review comments requesting changes — a human has weighed in, leave it for them.
   - **Catch-all for unhandled states** (`BLOCKED`, `HAS_HOOKS`, or any future GitHub status not listed above): compute age with jq, and if **older than 168h (7 days)**, close with comment:
     ```bash
     AGE_H=$(gh pr view NUMBER --json createdAt --jq '((now - (.createdAt | fromdateiso8601)) / 3600 | floor)')
     ```
     If `AGE_H >= 168`:
     ```bash
     gh pr close NUMBER --comment "Closing: unhandled mergeStateStatus '${STATUS}' after ${AGE_H}h. The fix may be re-proposed in a future self-improve run."
     ```
     If under 168h, log `SELF_IMPROVE_MERGE_UNHANDLED: PR #NUMBER has mergeStateStatus '${STATUS}' (${AGE_H}h old) — skipping (under 7d)` and move to the next PR. This prevents PRs with rare or new GitHub statuses from accumulating indefinitely.

   Log all merge/close actions to `memory/logs/${today}.md`. If any PRs were merged, include them in the final notification.

   **Pull merged changes** — After merging/closing stale PRs, sync the local working tree so subsequent steps assess and branch from current main:
   ```bash
   git pull origin main
   ```
   Without this, Steps 1–5 run against stale code: the assessment may propose improvements that were just merged, and the branch created in Step 4 may immediately conflict with the just-landed PRs.

0.75. **Dispatch-gap health check** — Self-improve acts as a secondary system health monitor. If heartbeat (the primary monitor) is itself affected by a dispatch gap, self-improve is the fallback that surfaces the problem — it runs on a separate schedule (*/2) and has historically remained dispatched during outages that affected other skills.

   Read `memory/cron-state.json` and cross-reference with enabled skills in `aeon.yml`. For each enabled skill with a cron schedule (skip `workflow_dispatch` and `reactive`), compute hours since `last_dispatch` using jq (do NOT compute date math manually — use jq's `now` and `fromdateiso8601`, consistent with Step 0.5 age computation):
   ```bash
   jq -r '
     to_entries[]
     | select(.value.last_dispatch)
     | {skill: .key, hours: (((now - (.value.last_dispatch | fromdateiso8601)) / 3600) | floor)}
     | "\(.skill)\t\(.hours)"
   ' memory/cron-state.json
   ```

   Filter the results to only skills that are `enabled: true` in `aeon.yml` and whose `schedule` is a cron expression (not `workflow_dispatch` or `reactive`). Grep aeon.yml for each skill to confirm it's enabled.

   **Schedule-aware threshold** — A fixed 72h threshold causes false positives for weekly and less-frequent skills. For example, `skill-leaderboard` (Sunday) would be flagged at 92h on a Thursday — that's normal, not stale. Compute a per-skill threshold from the day-of-week field of its cron schedule:

   ```bash
   schedule_threshold() {
     local sched="$1"
     local dow=$(echo "$sched" | awk '{print $5}')
     if [ "$dow" = "*" ]; then echo 72; return; fi
     local days=($(echo "$dow" | tr ',' '\n' | sort -n))
     local max_gap=0 n=${#days[@]}
     for ((i=0; i<n-1; i++)); do
       local gap=$(( (days[i+1] - days[i]) * 24 ))
       [ $gap -gt $max_gap ] && max_gap=$gap
     done
     local wrap=$(( (7 - days[n-1] + days[0]) * 24 ))
     [ $wrap -gt $max_gap ] && max_gap=$wrap
     echo $(( max_gap + 48 ))
   }
   ```

   Reference thresholds for current schedules:
   - `*` (daily / DOM-only stepping): **72h**
   - `1,3,5` (Mon/Wed/Fri): max gap Fri→Mon = 72h → **120h**
   - `0,3` (Sun/Wed): max gap Wed→Sun = 96h → **144h**
   - Single day `0`, `1`, or `6` (weekly): max gap = 168h → **216h**

   For each candidate skill, extract its schedule from aeon.yml, compute `schedule_threshold`, and **only flag the skill if hours > threshold**. This prevents false alerts for weekly skills (observed: `hyperstitions-ideas` at 51h on the Monday after its Saturday run would reach 99h by the next self-improve cycle and trigger a false alert under the old 72h rule).

   **If no gaps found:** Continue silently to Step 1.

   **If gaps found:**

   **A. Auto-redispatch stale skills** — When heartbeat is down, self-improve is the only remaining skill that can restart stalled dispatching. Attempt to redispatch each stale skill (adapted from heartbeat's auto-trigger logic):

   **Permissions preflight — check ONCE before any dispatch attempts:**
   ```bash
   OWNER_REPO=$(gh repo view --json nameWithOwner -q .nameWithOwner)
   PROBE=$(gh api "repos/$OWNER_REPO/actions/workflows/aeon.yml/dispatches" \
     -X POST -f ref=__permission_probe__ 2>&1 || true)
   ```
   - If `PROBE` contains `403` or `Resource not accessible`: **skip ALL dispatch attempts** — note "dispatch unavailable (actions: read only)" in the notification and log. Do NOT attempt individual dispatches.
   - If `PROBE` contains `422` or `Unprocessable Entity`: write access confirmed (invalid ref but permissions sufficient). Proceed to dispatch.

   **Dedup guard — check before dispatching each skill:**
   ```bash
   gh run list --workflow=aeon.yml --json displayTitle,status --jq \
     '.[] | select(.status == "queued" or .status == "in_progress") | .displayTitle'
   ```
   If a skill is already `queued` or `in_progress`, skip it.

   **Skip meta/housekeeping skills:** Do NOT redispatch `self-improve` (already running), `heartbeat`, `memory-flush`, `reflect`, `self-review`, or `cost-report`. These either run themselves or are low-priority housekeeping. Only redispatch content, monitoring, and reporting skills.

   For each eligible stale skill that passes the dedup check:
   ```bash
   gh workflow run aeon.yml -f skill="SKILL_NAME"
   ```

   Track which skills were dispatched, skipped (already running), or failed.

   **B. Send notification** via `./notify`:
   ```
   ⚠ Dispatch Gap — ${today}

   ${N} scheduled skill(s) overdue (exceeding schedule-aware threshold):
   - ${skill}: last dispatched ${date} (${hours}h ago, threshold ${threshold}h)
   - ...

   Heartbeat (primary monitor) is ${heartbeat_status}.
   Auto-redispatch: ${dispatched_count} skills kicked, ${skipped_count} skipped (already running/meta), ${failed_count} failed.
   ${dispatched_list}
   ```

   Log `SELF_IMPROVE_DISPATCH_GAP: ${N} skills overdue (schedule-aware): [list with thresholds]. Redispatched: [dispatched_list]` to `memory/logs/${today}.md`. This alert is independent of the improvement PR flow — continue to Step 1 regardless. The alert fires on every self-improve run where gaps persist (max every 2 days) to ensure the operator is reminded until the dispatch issue is resolved.

1. **Assess what needs improving** (in this priority order):
   a. If `${var}` is set, work on that specific improvement.
   b. Check `memory/logs/` from the last 24 hours — look for:
      - Skills that logged errors or produced empty/low-quality output
      - Notifications that were truncated or failed (Markdown parse errors)
      - Skills that ran but didn't send notifications when they should have
      - Patterns in the logs that suggest a skill needs tweaking
   c. Check `articles/repo-actions-*.md` for ideas that target the agent itself (not the watched project repos).
   d. Read the current skills in `skills/` — look for:
      - Prompts that are vague or produce inconsistent results
      - Missing error handling or edge cases
      - Skills that could be more useful with small tweaks
      - Notification formats that could be clearer or richer
   e. Check `aeon.yml` and `.github/workflows/` for workflow improvements.
   f. If nothing needs improving, log "SELF_IMPROVE_SKIP: agent is healthy" and **do NOT send any notification. Stop here.**

2. **Pick ONE improvement** — the most impactful, smallest-effort fix. Don't try to do everything at once.

2.5. **Duplicate PR check** — Before implementing, verify no open PR already addresses this improvement:
   ```bash
   gh pr list --state open --json number,title,body \
     --jq '[.[] | select(.title | startswith("improve:"))] | .[] | "\(.number)\t\(.title)"'
   ```
   If any open PR targets the same files or describes the same change, log `SELF_IMPROVE_DEDUP: open PR #N already targets this area — skipping` and **stop**. Do NOT create a second PR for the same improvement.

3. **Implement the improvement** directly in this repo. You have full access to:
   - `skills/*/SKILL.md` — skill prompts and instructions
   - `aeon.yml` — skill config, schedules, vars
   - `.github/workflows/` — workflow files
   - `CLAUDE.md` — agent instructions
   - `dashboard/` — dashboard code
   - `memory/` — memory files
   - `notify` script template in workflows

4. **Create a branch, commit, and push**:
   ```bash
   git checkout -b improve/short-description
   git add <files-you-changed>   # ONLY the improvement files — see note below
   ```

   **Safety net — unstage volatile files before committing.** Even with targeted staging, the agent sometimes accidentally includes volatile files. Run this cleanup unconditionally after every `git add`:
   ```bash
   git reset HEAD -- memory/ .outputs/ dashboard/outputs/ .pending-notify/ memory/token-usage.csv 2>/dev/null || true
   ```
   Then verify only improvement files remain staged:
   ```bash
   git diff --cached --name-only
   ```
   If the staged list includes ANY file under `memory/`, `.outputs/`, `dashboard/outputs/`, `.pending-notify/`, or `memory/token-usage.csv`, do NOT proceed — unstage them manually and retry. If no improvement files remain staged after cleanup, the `git add` was entirely volatile files — re-stage only the intended improvement files by name.

   ```bash
   git commit -m "improve: description of what was changed"
   git push -u origin improve/short-description
   ```
   **IMPORTANT — targeted staging only.** Use `git add <file1> <file2> ...` with the specific files you modified for the improvement (skill files, aeon.yml, workflow files, etc.). Do NOT use `git add -A` or `git add .` — these include volatile files that change on every cron run (memory/logs/, .outputs/, dashboard/outputs/, memory/token-usage.csv) and cause immediate merge conflicts, making the PR unmergeable within hours.

5. **Open a PR** on this repo:
   ```bash
   gh pr create \
     --title "improve: short description" \
     --body "## What
   Description of the improvement.

   ## Why
   What triggered this — a log entry, a failed skill, a pattern noticed.

   ## Changes
   - file1: what changed
   - file2: what changed

   ---
   *Self-improved by Aeon*"
   ```

6. **Update memory** — log to `memory/logs/${today}.md` and update `memory/MEMORY.md` Skills Built table.

7. **Send a DETAILED notification** via `./notify`:
   ```
   *Agent Self-Improvement — ${today}*

   [What was improved]
   [2-3 sentences explaining the change in plain language]

   Why: [What triggered this — a specific log entry, error pattern, or quality issue observed over the last week]

   What changed:
   - [file 1]: [what was modified and why]
   - [file 2]: [what was modified and why]

   Impact: [How this makes the agent better — more reliable notifications? Better skill output? Fewer errors?]

   PR: [url]
   ```

   **Important:** If no improvement was needed, do NOT send any notification.
