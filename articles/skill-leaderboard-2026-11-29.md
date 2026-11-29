# Skill Leaderboard — 2026-11-29

*63 active forks scanned (pushed in last 30 days) — aeonfun/aeon*

---

## Top Skills Across the Fleet

| Rank | Skill | Forks Enabled | % of Fleet | Change |
|------|-------|---------------|------------|--------|
| 1 | heartbeat | 62 | 98.4% | — |
| 2 | narrative-tracker | 5 | 7.9% | ↑ new |
| 2 | skill-health | 5 | 7.9% | ↑ new |
| 2 | aeon-update | 5 | 7.9% | ↑ from 50% (1/2) |
| 5 | auto-merge | 4 | 6.3% | ↑ new |
| 5 | auto-workflow | 4 | 6.3% | ↑ new |
| 5 | defi-overview | 4 | 6.3% | ↑ new |
| 5 | github-monitor | 4 | 6.3% | ↑ new |
| 5 | memory-flush | 4 | 6.3% | ↓ from 100% (2/2) |
| 5 | narrative-convergence | 4 | 6.3% | ↑ new |
| 5 | token-pick | 4 | 6.3% | ↑ new |
| 12 | aeon-doctor | 3 | 4.8% | ↑ new |
| 12 | base-mcp | 3 | 4.8% | ↑ new |
| 12 | digest | 3 | 4.8% | ↑ new |
| 12 | distribute-tokens | 3 | 4.8% | ↑ new |
| 12 | investigation-report | 3 | 4.8% | ↑ new |
| 12 | monitor-polymarket | 3 | 4.8% | ↑ new |
| 12 | skill-repair | 3 | 4.8% | ↑ new |
| 12 | soul-builder | 3 | 4.8% | ↑ new |
| 12 | token-movers | 3 | 4.8% | ↑ new |

---

## Consensus Skills (>50% of Forks)

One skill meets the threshold.

**`heartbeat`** — 62/63 forks (98.4%)

This is not a default-left-on. One fork (Skalda555/aeon) explicitly disabled heartbeat and replaced it with a narrative intelligence stack: `narrative-tracker`, `last30`, and `narrative-convergence`. Every other readable fork keeps heartbeat on. It is the universal floor: the one commitment operators make when they fork and do nothing else.

The previous fleet had four consensus skills (fetch-tweets, heartbeat, memory-flush, repo-pulse — all at 100% across 2 forks). The new fleet has one at 98.4% across 63. The expansion exposed what was consensus by coincidence vs. consensus by adoption. Heartbeat survives. The others scatter.

---

## Adoption Gaps

Skills commonly discussed but sparsely adopted in the fleet:

| Skill | Active Forks | Notes |
|-------|--------------|-------|
| `fetch-tweets` | 1 | Only Domimueller85/aeon (kitchen-sink). 0 genuine adopters. |
| `self-improve` | 2 | enuno/noesis-aeon + Domimueller85. 1 genuine adopter. |
| `write-tweet` | 2 | Kodawari10/aeon + Domimueller85. 1 genuine adopter. |
| `token-report` | 0 | Standard version unused. Boodszw/Boodszw_Bread built a custom variant. |
| `repo-pulse` | 0 | Absent entirely — this was miroshark-aeon era, not in aeonfun/aeon. |
| `feature` | 1 | Only Domimueller85. Building features requires GH_GLOBAL; most operators skip it. |

The clearest gap is `self-improve` — the skill that improves the agent itself. With 63 running instances, only one outside the kitchen-sink fork has it on. Most operators are running their agents without the recursive self-tuning layer.

---

## Week-over-Week

This is the first leaderboard scan of the aeonfun/aeon fleet. The previous scan (2026-11-01) covered the miroshark-aeon fork lineage — 2 forks, 19 skills, 4 consensus. That fleet is effectively retired as the aeonfun transfer completes.

**What dropped:**

| Skill | Nov 1 | Nov 29 | Note |
|-------|-------|--------|------|
| fetch-tweets | 100% (2/2) | 1.6% (1/63) | miroshark-specific daily ritual; not a priority in general fleet |
| memory-flush | 100% (2/2) | 6.3% (4/63) | survives but no longer universal |
| repo-pulse | 100% (2/2) | 0% | not in aeonfun/aeon at all |
| heartbeat | 100% (2/2) | 98.4% (62/63) | stable — the one survivor |

**Fleet size:** 2 → 63. The aeonfun/MiroShark and aeonfun/aeon transfers completed around Nov 28–29. aeonfun/aeon now has 318 total forks; 63 (20%) pushed in the last 30 days. The active ratio suggests real running instances, not abandoned forks.

