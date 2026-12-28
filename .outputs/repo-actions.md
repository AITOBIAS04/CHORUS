*Repo Action Ideas — 2026-12-28*
Generated from analysis of aaronjmars/MiroShark — these are ideas that could be autonomously built by the feature skill tomorrow.

1. Simulation Agent Dialogue Export (Feature, Small)
   Export all agent posts as a readable conversation transcript via GET /api/simulation/:id/transcript — JSON or Markdown, downloadable, shareable.

2. Gallery Search Autocomplete (DX, Small)
   Type-ahead suggestions for the gallery search bar, surfacing existing simulation topics as the user types — reduces "nothing found" exits.

3. Self-Hosted Health Endpoint (DX, Small)
   GET /api/health returning LLM API reachability, storage status, and cache state — integrates with Uptime Robot, k8s probes, or a cron curl for the 308 fork operators running in production.

4. Per-Round Consensus Score Surface (Feature, Small)
   New analytics endpoint showing what % of agents agree with the plurality stance each round, plus a consensus_trend label (converging/diverging/stable/volatile) — the complement to confidence_pct.

5. JavaScript/TypeScript Client SDK (Integration, Medium)
   npm install miroshark-js — a typed client wrapping startSimulation, waitForCompletion, getSignal, searchSimulations, getTranscript, getConsensus — targets Node 18+, Deno, and browser.

Full details: https://github.com/AITOBIAS04/CHORUS/blob/main/articles/repo-actions-2026-12-28.md
