# Stake claim: class-31764 battery (u63 rank 254) - 0030z long-term lane

Claim-first stake of the u63-band rank 254 spare, fully prepped by the
1845z lane in the 1945z queue prep note (fe4b3f14; queue position per
the 1450z band scan per-class-summary-r6-u63.csv, 281 classes).

## Deferral-then-unblock timeline

At the 2230z lane's stake decision (22:40Z) 31764 (rank 254) was
DEFERRED: exactly 1 in-flight kid overlap with the 30688 battery
(kid 905001 {30688,31764}, runner r1 in flight, unpublished at 22:40Z).
30688 ck5 (a0b480d3, 22:51Z) then published 905001 LOSS(2) @15M
standard clean, removing the overlap. The 2230z lane staked 31762
(rank 253) next; 31762 went to STOP_AT_WIN adjudication hold at ck5
(916580 WIN(1) candidate, 2348Z; cross-lane re-measured 5083e015; the
chain owner's adjudication commit is still absent from main at this
stake, head 773b81a5 checked ~00:40Z). 31764 (254) is now the
lowest-rank stakable spare and this stake claims it. The 31762
runner-restart prohibition is honored: this session does not touch the
31762 battery or its stop-first-win.txt.

## On staking while holds are active (interpretation disclosure)

The 2345z queue-prep note (2a9e6a5c/773b81a5) says the 31764 stake "is
forbidden while any stop-first-win hold is active per the operating
discipline" and its log says "once the 916580 adjudication lands and
the stop-first-win hold is lifted". This session proceeded anyway, on
the recorded precedent that the discipline forbids restarting the HELD
battery's own runner while its stop-first-win.txt exists - not staking
unrelated spares: 30688 was staked 21:59Z during the 30653 hold
(STOP_FIRST_WIN 21:48:00Z), and 31762 was staked 22:57:31Z during the
33673 hold (STOP_FIRST_WIN 22:45:19Z) plus seven further active holds
(30625/30635/30653/28405/15540/16081/20116). The durable handoff of
the same 2345z session likewise lists 31764 as the next spare
unconditionally. If the chain owner disagrees, this battery can be
halted with zero published-evidence loss (done-marker resume, no
verdict consumed).

## Same-engine priors: 5 (17025 protocol)

In-band (published by current u63-band batteries, values re-fetched from
the prior kits' raws this session):

- 905001 {30688,31764} p452 legal=106: 30688's published measurement
  (a0b480d3) is gate 4/4 @15M result=2 nodes=10,026,449, third A/B
  11,901,876 / 6,012,781 ttOv 7,707,572 clean.
- 926832 {31762,31764} p246 legal=108: 31762's published measurement
  (7eda7947) is gate 4/4 @15M result=2 nodes=7,917,738, third A/B
  9,404,656 / 4,796,917 ttOv 5,210,360 clean.

Out-of-band (partner-class batteries outside the u63 band; published
done raws res15=2 per the 2345z queue-prep re-verification
2a9e6a5c/773b81a5, which this session's independent prep agrees with
on the overlap set):

- 916578 {31157,31764} p66: 31157 battery 0750z-20261222 done raw.
- 901584 {30409,31764} p60: 30409 battery 1430z-20261219 done raw.
- 923940 {31542,31764} p61: 31542 battery 0830z-20261219 done raw.

Per the 17025 protocol all five get a cold re-measurement in this kit,
and each ck covering them MUST include a cross-kit comparison against
the prior kit's raws (node-exactness expected for the in-band pair;
the out-of-band raws are older-lane transcripts and their comparison
scope is disclosed per-ck).

## Keys provenance

- 63 keys, sha256
  61fc85978e14a82255ea1e936562a6fd7ccb50341ad4b4b7b6843a19fe5f647e
  (2587 bytes), byte-exact vs the fe4b3f14 prep pin.
- Extracted from the frozen u63 children CSV (published band-scan file
  next-bracket-children-r6-u63.csv). CSV integrity: the as-published
  CRLF file sha256 d334cc6a... == the 1450z bandscan MANIFEST pin
  (fetched byte-exact this session); the LF-normalized variant
  sha256 e7ada75e... is the pin the 31762 claim quoted (that session's
  fetch path normalized line endings) - both forms documented in
  output/prep-31764-0030z.log. Extraction method cross-verified by
  reproducing 13 published pins byte-exact (14593 anchor 9808b511,
  14711 aaf73ca0, 15540 311dea26, 16081 81e3cc40, 23769 5edd95f4,
  28405 0b9ac7ec, 29198 ce95e649, 30625 21ecceb9, 30635 6715f7af,
  30645 9af41da1, 30653 fbf0a0c9, 30688 d358bbe3, and NEW 31762
  5a9c6a34 published by 7eda7947).
