# Push Recap — 2026-12-25

## Overview
6 substantive commits by 4 authors (0 automation commits filtered). Christmas Day brought a major expansion of the secret-egress scanner — four PRs from external contributor JUKI (jukitools) added Go, Rust, PowerShell, and Python http.client language support plus non-HTTP exfil sinks (scp, cloud storage, git remotes, DNS via ping/traceroute) and a DNS lookup refinement. Separately, the MCP server gained droid and qwen harness support, and all Remotion packages moved to 4.0.551 for a patched semver dependency.

**Stats:** 9 files changed, +1,297/-661 lines across 6 substantive commits (719/638 of those are lockfile churn from the Remotion bump)

---

## aeonfun/aeon

### Secret Egress Scanner: Language & Sink Expansion
**Summary:** Four PRs from JUKI dramatically widened the egress scanner's coverage. The scanner now detects secret exfiltration across Go (`os.LookupEnv`, `http.Get`, `net.Dial`), Rust (`env::var`, `reqwest`, `ureq`, `TcpStream::connect`), PowerShell (`$env:NAME`, `Invoke-WebRequest`/`Invoke-RestMethod` and `iwr`/`irm` aliases), and Python stdlib (`http.client.HTTPSConnection`). Non-HTTP exfil channels were added: `scp`/`rsync`/`sftp`/`ftp` remote targets, `git push`/`clone` with secrets in remote URLs, cloud storage uploads (`aws s3`, `gsutil`, `az`, `rclone`, `s3cmd`, `mc`), `gh gist create`, mail submission (`sendmail`, `mailx`, `mutt`), and raw socket channels (`/dev/tcp`, `/dev/udp`, `socat`). DNS egress detection now also covers `ping`, `traceroute`, `traceroute6`, and `mtr`, with a negative lookbehind so PowerShell's `Write-Host` isn't misread as the `host` DNS lookup command.

