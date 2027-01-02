---
name: Heartbeat
description: Proactive ambient check — surface anything worth attention
var: ""
---
> **${var}** — Area to focus on. If empty, runs all checks.

If `${var}` is set, focus checks on that specific area.

### Step 0. Same-day rerun dedup

If `${var}` is empty and `memory/logs/${today}.md` already contains a `## Heartbeat` entry (match the heading prefix, not rerun headings), log a brief rerun-quiet summary to `memory/logs/${today}.md` and **stop here**:
```
## Heartbeat (rerun) — ${today}

- HEARTBEAT_RERUN_QUIET: heartbeat already ran today — skipping full re-analysis
- [Copy the System health and HEARTBEAT_OK/notification status lines from the first entry]
```
Heartbeat checks current system state which rarely changes in the minutes between scheduler double-dispatches. The first run already dispatched missing skills and sent notifications; re-running the full check (cron-state read, PR listing, schedule analysis, workflow status queries) only to deduplicate identical findings wastes API calls and tokens. If a skill fails between dispatches, tomorrow's heartbeat catches it.

---

Read memory/MEMORY.md and the last 2 days of memory/logs/ for context.

Check the following:

### 0. System health (cron-state analysis)
Read `memory/cron-state.json`. For each skill, note `consecutive_failures` and `last_error`.
- If **>80% of skills** have `consecutive_failures >= 10` with similar `last_error` signatures (e.g. all contain "Not logged in" or all show 0 tokens): this is a **systemic failure** (auth, infra, or config). Classify it as such — don't list individual skill failures. Report the root cause, when it started (`last_success` dates), and the remediation (e.g. "renew ANTHROPIC_API_KEY in repo secrets").
- If **this heartbeat succeeds after a systemic failure**: you're in **recovery mode**. Note how long the outage lasted, check `memory/issues/` for open issues matching this pattern, and update them. Log a RECOVERY event.
- `consecutive_failures` goes back to 0 at the next success, so an outage that ended before this run leaves no trace there. List the failed runs of the last 24 hours as well:
  ```bash
  gh api "repos/{owner}/{repo}/actions/workflows/aeon.yml/runs?status=failure&per_page=100" --jq '.workflow_runs[] | select((.created_at | fromdateiso8601) > now - 86400) | [.created_at, .display_title] | @tsv'
  ```
  If **three or more different skills** failed in the last 24 hours, report the outage even when everything is healthy now: when it started and ended, how many runs failed, and the cause from the matching `last_error`. If the cause is `usage_limit_reached`, say so plainly: the skills share one Claude allowance with this heartbeat, so during such an outage no heartbeat can run. Never write "no systemic issues" for a day with such an outage.
- If only **individual skills** are failing (1-3 skills, different errors): report them individually with their specific error.
- Check `memory/issues/INDEX.md` — if an open issue matches what you're seeing, update its status rather than filing a duplicate.

### 1. Standard checks
- [ ] Any open PRs stalled? Compute exact PR ages using jq (do NOT estimate hours from timestamps manually — LLM date math is error-prone):
  ```bash
  gh pr list --state open --json number,title,createdAt --jq '.[] | {number, title, age_hours: ((now - (.createdAt | fromdateiso8601)) / 3600 | floor)}'
  ```
  Use the `age_hours` value directly for threshold checks:
  - PRs with titles starting with `improve:` are auto-merged by self-improve (runs every 2 days) — only flag these after **72h** (`age_hours >= 72`), not 24h.
  - All other PRs: flag after **24h** (`age_hours >= 24`).
