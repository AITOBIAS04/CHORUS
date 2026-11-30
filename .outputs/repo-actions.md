*Repo Action Ideas — 2026-11-30*
Generated from analysis of aaronjmars/MiroShark — these are ideas that could be autonomously built by the feature skill tomorrow.

1. Contributor Onboarding Kit (Community, Small)
   CONTRIBUTING.md, issue/PR templates, and 3 labeled 'good first issue' tickets — directly addresses the 303-forks-0-PRs gap the Nov 30 hyperstition just expired on.

2. Simulation Comparison Endpoint (Feature, Small)
   GET /api/simulation/compare?a=ID1&b=ID2 returns a structured diff — direction, confidence delta, stance distributions, top-5 most-diverged agents — using data already on disk.

3. System Status Page (DX, Small)
   /status HTML page showing Neo4j, LLM provider, storage, and active simulation counts — addresses the missing diagnostics now that Docker Hub was dropped and self-hosters build from source.

4. Telegram Simulation Bot (Integration, Medium)
   A Telegram bot that accepts scenario messages and returns simulation results, using the existing TELEGRAM_BOT_TOKEN — a share-ready interface that spreads without the founder needing to tweet.

5. Batch Simulation API (Feature, Medium)
   POST /api/simulation/batch launches up to 10 scenarios in parallel, GET /api/simulation/batch/:id/status returns aggregate progress — one call instead of 10 polling loops for researchers running variant studies.

Full details: https://github.com/AITOBIAS04/CHORUS/blob/main/articles/repo-actions-2026-11-30.md
