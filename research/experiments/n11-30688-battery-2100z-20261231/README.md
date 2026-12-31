# n11-30688 battery (2100z continued) - 63-key STOP_AT_WIN battery

Class 30688 battery, 2100z hourly long-term-lane sandbox session
(second stake of the session, after the 30653 battery went on
STOP_AT_WIN adjudication hold). Claim of the u63-band rank 252
spare fully prepped by the 1845z lane in the 1945z queue prep note
(fe4b3f14; queue position per the 1450z band scan
per-class-summary-r6-u63.csv, 281 classes).

Kit lineage: sed 30653 -> 30688 from the published 30653 kit
(8682d20a; itself 30645 lineage e6d890f9, 30635 lineage 03ea67bd,
29198 lineage, 22150-kit per-key pattern); engine pins unchanged
through the whole chain (jsreplay 845856175d / third_impl
08ea958ff5 / k18.csv ece228430f); NO content change beyond the
class rename - slice_end denominator stays 63.

## Status
- Rank 252 in the u63 band. 63 unknown children, 0 winchild keys,
  54 cold single-service keys + 9 dual keys (all 9 fresh-cold
  no-kit: no same-engine prior measurement exists for any 30688
  dual).
- Keys: 63 (sha256
  d358bbe34cfaf54587623bb84e6859bc2b8410590b4d760de7f14d1a1d221a47),
  extracted from the frozen u63 children CSV (working-copy identity
  keys-14593.txt sha256 9808b511 reproduced byte-exact plus all ten
  staked-class pins 14711/15540/16081/23769/28405/29198/30625/30635/
  30645/30653 reproduced), legal 94..115 mean 107.222222, 0 dup
  s5_index, 0 dup key, 0 winchild, 0 witness overlap, 0 WIN overlap,
  0 kid overlap x 16 in-flight/held batteries (re-verified this
  session, including the 30645 and 30653 batteries staked after the
  fe4b3f14 prep; 30653 counts as held - STOP_AT_WIN adjudication
  hold, its keyset is not measurable by another battery).
- k18cal START PASS 21:59:05Z (gate pp1/pp2 node-exact 2,794,769,
  third 3,206,199 / 1,825,665 / ttOverwrites 66,792 clean).
- Runner: parallel_slice_30688.sh, maxpar 2, budget 100000s,
  STOP_AT_WIN, done-marker skip, setsid detached (r1 22:00Z).

## Layout
- claim.md - stake claim (queue position, keys provenance,
  dual-service disclosure, kit lineage, k18cal START PASS).
- input/keys-30688.txt - 63 keys, "s5_index key legal" format,
  published priority order.
- scripts/ - battery scripts (sed 30653 -> 30688; jsreplay.js /
  third_impl.js engine pins unchanged) + prep_30688.py (full
  16-battery overlap re-verification, this session).
- output/raw/ - per-key gate/third/legal/done raws, slice logs,
  runner logs, k18cal bracket rows, audit logs.

## Epistemic state
- 11x11 empty board: UNKNOWN. Nothing in this kit changes that.
- Verdicts are NOT consumed. All rows are adoption-pending
  scratch. WIN/LOSS adjudication is the chain owner's exclusive
  right.
