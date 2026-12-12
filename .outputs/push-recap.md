*Push Recap — 2026-12-12*
aeonfun/aeon — 3 substantive commits by 2 authors (Enclaus, YUSA)

Robinhood Chain & Enclaus Pack: Enclaus landed two PRs adding chain ID 4663 support to sc-audit (robinhood:0x or rhc: prefix) and listing the Enclaus Pack in the community skill catalog — two skills for exploit-checking live Robinhood Chain contracts, including a sealed proof-of-exploit pattern that runs against a pinned fork of on-chain state.

Security slug reservation: YUSA closed a gap where a malicious pack could plant skills/security on instances where the directory was missing, hijacking the trusted-sources.txt allowlist that controls which sources bypass the security scan. Both installers now refuse the security slug in any letter case, with tests covering the case-insensitive match.

Key changes:
- sc-audit now supports 17 chains; Sourcify keyless fetch verified on 4663 (87-file contract)
- Enclaus Pack is the first single-chain-focused community pack (crypto category, read-only, no secrets)
- skill_slug_reserved() adds a new protection class above skill_may_replace — names that can never be installed

Stats: 9 files changed, +79/-6 lines
Full recap: https://github.com/AITOBIAS04/CHORUS/blob/main/articles/push-recap-2026-12-12.md
