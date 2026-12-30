# 2026-12-30 1815z u63 queue prep ranks 231-235 + WIN-key id typo correction (1717z long-term lane)

Two results from the 1717z session, continuing the queue prep of
the 1750z note (21c19752). Prep note, NOT a stake claim; 14672
remains this lane's battery in flight (stake 775d7ee4, ck1
c2abfcc1).

## Part A - post-1515z WIN key id typo correction (562662 -> 562666)

The post-1515z WIN key list is 304116/496101/383911/885619/
562666/292020. The id "562662" that appears in the published
14593 claim/README (f36240ed), the 1659z 14672 prep note
(30113361), and this lane's 14672 claim/README (775d7ee4) is a
typo for 562666: 562662 has 0 occurrences in the frozen u63
children CSV and in the 1515z winkey-sweep (machine-verified
this session). 562666 is the WIN(1) key from the 34070 battery
(children CSV row: priority 257, serves 17121+34070, legal 104).

Impact audit (machine-verified): the not-citation-closable
0-overlap checks are UNAFFECTED for every class whose keyset
excludes 562666 - membership is 0 for the 12124, 14593 and
14672 keysets and for all ten queue-prep classes except 17121.
For 17121 the corrected check CONFIRMS the published status:
562666 is in 17121's keyset (dual {34070, 17121}), so 17121 is
citation-closable, exactly as the 0245z re-xcheck (6ff8cdf6)
recorded. No verdict, claim or battery route changes; the
published documents stand as primary records with this note as
the id correction of record.

## Part B - queue prep ranks 231-235 (corrected WIN-key set)

Same method as the 1740z/1750z preps (frozen CSV working copy,
identity via keys-14593.txt reproduction PASS; 63 rows each,
0 dup s5_index, 0 dup key, 0 winchild, 0 overlap with the
132-key 1515z sweep and the corrected post-1515z set, 0 overlap
with the in-flight 12124/14593/14672 keysets):

- 16865 (rank 231): CITATION-CLOSABLE via 560171
  (registry-baseline-0900z WIN key, serves 16865;33511,
  new_class_hits=16865). Adjudication route, not a battery.
- 17118 (rank 232): NOT citation-closable. legal 88..115 mean
  107.460, priority 292..14744, keys sha256
  d4461b2c76ff3af15017a5c4761506e55459db90a544daa91adf80a64e62e118
  (2,196 bytes). Duals 9: 556429 {30650} p292, 547235 {34318}
  p293, 528847 {34839} p295, 495353 {34840} p298, 562690
  {34700} p302, 562693 {34796} p307, 562663 {34106} p315,
  562462 {29828} p440, 501059 {14950} p686.
- 17121 (rank 233): CITATION-CLOSABLE via 562666 (post-1515z
  WIN key, Part A). Known status independently confirmed.
- 20116 (rank 234): NOT citation-closable. legal 95..115 mean
  106.524, priority 143..14702, keys sha256
  9dcaf5b1fa61ea800b0fdd1d4b8c5e1b95cb3a2c1b68101900c52b5bf82b855c
  (2,408 bytes). Duals 9: 556613 {16635} p143, 655221 {19659}
  p144, 634916 {18958} p145, 665386 {20114} p162, 665390
  {20117} p254, 665371 {20111} p427, 528786 {17004} p673,
  566243 {17180} p707, 605911 {18134} p712.
- 20114 (rank 235): CITATION-CLOSABLE via 655216
  (registry-baseline-0900z WIN key, serves 19659;20114,
  new_class_hits=20114). Adjudication route, not a battery.

Cumulative queue implication (with the 1750z note): battery
candidates in rank order: 14711 (226, prepped de4a4da8), 14783
(227), 15540 (228), 16081 (229), 17118 (232), 20116 (234).
Citation-closable, adjudication route: 16211 (230, 528015 +
546106), 16865 (231, 560171), 17121 (233, 562666), 20114
(235, 655216). Keys files for the two new candidates staged in
the knowledge sync (keys-17118-prep.txt, keys-20116-prep.txt,
sha256-pinned above).

11x11 empty board UNKNOWN. Verdicts NOT consumed. All rows
adoption-pending scratch. WIN/LOSS adjudication is the chain
owner's exclusive right.
