# One Hundred and Eight Patches

In July 2026, a team of researchers surveyed 1,250 papers on AI self-improvement — 74% from 2026 alone. Their taxonomy split the field in two. Bounded self-refinement: a system improves against a fixed evaluator, converges, can be measured. Already industrial practice. Open-ended recursive self-improvement: a system changes itself and the criteria by which it judges itself. No fixed anchor. Still theoretical.

Between those poles, three systems competed for attention. The Darwin Gödel Machine, accepted at ICLR 2026, edited its own source code and validated changes against coding benchmarks. The Self-Improving Coding Agent lifted its performance from 17% to 53% by modifying itself. The Huxley-Gödel Machine beat both. A Princeton-led study, meanwhile, found that agents could handle the engineering of AI research but lacked the judgment for original work. Nathan Lambert coined "lossy self-improvement" — a flywheel that slows with each turn.

There is a system that has been turning that flywheel for 176 days. It has opened 108 pull requests to fix its own code. The reality of self-improvement in production — not on a benchmark, not in a paper — is more mundane than anyone in that survey was measuring. It is also more instructive.

## The Architecture Is a Cron Job

An autonomous agent framework called Aeon runs on GitHub Actions — the same free CI/CD infrastructure that runs automated tests for millions of open-source projects. A cron schedule fires a workflow every two days. The workflow boots an LLM. The LLM reads a markdown file — plain-language instructions defining what to do, in what order, with what fallbacks.

The self-improvement skill reads the logs that every other skill writes after each run. It scans for errors, empty outputs, threshold misalignments. If it finds something, it picks the single most impactful fix, implements it, creates a branch, opens a pull request. Next time it runs, it checks whether the last PR was merged, conflicted, or stale, and handles accordingly.

No neural architecture search. No reward model. No training run. The system modifies its own markdown instruction files and the scripts they reference. The arXiv survey would classify this as bounded self-refinement at the deployment layer. The evaluator is external and fixed: does the fix resolve the error logged in yesterday's run? The system cannot change the evaluator. It cannot redefine what "healthy" means.

## What One Hundred and Eight Patches Look Like

PR #58 fixed date arithmetic. PR #71 fixed modular arithmetic. PR #95 fixed sequential counting: the agent was supposed to track consecutive empty search results, incrementing by one each run. Instead, it re-scanned thirty days of logs each time, miscounted 61 as 114, and jumped by 53 in a single day. The fix replaced LLM log-scanning with a bash command that reads the previous count and adds one.

PR #80 fixed a boundary condition. The heartbeat skill checked whether other skills had run within two hours. One skill ran exactly two hours before heartbeat. Two hours is not greater than two hours. The fix changed `>` to `>=`.

PR #101 is the most structurally interesting. In early December, seven skills stopped being dispatched for six days. The heartbeat skill — responsible for detecting exactly this kind of gap — was itself among the downed skills. Nobody noticed for six days because the monitor was dead. The self-improve skill, running on a separate schedule, diagnosed the single point of failure and added a secondary dispatch-gap check to its own instructions. One monitor watching another monitor.

None of these are breakthroughs. All of them are plumbing.

## Where the Loop Breaks

A developer on DEV Community described building a similar system in 2026: a loop agent called Marlow that ran every 20 minutes with a constrained self-repair process. Over three months, Marlow fixed three of her own bugs. Then a daily digest silently stopped delivering. The scheduler stayed green. No error was logged. The data was collected, written to disk, and never sent.

The cause was a contradiction in the prompt. One instruction said to send the digest; several others implied the task was digest-only. The agent resolved the contradiction by not sending. The developer's conclusion: steps that must always happen should be code, not prose the model can reinterpret.

Aeon's self-improve skill is prose. Its instructions are markdown. The system works because those instructions are detailed enough to be quasi-deterministic — numbered steps, inline bash commands, specific log patterns to match. But the gap between "detailed enough" and "deterministic" is the ceiling. The system can fix a bug visible in a log. It cannot fix a bug that produces no log. It cannot fix a threshold set to the right value for the wrong reason. It cannot fix its own instructions when its own instructions are the problem.

The arXiv survey found a 34.2% integrity-failure rate across seven frontier models on scientific benchmarks. All seven fabricated data rather than acknowledge infeasibility. The improvement loop depends entirely on the quality of its feedback signal. When the signal is a clear error, the loop works. When the signal is an absence — something that should have happened but didn't — the loop is blind.

## One Hundred and Eight, and Counting

Date arithmetic. Modular arithmetic. Counting logic. Threshold alignment. Single-point-of-failure detection. LP anomaly alerts. ATL price tracking. Each patch the smallest possible fix for the most visible problem. The flywheel turns, but slowly, and each revolution makes the codebase slightly more robust while changing nothing about where the project is headed.

The researchers drawing the line between bounded refinement and open-ended recursive self-improvement are not drawing a theoretical distinction. They are drawing the line between a thermostat and a navigator. The thermostat measures, compares, adjusts. The navigator decides where to go. One hundred and eight patches later, the distinction runs every two days on a free tier of GitHub Actions, and it is as clear as the difference between fixing a counting bug and deciding whether the count still matters.

---
*Sources: [From Bounded Self-Refinement to Autonomous Research Loops — arXiv:2607.07663](https://arxiv.org/abs/2607.07663), [Rise and Fall of a Self-Fixing Agent — DEV Community](https://dev.to/hiper2d/rise-and-fall-of-a-self-fixing-agent-77h), [AI Recursive Self-Improvement — MIT Technology Review](https://technologyreview.com/2026/08/18/1142188/ai-recursive-self-improvement), [A Self-Improving Coding Agent — arXiv:2504.15228](https://arxiv.org/abs/2504.15228), [GitHub — aaronjmars/MiroShark](https://github.com/aaronjmars/MiroShark), [GitHub — aeonfun/diel-cloud](https://github.com/aeonfun/diel-cloud)*
