# n11-33673 battery - 63-key STOP_AT_WIN battery

Class 33673 battery, 2230z hourly long-term-lane sandbox session.
Claim-first stake of the u63-band rank 258 clean spare fully prepped by
the 1845z lane in the 1945z queue prep note (fe4b3f14; queue position
per the 1450z band scan per-class-summary-r6-u63.csv, 281 classes).
Ranks 253 (31762) and 254 (31764) deferred at this stake: 1 in-flight
kid overlap each with the 30688 battery (904996 resp. 905001, runner r1
in flight, unpublished at stake time).

Kit lineage: sed 30688 -> 33673 from the published 30688 kit (06dc4cba;
itself 30653 lineage 8682d20a, 30645 lineage e6d890f9, 30635 lineage
03ea67bd, 29198 lineage, 22150-kit per-key pattern); lineage roundtrip
9/9 byte-exact; engine pins unchanged through the whole chain (jsreplay
845856175d / third_impl 08ea958ff5 / k18.csv ece228430f); NO content
change beyond the class rename - slice_end denominator stays 63.

## Status
- Rank 258 in the u63 band. 63 unknown children, 0 winchild keys,
  55 cold single-service keys + 8 dual keys (all 8 fresh-cold no-kit:
  no same-engine prior measurement exists for any 33673 dual).
- Keys: 63 (sha256
  e8abc4d33216dab7a9c1a734ae8486f29913277edf3984892780e69de95538c9),
  extracted from the frozen u63 children CSV (published band-scan file
  next-bracket-children-r6-u63.csv sha256 e7ada75e, fetched byte-exact
  this session; extraction method cross-verified by reproducing 12
  published pins byte-exact: 14593 anchor, 14711, 15540, 16081, 23769,
  28405, 29198, 30625, 30635, 30645, 30653, 30688), legal 92..115 mean
  108.412698, 0 dup s5_index, 0 dup key, 0 winchild, citation-closable
  not listed, 0 witness overlap, 0 WIN overlap, 0 kid overlap x 17
  in-flight/held batteries (re-verified this session: 12016, 14711,
  12243, 12166, 14783, 15540, 16081, 17118, 20116, 23769, 28405, 29198,
  30625, 30635, 30645, 30653, 30688).
- k18cal START PASS 22:40:15Z (gate pp1/pp2 node-exact 2,794,769,
  third 3,206,199 / 1,825,665 / ttOverwrites 66,792 clean).
- Runner: parallel_slice_33673.sh, maxpar 2, budget 100000s,
  STOP_AT_WIN, done-marker skip, setsid detached (r1 22:40:23Z pid 1283,
  /proc-verified single instance).

## Layout
- claim.md - stake claim (queue position, keys provenance, dual-service
  disclosure, kit lineage, k18cal START PASS).
- input/keys-33673.txt - 63 keys, "s5_index key legal" format,
  published priority order.
- scripts/ - battery scripts (sed 30688 -> 33673; jsreplay.js /
  third_impl.js engine pins unchanged) + prep_33673.py (full 17-battery
  overlap re-verification, this session; works from the published frozen
  CSV, see claim.md for the sha).
- output/raw/ - per-key gate/third/legal/done raws, slice logs,
  runner logs, k18cal bracket rows, audit logs.

## Epistemic state
- 11x11 empty board: UNKNOWN. Nothing in this kit changes that.
- Verdicts are NOT consumed. All rows are adoption-pending
  scratch. WIN/LOSS adjudication is the chain owner's exclusive
  right.
