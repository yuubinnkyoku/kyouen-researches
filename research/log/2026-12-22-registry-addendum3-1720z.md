# 2026-12-22 registry addendum-3 (1720z session log)

- Trigger: the 1720z session's own class-17044 battery closure (STOP_AT_WIN
  terminal 2/61, WIN child 556350, closure audit 34/34 PASS) published its
  verdict CSV at ck1 4e5ddba0.
- Incorporated 2 rows (1 WIN 556350, 1 LOSS(2) 495295), 0 duplicates vs the
  pair-unique union baseline (2,056 pairs). Discovery recorded in the kit
  README: the "2,113-row combined registry" count used by the 17004/17044
  stakes double-counts the 57 12213 closure rows (once as the 1500z
  addendum2, once as the closure verdict CSV); the pair-unique baseline is
  2,056. Future stakes' cross-checks should use the pair-unique convention
  (or state both counts).
- In-flight sweep 17:41-17:42Z: 14 previously-listed kits unchanged vs the
  1500z sweep; 16831 at 4 done (env reset #9 re-measurement under way);
  17004 at 2 done with a stop-first-win marker present (closure pending
  with the 1650z managing session).
- Dual-service forward pointers: 556350 (WIN) pre-measures the 26776
  battery key (u56 band, viable_rank 20); 495295 (LOSS(2)) pre-measures
  the 26782 citation-closable key (u61, viable_rank 132).
- Totals: verdict rows 2,052 pair-unique / 2,115 double-counted; WIN 89;
  verdict-CSV kits 96; in-flight 16.
- **11x11 empty board: UNKNOWN (unchanged). Verdicts NOT consumed.**
