# audit-backtrack-round25 — task-114 independent audit

Scratch-only, gitignored audit of tracked `research/experiments/w37-partial-general-round24-20261227`
(a21/a22 certificates) and, as an addendum, concurrent scratch
`scratch/partial-a23-round25/`. No commits, no tracked edits; only new files here
(273 KB before README/REPORT, far under 100 MB).

## Result

**No soundness bug or numeric discrepancy found.** All independent checks passed:

- Geometry regenerated from the F7 symplectic form equals tracked and scratch
  `geom.txt` byte-for-byte; lines 0/1/13/19 and pencils confirmed.
- WLOG normalization independently reproduced with explicit symplectic
  transvections and sympy: |G|=138,297,600; stabilizers 345,744 → 6,174 → 126 → 3;
  K1 orbit of line13 = C1 (49), K2 orbit of line19 = C2 (42); line and ordered-pair
  orbits 400 and 22,400. Hence `P0=line0`, `N∋{1,13,19}` is WLOG for every a≥8.
- C/D/N decomposition checked in both directions; C++ source audited for pruning,
  recursion remainder, dmask zeroing, foundP line0, counters, races, overflow and
  labels. Both `exactCoverN` early tests are sound necessary conditions (not
  sufficient); the Rec engine is only entered after them.
- Independent single-thread C++ enumerator (`indep_enumerator.cpp`, std::bitset,
  geometry-derived tuples) **reproduces all eight reported fields on 12/12 rows
  for each of a21, a22 and a23 — 36/36 rows, zero mismatches.** Sample = indices
  0,4,7,6278,6320,7890,9219 plus seeded-random 4079,2264,12042,3917,7323
  (`random.Random(20261227)`). a24 control counts and exact P/N lists including
  line0 match; a20 idx4/7/7890 match round23 fixed-binary rows. On the sample,
  bypassing early rejects explored 8,298 (a21) / 54,292 (a22) rejected calls and
  found 0 solutions, consistent with necessity.
- Independent raw-row aggregation for a21/a22 confirms every row complete, capped0,
  found0, exactCalls0, exactNodes0, with totals equal to summaries/logs/summary
  JSON: a21 nodes 14,270,914,021, leaves 270,018 (k20 new 215,712), Dleaves
  2,050,902, invocations 2,266,614; a22 nodes 15,270,782,727, leaves 1,345,806
  (k21 new 1,075,788), Dleaves 14,218,344, invocations 15,294,132.
- All 21 SHA256 entries in round24 `results_summary.json` match; headline
  source/exe/raw/final hashes match README/REPORT; determinism sample rows match.
- Scratch a23 addendum: complete 16,807 rows, homogeneous 16-thread binary, nodes
  16,191,092,792, leaves 4,399,290 (new k22 3,053,484), Dleaves 67,606,812,
  invocations 70,660,296, exactCalls/exactNodes/capped/found all 0. Raw/final/
  source/exe hashes match its summary; source diff from round24 is only comments,
  geometry path and a23 mode dispatch; independent sample 12/12 matches.

## Warnings (not defects)

- Scope is disjoint-side partial-spread trades as defined/normalized in round22:
  solver constructs P∩N=∅; broader overlap-allowed trades reduce to smaller
  disjoint subtrades but the global bound also relies on prior a≤20 exclusions.
- Computational certificate, not formal proof (no DRAT/LRAT/Lean). Full 16,807
  rows were not independently re-enumerated; samples+controls+source audit+raw
  invariants+hashes support them. Binary was not recompiled byte-identically.
- Positive-control counts truncate at first solution (`found` early return);
  irrelevant to negative runs where found stays false.
- `exactCalls=0` means zero calls passed early tests into Rec, not zero invocations.
  `exactNodes` counts expanding nonterminal Rec calls.
- Geometry path is hardcoded to scratch layout; `geom.txt` is not in the 21-file
  hash manifest, but tracked/a23/regenerated all share SHA256
  `2678e285910db2c48095f564863e23ef72d566c9ebb955ef51234c5c3fb63d88`.
- a23 evidence was scratch-only at audit time; no tracked statement was altered.

## Files

- [REPORT.md](REPORT.md) — full methods, tables, proof sketch, warnings, scope.
- `indep_enumerator.cpp` / `.exe` and `indep_*.tsv` — independent implementation
  and raw rows (`a21_rows`, `a22_rows`, `a23_rows`, `a20_controls`, `a24_control`,
  `a21_noearly`, `a22_noearly`).
- `audit_assets.py` → `audit_assets_report.json`; `audit_a23.py` →
  `audit_a23_report.json`; `compare_rows.py` → `independent_row_comparison.json`.
- `normalization_check.py` → `normalization_check_result.json` / `.log`.
- `geom_regenerated.txt` — independent geometry dump.

Verdict: suitable as strong computational negative evidence for normalized
partial-spread trades a21/a22/a23 conditional on the scope above; do not cite as
a formal proof or unconditional classification.
