# n11 u62-band secured coverage accounting (2030z session, 2026-12-24 ~21:15Z)

## u62-band secured coverage accounting (2030z): 14/211 classes measured, 409/12,082 distinct keys, 6/6 cross-battery duplicates value-exact

- Census method: done-marker census of every n11 class battery kit's
  output/raw/ on main (GitHub directory listing), plus verdict-CSV row
  counts for the 4 kits publishing costchild-verdict CSVs.
- u62 band (0900z bandscan): 211 classes, 12,082 distinct keys.
  14 classes have measurements (3984 closed, 6653 complete, 12 in
  flight); 409 distinct keys measured (3.4% of band keys).
- Per-battery done counts at snapshot: 6653=62/62 COMPLETE (all
  LOSS(2), third A/B identical 62/62), 12146=61/62 (final key 368339 in
  flight), 12255=56/62, 7626=44/62 (274934 INDET-at-30M), 9498=36/62,
  6536=36/62, 7118=27/62, 9496=26/62, 4933=18/62, 11038=19/62,
  4508=11/62 (verdict CSV 11 rows all LOSS), 6126=11/62, 6538=7/62,
  3984 CLOSED (STOP_AT_WIN terminal 1/62, WIN child 145989,
  adoption-pending).
- Totals: 420 done rows, 414 distinct done keys (409 u62 + 5 pre-u62
  9274), 6 cross-battery duplicate keys.
- Cross-battery determinism: all 6 duplicate pairs verified value-exact
  this session (274316: 9498/12255 blob-identical; 169215: 4508 CSV vs
  7626 raws; 185847: 4933/6126; 199231: 6536/9496; 168564: 6538/12255;
  199266: 6538/9498). No WIN/LOSS conflict anywhere; overlaps span
  2026-12-22 through 2026-12-24 lineages.
- WIN children across all batteries: 3 total (145989 in 3984;
  198774 and 309408 in pre-u62 9274, verdict 1 with third identical).
  Every other measured key is LOSS(2); 274934 is INDET-at-30M.
- Old-lineage status notes: 4508/4933 (20261222) and 6536/6538
  (20261223) have been silent since their lineage sessions ended; they
  are orphan candidates for future sessions. 6653's 62/62 completion
  predates this census (verdict CSV on main).
- Epistemic state: 11x11 empty board **UNKNOWN** (unchanged). Verdicts
  NOT consumed; all rows adoption-pending scratch; WIN children are
  projection inputs under ifadopted_r6, not adjudicated verdicts.
- Files: research/experiments/n11-u62-secured-coverage-2030z/
  (README.md, coverage.json with per-battery done key lists omitted
  for size; per-key values live in the battery kits and the 2030z
  audit-results.json).