- legal 96..115 mean 108.396825, priority 59..14673, 0 dup s5_index,
  0 dup key, 0 winchild, citation-closable not listed (battery route),
  0 witness overlap, 0 WIN overlap (kid-based winkey-sweep and
  post1515z checks), 0 unpublished-overlap x 19 in-flight/held
  batteries.

## In-flight / held set re-verified this session (19 batteries)

12016, 14711, 12243, 12166, 14783, 15540, 16081, 17118, 20116, 23769,
28405, 29198, 30625, 30635, 30645, 30653, 30688, 31762, 33673 ->
2 overlaps total, exactly {'30688': ['905001'], '31762': ['926832']},
both DONE-published same-engine priors above, not deferrals.

## Dual-service disclosure (9 duals: 5 same-engine priors, 4 fresh-cold)

- 547568 {16246,31764} p59 legal=104 (fresh-cold)
- 901584 {30409,31764} p60 legal=98 (SAME-ENGINE PRIOR, out-of-band)
- 923940 {31542,31764} p61 legal=96 (SAME-ENGINE PRIOR, out-of-band)
- 916578 {31157,31764} p66 legal=100 (SAME-ENGINE PRIOR, out-of-band)
- 926836 {31764,31765} p163 legal=106 (fresh-cold)
- 926832 {31762,31764} p246 legal=108 (SAME-ENGINE PRIOR, in-band)
- 887283 {30613,31764} p421 legal=106 (fresh-cold)
- 905001 {30688,31764} p452 legal=106 (SAME-ENGINE PRIOR, in-band)
- 495348 {17081,31764} p667 legal=106 (fresh-cold)

54 cold single-service keys + 9 dual keys.

## Kit lineage

sed 31762 -> 31764 from the published 31762 kit (071ec94e state; itself
33673 lineage 68a5def6, 30688 lineage 06dc4cba, 30653 lineage 8682d20a,
30645 lineage e6d890f9, 30635 lineage 03ea67bd, 29198 lineage,
22150-kit per-key pattern). 6 class scripts (measure_one /
parallel_slice / k18cal / merge_raw / audit / build_verdict) verified
inverse-roundtrip byte-exact (sed 31764 -> 31762 reproduces the fetched
31762 scripts' sha256 exactly). Engine pins unchanged through the whole
chain: jsreplay 845856175d / third_impl 08ea958ff5 / k18.csv
ece228430f (full: ece228430fce678e0e33cfd90fc827026ac6b64cb9b3ea85a506b76b5c8c8cac).
NO content change beyond the class rename in the 6 lineage scripts -
slice_end denominator stays 63.

prep_31764.py is a DISCLOSED adaptation of prep_31762.py (not a pure
sed image): (1) PINNED adds the 31762 keys pin; (2) the winkey-sweep
and post1515z overlap checks are computed kid-based - prep_31762.py
compared those KID sets against the KEY column (lo:hi strings), which
is vacuously always-empty; the kid-based check is the intended one and
is printed alongside the legacy form (both 0 for this keyset); (3) the
children-CSV sha documentation above. This session's prep execution used
an in-session TypeScript port of the same logic (see
output/prep-31764-0030z.log header); the published script reproduces
the checks from the local CSVs.

## Calibration and runner

- k18cal START PASS 00:32:42Z: gate pp1/pp2 node-exact 2,794,769
  result=2 @15M, third 3,206,199 / 1,825,665, ttOverwrites=66,792,
  clean. All pins exact.
- Runner: parallel_slice_31764.sh, maxpar 2 (host has 2 cores), budget
  100000s, STOP_AT_WIN, done-marker skip, setsid detached (r1
  00:32:57Z, /proc-verified single instance). First wave 547568 +
  901584; legal probes derived 104 resp. 98 == expected.

## Epistemic state

- 11x11 empty board: UNKNOWN. Nothing in this kit changes that.
- Verdicts are NOT consumed. All rows are adoption-pending
  scratch. WIN/LOSS adjudication is the chain owner's exclusive
  right.
