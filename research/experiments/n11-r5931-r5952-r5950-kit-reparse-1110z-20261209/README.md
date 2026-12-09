# n11 3-kit second-session re-parse: r5931 + r5952 + r5950 battery CLOSED kits (2026-12-09 ~11:10Z)

Independent re-parse, from primary materials, of the three battery
CLOSED kits published by the 09:13Z-10:2xZ session:

| kit | publication commit | row | verdict |
| --- | --- | --- | --- |
| n11-r5931-third60m-battery-closed-20261209 | 89859915 (09:41:39Z) | r5931 | third WIN(1) @31,921,560 @60M A/B node-identical == gate WIN(1) @26,656,768 @30M |
| n11-r5952-third60m-battery-closed-20261209 | 616fb772 (09:41:50Z) | r5952 | third LOSS(2) @35,827,250 @60M A/B node-identical == gate LOSS(2) @29,529,339 @30M |
| n11-r5950-indef100m-battery-closed-20261209 | 216f91f6 (10:10:50Z) | r5950 | gate LOSS(2) @36,145,025 @100M 4/4 node-exact + third LOSS(2) @42,860,613 @100M A/B node-identical |

This session is a DIFFERENT session from the publisher (third-party
role). The verifier `reparse_3kit.py` is an independent implementation;
the kits' own verifiers (verify-third60m-r5931.py, -r5952.py,
verify-r5950-100m.py) were NOT imported or executed.

## Result

**REPARSE_OK=68 / REPARSE_BAD=0**, two runs byte-identical
(output/reparse-output.txt, output/reparse-output-run2.txt).

Highlights of what was independently confirmed (per kit):

- Q1: every MANIFEST-sha256 pin recomputed byte-exact (9 + 9 + 18).
- Q2: every kit copy byte-identical to the knowledge-mount originals
  (`_r5931-third60m-battery/`, `_r5952-third60m-battery/`,
  `_n11-r5950-indef100m-battery-20261209/`, and the 14170 lane input
  csvs) - 8 + 8 + 19 pairs, 0 mismatches.
- Q3: verdicts re-derived from the raws with an independent parser:
  third A/B pair node-identity on fields 1-8,10- (walls excluded),
  status clean, nodes < cap (decisive, not runlimit); r5950 gate
  4/4 node-exact at 100M; .done / .third.done line consistency.
- Q4: two-impl agreement re-derived (gate result == third result for
  all three rows); third/gate node ratios 1.1975 / 1.2133 / 1.1858
  (family band ~1.18-1.22); lane 30M context re-read (r5931/r5952
  third runlimit:cap INDET at 15M/30M, r5950 full-INDET - battery was
  required for all three).
- Q5: worklist facts re-derived from the pinned probe-worklist
  (202992f5434aeeaa): key/legal/serving class 14170 for r5931
  (1152921504606851104:68719476738, 104), r5952
  (1152991873351024672:68719476738, 108), r5950
  (1152939096792891424:68719476738, 109); **all three keys unique in
  the 63,758-row worklist (no dupkey partner, 1 occurrence each)**.
- Q6: engine pins re-verified (third_impl.js 08ea958f fleet pin in all
  three kits; k18.input.csv 40a6aa78 and host_bin 36542394 for r5950).
- Q7/Q8: battery.log generation histories re-parsed (2 generations
  for r5931/r5952 with RECONSTRUCTED banner + A SKIP + BATTERY_END;
  3 generations for r5950 with banner + ALL_COMPLETE, all START lines
  pinning bin=36542394 + third=08ea958f); prereg-before-launch
  ordering re-checked (50e3bdec 09:08:16Z < BATTERY_START 09:08:25/26Z;
  818ab425 09:16:46Z < 09:16:57Z; commit timestamps are GitHub
  records from list_commits).
- Q7 (r5950): k18cal re-derived == fleet-standard values (gate pair
  LOSS(2) @2,794,769 @15M node-identical, third LOSS(2) @3,206,199,
  second 1,825,665, ttOverwrites=66,792) - cross-battery determinism
  consistent with the 249th-collision re-parse record.
- Q8/Q9: kit verify-output.txt == verify-output-run2.txt
  byte-identical in all three kits (the publishers' 2-run claims hold
  at blob level: identical git blob SHAs), and the kits' headline
  numbers agree with this re-derivation.

## Provenance of the re-parse inputs

- Kit files were fetched from main AT the publication commit
  (get_file_contents sha=89859915 / 616fb772 / 216f91f6; 2nd
  transport). kit-pins.txt records the git blob SHA1 of every fetched
  file (51 files); all staged copies were re-hashed locally and their
  computed git blob SHAs match the download markers (0 mismatches).
- Mount originals and 14170 lane raws were read directly from the
  knowledge mount (paths in reparse_3kit.py).
- Checker-side bugs found and fixed during development (disclosed):
  ISO-vs-time-only timestamp comparison and comma-separated number
  matching in the verify-output cross-check; 4 initial FAILs were
  both checker-side, no kit defect found.

## Epistemic state

Standard 11x11 empty board, 19 roots, two-stone root {60,27},
third-move {100,108}, S2, and all closure classes (14170 included)
remain UNKNOWN at all times; verdicts not consumed; all rows remain
adoption-pending scratch; WIN/LOSS adjudication is chain-owner only;
nodes/wall_s are df-pn bookkeeping, not game outcomes or distances;
check.py / build.py not run (no repo checkout, customary disclosure);
computer unreachable (scheduled-task run).
