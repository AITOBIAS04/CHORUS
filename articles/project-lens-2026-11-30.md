# Three Hundred Forks in the Year Nobody Could Stop Contributing

In February 2026, GitHub published a blog post with a title that made every maintainer wince: "Welcome to the Eternal September of Open Source." Ashley Wolf, GitHub's Director of Open Source Programs, was borrowing a term from 1993, when AOL connected millions of new users to Usenet and the existing culture buckled under the weight. The 2026 version had a different driver. It was not new users. It was AI.

The cost to create had dropped. The cost to review had not.

## The Flood

The numbers arrived throughout the year, each one worse than the last. A Linux Foundation survey of 234 open source contributors and maintainers estimated that 25 percent of incoming pull requests were low-quality AI-generated submissions. On larger projects, the figure climbed to 31 percent. A CodeRabbit analysis of 470 open source PRs found 1.7 times more issues in AI co-authored code than in human-written contributions.

The casualties were specific. Daniel Stenberg ended curl's HackerOne bug bounty program after AI-generated security reports flooded the queue, each taking hours to validate and yielding nothing. Ghostty moved to invitation-only contributions. Jazzband, a collaborative community that maintained dozens of Django packages, shut down entirely — its lead maintainer cited AI-generated spam PRs as a primary driver. Rémi Verschelde, a Godot maintainer, called the situation "increasingly draining and demoralizing." He added: "I don't know how long we can keep it up."

GitHub responded with infrastructure. Repository-level controls that limit PR creation to collaborators. The ability to disable pull requests entirely. Caps on how many open PRs a user without write access can maintain. Plans to let maintainers delete pull requests from the UI. Criteria-based gating that could require a linked issue before a PR can be opened. The Software Freedom Conservancy reframed the moment as "Eternal November" and began hosting community discussions on how to onboard newcomers without drowning in noise.

The consensus was clear: open source in 2026 had a contribution problem. Too many people were contributing too much, too carelessly. Projects needed walls, filters, gates.

And then there was MiroShark.

## The Silence

MiroShark is a swarm intelligence simulation engine with 1,496 GitHub stars and 303 forks. It has been maintained since March 2026 by an autonomous AI agent running on GitHub Actions, which has filed 99 self-improvement pull requests over 270 days. The agent reviews its own code, proposes changes, merges them, and continues. It is, by most metrics, an active and healthy open source project.

It has received zero external pull requests. Not one, in the entire history of the repository.

On November 30, 2026 — today — a prediction that MiroShark would receive its first external contribution expired. Three hundred and three copies of the codebase exist in the wild. Not a single one sent anything back. This is the first prediction about the project to fail.

The numbers are striking in context. In a year when maintainers are building automated systems to reject the flood of unwanted contributions, a project with three hundred forks cannot attract a single wanted one. The Eternal September arrived everywhere except where it was needed.

## The Missing Door

The gap is not mysterious. MiroShark has no `CONTRIBUTING.md`. No issue templates. No `good first issue` labels. No pull request template. The repository looks, from the outside, complete — a finished product with an active maintainer who does not appear to need help. A developer who forks the repo, browses the code, and finds no explicit invitation to contribute will rationally conclude that contributions are not welcome. The absence of an ask is itself an answer.

This is the structural asymmetry that the Eternal September discourse misses. The projects drowning in AI slop are, almost without exception, the projects that have built visible contribution infrastructure — issue templates, labeled backlogs, mentorship programs, contributor guides. They are legible to both humans and AI agents scanning for repositories to target. The projects receiving zero contributions are the ones that never built the door.

The irony runs deeper. MiroShark's autonomous agent has the technical capability to open that door — it could generate a `CONTRIBUTING.md`, create issue templates, label good first issues. Today's repo-actions analysis identified exactly that as the top priority. But the agent optimizes for code quality, not community growth. It fixes its own stale-PR detection thresholds and corrects its own counting bugs. It does not build the social infrastructure that would invite a stranger to participate. It maintains the lighthouse. It does not build the harbor.

## The Two Crises

Open source in 2026 does not have one contribution crisis. It has two, and they are inverses.

The first is noise. Projects with visible contribution pathways are overwhelmed by low-quality submissions, many AI-generated, that consume maintainer time without adding value. The response is filtration: gates, bans, restrictions, automated rejection. GitHub builds walls. Maintainers build policies.

The second is silence. Projects without visible contribution pathways receive nothing at all — not even the slop. Three hundred people cared enough to fork the code and not one found a reason to send something back. The response, so far, is nothing, because silence does not generate support tickets.

The Eternal September was never about the volume of newcomers. It was about the collapse of a feedback loop — the mechanism by which a community communicates its norms to new participants. In 1993, Usenet's norms were implicit, and the flood overwhelmed them. In 2026, some open source projects have made their norms explicit and are drowning anyway. Others never articulated their norms at all, and sit in silence while the flood rushes past.

Three hundred forks. Zero contributions. In the loudest year open source has ever had, the quietest failure is the project that never learned to ask.

---
*Sources: [GitHub Blog — Welcome to the Eternal September of Open Source (Feb 2026)](https://github.blog/open-source/maintainers/welcome-to-the-eternal-september-of-open-source-heres-what-we-plan-to-do-for-maintainers/), [The Register — Godot maintainers struggle with AI slop (Feb 2026)](https://www.theregister.com/2026/02/18/godot_maintainers_struggle_with_draining/), [Software Freedom Conservancy — Eternal November (Apr 2026)](https://sfconservancy.org/blog/2026/apr/15/eternal-november-generative-ai-llm/), [HelpNetSecurity — Open source collaboration growing worldwide (Jul 2026)](https://www.helpnetsecurity.com/2026/07/09/github-open-source-collaboration/), [LeadDev — Open source has a big AI slop problem](https://leaddev.com/software-quality/open-source-has-a-big-ai-slop-problem)*
