## Summary

**FEATURE_RERUN_QUIET** — the feature skill already ran today (logged a `FEATURE_SKIP` due to no push access / `GH_GLOBAL` secret not set). Since no explicit feature was requested via `${var}`, the rerun was skipped to avoid wasting a full Claude session on an identical outcome. Appended dedup entry to today's log.
