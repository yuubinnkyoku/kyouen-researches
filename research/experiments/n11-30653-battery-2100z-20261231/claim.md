# Stake claim: n11-30653 battery (2100z long-term lane)

## Queue position

u63-band rank 251 (1450z band scan per-class-summary-r6-u63.csv,
281 classes). Clean 0-overlap spare published in the 1945z queue
prep fe4b3f14 (1845z lane), lowest remaining rank after rank 249
(30645, staked 1950z e6d890f9) and the rank-250 deferral (30650,
1 kid overlap with in-flight 17118). No other stake of 30653 exists
on main at push time (latest main re-fetched immediately before
push).

## Keys provenance (prep_30653.py, this session, full re-verification)

- Frozen u63 children CSV working copy (sha256 e7ada75e64c2728604
  745d1fa4ca447e4708c89f763b17ed32c7e073dea97bf0), same lineage as
  every 1619z-xcheck-lineage prep.
- Working-copy identity: keys-14593.txt sha256 9808b511 reproduced
  byte-exact; all nine staked-class pins reproduced (14711 aaf73ca0,
  15540 311dea26, 16081 81e3cc40, 23769 5edd95f4, 28405 0b9ac7ec,
  29198 ce95e649, 30625 21ecceb9, 30635 6715f7af, 30645 9af41da1).
- 30653 keyset: 63 rows, keys sha256 fbf0a0c9107b69d934e5137cc8c56c
  71ef94926a450a3a0bdb0b6a0ff7bea72e (2,355 bytes), byte-exact
  match to the fe4b3f14 published pin. legal 94..115 mean
  107.968254, priority 169..14707, 0 dup s5_index, 0 dup key,
  0 winchild.
- Not citation-closable (citation-closable CSV cross-check, mandatory
  since 3ebb2134): 30653 not listed, witness overlap 0.
- WIN overlap 0 (winkey-sweep-u63.csv 132-key sweep and the
  post-1515z set 304116/496101/383911/885619/562666/292020).
- In-flight kid overlap 0 x 15 batteries (12016 / 14711 / 12243 /
  12166 / 14783 / 15540 / 16081 / 17118 / 20116 / 23769 / 28405 /
  29198 / 30625 / 30635 / 30645). The 15th check (30645) is new
  this session: fe4b3f14 checked 14 batteries before the 30645
  stake; this prep re-runs the discipline with 30645 included and
  the overlap is still 0.

## Dual-service disclosure (9 dual keys, all fresh-cold no-kit)

556436 {17121,30653} p169 legal=108; 901496 {30653,34321} p171
legal=108; 897083 {30653,34919} p173 legal=108; 887293
{30653,34942} p176 legal=108; 903668 {30653,34922} p180 legal=94;
903667 {30653,34885} p195 legal=96; 903639 {30653,34070} p258
legal=104; 887635 {29762,30653} p431 legal=104; 496088
{14846,30653} p677 legal=106.

No same-engine prior measurement exists for any of the nine duals
(no published gate/third raws for these kids in any kit on main),
so the 17025 same-engine cross-kit protocol does not apply; all
nine are fresh-cold first measurements under this battery. 17121
is citation-closable lineage (adoption route differs, measurement
route identical); 29762/14846 are u62 partners (cross-band
witnesses); 34321/34919/34942 are the mutually-dual-linked clean
spares of the 2000z prep 6a09ea8173 (not in-flight, prep-only);
34922/34885/34070 are adjacent-band classes.

## Kit lineage

sed 30645 -> 30653 from the published 30645 kit (e6d890f9), itself
30635 lineage (03ea67bd), 29198 lineage, 22150-kit per-key pattern
(1520z takeover lineage). Engine pins unchanged: jsreplay.js
845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df,
third_impl.js 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea054
6800cc4a1998, k18.csv ece228430fce678e0e33cfd90fc827026ac6b64cb9b3
ea85a506b76b5c8c8cac. No content change beyond the class rename;
slice_end denominator stays 63.

## k18cal START PASS

21:05:39Z: gate pp1/pp2 @15M node-exact 2,794,769 result=2 (both
passes identical), third @15M 3,206,199 / 1,825,665 ttOverwrites
66,792 clean. Matches the lane convention pins exactly.

## Protocol

Runner parallel_slice_30653.sh, maxpar 2 (host 2 cores), budget
100000s, STOP_AT_WIN (stop-first-win.txt halts the launch loop),
done-marker skip, setsid detached. Per-key: gate 4 fresh-cold
passes @15M; 4/4 INDET -> 30M battery b1-b4; third A/B pair at the
resolving cap; third INDET at cap -> A30/B30 @30M escalation.
Publish-as-you-go: every completed key is pushed as a ck before
further work. WIN(1) candidates halt the battery (STOP_FIRST_WIN),
are published as candidates only, and WIN/LOSS adjudication
remains the chain owner's exclusive right.

11x11 empty board UNKNOWN. Verdicts NOT consumed. All rows
adoption-pending scratch.
