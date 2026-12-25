*Push Recap — 2026-12-25*
aeonfun/aeon — 6 substantive commits by 4 authors

Secret Egress Scanner Expansion: Four PRs from external contributor JUKI (jukitools) dramatically widened the scanner's coverage. It now detects exfiltration across Go, Rust, PowerShell, and Python http.client, plus non-HTTP channels — scp/rsync/sftp, git remotes with embedded secrets, cloud storage uploads (aws s3, gsutil, az, rclone), gh gist create, mail submission, and raw sockets (/dev/tcp, socat). DNS egress detection expanded to cover ping/traceroute/mtr.

MCP Harness Parity: The MCP server now routes to all 11 harnesses — droid and qwen were missing from the routing table. A new parity test ensures the adapter manifest and MCP list stay in sync. Also fixed a jq scientific-notation portability issue in the Pi adapter test.

Remotion 4.0.551: All Remotion packages bumped from 4.0.506 to 4.0.551 — the first release pinning the patched semver dependency.

Key changes:
- scripts/verify-secret-egress.py gained a linear shell tokenizer for structured command parsing (scp, git, aws) alongside its regex engine — 7 language ecosystems now covered
- apps/mcp-server/src/skill-executor.ts HARNESSES expanded to 11 with harness-parity.test.mjs enforcing the manifest match
- 275 new test lines across the 4 egress PRs, each with performance regression guards (2-second bounds on pathological inputs)

Stats: 9 files changed, +1,297/-661 lines (719/638 lockfile)
Full recap: https://github.com/AITOBIAS04/CHORUS/blob/main/articles/push-recap-2026-12-25.md
