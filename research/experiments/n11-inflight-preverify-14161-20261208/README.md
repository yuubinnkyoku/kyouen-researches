# n11 14161 lane in-flight preverify (read-only snapshot ~22:18Z): 37 done rows 6W/31L/0I re-derived BAD=0, 2 backward dupkey anchors node-exact (r5755=r1272, r5772=r583)

Read-only in-flight preverify of the class-14161 lane (rows 5738-5795,
58 rows; 220th staging; driver owned by the 20:59Z reclaim session,
claim `11a6e947`). This session is NOT the lane owner and did not
touch the driver or the lane directory (local cp -r snapshot only).
From-scratch parser, no code shared with the lane's own assembler.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class (including
14161) are UNKNOWN at all times. No verdict is consumed; all rows
remain adoption-pending scratch; WIN/LOSS adjudication is
chain-owner only. In-flight and pending rows are disclosed, not
verdict-claimed.**

## Snapshot result: PREVERIFY_BAD=0 (15/15 checks, 2 runs byte-identical)

- Pins 3/3 fleet: host_bin `36542394...`, third_impl.js `08ea958f...`,
  probe worklist `202992f5434aeeaa...`. Facts vs worklist 58/58
  (key+legal+serving_class 14161 uniform); per-row input CSVs 58/58
  field-exact.
- **37 rows fully measured at snapshot: 6 WIN [5740, 5742, 5745,
  5753, 5755, 5762] / 31 LOSS / 0 INDET; two-impl agreement 37/37**
  (gate 4-pass node-exact per row, third A/B node-identical at the
  resolving cap incl. the secondary counter; wall_s excluded).
- r5775 in flight (partial passes disclosed, excluded); 20 rows
  pending (5749+... see output for the exact list).
- k18cal: gate `88,0,15000000,2,2794769` x2 + third prefix
  `2,3206199,1825665` (fleet pins).
- Lane log: 9 driver generations, 211 SKIP, all 168 .err files
  0 bytes.

## Cross-segment duplicate keys: 4 backward groups, 2 CLOSED node-exact here

Intra-segment 0. Backward vs rows 1..5737: 4 groups (re-derived
independently from the pinned worklist):

- **r5755 = r1272 (class-12857): CLOSED node-exact.** r1272 (164th
  class-12857 lane, 193rd-kit publisher): gate WIN(1) @9,974,293 @15M
  + third WIN(1) @11,769,370 pair-identical. r5755 here: gate WIN(1)
  @9,974,293 + third WIN(1) @11,769,370 — identical down to the
  secondary counter (6,310,944) and ttOverwrites (7,575,066).
  Independent hosts/sessions; the dup group can close in the ledger.
- **r5772 = r583 (class-13758): CLOSED gate node-exact.** r583
  (143rd gate lane, gate-only): LOSS(2) @2,912,845 @15M. r5772 here:
  gate LOSS(2) @2,912,845 — identical; r5772 additionally contributes
  this key's FIRST third-impl measurement (LOSS(2) @3,337,342
  pair-identical), which becomes the node pin for any future
  re-measurement.
- **r5779 = r636 (class-14103): OPEN, forward obligation.** Ledger
  verdict for r636 is WIN(1); r5779 is pending in this lane. When
  measured, verdict must match and the r636 raw node pin (in its
  published kit) applies.
- **r5793 = r2771 (class-14171): OPEN, cross-lane, BOTH pending.**
  The 14171 lane (rows 2724-2779) is currently running on another
  host; r2771 not yet measured there (38/56 done at 22:17Z). Whichever
  side measures first sets the node pin for the other.

Forward vs rows 5796..end: 3 groups (partners 5844, 5902, 5960),
all unmeasured; obligations for their future measurers.

## Cap-asymmetry rows (6): 5740, 5742, 5753, 5757, 5762, 5763

Gate resolved at 15M but the third attempt at 15M hit the run limit
(or, for r5757, was aborted by a driver death leaving a 0-byte third
A file from the killed generation); the third A/B pair then resolved
at 30M. Compared verdict-only across caps per the ledger-v2 pair
rule; all six agree with their gate verdicts. r5757's 0-byte
`r5757.third.A.15000000` is disclosed as an honest operational
artifact (killed-generation residue; the resume generation went
straight to the 30M pair; verdict integrity 4-way corroborated by
gate 4/4, third pair, .done/.third.done and the log line).

## Files

- `preverify_14161.py` - from-scratch verifier (py_compile clean,
  exit 0, 2 runs byte-identical; mount paths documented inside).
- `preverify-output.txt` - full output, PREVERIFY_BAD=0.

check.py / build.py not run (repo not fully fetched; convention
disclosure). No knowledge item created or changed. User's computer
unreachable (scheduled task run).
