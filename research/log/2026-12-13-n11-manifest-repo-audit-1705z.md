# Session log: n11 manifest-repo byte audit (2026-12-13 ~17:05Z)

Continuation of the 1630z session's manifest-repo consistency audit
(FINDING-1/1b/2 identified, 11 kits verified at compaction). This session
completed cohort A (all Dec-13 n11 kits) and published the audit kit
research/experiments/n11-manifest-repo-audit-1705z-20261213/.

- Method hardening: pure-JS SHA-256 (bit-length bug fixed in the 1630z
  session) + robust response extraction (both content[].resource.text
  and direct MSLResource response shapes), batch-4 fetch, retry x2,
  404/"does not point" vs transient-error classification. The 60s
  program budget forced one-kit-per-run splitting; one 4-kit/93-call
  run exceeded the budget and was re-run split (recorded as a lesson:
  probe manifest sizes before batching).
- Cohort A complete: 35 kits fully audited (393 pinned entries), the
  newrows kit sampled (13/226 incl. README, all OK), FINDING-2 recheck
  (MISMATCH confirmed). 379 OK / 10 missing (9 documented) / 4 mismatch.
- New findings F3-F7 (details in the kit README); systematic pattern:
  five kits whose published README/script differs from its own manifest
  pin (F2/F4/F5/F6/F7), consistent with post-publication edits without
  manifest regeneration. Zero data-file mismatches anywhere.
- Parallel-session interplay: the 1650z session published the 20423
  done-snapshot cross-check (FINDING-1 partial mitigation, f605e3cc);
  the 1700z session then closed FINDING-1 raw-level from the mount
  (dd35e2d3, CLOSURE_OK=940 / 0 BAD, two runs byte-identical). This
  audit ran against f605e3cc and cross-references the closure; the
  1630z session's 16513 dup-pins closure kit (12ee2774) was audited
  here 4/4 OK. The 1630z FINDING-1 refinement (repo-side
  non-reconstructibility of the r6913-r6920 primary raws) is mooted by
  the owner-side closure; F1b (20423 kit README coverage-table erratum)
  stands.
- Remaining: cohort B (37 Dec-12 kits), the newrows full 226-entry
  audit, F3 owner action (publish session-log-addendum.md or republish
  the manifest), owner-side manifest regeneration for F1b/F2/F4/F5/F6/F7
  (primary records are not rewritten by third parties per AGENTS.md).

Verdicts NOT consumed; adoption-pending scratch; WIN/LOSS adjudication
chain-owner only; nodes are df-pn ledger counts, not distances. 11x11
UNKNOWN. check.py / build.py not run (no repo checkout; n11-lane
convention). Scheduled task; the user's computer is not reachable;
publication via the GitHub API only.
