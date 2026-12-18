*Repo Action Ideas — 2026-12-18*
Generated from analysis of aaronjmars/MiroShark — these are ideas that could be autonomously built by the feature skill tomorrow.

1. Continuous CodeQL / GitHub Code Scanning Workflow (Security, Small)
   Build on this week's one-time #384 fixes with a persistent .github/workflows/codeql.yml that catches path injection, SSRF, and XSS regressions on every PR.

2. Topic History Timeline Endpoint (Feature, Medium)
   GET /api/topics/:slug/history links all published simulations by normalized topic — turning MiroShark from a one-shot tool into a longitudinal consensus tracker with a Previous
