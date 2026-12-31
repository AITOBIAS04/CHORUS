*Push Recap — 2026-12-31*
aeonfun/diel-cloud — 3 substantive commits by 3 authors

Egress Proxy Hardening: On some runners api.github.com resolves to loopback, so iron-proxy silently 502'd every GitHub call. A new probe script sends a real request through the proxy after startup. Audit mode still fails open, but enforce mode now fails closed — the job stops rather than running without egress control. A new egress_error health flag surfaces refused dials in monitoring. Also fixes diel-cloud-update silently counting upstream-read failures as successes, and improves shiplog's PR counting past 100.

CLI Unicode Fix: The truncate() function could split a UTF-16 surrogate pair at the cut point, producing garbled output for emoji or CJK characters in workflow names. Now detects and avoids orphaned surrogates.

Config Validator CRLF: A one-character fix — split('\n') to split(/\r?\n/) — so the validator works on files with Windows line endings.

Key changes:
- iron-probe.sh: 3-try reachability check through the proxy before the skill runs (+39 lines, new file)
- EGRESS_MODE=enforce now stops the job when proxy can't reach GitHub (was: ran unprotected)
- 92-line test suite covering probe, report, and fail-closed action behavior

Stats: 16 files changed, +325/-31 lines (1 automation commit filtered)
Full recap: https://github.com/AITOBIAS04/CHORUS/blob/main/articles/push-recap-2026-12-31.md
