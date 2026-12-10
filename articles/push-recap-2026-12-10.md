# Push Recap — 2026-12-10

## Overview
4 substantive commits by 3 authors across 2 repos. The day was dominated by a major security sweep on aeonfun/aeon: CodeQL critical and high alerts were resolved across the dashboard, the skill scanner gained LD_PRELOAD backdoor detection, and MiroShark dropped its Dependabot config entirely.

**Stats:** 20 files changed, +576/-154 lines across 4 substantive commits

---

## aeonfun/aeon

### Security Hardening: SSRF, Path Injection & ReDoS Fixes
**Summary:** Two back-to-back PRs closed every critical and high CodeQL alert on the dashboard. PR #1435 rewrote how the dashboard constructs GitHub API URLs and validates filesystem paths, eliminating SSRF, path injection, and ReDoS vulnerabilities. PR #1436 followed up by adding a `resolve()`-based path containment check for all local filesystem operations, ensuring no crafted path can escape the repo checkout.

**Commits:**
- `024ae05` — fix(security): resolve CodeQL critical and high alerts (#1435)
  - Changed `apps/dashboard/lib/github.ts`: Added `isSafeRepoPath()` regex validator (rejects `..`, backslash, control chars), `isValidRepoSlug()` for owner/name, and `contentsUrl()` that builds URLs on a fixed `api.github.com` host with percent-encoded segments — eliminates SSRF alerts #25 #26 #27 and path injection #32 #33 #34. Every read/write function now validates paths before touching the filesystem or network. `GITHUB_REPO` is trimmed (trailing newline from pasted secrets no longer breaks hosted mode). (+60, -14 lines)
  - Changed `apps/dashboard/lib/frontmatter.ts`: Rewrote the frontmatter regex from `/^---\s*\n([\s\S]*?)\n---/` (quadratic on hostile input — an unclosed block with many blank lines caused exponential backtracking) to a linear `matchFrontmatter()` function using atomic groups and a forward-scan fallback. The `extractList()` helper's inner regex was also quadratic (`/^[ \t]*-\s*(.+?)\s*(?:#.*)?$/` on a `-` followed by many spaces); replaced with a `listItem()` function that builds a `tailOk[]` suffix table in one pass. (+73, -7 lines)
  - Changed `apps/dashboard/lib/builders.ts`: Replaced `normGoal()`'s `/\s*\|\s*/g` regex (quadratic on long runs of spaces around pipes) with a `split('|')` + `trim` approach. `normHandle()` replaces `/\/.*$/` (safe but unclear) with an explicit `indexOf('/')` slice, and adds line-break rejection before cutting. (+16, -5 lines)
  - Changed `apps/dashboard/app/api/upload/route.ts`: Moved `sanitizeRelativePath()` and `assertSkillDestPath()` to `lib/skill-upload.ts`. Upload route now validates every destination path before writing any file — a single bad filename returns 400 instead of leaving a half-written skill folder. Added `isOsJunk()` filter to skip macOS `Icon\r`, `.DS_Store`, `._*`, `__MACOSX/`, Windows `Thumbs.db` and `desktop.ini`. Error messages now include the bad path. (+15, -22 lines)
  - Changed `apps/dashboard/lib/skill-upload.ts`: Received the path-validation functions from the upload route, plus new `isOsJunk()` and an `isSafeRepoPath()` check inside `assertSkillDestPath()` to catch backslashes and control characters. (+39, -0 lines)
  - Changed `apps/dashboard/lib/skills.ts`: `getRepoSlug()` now trims `GITHUB_REPO`. (+2, -1 lines)
  - Changed `scripts/competitor-monitor.mjs`: Replaced the cubic `/\<script\b[\s\S]*?<\/script\b[^>]*>/gi` regex with a forward-scan `stripElement()` function that finds each open tag, then searches forward for the matching close tag with a 256-char tail cap. Hostile pages with unclosed `</script` fragments no longer cause exponential runtime. (+26, -6 lines)
  - Changed `scripts/seo-audit.mjs`: Same pattern — replaced the script-matching regex with a `scriptElements()` generator that does a bounded forward scan. The structured-data (ld+json) extraction loop now uses this. (+21, -1 lines)
  - New file `apps/dashboard/lib/github-paths.test.ts`: 126 lines of tests covering safe/unsafe paths, traversal rejection, long hostile input performance, owner/name validation, and verifying that hosted-mode API calls only hit the correct `api.github.com` contents endpoint. Also tests `GITHUB_REPO` trailing-newline handling.
  - New tests in `apps/dashboard/lib/frontmatter.test.ts`: Tests for hostile input (50K blank lines, dash+spaces, unclosed blocks) verifying parse time stays under 500ms, plus CRLF handling. (+47 lines)
  - New tests in `apps/dashboard/lib/skill-upload.test.ts`: Tests for `assertSkillDestPath` (traversal, backslash, control chars) and `isOsJunk` (macOS/Windows metadata files). (+46 lines)

- `355aa95` — fix(dashboard): resolve every local repo path and confirm it stays in the checkout (#1436)
  - Changed `apps/dashboard/lib/github.ts`: Added `localRepoPath()` function that calls `resolve()` on the joined path and verifies the result starts with `resolve(REPO_ROOT) + sep` — a defense-in-depth check ensuring no path (even one that passed the segment regex) can read or write outside the checkout. All local-mode operations (`getFileContent`, `updateFile`, `createFile`, `getDirectory`, `deleteDirectory`) now use this instead of raw `join(REPO_ROOT, path)`. Replaced `join(fullPath, '..')` with `dirname(fullPath)` in `createFile`. (+18, -8 lines)

**Impact:** This is a comprehensive security sweep closing 12+ CodeQL alerts. The dashboard can no longer be tricked into reading arbitrary files, making SSRF requests to other GitHub API endpoints, or hanging on crafted HTML input. All fixes include regression tests with hostile-input benchmarks.

### Skill Scanner: Dynamic-Linker Preload Backdoor Detection
**Summary:** YUSA's PR #1429 teaches the skill scanner to detect `LD_PRELOAD` injection attacks and writes to `/etc/ld.so.preload` — the dynamic linker's mechanism for injecting shared objects into every process on a host. This is the latest in a series of persistence-mechanism detectors added to the security scanner.

**Commits:**
- `3011807` — skill-scan: flag dynamic-linker preload backdoors (ld.so.preload + LD_PRELOAD) (#1429)
  - Changed `scripts/skill-scan.sh`: Added two HIGH-severity rules and one MEDIUM rule. The HIGH rules flag: (1) writes to `/etc/ld.so.preload` via redirect, `tee`, `cp`/`mv`/`install`/`ln` — a system-wide rootkit hook that persists across boots; (2) `LD_PRELOAD=<lib>.so` assignments where the library comes from `/tmp/`, `/var/tmp/`, `/dev/shm/`, `~/`, `$HOME/`, or relative paths — the per-process injection variant. The MEDIUM rule surfaces `LD_PRELOAD` from system paths (jemalloc, tcmalloc, libfaketime) as WARN, since those are legitimate allocator/test preloads. Reads (`cat /etc/ld.so.preload`), `ldconfig -p`, and `$LD_LIBRARY_PATH` stay clean. (+21 lines)
  - Changed `docs/skill-scan-calibration.md`: Updated the persistence section — `LD_PRELOAD` is no longer listed as "not covered." Added grading explanation for HIGH vs MEDIUM based on library location. Updated fixture inventory. (+26, -5 lines)
  - Changed `CHANGELOG.md`: Documented the new detection capability. (+9 lines)
  - New fixture `malicious-ldpreload-backdoor/SKILL.md`: Test case with `> /etc/ld.so.preload` and `LD_PRELOAD=/tmp/evil.so` — expects FAIL.
  - New fixture `malicious-ldpreload-staging/SKILL.md`: Test case with `LD_PRELOAD` from `/dev/shm`, `$HOME`, and `./` — expects FAIL.
  - New fixture `warn-ldpreload-system-lib/SKILL.md`: Test case with jemalloc from `/usr/lib` — expects WARN.
  - New fixture `benign-ldpreload-inspect/SKILL.md`: Test case with read-only loader inspection (`cat`, `ldconfig -p`, `$LD_LIBRARY_PATH`) — expects PASS.

**Impact:** Closes a gap in the skill scanner's persistence-detection coverage. The only remaining uncovered persistence vector noted in the calibration doc is now git hooks. The grading distinction (HIGH for staging paths, MEDIUM for system libraries) avoids false positives on legitimate allocator preloads while catching actual injection attempts. All 93 first-party skills continue to pass with 0 FAIL.

---

## aaronjmars/MiroShark

### Housekeeping: Dependabot Removal
**Summary:** The founder removed the entire Dependabot configuration, ending automated dependency update PRs across all five ecosystems (pip, npm root, npm frontend, GitHub Actions, Docker).

**Commits:**
- `1c59859` — chore: remove Dependabot config
  - Removed `.github/dependabot.yml`: The 84-line config covered weekly grouped updates for pip (backend), npm (root + frontend), GitHub Actions, and Docker. It included a Python 3.15 version ignore for torch compatibility. All dependency automation is now gone — the repo that never received a human PR will no longer receive automated ones either. (-84 lines)

**Impact:** With zero external contributors across 306 forks and Dependabot being the only source of PRs, this removes the last automated PR generator. The repo's PR activity will drop to zero unless a human or the Aeon agent opens one. This is notable in context: the repo transfer to `aeonfun` happened Nov 28, and the founder has been actively cleaning up infrastructure since.

---

## Developer Notes
- **New dependencies:** None
- **Breaking changes:** `isSafeRepoPath` and `isValidRepoSlug` are now exported from `github.ts` and used by `skill-upload.ts` — any code constructing repo paths should use these validators
- **Architecture shifts:** All local filesystem access in the dashboard now goes through `localRepoPath()` with resolve+containment check; all GitHub API URLs go through `contentsUrl()` with percent-encoding — no more string concatenation for either path
- **Tech debt:** The calibration doc notes git hooks as the last uncovered persistence vector in the skill scanner

## What's Next
- The security sweep suggests the aeon project is preparing for broader adoption — CodeQL, SSRF, and ReDoS fixes are the kind of hardening you do before opening up to untrusted input
- With Dependabot removed from MiroShark, the only remaining automated activity is Aeon's self-improve PRs on the agent repo
- YUSA's continued security contributions (8+ merged PRs) make them the only external contributor to the aeonfun/aeon ecosystem — still zero for MiroShark itself
