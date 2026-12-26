# The Floor Vanished. The Code Didn't.

Five days ago, MiroShark's liquidity was $2.46 million. Today it is $21,000. The mmETH pool — the dominant pool, holding $2.4 million of that total — is gone from the API. No announcement. No migration notice. No post from the founder, who hasn't posted anything in 172 days. The price dropped 62% in a single day to $0.000000273, a new all-time low. Fully diluted valuation: $27,328. The token is down 98.2% from its May high.

What didn't vanish is the code.

## Christmas Day, Eighteen Commits

Over the past seven days, Diel Cloud — the agent framework that shares MiroShark's founder — received 18 commits from five contributors. Seven of those landed on Christmas Day alone: JUKI extending the secret-egress scanner to detect Go and Rust environment variable references, PowerShell web cmdlets, Python http.client exfiltration, and DNS egress via ping and traceroute. A contributor named n00b-bot-rgb fixed the MCP server's harness acceptance for droid and qwen. The founder bumped Remotion dependencies.

On December 23 and 24, Napoleon shipped eight fixes to the chain runner, the scheduler, and the state ledger — the kind of infrastructure plumbing that only matters if the system is real and people are running it. A new contributor, chosen-141, opened two PRs for cron validation and config checking. Dan submitted a community skill pack. The repo now has 807 stars, 341 forks, and multiple external contributors actively opening pull requests on holidays.

MiroShark, meanwhile, has not received a commit since December 15. Its last non-automation commit was a CodeQL fix. Zero open pull requests. Zero open issues. Zero external contributions in nine months of existence. The 1,511 stars keep accumulating at their slow, steady pace — five more since last week — measuring nothing about the health of the project beneath them.

## What $21,000 Means

The liquidity collapse is not a rug pull in the classic sense. No one withdrew funds from a time-locked contract. The mmETH pool, which held the vast majority of MiroShark's visible liquidity, simply stopped appearing in the API response between December 21 and December 26. Whether it was removed, migrated, or hit by a data-layer failure, the effect is the same: a token that already struggled with sub-$1,000 daily volume on some days now has a total visible liquidity of $21,106. That is roughly 1.4% of what it had five days ago.

The timing is notable. December 21 was the last token report before the holiday gap — price at $0.000000806, LP at $2.46M, everything tracking its usual slow bleed. By December 26, the price had cratered and the liquidity backing it had evaporated. The 109 buys and 47 sells in the past 24 hours produced $29,434 in volume, the highest in weeks, driven by panic and perhaps by the same mechanical seller that has been extracting in hourly intervals since at least November.

## The Divergence Everyone Knows About

This is not unique to MiroShark. Across crypto, the gap between development activity and token price has become a defining pattern of late 2026. Internet Computer trades 99.7% below its all-time high while logging 200+ daily commits, the third highest in the industry by Santiment's count. Keep Network is 98% below ATH with an active DAO still voting on protocol changes. Market-wide, weekly crypto commits have fallen 75% from their peak — from roughly 871,000 to 218,000 — but the projects that survived the cull are still shipping.

What makes MiroShark unusual is that the development didn't survive. The project with 1,511 stars is silent. The project with 807 stars, the one the founder actually works on, is where the building happens. The token was always priced against the wrong repo.

## What's Left

Here is what MiroShark has at the end of 2026: a simulation engine that works, a Hugging Face dataset, documentation in six languages, and a GitHub star count that will probably keep climbing. It does not have a contributor community, a liquidity floor, a social presence, or a reason to believe any of those are coming back. The FDV-$100K prediction needs a 266% recovery in five days. The price-doubling prediction needs to clear a target that is now nearly seven times the current price, from a base that just lost 99% of its liquidity.

Diel Cloud has something simpler: people writing code on Christmas. Secret scanners learning new languages. Infrastructure getting fixed because someone noticed it was broken and that bothered them enough to open a PR during the holiday week.

The liquidity floor was always an abstraction — a number on a screen backed by a pool that could disappear between one API call and the next. The commits are concrete. Someone typed them. Someone reviewed them. Someone merged them on December 25 because the work mattered more than the day.

The floor vanished. The code didn't. That's the whole story.

---
*Sources: [GitHub — aaronjmars/MiroShark](https://github.com/aaronjmars/MiroShark), [GitHub — aeonfun/diel-cloud](https://github.com/aeonfun/aeon), [DexScreener — MiroShark](https://dexscreener.com/base/0xd7bc6a05a56655fb2052f742b012d1dfd66e1ba3), [8 Crypto Projects Down 95-99% From ATH But Still Building — KuCoin](https://www.kucoin.com/news/flash/8-crypto-projects-down-95-99-from-ath-but-still-building), [Developer Activity Surges Despite Volume Downturn — MyToken](https://mytoken.io/news/506663), [Slow Liquidity Drain Scams — arXiv 2503.04850](https://arxiv.org/html/2503.04850v2)*
