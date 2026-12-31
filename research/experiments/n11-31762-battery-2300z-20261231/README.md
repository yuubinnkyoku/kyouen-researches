# n11-31762 battery - 63-key STOP_AT_WIN battery

Class 31762 battery, 2230z hourly long-term-lane sandbox session.
Claim-first stake of the u63-band rank 253 spare fully prepped by the
1845z lane in the 1945z queue prep note (fe4b3f14; queue position per
the 1450z band scan per-class-summary-r6-u63.csv, 281 classes).
Deferred at the 22:40Z decision (1 in-flight kid overlap with the 30688
battery: 904996), unblocked when 30688 ck4 (82c7e8b7) published 904996
LOSS(2); staked as the lowest-rank stakable spare after 30688 ck5
(a0b480d3) also unblocked 31764 (254, next spare).

Kit lineage: sed 33673 -> 31762 from the published 33673 kit (68a5def6;
itself 30688 lineage 06dc4cba, 30653 lineage 8682d20a, 30645 lineage
e6d890f9, 30635 lineage 03ea67bd, 29198 lineage, 22150-kit per-key
pattern); lineage roundtrip 8/8 byte-exact; engine pins unchanged
through the whole chain (jsreplay 845856175d / third_impl 08ea958ff5 /
k18.csv ece228430f); NO content change beyond the class rename -
slice_end denominator stays 63.

## Status
- Rank 253 in the u63 band. 63 unknown children, 0 winchild keys,
  54 cold single-service keys + 9 dual keys (8 fresh-cold no-kit +
  1 same-engine prior: 904996 {30688,31762}, 30688 published gate
  9,121,104 result=2, third 10,705,781 / 5,392,362 ttOv 6,511,477;
  17025 cold re-measure + cross-kit node-exact protocol applies, its
  ck MUST compare against the prior).
- Keys: 63 (sha256
  5a9c6a34ee5e744baa3a3ca8fcd3bbfa5da2693051fc06f00369efbf1b4d3280),
  extracted from the frozen u63 children CSV (published band-scan file
  next-bracket-children-r6-u63.csv sha256 e7ada75e, fetched byte-exact
  this session; extraction method cross-verified by reproducing 12
  published pins byte-exact: 14593 anchor, 14711, 15540, 16081, 23769,
  28405, 29198, 30625, 30635, 30645, 30653, 30688), legal 96..115 mean
  107.761905, 0 dup s5_index, 0 dup key, 0 winchild, citation-closable
  not listed, 0 witness overlap, 0 WIN overlap, 0 unpublished-overlap
  x 18 in-flight/held batteries (re-verified this session: 12016,
  14711, 12243, 12166, 14783, 15540, 16081, 17118, 20116, 23769, 28405,
  29198, 30625, 30635, 30645, 30653, 30688, 33673; the single overlap
  904996 is the DONE-published same-engine prior, not a deferral).
- k18cal START PASS 22:57:31Z (gate pp1/pp2 node-exact 2,794,769,
  third 3,206,199 / 1,825,665 / ttOverwrites 66,792 clean).
- Runner: parallel_slice_31762.sh, maxpar 2, budget 100000s,
  STOP_AT_WIN, done-marker skip, setsid detached (r1 22:57:51Z pid 6675,
  /proc-verified single instance). First wave 926832 + 926833.

## Layout
- claim.md - stake claim (deferral-then-unblock timeline, keys
  provenance, same-engine prior disclosure, dual-service disclosure,
  kit lineage, k18cal START PASS).
- input/keys-31762.txt - 63 keys, "s5_index key legal" format,
  published priority order.
- scripts/ - battery scripts (sed 33673 -> 31762; jsreplay.js /
  third_impl.js engine pins unchanged) + prep_31762.py (full 18-battery
  overlap re-verification, this session; works from the published frozen
  CSV, see claim.md for the sha).
- output/raw/ - per-key gate/third/legal/done raws, slice logs,
  runner logs, k18cal bracket rows, audit logs.

## Epistemic state
- 11x11 empty board: UNKNOWN. Nothing in this kit changes that.
- Verdicts are NOT consumed. All rows are adoption-pending
  scratch. WIN/LOSS adjudication is the chain owner's exclusive
  right.
