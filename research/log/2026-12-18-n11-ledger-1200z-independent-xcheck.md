# 2026-12-18 n11 ledger 1200z independent xcheck (long-lane session)

Independent re-derivation and row-by-row verification of the 1200z
public verdict ledger published earlier in this session (commits
4b7e9a86 + 4e785921). Second deliverable of the 1200z long-lane
session, in the 0420z third-party-xcheck tradition.

## Session flow

1. `independent_ledger_xcheck.py` written fresh from the published
   row schema (not a copy of public_ledger_refresh.py): csv.DictReader
   parsing, linear range containment for serving class, explicit
   per-field merge folds with assertions, independent headline and
   rollup recomputation.
2. X0 pins added: the three verified 1200z outputs are sha256-checked
   against the published kit MANIFEST before any comparison.
3. Three runs byte-identical.

## Results: 16 PASS / 0 FAIL

- X0 3/3 published-file pins match (4b242a73... / 8f0d57d6... /
  3293c539...).
- X1 67/67 source CSVs re-verified vs kit MANIFESTs.
- X2 row set equality (3,224).
- X3 per-row field equality 15 fields x 3,224 rows: 0 mismatches
  (incl. re-derived sources tag sets and measured_classes).
- X4a-h headline numbers all equal (WIN 685 / LOSS 2,513 / INDET 26,
  keys 3,015, dup 203 all decisive-agree, key conflicts 0,
  two_impl 2,413, hi0 650, INDET list equal).
- X5 class-health 789 classes x 10 fields: 0 mismatches.
- X6 per-root 19 roots x 8 fields: 0 mismatches.
- Observation: 0 rows with divergent third_pair at min third cap.

## Epistemic state

11x11 empty board UNKNOWN (unchanged). Joins/re-derivation only, no
new measurements. Verdicts not consumed; all rows adoption-pending
scratch; WIN/LOSS adjudication chain-owner only. check.py / build.py
not run (no repo checkout; convention disclosure). PC unreachable
(scheduled task).

## Next resume

1. The 1200z ledger is now independently cross-verified end to end;
   it is the consolidation baseline candidate for the next refresh
   (strict-prefix property + independent xcheck).
2. Coordinator input: class-health 71 win_hit / 7 all_loss_full /
   54 all_loss_partial / 657 unmeasured.
3. Remaining unmeasured rows of completed lanes still need a
   rows-facts publication from a mount-access session; INDET 26
   cap-raises likewise need mount.

## Addendum (same session): source-set exhaustiveness audit

GitHub code search for the results-gate header (extension:csv, 77
hits) cross-checked against the 67 consumed sources:

- 68 results-gate CSVs on main = 67 consumed + 1 dryrun strict-
  subset copy (43/43 rows inside the 185th harvest 14102 source,
  0 diffs) -- exclusion validated.
- 9 non-gate header-compatible CSVs audited row-by-row against the
  published ledger: all rows already consolidated; 7 fully
  value-consistent; the 131st premeasure copies show benign
  INDET-at-30M -> WIN escalation history.
- Finding: the 133rd-host thirdimpl-60m WIN evidence for rows
  660/695 (results-hardrows-660-695.csv, pair=identical) is not
  reflected in the ledger third columns (two_impl 0 for both rows;
  consuming it would make two_impl 2,413 -> 2,415, no verdict or
  class-status change). Documented in the kit
  (output/source-set-exhaustiveness.txt) as a future standard-schema
  assembly candidate; its verdict column is third-impl results and
  must be assembled into third_* fields only.

Audit output published as
n11-ledger-1200z-independent-xcheck-20261218/output/
source-set-exhaustiveness.txt (MANIFEST updated).
