# 2026-12-31 2000z u63 queue prep ranks 269-281, band complete (1845z long-term lane)

Queue pre-verification for u63-band ranks 269-281 (classes 34313, 34318,
34321, 34472, 34635, 34597, 34636, 34598, 34840, 34897, 34919, 34946,
34942), the FINAL u63-band prep: with this batch every one of the 281
band-scan classes has a published, pin-verified 63-row keyset prep
(1835z 655a97c4 ranks 241-249, 1845z fe4b3f14 ranks 250-258, 1955z
a8a8031d ranks 259-268, this prep ranks 269-281). Ranks from the 1450z
band scan per-class-summary-r6-u63.csv. Same frozen-CSV method as the
earlier preps. Prep note, NOT a stake claim; 30625 remains this lane's
battery on STOP_AT_WIN hold (6/63, ck3 778c717d, WIN candidates
897056/903566 adjudication-pending, no adjudication commit on main as of
this prep).

## Working-copy identity: ALL 10 published pins reproduced byte-exact

Extraction from the LF working copy of the frozen u63 children CSV
(sha256 e7ada75e64c2728604745d1fa4ca447e4708c89f763b17ed32c7e073dea97bf0)
reproduced, byte-exact, the published keys sha256 of ten classes: 14593
(9808b511, the 1619z xcheck anchor), 14711 (aaf73ca0), 15540 (311dea26),
16081 (81e3cc40), 23769 (5edd95f4), 28405 (0b9ac7ec), 29198 (ce95e649),
30625 (21ecceb9), 30645 (full pin 9af41da106652b272914e01e61c11767885d3862
3a2fdb934888be2ed1ddb50d), 30635 (6715f7af, stake 03ea67bd lineage).

## Deferral analysis (machine-checked kid-level, 15 in-flight/held batteries)

The in-flight overlap discipline checks 15 batteries: 12016 / 14711 /
12243 / 12166 / 14783 / 15540 / 16081 / 17118 / 20116 / 23769 / 28405 /
29198 / 30625 / 30635 / 30645. Kids for all 15 rebuilt from the same
frozen CSV (63 each, pin-verified). Informational overlap vs the
published 1845z (fe4b3f14) and 1955z (a8a8031d) prep keysets is reported
per class but never a deferral reason (adoption-pending candidates, not
in-flight).

- 34313 (269): DEFERRED - 1 kid overlap with in-flight 30645 (901494
  {30645,34313}). The freshly staked 30645 (1950z e6d890f9) already
  blocks this class.
- 34318 (270): DEFERRED - 1 kid overlap with in-flight 17118 (547235
  {17118,34318}).
- 34472 (272): DEFERRED - 1 kid overlap with held 16081 (494446
  {16081,34472}).
- 34635 (273): DEFERRED - 1 kid overlap with held 16081 (542498
  {16081,34635}).
- 34597 (274): DEFERRED - 1 kid overlap with in-flight 30645 (897082
  {30645,34597}).
- 34636 (275): DEFERRED - 1 kid overlap with held 16081 (542409
  {16081,34636}).
- 34598 (276): DEFERRED - 1 kid overlap with in-flight 30645 (887292
  {30645,34598}).
- 34840 (277): DEFERRED - 1 kid overlap with in-flight 17118 (495353
  {17118,34840}).
- 34897 (278): DEFERRED - 1 kid overlap with held 15540 (521752
  {15540,34897}).
- 34946 (280): DEFERRED - 1 kid overlap with held 15540 (524195
  {15540,34946}).

No citation-closable class in this batch (the seven listed classes
9486/16211/16865/20114/23768/33006/33879 all sit at earlier ranks), as
expected.

## Clean 0-overlap battery candidates (3 spares, keys sha256 pinned)

All three: exactly 63 serving rows, 0 dup s5_index, 0 dup key, 0 winchild,
not citation-closable, 0 witness overlap, 0 WIN overlap (132-key sweep and
post-1515z set), 0 kid overlap x 15 in-flight/held batteries.

- 34321 (271): legal 99..115 mean 108.889, priority 170..14708, keys
  sha256 fc8f6f20af39939808825b01e558fe32c02b04857d96107aa44ece1f69133bfe
  (2,529 bytes). Duals 9: 547239 {17121} p170, 901496 {30653} p171,
  957770 {34919} p174, 956003 {34942} p177, 958325 {34922} p181, 958324
  {34885} p196, 956124 {34070} p259, 887637 {29762} p432, 496091 {14846}
  p678.
- 34919 (279): legal 96..115 mean 108.746, priority 172..14709, keys
  sha256 01a4fcd9ebf535f37412a0527b3a6db950e30290006d8f54ef84959e9b2544db
  (2,707 bytes). Duals 9: 528857 {17121} p172, 897083 {30653} p173,
  957770 {34321} p174, 962388 {34942} p178, 962481 {34922} p182, 962398
  {34885} p197, 956128 {34070} p260, 887640 {29762} p433, 496093 {14846}
  p679.
- 34942 (281): legal 100..115 mean 109.492, priority 175..14710, keys
  sha256 59c9fd75e8f814ebb9b12ef35dc9b1c35d422309d63630dcd8794844db083c49
  (2,894 bytes). Duals 9: 495358 {17121} p175, 887293 {30653} p176,
  956003 {34321} p177, 962388 {34919} p178, 962496 {34922} p183, 962400
  {34885} p198, 956130 {34070} p261, 887642 {29762} p434, 496095 {14846}
  p680.

The three spares are mutually dual-linked (957770 {34321,34919}, 956003
{34321,34942}, 962388 {34919,34942}) and each shares exactly one dual
with the published (not in-flight) 250-258 prep candidate 30653 (901496 /
897083 / 887293), mirroring the 33673 cluster of the 259-268 prep. The
coordinator should treat 34321/34919/34942 as one dual cluster when
staking. Notable: 17121 is citation-closable lineage; 29762/14846 are u62
partners (cross-band witnesses); 34922/34885/34070 are adjacent-band
classes.

## Band-complete milestone

With this prep published, all 281 u63-band classes from the 1450z band
scan have published, pin-verified 63-row keyset preps. The battery
candidate queue for the coordinator now spans the full band: clean
spares published per batch (5 in 250-258, 4 in 259-268, 3 in 269-281,
plus the 1835z batch), deferred classes tagged with their single
in-flight blocker, and the citation-closable classes (33006 at 257,
33879 at 263) routed to adjudication.

## Files

- scripts/prep_ranks269_281.py (the full verification, reproducible from
  the frozen CSV)
- input/keys-<class>.txt x 13 (s5_index key legal, priority order,
  sha256-pinned above)
- output/prep-ranks269-281.log (full run output)

11x11 empty board UNKNOWN. Verdicts NOT consumed. All rows
adoption-pending scratch. WIN/LOSS adjudication is the chain owner's
exclusive right.
