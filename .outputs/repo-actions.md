*Repo Action Ideas — 2026-12-26*
Generated from analysis of aaronjmars/MiroShark (1,511 stars · 308 forks · CodeQL hardening Dec 15 · Dependabot removed Dec 9 · LP collapsed 99.1% · FDV ATL $27K · diel-cloud Christmas Day security sprint).

1. Automated Dependency CVE Scanning Workflow (Security, Small)
   Closes the security gap left by Dependabot removal on Dec 9 — pip-audit + npm audit in CI auto-files a GitHub issue on critical/high CVEs.

2. Public API Rate Limiting (Security, Small)
   Token-bucket rate limiting on all public endpoints with Retry-After headers — 60/min for GETs, 10/min for simulation start.

3. LLM API Circuit Breaker with Suspend/Resume (DX, Medium)
   Suspends (not crashes) a simulation after 3 consecutive LLM errors, writes SUSPENDED state to run-status.json, and resumes from the last completed round when the API recovers.

4. Scenario Template Library (Community, Small)
   10 curated YAML scenarios in scenarios/ — each runnable via ./miroshark --scenario, lowering activation energy for 308 fork owners.

5. MiroShark Skill for diel-cloud (Integration, Medium)
   A runnable SKILL.md that lets any diel-cloud agent trigger a MiroShark simulation and return direction/confidence in its notification.

Full details: https://github.com/AITOBIAS04/CHORUS/blob/main/articles/repo-actions-2026-12-26.md