- [ ] Anything flagged in memory that needs follow-up?
- [ ] Check recent GitHub issues for anything labeled urgent (use `gh issue list`)
- [ ] Scan aeon.yml for enabled scheduled skills — cross-reference with today's log (`memory/logs/${today}.md`) to find any that haven't run when expected.

  **Matching skill names to log entries:**
  Skills log under `## Headers` that may use the kebab-case name or a human-readable variant. To check if a skill ran, do **two case-insensitive searches**: one for the original name (with hyphens) and one with hyphens replaced by spaces. A match on either confirms the skill ran. Examples for all enabled skills:
  - `token-report` → search for "token-report" OR "token report" (matches `## Token Report — $MiroShark`)
  - `push-recap` → search for "push-recap" OR "push recap" (matches `## Push Recap — 2026-...`)
  - `fetch-tweets` → search for "fetch-tweets" OR "fetch tweets" (matches `## fetch-tweets — MIROSHARK`)
  - `feature` → search for "feature" (matches `## Feature Skill — ...`, `## Feature: ...`, `## Feature Build — ...`)
  - `repo-pulse` → search for "repo-pulse" OR "repo pulse" (matches `## Repo Pulse`)
  - `project-lens` → search for "project-lens" OR "project lens" (matches `## Project Lens`)
  - `repo-actions` → search for "repo-actions" OR "repo actions"
  - `repo-article` → search for "repo-article" OR "repo article"
  - `weekly-shiplog` → search for "weekly-shiplog" OR "weekly shiplog" OR "shiplog"
  - `skill-leaderboard` → search for "skill-leaderboard" OR "skill leaderboard" OR "leaderboard"
  - `hyperstitions-ideas` → search for "hyperstitions" (matches `## Hyperstitions Ideas`)
  - `memory-flush` → search for "memory-flush" OR "memory flush" (matches `## Memory Flush — ...`)
  - `self-improve` → search for "self-improve" OR "self improve" OR "agent self-improvement"
  - `heartbeat` → search for "heartbeat" (matches `## Heartbeat — ...`)

  **Timing rules (avoid false positives):**
  - GitHub Actions cron has ±10 min jitter and skills take 5-15 min to complete.
  - Only flag a skill as missing if its scheduled time was **2 or more hours ago** (i.e. `>=2h`, not `>2h` — skill-leaderboard at 17:00 is exactly 2h before heartbeat at 19:00 and was previously invisible at the boundary).
  - Also check `gh run list --workflow=aeon.yml --created=$(date -u +%Y-%m-%d) --json displayTitle,status` — if the skill is currently `in_progress` or `queued`, don't flag it.
  - For day-of-week schedules (e.g. `0 20 * * 0` for Sundays), only check on the matching day.
  - **For day-of-month step schedules** (e.g. `*/2` in the day-of-month field): compute whether today's day matches the step pattern. Use:
    ```bash
    TODAY_DOM=$(date -u +%-d)
    ```
    A cron field `*/N` matches when `TODAY_DOM % N == 0`. For example, `*/2` runs on days 2, 4, 6, … but NOT on days 1, 3, 5, …. If the skill's schedule has a `*/N` day-of-month field and `TODAY_DOM % N != 0`, **skip that skill entirely** — do not flag it as missing. (Observed false positive: Oct 1 heartbeat flagged self-improve and repo-actions as missing, but both use `*/2` and Oct 1 is day 1.)

Before sending any notification, grep the last 48h of logs for the same issue. If the same missing-skill or stalled-PR was already reported, skip it. Batch all findings into a single notification.

### Open issue escalation (overrides dedup)
Even if ALL findings from the standard checks are deduped, check `memory/issues/INDEX.md` for open issues. For each open issue:
1. Calculate how many days it has been open (from `detected_at` to today).
2. If the issue has been open **3+ days**, it is **escalating** — always include a status line in the notification, regardless of the 48h dedup window.

Format for escalating issues:
```
⚠️ ISS-NNN still open (Nd) — [title]
Status: [status] | Affected: [affected_skills]
```

This ensures the operator is reminded about persistent failures that haven't been resolved, even when the specific findings haven't changed. An issue that persists for days is more urgent, not less — silence signals "all clear" when the problem is still active.

If nothing needs attention **and** no open issues qualify for escalation, log "HEARTBEAT_OK" and end your response.

If something needs attention:
1. **Auto-trigger missing skills** — for each skill confirmed missing (not just stalled PRs or issues), dispatch it if not already running:

   **Permissions preflight — check ONCE before any dispatch attempts:**
   The workflow token may only have `actions: read` scope (check aeon.yml `permissions:` block). Probe for write access without triggering a real workflow run — send a dispatch request with an invalid ref:
   ```bash
   OWNER_REPO=$(gh repo view --json nameWithOwner -q .nameWithOwner)
   PROBE=$(gh api "repos/$OWNER_REPO/actions/workflows/aeon.yml/dispatches" \
     -X POST -f ref=__permission_probe__ 2>&1 || true)
   ```
   The invalid ref ensures no workflow run is created. Check the response:
   - If `PROBE` contains `403` or `Resource not accessible`: **skip ALL dispatch attempts** for this run — just list missing skills with a note: "dispatch unavailable (actions: read only; manual re-run or scope upgrade needed)". Do NOT attempt individual dispatches; they will all fail the same way.
   - If `PROBE` contains `422` or `Unprocessable Entity`: write access is confirmed (ref is invalid but permissions are sufficient). Proceed to dispatch.

   **Do NOT** use `gh workflow run aeon.yml -f skill="heartbeat"` as the probe — that creates a real workflow run and wastes compute.

   **If dispatch IS available**, proceed:

   **Dedup guard — check before dispatching:**
   Before firing `gh workflow run` for a skill, check whether a run for that skill is already `queued` or `in_progress`:
   ```bash
   gh run list --workflow=aeon.yml --json displayTitle,status --jq \
     '.[] | select(.status == "queued" or .status == "in_progress") | .displayTitle'
   ```
   If the output contains the skill name (case-insensitive), **skip the dispatch** — the skill is already pending. Only dispatch skills that have no active or queued run:
   ```bash
   gh workflow run aeon.yml -f skill="SKILL_NAME"
   ```
   Skip auto-trigger for: `heartbeat` itself, `memory-flush`, `self-improve`, `reflect`, `self-review` (meta/housekeeping skills). For all other confirmed-missing daily or weekly skills that pass the dedup check, dispatch them.

2. Send a concise notification via `./notify` listing what was flagged, what was auto-triggered (or why dispatch was skipped), and what was already queued/in-progress.
3. Log the finding and action taken to memory/logs/${today}.md.
