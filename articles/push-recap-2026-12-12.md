# Push Recap — 2026-12-12

## Overview
3 substantive commits by 2 authors (Enclaus, YUSA) on aeonfun/aeon, 0 automation commits filtered. The day split between ecosystem expansion — Robinhood Chain (4663) landed as the newest supported chain in sc-audit alongside the Enclaus Pack joining the community skill registry — and a security hardening fix that reserves the `skills/security` slug so no community pack can hijack the trusted-sources list.

**Stats:** 9 files changed, +79/-6 lines across 3 substantive commits

---

## aeonfun/aeon

### Robinhood Chain Support & the Enclaus Pack
**Summary:** Enclaus contributed two PRs that together bring a new chain and a new community skill pack into the ecosystem. The sc-audit skill now maps `robinhood:0x<address>` (or `rhc:`) to chain ID 4663, so on-chain contract audits work against Robinhood Chain without any new backend host. Separately, the Enclaus Pack — two skills for exploit-checking live 4663 contracts — was added to the community skill pack catalog and documentation.

**Commits:**
- `d18f17c` — feat(sc-audit): read Robinhood Chain (4663) contracts in on-chain mode (#1440)
  - Changed `skills/sc-audit/SKILL.md`: Added `robinhood` / `rhc` alias mapping to chain ID 4663 in the §S1 chain table. Added a note to §S2b explaining why the chain gets no BLOCKSCOUT host (its public explorer answers keyless curl with a bot challenge) and that Etherscan V2 serves 4663 on paid plans only — on a free key, source comes from Sourcify and the step-4 balance/proxy reads come back empty. (+2, -1 lines)
  - Changed `CHANGELOG.md`: Documented the new chain support with details on Etherscan V2 paid-plan caveat and Sourcify keyless fetch verification (87-file verified contract on 4663 through unchanged §S2b steps). (+7 lines)

- `a76f34e` — docs(packs): list the Enclaus Pack (#1441)
  - Changed `catalog/skill-packs.json`: Added the Enclaus Pack entry (`enclaus/aeon-skills`) with two skills (`enclaus-check`, `enclaus-prove`), category `crypto`, trust level `community`, no secrets required, capabilities `read_only` + `external_api` + `sends_notifications`. Updated the catalog date to 2026-12-11. (+21, -1 lines)
  - Changed `docs/community-skill-packs.md`: Added a row to the human-readable pack table describing the two skills: a free keyless exploit check by address, and a sealed proof-of-exploit task draft that runs on a pinned fork of real state. Read-only, never signs. (+1 line)

**Impact:** Robinhood Chain becomes the 17th supported chain for on-chain audits. The Enclaus Pack is the first community pack focused on a single chain's exploit surface — its `enclaus-prove` skill introduces a novel sealed-proof pattern where the exploit draft runs against a pinned fork of on-chain state and only costs anything if it succeeds. Both contributions come from the same author, suggesting a focused contributor building tooling around a specific chain.

### Security Hardening: Reserved Slug Protection
**Summary:** YUSA's PR closes a gap in the skill installer's protection model. The `skills/security` directory holds `trusted-sources.txt` — the allowlist of sources that bypass the security scan. The existing `skill_may_replace` guard only protected directories that already existed, meaning on a fresh instance where `skills/security` hadn't been created yet, a malicious pack could plant its own `trusted-sources.txt` there, whitelisting itself to bypass all future scans.

**Commits:**
- `ac47de7` — installers: reserve the 'security' slug so a pack cannot plant skills/security where it is missing (#1442)
  - Changed `scripts/lib/skill-install.sh`: Added `skill_slug_reserved()` function that returns true when a slug matches "security" (case-insensitive via `tr`), and `skill_slug_reserved_msg()` that prints the refusal message. The case-insensitive check is deliberate: macOS and Windows checkouts treat `skills/Security` and `skills/security` as the same directory. (+18 lines)
  - Changed `bin/install-skill-pack`: Added a `skill_slug_reserved` check before the existing `skill_may_replace` guard, so the reserved-name rejection fires before anything else can proceed. `--force` does not override it. (+7, -2 lines)
  - Changed `bin/add-skill`: Same reserved-slug check added in the same position. (+7, -2 lines)
  - Changed `docs/community-skill-packs.md`: Documents the reservation — `security` in any letter case is refused, with an explanation of why the directory is special. (+2 lines)
  - Changed `scripts/tests/test_community_skill_install.sh`: Three new test cases: (1) neither installer creates `skills/security` when missing, even with `--force`; (2) `Security` (capitalized) is also refused — verifies the case-insensitive match; (3) verifies both `install-skill-pack` and `add-skill` paths. (+14 lines)

**Impact:** This is a defense-in-depth fix for the community skill pack ecosystem. Without it, a pack author could effectively disable security scanning for their own skills by being the first to claim the `skills/security` slug on instances that hadn't created it yet. Combined with YUSA's earlier work on the skill scanner (LD_PRELOAD detection, SARIF output, CodeQL fixes), this represents continued systematic hardening of the trust boundary between first-party and community code.

---

## Developer Notes
- **New dependencies:** None
- **Breaking changes:** None — both installers now refuse the `security` slug, but no existing pack uses it
- **Architecture shifts:** The installer protection model now has two layers: `skill_slug_reserved` (names that can never be installed, regardless of state) and `skill_may_replace` (names that can't be replaced unless from the same source). Reserved names are a stricter class.
- **Tech debt:** None introduced

## What's Next
- The Enclaus Pack (`enclaus/aeon-skills`) is listed but its repo isn't linked to any CI yet — expect follow-up PRs wiring it into the test matrix
- Robinhood Chain support in sc-audit is Sourcify-only on free keys (Etherscan V2 needs a paid plan for 4663) — if the project picks up an Etherscan paid key, full balance and proxy reads would become available
- YUSA's security hardening continues to close gaps in the installer trust model — git hooks remain the last noted uncovered persistence vector in the skill scanner calibration doc
