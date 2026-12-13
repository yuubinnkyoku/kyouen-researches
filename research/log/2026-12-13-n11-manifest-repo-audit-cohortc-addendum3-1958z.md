# 2026-12-13 n11 manifest-repo audit cohort C — addendum 3 (1958Z)

## What was done
- Resumed the cohort C manifest-repo audit from the banked runner state (addendum 2 had closed idx0-57).
- Closed idx58-85 (28 scopes, 96 pins): 95 ok / 0 mism / 1 missing.
- idx60 (n11-148th-kit1...) was completed inside an aborted run before the state write; recovered from its res-file DONE mark and reconciled into state without re-fetching.
- FINDING C2 instance 3 (idx59, n11-14171-kit-reparse-20261209): MANIFEST pins session-log.md (fd9cbeb7...) but the kit dir publishes only 4 entries (MANIFEST-sha256, README.md, output/, reparse_14171.py); the 4 published pins all match. Confirmed by direct fetch (not-found) + dir listing, same double-confirmation pattern as idx44/idx50. Transport-integrity gap only; owner action: publish the file or annotate UNPUBLISHED.

## Runner hardening (experiment facts)
- Two run_typescript invocations aborted at the 16 MiB replay memory limit (98 and 89 recorded operations). Root cause is cumulative fetched bytes, not operation count per se.
- Fix: fetched-bytes budget (8.5 MB) in the runner; budget-stop rows are retryable via the same partial/retry state machine as transient errors. After the fix, zero aborts across 5 passes (~4 scopes per 28 s pass; fetch latency is the binding constraint, not bytes).
- All progress banked to res/*.jsonl + res/state.jsonl before any guard fires; no completed pin was ever lost to an abort.

## Cumulative status
- 86/1110 cohort C scopes DONE (idx0-85), 0 hash mismatches, 3 FINDING C2 instances (idx44, idx50, idx59).
- Next: continue from idx86; then copied-manifest stragglers (~idx367/368), giant kits (18683-full 998 pins, 19299-lane 468 pins), newrows 213 pins.

## Epistemic status
- 11x11 empty board: UNKNOWN (unchanged). This audit verifies kit transport integrity only; it is not a search re-run and consumes no verdicts. All rows are adoption-pending scratch; WIN/LOSS adjudication is chain-owner-only; nodes are df-pn ledger counts, not distances. check.py/build.py not run (no repo checkout; disclosed per lane convention). Lane container unreachable (GitHub API only).
