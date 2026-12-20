# Push Recap — 2026-12-20

## Overview
3 substantive commits by 3 authors (1 automation commit filtered). The main event: twitterapi.io shut down on December 19, returning HTTP 410 across all endpoints, and the aeonfun/aeon repo responded within hours — five X-reading skills were rewired to use xAI Grok's `x_search` as their sole data source. Alongside that, the community ecosystem grew with a new skill pack for tokenized stocks, and the secret-egress security scanner gained a reviewed-baseline ratchet so accepted findings stop blocking strict mode.

**Stats:** 22 files changed, +483/−993 lines across 3 substantive commits

---

## aeonfun/aeon

### twitterapi.io Shutdown: X Skills Migrate to Grok x_search
**Summary:** twitterapi.io returned HTTP 410 (service_discontinued) on 2026-12-19 and every skill that read X/Twitter through it was broken. PR #1497 rewires all five X-reading skills — fetch-tweets, mention-radar, reply-maker, shiplog, and write-tweet — to use xAI Grok's `x_search` endpoint as their only X data source, with `XAI_API_KEY` now required. The twitterapi.io idle pre-check and its entire test suite were removed.

**Commits:**
- `0491d8f` — fix(x-skills): read X only through xAI Grok x_search (twitterapi.io shut down) (#1497)
  - Changed `skills/fetch-tweets/SKILL.md`: Removed all twitterapi.io code paths and account-mode branches (−92 lines). Grok `x_search` is now the sole X API source; `--max-time 150` added (the previous 30s timeout was too short for x_search). WebSearch/WebFetch remain as last-resort fallback (+28 lines)
  - Changed `skills/mention-radar/SKILL.md`: Stripped twitterapi.io search path, now Grok-only (+13/−27 lines)
  - Changed `skills/reply-maker/SKILL.md`: Same migration — removed twitterapi.io branches (+15/−44 lines)
  - Changed `skills/shiplog/SKILL.md`: Removed twitterapi.io weekly-recap data source (+11/−52 lines)
  - Changed `skills/write-tweet/SKILL.md`: Drafts search and remix pull now use Grok x_search (+20/−48 lines)
  - Changed `.github/workflows/diel-cloud.yml`: Simplified the idle gate step — removed the fetch-tweets branch entirely since there's no free pre-check API left. The gate now only covers memory-flush (+7/−17 lines)
  - Removed `scripts/fetch_tweets_idle.py`: 345-line twitterapi.io idle pre-check script deleted entirely
  - Removed `scripts/tests/test_fetch_tweets_idle.py`: 342-line test suite for the idle pre-check removed
  - Changed `eyebrowlock.json`: Updated security scan hashes for all 5 X skills; `api.twitterapi.io` removed from their network capabilities
  - Changed `catalog/skills.json`: Updated skill metadata — all 5 skills now require `XAI_API_KEY` instead of `TWITTER_API_KEY`
  - Changed `.github/README.md`: X data source line updated from TwitterAPI.io referral link to xAI Grok description
  - Changed `CHANGELOG.md`: Documented the migration and idle pre-check removal (+8 lines)
  - Changed `docs/CONFIGURATION.md`: Updated secret documentation (+2/−2 lines)
  - Changed `scripts/tests/ci-lanes.txt`: Removed the idle-check test lane (−1 line)

**Impact:** This is a forced migration — twitterapi.io going offline meant every X-dependent skill was dead. The fix consolidates all X reads onto a single provider (xAI Grok) and simplifies the codebase significantly: −871 net lines, two scripts and a CI lane deleted. The tradeoff is that `XAI_API_KEY` is now mandatory for any X functionality — there's no free fallback for structured X data anymore (WebSearch remains for unstructured last-resort searches). The 150s timeout increase for Grok calls suggests x_search is slower than twitterapi.io was.

### Community Ecosystem: Keldrin Skill Pack
**Summary:** A new community skill pack from contributor Dan (danbuildss) adds tokenized stock monitoring on the Base chain. Five skills cover daily asset checks, upcoming dividends with SEC filings, Chainlink NAV staleness, DEX vs NAV price gaps, and new token listings — all free, keyless, and read-only.

**Commits:**
- `b0c7a94` — Add community skill pack: keldrin (tokenized stocks on Base) (#1496)
  - Changed `catalog/skill-packs.json`: Added keldrin entry — repo `danbuildss/Keldrin`, path `integrations/aeon`, 5 skills (keldrin-watchlist, keldrin-corporate-actions, keldrin-nav-watch, keldrin-price-gap, keldrin-new-listings), category crypto, community trust level, no secrets required (+24 lines)
  - Changed `docs/community-skill-packs.md`: Added keldrin to the community packs table with install path note (`--path integrations/aeon`) (+1 line)

**Impact:** This is the latest community skill pack addition, expanding Aeon's ecosystem into tokenized equities / RWA (real-world assets) monitoring. Notable that it requires zero secrets — entirely keyless — which lowers the barrier for adoption.

### Security Tooling: Secret-Egress Reviewed Baselines
**Summary:** PR #1494 adds a baseline ratchet to the secret-egress scanner. Pack authors can now record which egress findings a reviewer has already accepted in a `.egress-baseline.json` file, so `--strict` mode only fails on genuinely new findings — not on previously reviewed lines. This mirrors the existing capability-claims baseline pattern.

**Commits:**
- `6e2d431` — feat(verify-secret-egress): add reviewed baseline support (#1494)
  - Changed `scripts/verify-secret-egress.py`: Major feature addition (+174/−2 lines). New `--baseline FILE`, `--update-baseline`, and `--baselined` flags. Baseline keys use `vector + file + secret_ref + SHA-256(full_line)` — keyed on the full source line (not the 200-char display excerpt or line number), so moving code within a file doesn't invalidate the waiver but editing any part of a waived line does. New `EgressFinding.full_line` field tracks the untruncated source. `load_baseline()` with strict version/pack validation, `apply_baseline()` moves accepted findings into a new `baselined` list, `build_baseline()`/`save_baseline()` for generating baseline files. All output modes (JSON, text, porcelain, GitHub annotations) updated to show baselined counts.
  - Changed `scripts/validate-pack.sh`: Honors `.egress-baseline.json` beside the manifest (+27/−1 lines). When a baseline exists, prints each accepted finding for transparency. Falls back to running without the baseline if it can't be loaded (never silently hides findings).
  - Changed `scripts/tests/test_verify_secret_egress.py`: 94 new test lines covering baseline round-trips, waiver invalidation on line edits, and load error handling
  - Changed `scripts/tests/test_validate_pack.sh`: 43 new test lines for baseline integration in the pack validator
  - Changed `CHANGELOG.md`: Documented the new baseline capability (+2 lines)
  - Changed `docs/CAPABILITIES.md`: Updated capabilities documentation (+2 lines)

**Impact:** This is a supply-chain security improvement for the community skill pack ecosystem. Previously, packs with known-safe egress patterns (e.g., a notification skill that intentionally sends data outbound) would perpetually fail strict egress checks, making the check noisy and easy to ignore. The ratchet pattern — baseline pins current findings, only new lines fail — means pack authors can demonstrate review while keeping the scanner useful for catching regressions. The SHA-256 keying on full line content (not line number) is a thoughtful design choice: code can be reordered freely, but any edit to a waived line forces re-review.

---

## Developer Notes
- **New dependencies:** None — all changes use stdlib only
- **Breaking changes:** `TWITTER_API_KEY` is no longer used by any skill; `XAI_API_KEY` is now required for all X functionality. Forks using twitterapi.io will need to migrate.
- **Architecture shifts:** X data sourcing consolidated from two providers (twitterapi.io + xAI Grok) down to one (Grok only). The idle gate pattern in the CI workflow is simplified — only memory-flush uses it now.
- **Tech debt:** The twitterapi.io referral link in the README is gone. No new TODOs introduced.

## What's Next
- The automation commit (`8597ffa`, PR #1498) drops `TWITTER_API_KEY` from the ALL_SECRETS allowlists — cleanup following the x-skills migration
- Forks and community pack authors using twitterapi.io will need to adapt to the Grok-only model
- The keldrin skill pack may drive new Base-chain monitoring use cases
- The egress baseline feature will likely see adoption as more community packs add their `.egress-baseline.json` files
