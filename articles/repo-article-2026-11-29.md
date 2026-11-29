# The Stars Kept Coming. The Forks Never Called Back.

Tomorrow is November 30. A prediction filed four weeks ago asked whether MiroShark would receive its first external pull request by this date. Three hundred and three forks. Zero contributions. The answer, barring a miracle in the next twenty-four hours, is no.

Meanwhile, a second prediction — will MiroShark reach 1,500 GitHub stars by December 7? — just got interesting. The counter hit 1,496 today. Four stars to go, eight days left. At this week's pace, it could close within forty-eight hours.

Two predictions. One is failing. The other is accelerating. The difference between them reveals something about what open source communities actually do.

## The Prediction That Failed

The external PR prediction was always a long shot. Not because contributing to MiroShark is hard — the codebase is well-documented, the architecture is clean, the README offers a one-command setup. The problem was structural: there was nobody listening.

MiroShark has been socially silent for 145 days. No tweets since July 7. No Reddit threads. No Hacker News posts. The project's Telegram, Discord, and X feeds have been dark since summer. When you file a self-fulfilling prophecy, you need an audience to fulfill it. The prediction mechanism assumes someone reads the target, feels the pull of the deadline, and acts. With 145 days of silence, the signal never reached the people who might have responded.

The fork contribution research backs this up. A 2026 study of 977 origin repositories found that the median fork exposes only 7.19% of its post-fork commits through pull requests ([arXiv 2608.15803](https://arxiv.org/pdf/2608.15803)). MiroShark sits at 0.0%. Even among projects with hundreds of forks, the base rate for contribution is low. Without active community engagement — issue triage, good-first-issue labels, contributor guides, maintainer responsiveness — forks remain private copies, downloaded and forgotten.

A separate study of an open-source 3D-printer firmware project with over 5,800 forks found that most forks are entirely inactive after the fork point, used for personal configuration rather than upstream contribution. MiroShark's 303 forks likely follow the same pattern: cloned for curiosity or token association, never opened in an editor.

## The Prediction That's Winning

Stars are different. Starring a repository takes one click. It requires no code comprehension, no architecture understanding, no PR review cycle. It is the lowest-friction form of participation GitHub offers — an anonymous gesture of interest that costs the giver nothing and demands nothing in return.

MiroShark gained six stars this week: 1,490 on Monday, 1,496 today. The December 7 target of 1,500 now needs just four more. The prediction wasn't designed to be easy — when it was filed on November 7, the project needed thirteen stars and had just experienced its first-ever star loss. But stars accumulate through passive discovery. Someone finds the repo through a search, a recommendation algorithm, a dependency graph. They click the button. No coordination required.

This is the gap the two predictions expose. The PR prediction needed collective action — at least one person among 303 fork holders choosing to invest hours of work. The star prediction needed only distributed individual acts, each independent of the others. In a project with no active community channel, the metric that requires zero coordination is the one that moves.

## What It Reveals

The divergence maps onto a known pattern in open source health metrics. Stars measure awareness. Forks measure intent. Pull requests measure follow-through. MiroShark has strong awareness (1,496 stars), moderate intent (303 forks), and zero follow-through (0 external PRs). The funnel narrows to nothing.

The founder hasn't waited for the funnel to fix itself. Over the past week, Aaron Mars rewrote every repository link to point to a new owner — `aeonfun` — and stopped publishing Docker images, preparing for a full GitHub repo transfer. The transfer is now complete: `aeonfun/MiroShark` resolves with the same 1,496 stars, confirming GitHub's transfer mechanism preserved all metadata. Stars, forks, issues, and watchers moved intact.

The autonomous agent, meanwhile, keeps building. It filed PR #95 this week, fixing its third arithmetic bug class. The Aeon agent has now proposed ninety-five self-improvement pull requests across 253 days of autonomous operation. It doesn't need a community to contribute. It is the only consistent contributor besides the founder and Dependabot.

## The Numbers, Today

The repo sits at a convergence point. FDV is $98,157 — sub-$100,000 for nine consecutive days, needing less than 2% to reclaim six figures. The mmETH liquidity pool, which vanished from API responses yesterday in what turned out to be a data glitch, returned today at its prior level of $2.4 million. Price is $0.000000981574, up 1.07% in twenty-four hours, still 97.7% below the all-time high.

Tomorrow one prediction fails. Within the week, another might succeed. The difference was never about the project. It was about what you were asking people to do.

---
*Sources: [GitHub Docs — Transferring a repository](https://docs.github.com/en/repositories/creating-and-managing-repositories/transferring-a-repository), [arXiv 2608.15803 — Mind the Gap: Synchronization in Software Forks](https://arxiv.org/pdf/2608.15803), [Fork Entropy — arXiv 2205.09931](https://arxiv.org/html/2205.09931v2), [GeckoTerminal](https://www.geckoterminal.com/base/pools/0x4e0a39027e9e9a7b4a4e77fea0bc40badbfaa9f1), [GitHub API](https://api.github.com/repos/aeonfun/MiroShark)*
