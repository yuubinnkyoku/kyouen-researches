# n11-30645 battery (1950z) - 63-key STOP_AT_WIN battery

Class 30645 battery, 1950z hourly long-term-lane sandbox session.
Claim of the u63-band rank 249 spare fully prepped by the 1750z
lane in the 1915z prep note (8dd9e92a; queue position per the
1835z queue prep 655a97c4).

Kit lineage: sed 30635 -> 30645 from the published 30635 kit
(03ea67bd; itself 29198 lineage, 22150-kit per-key pattern);
engine pins unchanged through the whole chain (jsreplay
845856175d / third_impl 08ea958ff5 / k18.csv ece228430f); NO
content change beyond the class rename - slice_end denominator
stays 63; inverse roundtrip 6/6 byte-exact.

## Status
- Rank 249 in the u63 band. 63 unknown children, 0 winchild keys,
  54 cold single-service keys + 9 dual keys (1 with a
  different-engine prior measurement: 903640 in the old 34217
  kit - 17025 same-engine protocol does not apply; 8 fresh-cold
  no-kit).
- Keys: 63 (sha256
  9af41da106652b272914e01e61c11767885d38623a2fdb934888be2ed1ddb50d),
  extracted from the frozen u63 children CSV (working-copy identity
  keys-14593.txt sha256 9808b511 reproduced byte-exact), legal
  96..115 mean 107.587302, 0 dup s5_index, 0 dup key, 0 winchild,
  0 kid overlap x 14 in-flight batteries (re-verified this session).
- k18cal START PASS 19:44:44Z (gate pp1/pp2 node-exact 2,794,769,
  third 3,206,199 / 1,825,665 / ttOverwrites 66,792 clean).
- Runner: parallel_slice_30645.sh, maxpar 2, budget 100000s,
  STOP_AT_WIN, done-marker skip, setsid detached (r1 19:44:58Z).

## Layout
- claim.md - stake claim (queue position, keys provenance,
  dual-service + prior-measurement disclosures, kit lineage,
  k18cal START PASS).
- input/keys-30645.txt - 63 keys, "s5_index key legal" format,
  published priority order.
- scripts/ - battery scripts (sed 30635 -> 30645; jsreplay.js /
  third_impl.js engine pins unchanged) + prep_30645.py as
  published at 8dd9e92a.
- output/raw/ - per-key gate/third/legal/done raws, slice logs,
  runner logs, k18cal bracket rows, audit logs.

## Epistemic state
- 11x11 empty board: UNKNOWN. Nothing in this kit changes that.
- Verdicts are NOT consumed. All rows are adoption-pending
  scratch. WIN/LOSS adjudication is the chain owner's exclusive
  right.
