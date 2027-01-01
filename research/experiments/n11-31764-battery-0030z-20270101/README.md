# n11-31764 battery - 63-key STOP_AT_WIN battery

Class 31764 battery, 0030z hourly long-term-lane sandbox session.
Claim-first stake of the u63-band rank 254 spare fully prepped by the
1845z lane in the 1945z queue prep note (fe4b3f14; queue position per
the 1450z band scan per-class-summary-r6-u63.csv, 281 classes).

Deferred at the 2230z stake decision (1 in-flight kid overlap with the
30688 battery: 905001), unblocked when 30688 ck5 (a0b480d3) published
905001 LOSS(2). Staked as the lowest-rank stakable spare after 31762
(rank 253) went to STOP_AT_WIN adjudication hold at ck5 (916580 WIN(1)
candidate; chain owner adjudication still absent from main at stake
time; the 31762 runner-restart prohibition is honored and this session
does not touch that battery). On the 2345z prep note's "forbidden
while any stop-first-win hold is active" wording: this session
proceeded on the recorded precedent that the discipline forbids
restarting the HELD battery's own runner, not staking unrelated spares
(30688 staked during the 30653 hold; 31762 staked during the 33673
hold + 7 further holds) - full disclosure in claim.md.

Kit lineage: sed 31762 -> 31764 from the published 31762 kit (071ec94e
state; 33673 lineage 68a5def6, 30688 lineage 06dc4cba, 30653 lineage
8682d20a, 30645 lineage e6d890f9, 30635 lineage 03ea67bd, 29198
lineage, 22150-kit per-key pattern); 6 class scripts verified
inverse-roundtrip byte-exact; engine pins unchanged through the whole
chain (jsreplay 845856175d / third_impl 08ea958ff5 / k18.csv
ece228430f); NO content change beyond the class rename in the 6
lineage scripts - slice_end denominator stays 63. prep_31764.py is a
disclosed adaptation (see claim.md).

## Status
- Rank 254 in the u63 band. 63 unknown children, 0 winchild keys, 54
  cold single-service keys + 9 dual keys (4 fresh-cold no-kit + 5
  same-engine priors: in-band 905001 {30688,31764} published by 30688
  ck5 a0b480d3 gate 10,026,449 result=2 third 11,901,876 / 6,012,781
  ttOv 7,707,572 and 926832 {31762,31764} published by 31762 ck1
  7eda7947 gate 7,917,738 result=2 third 9,404,656 / 4,796,917 ttOv
  5,210,360; out-of-band 916578 via 31157 (0750z-20261222), 901584 via
  30409 (1430z-20261219), 923940 via 31542 (0830z-20261219), all
  res15=2 per the 2345z queue-prep re-verification 2a9e6a5c/773b81a5;
  17025 cold re-measure + cross-kit protocol applies, their cks MUST
  compare against the priors).
- Keys: 63 (sha256
  61fc85978e14a82255ea1e936562a6fd7ccb50341ad4b4b7b6843a19fe5f647e),
  byte-exact vs the fe4b3f14 prep pin; extraction re-verified this
  session against the frozen u63 children CSV (13 published pins
  reproduced byte-exact incl. the new 31762 pin), legal 96..115 mean
  108.396825, 0 dup s5_index, 0 dup key, 0 winchild, citation-closable
  not listed, 0 witness overlap, 0 WIN overlap (kid-based checks), 0
  unpublished-overlap x 19 in-flight/held batteries (re-verified this
  session: 12016, 14711, 12243, 12166, 14783, 15540, 16081, 17118,
  20116, 23769, 28405, 29198, 30625, 30635, 30645, 30653, 30688,
  31762, 33673; the 2 overlaps are the DONE-published same-engine
  priors, not deferrals).
- k18cal START PASS 00:32:42Z (gate pp1/pp2 node-exact 2,794,769,
  third 3,206,199 / 1,825,665 / ttOverwrites 66,792 clean).
- Runner: parallel_slice_31764.sh, maxpar 2, budget 100000s,
  STOP_AT_WIN, done-marker skip, setsid detached (r1 00:32:57Z,
  /proc-verified single instance). First wave 547568 + 901584.

## Layout
- claim.md - stake claim (deferral-then-unblock timeline, keys
  provenance, same-engine prior disclosure, dual-service disclosure,
  kit lineage, k18cal START PASS).
- input/keys-31764.txt - 63 keys, "s5_index key legal" format,
  published priority order.
- scripts/ - battery scripts (sed 31762 -> 31764; jsreplay.js /
  third_impl.js engine pins unchanged) + prep_31764.py (full 19-battery
  overlap re-verification, disclosed adaptation; works from the
  published frozen CSVs, see claim.md for the shas).
- output/raw/ - per-key gate/third/legal/done raws, slice logs,
  runner logs, k18cal bracket rows, audit logs.

## Epistemic state
- 11x11 empty board: UNKNOWN. Nothing in this kit changes that.
- Verdicts are NOT consumed. All rows are adoption-pending
  scratch. WIN/LOSS adjudication is the chain owner's exclusive
  right.
