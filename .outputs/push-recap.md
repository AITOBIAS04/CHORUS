*Push Recap — 2026-12-10*
aaronjmars/MiroShark — 1 commit by aaronjmars
aeonfun/aeon — 3 commits by Aaron Elijah Mars, YUSA

Security Sweep (CodeQL): Closed 12+ critical and high alerts across the aeon dashboard. Rewrote URL construction (SSRF), path validation (path injection), and regex patterns (ReDoS) in github.ts, frontmatter.ts, builders.ts, competitor-monitor, and seo-audit. Added resolve()-based containment check so no local path can escape the repo checkout. 173 lines of new tests with hostile-input benchmarks.

Skill Scanner (LD_PRELOAD): YUSA added detection for dynamic-linker preload backdoors — writes to /etc/ld.so.preload (system-wide rootkit hook) and LD_PRELOAD assignments from staging paths (/tmp, /dev/shm, $HOME). System-library preloads (jemalloc, tcmalloc) grade MEDIUM instead of FAIL. 4 new test fixtures.

Dependabot Removed (MiroShark): Founder deleted the entire Dependabot config — no more automated PRs across any ecosystem. The repo that never got a human PR will now get no PRs at all.

Key changes:
- localRepoPath() with resolve+startsWith containment replaces raw join() for all local filesystem ops
- contentsUrl() with percent-encoded segments replaces string concatenation for all GitHub API calls
- Cubic script-stripping regexes replaced with bounded forward-scan functions in competitor-monitor and seo-audit

Stats: 20 files changed, +576/-154 lines
Full recap: https://github.com/AITOBIAS04/CHORUS/blob/main/articles/push-recap-2026-12-10.md
