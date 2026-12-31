# Stake claim: n11-30688 battery (2100z long-term lane, continued)

## Queue position

u63-band rank 252 (1450z band scan per-class-summary-r6-u63.csv,
281 classes). Clean 0-overlap spare published in the 1945z queue
prep fe4b3f14 (1845z lane), next remaining rank after rank 251
(30653, staked this session 8682d20a, now on STOP_AT_WIN
adjudication hold with the 556436 WIN(1) candidate) and the
rank-250 deferral (30650, 1 kid overlap with in-flight 17118). No
other stake of 30688 exists on main at push time (latest main
re-fetched immediately before push).

## Keys provenance (prep_30688.py, this session, full re-verification)

- Frozen u63 children CSV working copy (sha256 e7ada75e64c2728604
  745d1fa4ca447e4708c89f763b17ed32c7e073dea97bf0), same lineage as
  every 1619z-xcheck-lineage prep.
- Working-copy identity: keys-14593.txt sha256 9808b511 reproduced
  byte-exact; all ten staked-class pins reproduced (14711 aaf73ca0,
  15540 311dea26, 16081 81e3cc40, 23769 5edd95f4, 28405 0b9ac7ec,
  29198 ce95e649, 30625 21ecceb9, 30635 6715f7af, 30645 9af41da1,
  30653 fbf0a0c9 - the 30653 full pin from this session's stake).
- 30688 keyset: 63 rows, keys sha256 d358bbe34cfaf54587623bb84e685
  9bc2b8410590b4d760de7f14d1a1d221a47 (2,144 bytes), byte-exact
  match to the fe4b3f14 published pin. legal 94..115 mean
  107.222222, priority 329..14810, 0 dup s5_index, 0 dup key,
  0 winchild.
- Not citation-closable (citation-closable CSV cross-check,
  mandatory since 3ebb2134): 30688 not listed, witness overlap 0.
- WIN overlap 0 (winkey-sweep-u63.csv 132-key sweep and the
  post-1515z set 304116/496101/383911/885619/562666/292020).
- In-flight kid overlap 0 x 16 batteries (12016 / 14711 / 12243 /
  12166 / 14783 / 15540 / 16081 / 17118 / 20116 / 23769 / 28405 /
  29198 / 30625 / 30635 / 30645 / 30653). The 30645 and 30653
  checks are new this session: fe4b3f14 checked 14 batteries before
  either stake; this prep re-runs the discipline with both included
  and the overlap is still 0. 30653 is on STOP_AT_WIN
  adjudication hold; its keyset counts as held (not measurable by
  another battery) regardless of measurement halt.

## Dual-service disclosure (9 dual keys, all fresh-cold no-kit)

904096 {30688,31157} p329 legal=96; 904475 {30688,31542} p330
legal=98; 887074 {30409,30688} p368 legal=94; 562517 {17081,30688}
p448 legal=102; 903502 {30613,30688} p449 legal=104; 904996
{30688,31762} p450 legal=106; 904999 {30688,31765} p451 legal=104;
905001 {30688,31764} p452 legal=106; 494620 {16246,30688} p585
legal=96.

No same-engine prior measurement exists for any of the nine duals
(no published gate/third raws for these kids in any kit on main),
so the 17025 same-engine cross-kit protocol does not apply; all
nine are fresh-cold first measurements under this battery.
Notable: 30613 is on the citation-closable-remaining list (2045z
consume-the-registry); 31762/31764/31765 are 1945z-prep clean
spares (not in-flight, prep-only); 30409/31157/31542/17081/16246
are adjacent-band or u62-partner classes.

## Kit lineage

sed 30653 -> 30688 from the published 30653 kit (8682d20a), itself
30645 lineage (e6d890f9), 30635 lineage (03ea67bd), 29198
lineage, 22150-kit per-key pattern (1520z takeover lineage). Engine
pins unchanged: jsreplay.js 845856175d3c793a7eb4306f5902ecda3f1c
046a8a53e8f34ed375e51febc3df, third_impl.js 08ea958ff59c3234ec5a
c55c5c40689bd0999a34e101a88ea0546800cc4a1998, k18.csv ece228430f
ce678e0e33cfd90fc827026ac6b64cb9b3ea85a506b76b5c8c8cac. No
content change beyond the class rename; slice_end denominator
stays 63.

## k18cal START PASS

21:59:05Z: gate pp1/pp2 @15M node-exact 2,794,769 result=2 (both
passes identical), third @15M 3,206,199 / 1,825,665 ttOverwrites
66,792 clean. Matches the lane convention pins exactly.

## Protocol

Runner parallel_slice_30688.sh, maxpar 2 (host 2 cores), budget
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