**Commits:**
- `00e00d1` — feat(verify-secret-egress): flag non-HTTP exfil sinks (#1495)
  - Rewrote large sections of `scripts/verify-secret-egress.py`: added `_UPLOAD_SINK` regex covering sftp/ftp URLs, git network commands, cloud storage upload commands, gist creation, and mail submission (+215 lines). Added `_COPY_COMMANDS`/`_TRANSFER_CLIENTS` token sets and `_upload_sink()` function that tokenizes lines on shell punctuation and scans linearly — commands embedded in `;`, `&&`, `$()`, subprocess arrays, and quoted strings are all detected. Added `_git_network()` and `_aws_upload()` helpers that walk global options (`git -C repo push`, `aws --profile prod s3 cp`) in a single pass to avoid quadratic rescanning. Added `_exempt_spans()` function to exclude `-i`/`--identity` paths (ssh/scp/sftp local auth keys) and `--exclude` patterns from credential-file findings, with `rsync -e "ssh -i KEY"` remote-shell support. Changed `.env` file matching to skip `.env.example`/`.sample`/`.template`/`.dist`/`.defaults`.
  - Added `docs/CAPABILITIES.md`: expanded the secret-egress documentation paragraph to describe the new non-HTTP channels (+1/-1 lines)
  - Added `CHANGELOG.md`: documented the non-HTTP exfil sink support and its scope (+2 lines)
  - Added 159 lines of tests in `scripts/tests/test_verify_secret_egress.py`: new `TestUploadSinks` class with tests for scp credential file egress, scp identity flag exemption, rsync .env shipping, identity exemption scoping to ssh/scp/sftp only, IP targets, .env.example and --exclude quieting, long-line performance bounds, aws s3 upload, gist create, git push with secrets in URLs, mail with secret body, clean transfers, git/aws global options, /dev/tcp and socat sinks, embedded scp/rsync/sftp shapes in shell punctuation and subprocess calls, short identity value exemption, rsync remote shell identity exemption, and repeated-option performance bounds

- `38cac40` — feat(secrets): detect PowerShell web cmdlets and Python http.client egress (#1509)
  - Modified `scripts/verify-secret-egress.py`: added PowerShell `$env:NAME` as a secret reference pattern in `SECRET_REF` regex. Added `Invoke-WebRequest`/`Invoke-RestMethod`/`iwr`/`irm` and `http.client.HTTPSConnection`/`HTTPConnection` to `_NET_SINK`. Added negative lookbehind on `_DNS_SINK` so `Write-Host` is not parsed as the `host` DNS command. Added PowerShell `-Body` and `-Headers` to context markers (+9/-5 lines)
  - Added `CHANGELOG.md`: documented PowerShell and Python http.client sink support (+2 lines)
  - Added 60 lines of tests: PowerShell invoke-webrequest/invoke-restmethod/iwr/irm with env secrets, Python http.client HTTPSConnection/HTTPConnection, Write-Host is not DNS, PowerShell with non-secret env, http.client without secrets, loopback exemption

- `f313784` — feat(secrets): flag DNS egress via ping/traceroute/mtr (#1510)
  - Modified `scripts/verify-secret-egress.py`: extended `_DNS_SINK` regex to include `ping`, `traceroute`, `traceroute6`, and `mtr` with a trailing-target guard so bare `ping()` calls don't match (+6/-2 lines)
  - Added `CHANGELOG.md`: documented the DNS channel expansion (+2 lines)
  - Added 19 lines of tests: ping/traceroute/mtr DNS exfiltration, plain host ping, bare ping() health check exemption, loopback ping exemption

- `67716da` — feat(secrets): detect Go and Rust env refs and HTTP sinks (#1513)
  - Modified `scripts/verify-secret-egress.py`: added Go `os.LookupEnv("NAME")` to `SECRET_REF` regex and Rust `std::env::var`/`env::var`/`env::var_os` patterns. Added Go `http.Get`/`Post`/`PostForm`/`Head`/`NewRequest`/`NewRequestWithContext`, `net.Dial`/`DialTimeout`, and Rust `reqwest::`/`ureq::` clients and `TcpStream::connect` to `_NET_SINK` (+8/-3 lines)
  - Added `CHANGELOG.md`: documented Go and Rust coverage (+2 lines)
  - Added 37 lines of tests: Go http.Get with env secret, Go LookupEnv in http.Post, Rust reqwest with env::var, Rust ureq post, Rust TcpStream with env secret, plus clean-path tests for Go/Rust without secrets or sinks

**Impact:** The secret-egress scanner went from covering shell, Node, and Python `requests`/`urllib` to covering seven language ecosystems and all major non-HTTP exfil channels. Community packs with Go or Rust tooling, PowerShell scripts, or file-transfer commands will now have their egress patterns flagged during validation. The linear tokenization approach ensures the new scp/rsync/git/aws matching doesn't degrade on pathologically long lines (performance tests enforce a 2-second bound). This is entirely from an external contributor (JUKI/jukitools) — the same security researcher who has been hardening the scanner since the YUSA findings.

### MCP Server: Droid & Qwen Harness Parity
**Summary:** The MCP server's harness list was missing the two newest harnesses (droid and qwen, added as adapters #10 and #11), so MCP routing couldn't dispatch to them. This commit adds both and fixes a subtle jq portability issue in the Pi adapter test where `jq` without decNumber renders `0.000012` as `1.2e-05`, breaking string comparison.

**Commits:**
- `f03f9ea` — fix(mcp-server): accept the droid and qwen harnesses (#1514)
  - Modified `apps/mcp-server/src/skill-executor.ts`: expanded `HARNESSES` array from a single-line list of 9 to a formatted list of 11, adding `"droid"` and `"qwen"` (+13/-1 lines)
  - New file `apps/mcp-server/test/harness-parity.test.mjs`: 36-line test that reads `harness-adapter/harnesses.json` and asserts every shipped adapter is selectable through MCP, plus verifies droid/qwen keep their requested provider while invalid names fall back to claude (+36 lines)
  - Modified `scripts/tests/test_pi_adapter.sh`: replaced string equality check `got '.total_cost_usd' == 0.000012` with `jq -e '.total_cost_usd == 0.000012'` to handle jq builds that render small numbers in scientific notation (+3/-1 lines)

**Impact:** Skills can now be dispatched to droid (Android-based) and qwen (Alibaba Qwen Code CLI) harnesses through the MCP server. The harness parity test will catch future mismatches between the adapter manifest and the MCP routing table.

### Dependency Update: Remotion 4.0.551
**Summary:** All Remotion packages were pinned to 4.0.551, the first release that pins the patched `semver` dependency. This is a security/correctness bump — the lockfile also picks up a patched `postcss-selector-parser`.

**Commits:**
- `f5c1da0` — chore(deps): move all Remotion packages to 4.0.551 (#1517)
  - Modified `skills/remotion/project/package.json`: bumped `@remotion/cli`, `@remotion/transitions`, `@remotion/zod-types`, and `remotion` from 4.0.506 to 4.0.551 (+4/-4 lines)
  - Modified `skills/remotion/project/package-lock.json`: regenerated lockfile with new versions across all transitive dependencies (+719/-638 lines)

**Impact:** The Remotion skill's video rendering pipeline now uses a semver-patched release, preventing potential version resolution issues.

---

## Developer Notes
- **New dependencies:** Remotion 4.0.506 → 4.0.551 (patched semver)
- **Breaking changes:** None — all changes are additive
- **Architecture shifts:** The secret-egress scanner gained a linear tokenizer (`_TOKEN_RE`, `_upload_sink()`) for shell command parsing, moving away from pure regex matching for the non-HTTP sink category. This is a meaningful architectural addition — the scanner now has two parsing strategies: regex for inline patterns (HTTP sinks, DNS lookups) and tokenized scanning for structured commands (scp, git, aws, rsync)
- **Tech debt:** None introduced. The four JUKI PRs (#1495, #1509, #1510, #1513) each add comprehensive test suites with performance regression guards

## What's Next
- JUKI's PR series appears to be building toward complete language coverage for the egress scanner — Go and Rust are now covered, but Java/Kotlin and C# (.NET) HttpClient patterns remain uncovered
- The MCP harness parity test will flag the next adapter addition automatically
- With droid and qwen now routable through MCP, skills can be dispatched to 11 harnesses — integration testing across the newer harnesses is the likely next step
- PR #1513 (Go/Rust) was the last merged; earlier PRs (#1495, #1509, #1510) were squash-merged in dependency order on Christmas Day
