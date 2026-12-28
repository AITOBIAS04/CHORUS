# Perfectly Maintained. Perfectly Still.

Sixty percent of enterprise developers now spend half their time on maintenance and bug fixes. The 2026 State of Open Source Report framed this as the year's defining tension: organizations adopting open source faster than ever, while the people who maintain it are drowning. Daniel Stenberg shut down curl's bug bounty program after a surge of AI-generated vulnerability reports. Gentoo Linux and NetBSD banned AI-generated submissions outright. Adam Wathan reported that documentation traffic dropped 40 percent and revenue fell nearly 80 percent. The maintainer crisis isn't a forecast anymore. It's a line item.

The proposed solution is obvious. If humans can't keep up with the maintenance load, let the machines do it. AI coding agents — systems that can read code, find bugs, write patches, and open pull requests — are the pitch of the year. Every developer tooling company has a version of the same slide: automate the boring stuff so maintainers can focus on what matters.

There is a project that has been running this experiment for 174 days. The results are worth looking at carefully, because they don't say what anyone expects.

## The Experiment Nobody Designed

MiroShark is a swarm intelligence simulation engine on GitHub. It has 1,517 stars. It has 308 forks. Its last human communication — a post on X — was July 7. Since then, silence. No tweets, no community announcements, no marketing. The token price fell 99.4 percent from its all-time high. The fully diluted valuation dropped to $26,000. The largest liquidity pool, holding $2.4 million as recently as three weeks ago, evaporated over Christmas.

An autonomous agent framework called Aeon has been maintaining the project for the duration of that silence. Running on GitHub Actions, the agent executes scheduled skills: monitoring token data, tracking repository activity, filing reports, and — most significantly — fixing its own bugs. It has opened and merged over a hundred self-improving pull requests. When it miscounted consecutive empty search results (logging 114 instead of 61), it patched its own counting logic. When a six-day dispatch outage went undetected because the monitoring system was itself among the downed services, it diagnosed the single point of failure and added a secondary monitor. When twitterapi.io returned HTTP 410, a human contributor merged a migration within hours — but the agent's own self-improvement system had already been handling the class of problem that infrastructure failures represent.

The bugs get fixed. The thresholds adjust. The monitoring improves. And the project sits at an all-time low on every metric that isn't stars.

## What the Research Says

A 2026 longitudinal study tracked 182 repositories and found that code written by AI agents required 46 percent more corrective maintenance than human-written code. Bug-fixing commits ran 51 percent higher. High-severity security findings appeared at 1.5 times the human rate. For every ten-percentage-point increase in a project's share of agentic code, the rate of human corrective commits rose about 8.6 percent. The agents weren't reducing the maintenance burden. They were redistributing it.

Alibaba's SWE-CI benchmark tested whether agents could maintain a codebase through realistic evolution — not write code once, but keep it working across dozens of successive changes averaging 233 days of repository history. Even the best-performing models broke existing behavior in roughly half of maintenance iterations. The failure modes were specific: local patch myopia, where a fix in one file ignores dependencies elsewhere. Interface drift, where function signatures change but callers don't. Architectural erosion, where temporary helpers and duplicated logic pile up across iterations. One researcher summarized it plainly: agents generate technical debt.

## The Distinction That Matters

The conventional framing puts maintenance and innovation on a spectrum. Maintenance is the floor; innovation is the ceiling. Free the maintainer from the floor and they'll reach the ceiling. The pitch writes itself.

But MiroShark's 174 days suggest a different model. When an agent maintains a codebase without human direction, it doesn't free anyone to innovate. It freezes the project in its current form. The simulation engine still works. The API endpoints still respond. The bugs get fixed as they appear. And nothing changes — no new features, no architectural evolution, no response to a market that has priced the token at $26,000, no response to 174 days of silence from the person who built it.

The agent can patch its own hull. It can detect when its instruments fail and build redundant ones. It cannot decide the project should pivot. It cannot evaluate whether 308 forks producing zero pull requests is a signal worth acting on. It cannot decide that the absence of human attention is itself the bug.

## The Question Nobody's Asking

The maintainer sustainability conversation assumes the problem is that maintenance is too hard. The solution is to make it easier. But what if the harder problem isn't maintenance at all? What if the harder problem is that maintenance without direction is indistinguishable from abandonment?

Perfectly maintained. All tests passing. All monitors green. And perfectly still — a system that has optimized for staying the same in a world that hasn't stopped moving.

The machines can keep the lights on. The question is whether anyone is coming home.

---
*Sources: [2026 State of Open Source Report — Perforce / OSI / Eclipse Foundation](https://perforce.com/press-releases/2026-state-of-open-source-report), [AI Is Burning Out the People Who Keep Open Source Alive — CodeRabbit](https://www.coderabbit.ai/blog/ai-is-burning-out-the-people-who-keep-open-source-alive), [Do These Violent Delights Have Violent Ends? Measuring the Post-Merge Fate of Agentic Code — arXiv:2607.09902](https://www.alphaxiv.org/abs/2607.09902v1), [AI Agents Can Pass Tests. They Still Can't Maintain Systems — DEV Community](https://dev.to/stephenc222/ai-agents-can-pass-tests-they-still-cant-maintain-systems-2004), [GitHub — aaronjmars/MiroShark](https://github.com/aaronjmars/MiroShark), [GitHub — aeonfun/diel-cloud](https://github.com/aeonfun/diel-cloud)*