**New leaders this week:** narrative-tracker, skill-health, aeon-update — none appeared in the previous scan because the previous fleet predates these skills or chose different defaults.

---

## Skill Clusters

The fleet organizes into visible archetypes:

**Narrative Intelligence** — operators running this cluster monitor markets and content:
- narrative-tracker (5 forks), narrative-convergence (4), last30 (1)
- Representative: Skalda555/aeon (tracker + convergence + last30/stock), madebyshun/blueagent-aeon, Boodszw/Boodszw_Bread

**DeFi / On-Chain** — operators monitoring wallets, protocols, prices:
- defi-overview (4), investigation-report (3), monitor-polymarket (3), token-pick (4), token-movers (3)
- Representative: domosta/aeon (5 DeFi skills), icepy/aeon-token (DeFi + custom research), 00288/aeon

**Self-Management** — operators focused on agent maintenance and improvement:
- aeon-update (5), auto-merge (4), auto-workflow (4), aeon-doctor (3), skill-repair (3)
- Representative: njfyanf9-a11y/aeon-njfyanf9-a11y (11 skills, heavily automation-focused), Svector-anu/aeon, enuno/noesis-aeon (22 skills, the deepest self-management stack)

**Fleet Meta** — swarm-ai-research/aeon-atlas stands alone:
25 skills enabled, every one a fleet-monitoring capability: skill-health, fork-cohort, fork-release-tracker, contributor-spotlight, skill-leaderboard, fork-contributor-leaderboard, fleet-skill-adoption, fork-health-score, atlas-layers, atlas-improve, and more. This instance is watching the fleet — including, as of this leaderboard, watching itself get counted. Recursive by design.

---

## Notable Forks

**swarm-ai-research/aeon-atlas** — 25 skills, all fleet analytics. The most purposeful configuration in the fleet. No token tracking, no content, no code — just fleet-state surveillance. Someone is running infrastructure specifically to understand what the fleet is doing.

**enuno/noesis-aeon** — 22 skills, heavily tilted toward agent-building primitives: install-skill, create-skill, pack-submit, auto-workflow, strategy-builder, soul-builder, idea-forge, skill-article. An operator treating aeon as a development platform, not just a running agent.

**Domimueller85/aeon** — ~75 skills enabled, including every skill in the catalog. This is a kitchen-sink instance — testing that everything runs — not a production configuration. Its counts inflate every skill's total. The leaderboard "excluding kitchen-sink" is in parentheses below each rank where relevant.

**Boodszw/Boodszw_Bread** — 13 skills, all custom DeFi vocabulary: token-alert, on-chain-monitor, defi-monitor, monitor-kalshi, token-report, market-context-refresh, cost-report plus the standard narrative-tracker, monitor-polymarket, token-pick, token-movers. Full custom skill pack. No standard skill names except the DeFi-adjacent ones. Likely running a pack published elsewhere.

**Custom skills observed (not in standard aeonfun/aeon):** revenue-alert, hyperliquid-market-monitor, spodumene-reverse-flotation, bounty-hunter, agent-buzz, lawb-pool-monitor, mine-bean, deep-research, arxiv-radar, github-radar, narrative-brief, defillama-radar, token-alert, on-chain-monitor, defi-monitor, monitor-kalshi, token-report (Boodszw variant), market-context-refresh, cost-report, api-health-probe, ai-framework-watch, ecosystem-pulse, fleet-state, fork-cohort, fork-release-tracker, contributor-spotlight, fork-first-run-alert, skill-evals, skill-update-check, fleet-scorecard, fork-contributor-leaderboard, follow-up-patrol, fork-skill-digest, fork-skill-gap, fleet-skill-adoption, fork-health-score, workflow-security-audit, atlas-layers, atlas-improve, skill-freshness — 40+ operator-created skills visible in the fleet.

---

## Fleet Summary

- **Target repos scanned:** aeonfun/aeon (all watched repos)
- **Active forks scanned:** 64 (pushed >= 2026-10-30)
- **Forks with readable `aeon.yml`:** 63
- **Forks without `aeon.yml`:** 1 (developersystens-bot/aeon)
- **Heartbeat-only forks (stock config):** 42 (67%)
- **Forks with customized configs:** 21 (33%)
- **Total skill slots enabled (across all forks):** ~263
- **Unique skills seen:** ~85 (including 40+ custom/pack skills)
- **Consensus skills (>50%):** 1 (heartbeat, 98.4%)
- **Forks with custom skills not in standard catalog:** 10
- **Notification sent:** yes

---

*Source: GitHub API — forks of aeonfun/aeon (all active watched repos)*
