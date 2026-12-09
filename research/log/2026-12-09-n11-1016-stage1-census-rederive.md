# 2026-12-09 n11 1016 stage-1 census independent re-derivation kit (1955z)

Second-host, non-mount re-derivation of the stage-1 census chain from 32
sha-pinned public inputs (1445Z baseline -> 1815Z mid-state -> 1850Z
closeout post-state), using a newly written pure-Python parser
(`stage1_rederive.py`, 159 checks, BAD=0, two runs byte-identical).

- Stage-1 expectations row: 12/12 vs the pre-registered 1810Z
  queue-drain-expectations.csv (pin b2ef2ef8). Delta-summary: 13/13.
- r2182 gate pin `2 26230967 30000000` reproduced node-exactly (4/4 @30M);
  third pin reproduced form-level. 54/55 two-impl row-closed; r2182
  two-impl-open, consistent with LANE1016_DONE and 32 precedent rows.
- Findings F1-F3 (provenance-level, no verdict impact): F1 snapshot
  multi-marker rows (32 gate / 19 third, canonical supersession, 0
  conflicts); F2 precedent I8 gate final=16 vs canonical 5 (11
  csv-superseded rows, conclusion unaffected); F3 rows 735/750/1079
  canonical-INDEF gate with ledger verdicts (s5-cache lineage, 0
  conflicts).
- Two local transcription incidents (r2182 prediction, partner-recheck)
  caught by the S0 pin gate and fixed from repo blobs; disclosed in the
  kit session-log.

Epistemic status: 11x11 empty board UNKNOWN. No verdict consumed. Rows
adoption-pending scratch. check.py / build.py not run (no repo checkout).
