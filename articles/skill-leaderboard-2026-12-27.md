# Skill Leaderboard — 2026-12-27

*65 active forks scanned (pushed in last 30 days) — aeonfun/aeon + aeonfun/diel-cloud forks*

---

## Top Skills Across the Fleet

| Rank | Skill | Forks Enabled | % of Fleet | Change |
|------|-------|---------------|------------|--------|
| 1 | heartbeat | 62 | 95.4% | ↓ from 98.4% |
| 2 | aeon-update | 5 | 7.7% | — stable |
| 2 | skill-health | 5 | 7.7% | — stable |
| 4 | aeon-doctor | 4 | 6.2% | ↑8 (was #12) |
| 4 | autoresearch | 4 | 6.2% | ↑ new entry |
| 4 | create-skill | 4 | 6.2% | ↑ new entry |
| 4 | github-monitor | 4 | 6.2% | — stable |
| 4 | github-trending | 4 | 6.2% | ↑ new entry |
| 9 | auto-merge | 3 | 4.6% | ↓ from #5 |
| 9 | auto-workflow | 3 | 4.6% | ↓ from #5 |
| 9 | digest | 3 | 4.6% | — stable |
| 9 | fleet-control | 3 | 4.6% | ↑ new entry |
| 9 | memory-flush | 3 | 4.6% | ↓ from #5 |
| 9 | monitor-polymarket | 3 | 4.6% | — stable |
| 9 | narrative-convergence | 3 | 4.6% | ↓ from #5 |
| 9 | narrative-tracker | 3 | 4.6% | ↓ from #2 |
| 9 | self-improve | 3 | 4.6% | ↑ new entry |
| 9 | skill-repair | 3 | 4.6% | — stable |
| 9 | spawn-instance | 3 | 4.6% | ↑ new entry |
| 9 | strategy-builder | 3 | 4.6% | ↑ new entry |
| 9 | token-movers | 3 | 4.6% | — stable |
| 9 | token-pick | 3 | 4.6% | ↓ from #5 |

---

## Consensus Skills (>50% of Forks)

One skill meets the threshold.

**`heartbeat`** — 62/65 forks (95.4%)

The slight drop from 98.4% (Nov 29) to 95.4% reflects new forks that forked with the template all-disabled. Three new forks joined the active window with heartbeat off — none have customized anything yet. The skill remains the defining constant of the fleet.

---

## Adoption Gaps

Skills in the upstream catalog with zero or near-zero fleet enablement:

| Skill | Active Forks | Notes |
|-------|--------------|-------|
| `canister-audit` | 0 | ICP security audit; no IC operators visible in the fleet |
| `canister-status` | 0 | ICP canister monitoring; same gap |
| `icp-deploy-check` | 0 | Pre-deploy IC safety checklist; zero uptake |
| `sns-digest` | 0 | NNS/SNS governance proposals; no IC governance operators |
| `diel-cloud-doctor` | 0 | The renamed `aeon-doctor` in the upstream; forks use the old name (4 forks) |
| `diel-cloud-update` | 0 | The renamed `aeon-update` in the upstream; forks use the old name (5 forks) |
| `action-converter` | 0 | New skill; not yet adopted |
| `price-alert` | 1 | Only Domimueller85/aeon (kitchen-sink). Lightweight ±20% trigger; underused. |
| `fetch-tweets` | 1 | Only Domimueller85. XAI_API_KEY barrier likely prevents adoption. |
| `feature` | 2 | GH_GLOBAL required. Most operators don't have it. |

The ICP cluster (canister-audit, canister-status, icp-deploy-check, sns-digest) is a complete dead zone. Zero forks in the active window are running any Internet Computer tooling. The skills exist in the catalog but have no visible adopters.

The rename gap is real: `diel-cloud-doctor` and `diel-cloud-update` show zero adopters while their old-name equivalents (`aeon-doctor`, `aeon-update`) are in top-5. Forks forked before the Dec 14–17 rebrand still use the old keys. Neither the old nor new name is "wrong" — they just don't match.

---

## Week-over-Week

Last leaderboard: 2026-11-29 (28 days ago — no scan within the past 7 days).

**Rising entries (new to top 20):**

| Skill | Nov 29 | Dec 27 | Note |
|-------|--------|--------|------|
| aeon-doctor | #12 (3 forks) | #4 (4 forks) | ↑8 positions; +1 genuine adopter |
| autoresearch | unranked | #4 (4 forks) | New entry; research loop gaining traction |
| create-skill | unranked | #4 (4 forks) | Operators building their own skills |
| github-trending | unranked | #4 (4 forks) | Repo discovery; first appearance in top 10 |
| fleet-control | unranked | #9 (3 forks) | Fleet management gaining traction |
| self-improve | unranked | #9 (3 forks) | Recursive self-tuning; more operators switching it on |
| spawn-instance | unranked | #9 (3 forks) | Multi-instance patterns emerging |
| strategy-builder | unranked | #9 (3 forks) | New entry; planning primitives |

**Fallen entries:**

| Skill | Nov 29 | Dec 27 | Note |
|-------|--------|--------|------|
| narrative-tracker | #2 (5 forks) | #9 (3 forks) | ↓7; some narrative-focused forks went inactive |
| defi-overview | #5 (4 forks) | 2 forks | Lost 2 active forks |
| auto-merge | #5 (4 forks) | #9 (3 forks) | -1 fork |
| auto-workflow | #5 (4 forks) | #9 (3 forks) | -1 fork |
| memory-flush | #5 (4 forks) | #9 (3 forks) | -1 fork |
| token-pick | #5 (4 forks) | #9 (3 forks) | -1 fork |
| narrative-convergence | #5 (4 forks) | #9 (3 forks) | -1 fork |
| base-mcp | #12 (3 forks) | 1 fork | Lost 2 active forks |
| soul-builder | #12 (3 forks) | 2 forks | -1 fork |
| distribute-tokens | #12 (3 forks) | 2 forks | -1 fork |

The narrative cluster took the biggest hit. `narrative-tracker` dropped from #2 to #9. Several narrative-intelligence forks that were active in November are no longer in the active window. This may reflect seasonal noise (holiday week activity lull) rather than genuine abandonment.

**Fleet size:** 63 → 65 forks (+2 active). The aeonfun/diel-cloud rebrand brought in new forks under the diel-cloud name; 7 of the 65 are diel-cloud forks (all using `diel-cloud.yml`).

---

## Skill Clusters (Dec 27)

**Self-Management** — The new plurality. Operators running agent maintenance stacks:
- aeon-update (5), skill-health (5), aeon-doctor (4), autoresearch (4), create-skill (4), self-improve (3), skill-repair (3), auto-workflow (3), auto-merge (3)
- Representative: SorenMoussavian/SorenOS-Aeon (25 skills, strongest production config), Bastiansure/aeon-bastiansure, omerf3450-lab/aeon

**Fleet Meta** — swarm-ai-research/aeon-atlas (25 skills, all fleet analytics):
- skill-health, fork-fleet, atlas-layers, skill-leaderboard, fork-contributor-leaderboard, operator-scorecard, fleet-scorecard, fork-health-score, fleet-skill-adoption — the full fleet-surveillance stack. This instance is measuring the fleet as this leaderboard is written.

**GitHub Intelligence** — github-monitor (4), github-trending (4), autoresearch (4):
- Operators building research pipelines around repo activity and trending open-source work.

**DeFi / On-Chain** — token-movers (3), token-pick (3), monitor-polymarket (3), onchain-monitor (2), defi-overview (2), investigation-report (2):
- domosta/aeon (6 DeFi skills), madebyshun/blueagent-aeon (token-movers, distribute-tokens, token-pick), Boodszw/Boodszw_Bread (custom DeFi pack)

**Custom Skills in the Fleet:**
New custom skills observed since Nov 29: `base-x-scanner`, `base-numbers` (basedbuddy/base-watch — Base chain monitoring), `flovia` (domosta/aeon), `revenue-alert` (domosta/aeon), `mine-bean` (damo-nu11/aeon-minebean), `deep-research` (madebyshun/blueagent-aeon), `lawb-pool-monitor` (lawbworld-tech/aeon).

---

## Notable Forks

**SorenMoussavian/SorenOS-Aeon** — 25 skills, the most purposeful production configuration in the fleet. Spans: PR triage, github intelligence, web research, MCP tooling, agent maintenance, fleet management, narrative analysis, content generation, and more. No kitchen-sink pattern; every skill has a clear role.

**swarm-ai-research/aeon-atlas** — 25 skills, all fleet-surveillance. atlas, atlas-layers, atlas-improve, skill-leaderboard, fork-contributor-leaderboard, skill-evals, fleet-scorecard, fork-health-score, fleet-skill-adoption, fork-first-run-alert — this instance is running the meta-layer of the fleet. It has skill-leaderboard enabled, which means it generated a competing version of this report today.

**Domimueller85/aeon** — ~76 skills, kitchen-sink. Every skill in the catalog. Useful as a signal of what skills exist, not what operators actually choose.

**Boodszw/Boodszw_Bread** — 13 skills, all custom DeFi vocabulary: token-alert, on-chain-monitor, defi-monitor, monitor-kalshi, token-report, market-context-refresh, cost-report plus the standard narrative/market trackers. Full operator-built pack. No ICP, no self-improvement, no github tooling — a focused DeFi observer.

**basedbuddy/base-watch** — 3 skills: base-x-scanner, base-numbers, heartbeat. Two completely custom skills built for Base chain surveillance. Minimal footprint, specific mission.

---

## Fleet Summary

- **Target repos scanned:** aaronjmars/MiroShark + aeonfun/aeon (all watched repos)
- **Active forks total:** 77 (pushed >= 2026-11-27): 65 from aeonfun/aeon, 12 from aaronjmars/MiroShark
- **Forks with readable config (aeon.yml / diel-cloud.yml):** 65
- **Forks without config:** 12 (all MiroShark forks — not agent deployments)
- **Heartbeat-only forks (stock config):** 44 (67.7%)
- **Forks with customized configs:** 19 (29.2%)
- **Forks with 0 enabled skills (all-disabled config):** 2 (ukiyo-p/aeon, icepy/aeon-token)
- **Total skill slots enabled (across all forks):** ~254
- **Unique skills seen:** ~90 (including 15+ custom/pack skills)
- **Consensus skills (>50%):** 1 (heartbeat, 95.4%)
- **New custom skills vs. Nov 29:** 7 (base-x-scanner, base-numbers, flovia, revenue-alert, mine-bean, deep-research, lawb-pool-monitor)

---

*Source: GitHub API — forks of aeonfun/aeon + aaronjmars/MiroShark (all watched repos)*
