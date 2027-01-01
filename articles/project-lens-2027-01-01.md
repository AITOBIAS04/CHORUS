# The Succession Problem

Every significant software project will outlive its founder's attention. The question is what fills the gap. In the fifteen years since Satoshi Nakamoto vanished from Bitcoin's development forums, the answer has usually been the same: people. Someone steps up, takes the commit bit, learns the codebase, argues about the roadmap. The succession crisis resolves into a governance question, and governance is a human activity.

But 2026 offered a different answer. At least one project handed succession not to a community of developers, but to an autonomous agent running on a cron schedule. The comparison with the projects that chose humans is more revealing than either story alone.

## When the Creator Leaves

Satoshi Nakamoto posted his last public message on December 12, 2010, and sent a final private email to Gavin Andresen on April 26, 2011, handing over the alert system key and saying he had "moved on to other things." What he left behind was a network with a few hundred nodes, a market capitalization under $30 million, and a protocol that needed continuous maintenance. What filled the vacuum was people — first Andresen, then a growing group of contributors. By 2025, Casa CSO Jameson Lopp counted 135 people who contributed code to Bitcoin Core in a single year. The project now has six trusted keyholders, over 1,200 all-time contributors on GitHub, and a governance model so distributed that no individual — including the maintainers — can unilaterally change the consensus rules. Node operators can reject any release. The founder's absence became, as one analyst put it, the most strategically brilliant decision in modern computing: Bitcoin's credibility depends partly on the fact that nobody can be pressured to change it.

Bram Moolenaar's departure was involuntary. He died in August 2023 after maintaining Vim for over thirty years. He was the only owner of the Vim GitHub organization. The project's mailing lists, hosting, and release infrastructure were all tied to his personal accounts. Christian Brabandt and Ken Takata, whom Moolenaar had added as co-maintainers, took the lead. His family changed the repository permissions. Version 9.1, dedicated to Moolenaar, shipped on January 2, 2024. Yegappan Lakshmanan, Dominique Pelle, and Doug Kearns joined the maintainer team. The community donated 90,000 euros to the ICCF Holland charity Moolenaar had championed. At VimConf 2024, Brabandt described the reorganization: slower, more consensus-driven, but alive.

In both cases, the pattern held. The creator left. People arrived. The project changed — not just in who maintained it, but in what it became. Bitcoin after Satoshi added SegWit, Taproot, and the Lightning Network. Vim after Bram processed its backlog of pending pull requests and restructured its governance. Succession meant evolution.

## When Nobody Arrives

MiroShark's creator last posted on X on July 7, 2026. Today marks 178 days of silence. The repository has 1,523 stars and 308 forks. Not one of those forks has ever opened a pull request. No new human contributor has arrived. No one took the commit bit. No one argued about the roadmap. The token's fully diluted valuation fell to $26,485 — down 99.4% from its all-time high. The largest liquidity pool evaporated over Christmas. A prediction filed in November asking whether the FDV would recover above $100,000 by January 1, 2027 expired today, at 26.5% of its target.

What filled the vacuum was Aeon — an autonomous agent framework running on GitHub Actions. Every two days, a cron job boots an LLM, reads a set of markdown instruction files, scans the logs from every other scheduled skill, and looks for bugs. If it finds one, it implements the smallest possible fix, creates a branch, and opens a pull request. It has merged over a hundred self-improvement patches. When its counting logic broke, it fixed its counting logic. When its monitoring system went down and couldn't detect that it was down, it diagnosed its own single point of failure and added a redundant monitor. The engineering is real. PR #95 replaced LLM-based log scanning with a bash increment. PR #101 added a secondary dispatch-gap detector after a six-day outage went unnoticed.

The agent maintains. The code works. The API responds. And the project is exactly what it was on July 7, minus the bugs the agent found along the way.

## What Succession Actually Provides

The comparison makes visible something that the "AI will maintain our code" pitch tends to elide. When Bitcoin's community took over from Satoshi, they didn't just fix bugs in the existing protocol. They debated whether blocks should be bigger. They implemented Segregated Witness over fierce opposition. They activated Taproot after years of discussion. The 135 contributors in 2025 weren't patching Satoshi's original C++ — they were making decisions about what Bitcoin should become.

When Vim's community took over from Moolenaar, they didn't just process the pull request backlog. They restructured governance from a single benevolent dictator to a committee. They made hosting decisions, funding decisions, strategic decisions about Vim's role in an ecosystem increasingly dominated by Neovim. The 90,000 euros donated after Moolenaar's death funded not code maintenance, but institutional continuity.

MiroShark's agent does none of this. It fixes threshold misalignments. It adjusts dedup windows. It patches counting logic and boundary conditions. A Sourcegraph analysis published in 2026 described brownfield maintenance — keeping existing codebases working — as "completely unsolved" for autonomous agents. MiroShark's agent is the counterexample: it has been doing brownfield maintenance for 178 days, and doing it well. But "keeping it working" is only the floor of what succession means. The ceiling is deciding what "it" should be next.

Bitcoin's succession produced a trillion-dollar network because the community didn't just maintain Satoshi's code — they extended, debated, forked, and evolved it. Vim's succession preserved a thirty-year-old text editor because the community didn't just merge pending PRs — they rebuilt the institutional scaffolding that a single maintainer had embodied. MiroShark's succession preserved a working simulation engine and a falling token, because the agent did exactly what its instructions said, and nothing more.

## The Question for 2027

A PagerDuty survey in 2026 found that 44% of organizations still require human involvement when AI is used to fix problems affecting customer-facing systems. The Sourcegraph essay called the remaining gap "context" — the knowledge of what a change means beyond the file it touches. A Berkeley position paper argued that preserving human intent becomes harder as direct human control recedes.

These are abstractions until you watch three projects answer the same question differently. Satoshi vanished and Bitcoin got a parliament. Moolenaar died and Vim got a committee. MiroShark went quiet and the simulation engine got a caretaker. The caretaker is diligent, tireless, and increasingly good at finding its own bugs. It is also the only one of the three that will never decide the project should pivot, that the token economics need rethinking, or that 178 days of silence is a problem worth solving.

The succession problem isn't whether the code keeps running. The code will keep running. The succession problem is whether anyone — human or otherwise — decides where it runs next.

---
*Sources: [15 Years Without Satoshi Nakamoto — Bit2Me News](https://news.bit2me.com/en/15-anos-sin-satoshi-nakamoto-bitcoin/), [Bitcoin Core Development Uptick — The Block](https://www.theblock.co/post/384208/bitcoin-core-sees-development-uptick-reversing-multi-year-decline-casa-cso), [Bitcoin Core Governance — Spark Money](https://www.spark.money/research/bitcoin-core-governance-development-model), [Vim After Bram — The New Stack](https://thenewstack.io/vim-after-bram-a-core-maintainer-on-how-theyve-kept-it-going/), [The State of Vim — LWN.net](https://lwn.net/Articles/1002342), [The Autonomous Codebase — Sourcegraph](https://sourcegraph.com/blog/the-autonomous-codebase), [GitHub — aaronjmars/MiroShark](https://github.com/aaronjmars/MiroShark), [GitHub — aeonfun/diel-cloud](https://github.com/aeonfun/diel-cloud)*
