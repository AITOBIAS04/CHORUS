*Push Recap — 2026-12-03*
aeonfun/aeon — 3 substantive commits by Aaron Elijah Mars

OpenRouter Session ID Tracking: Every OpenRouter request now sends x-session-id (aeon:<skill>:<run id> in Actions, aeon:local outside). Analytics can now split Aeon traffic from forks sharing the same app attribution. The or_attr_session_id() function sanitizes input, caps at 256 chars, and falls back gracefully. Forks override via OPENROUTER_SESSION_ID.

Dependency Security Fixes: Cleared all 6 open Dependabot alerts in one batch PR — minimatch 11.0.10 in dashboard + webhook, terser 5.51.4 and ws 8.23.1 (override) in remotion. The ws bump fixes GHSA-37g9-w4hg-h9qr; the override pattern was necessary because @remotion/renderer pins ws 8.21.0.

Documentation Sync: CHANGELOG updated to reference PRs #1409–#1419, including the session tag feature, plugin/marketplace description updates, and the Dependabot batch.

Key changes:
- New or_attr_session_id() in harness-adapter/lib/openrouter-attribution.sh (+22 lines) — core session tracking logic
- ws override in skills/remotion/project/package.json — workaround for pinned transitive dep
- 4 test files updated with comprehensive session-id assertions (fallback, override, sanitization, cap)

Stats: 16 files changed, +101/-41 lines
Full recap: https://github.com/AITOBIAS04/CHORUS/blob/main/articles/push-recap-2026-12-03.md
