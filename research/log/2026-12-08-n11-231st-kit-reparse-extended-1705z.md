# 2026-12-08 n11 231st kit re-parse EXTENDED addendum (race disclosed, REPARSE_BAD=0)

Session: 2026-12-08 ~16:41Z long-term-lane session (231st-kit
extended re-parse; no lane drivers run by this session). Published
~17:05Z.

## Context and race

The 231st host kit (class-23966 closeout, 1 WIN r2142 / 54 LOSS /
0 INDET, published 15:45-15:47Z by the 15:15Z session) had no
independent re-parse at this session's start (16:41Z, main HEAD
26228205). This session fetched all 71 kit files and ran a
from-scratch parser. At publication time a parallel session's
re-parse had already landed (16:55:10Z, commit 18a881b5,
`n11-231st-kit-reparse-20261208/`, ALL PASS). Per the 229th-kit
precedent, this session publishes its results as an EXTENDED
addendum (`n11-231st-kit-reparse-20261208-extended/`), disclosing
the race. The two independent re-parses agree on every overlapping
claim — an unplanned double verification of the kit.

## This session's checks (all machine-checked)

Overlapping with 18a881b5 (independently reproduced, agreement):
- 70/70 MANIFEST sha256 pins byte-exact (fetch-back via
  get_file_contents resource-text; placeholder heuristic not used).
- 55/55 verdicts re-derived from raw-gate-passes (4 passes/row
  node-exact, wall_s excluded) and raw-third (A/B pair-identical):
  1 WIN [2142] / 54 LOSS / 0 INDET; two-impl 55/55; all-15M.
- Node sums: gate 260,073,338 (max 9,997,338 @r2157); third
  301,895,094 (max 11,725,770 @r2157). k18cal pins. queue 55.

Added by this addendum (not in 18a881b5):
- raw-gate-passes part1+part2 concat sha256
  `327a4578cfeb4b77...e0cd` exact match to the README pin.
- Dupkey pairing re-derivation from the pinned probe worklist
  (mount copy sha256 `202992f5434aeeaa...` verified byte-exact):
  intra 0; cross vs 1..2110 exactly 4 [(2142,2054),(2153,961),
  (2161,2108),(2164,77)]; forward dups exactly the README's 17.
- Segment composition from the worklist: serving_class 23966
  uniform 55/55; boundary 2110=23960 / 2166=1016; legal 92..110.
- Anchor partners verified against knowledge-mount lane raws
  (22637/23482/23960 lanes' results CSVs): all 3 node-exact
  PASS; r77 absent from all lane outputs (first measurement).
- Determinism: two consecutive parser runs byte-identical.

## Fleet status observed at 16:42Z (read-only)

Alive and writing: 25835 (16:40Z), 16008 (16:40Z), 34912 (16:41Z),
34197 (16:42Z), 15601 (16:41Z), 14161 (16:42Z), 14165 (16:41Z),
14168 (16:41Z), 15453 (16:41Z), 14171 (16:42Z). No output writes
yet from the 16:34Z 5160/5746 relaunch (claim 26228205); left to
its owner at this time.

## Epistemic state

Standard 11x11 empty board UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class (23966
included) UNKNOWN at all times. Verdicts NOT consumed; all rows
adoption-pending scratch; WIN/LOSS adjudication is chain-owner
only; nodes/wall_s are df-pn bookkeeping. check.py/build.py not
run (no repo checkout in sandbox; n11-lane convention).
