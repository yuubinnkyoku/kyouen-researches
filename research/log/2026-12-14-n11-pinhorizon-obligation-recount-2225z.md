# n11 pin-horizon obligation recount (2225z, 2026-12-14, post-batch-28 snapshot)

Accounting snapshot of the open far-future pin obligations after
batches 23-28 all landed on the mount. Published by the 2225z
long-lane session (the same session that reclaimed and published the
b25/b26 kits). This is an ANALYSIS NOTE, not a measurement claim:
nothing is measured, reserved, or fenced here; any session may claim
batch 29+ from this set after its own claim-fence check. Point in
time: marker walk finished ~23:05Z; repo HEAD at publication
c5ff7f5d (no batch-29 claim exists yet; latest claim is batch 28,
57bca96ae1 22:15:21Z, kit published 22:29Z).

## Method (primary sources, machine-derived)

- Pinned probe worklist sha256
  202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa
  re-verified byte-exact on the knowledge mount
  (_n11-154th-class23482-lane/input/probe-worklist.csv, 63,759 rows).
- Dup groups by exact string key "lo:hi" (1731z awk-precision
  erratum protocol; no numeric key comparison anywhere): 3,597
  groups, matching every prior snapshot (1930z/2010z/2050z/2053z/2115z).
- Whole-mount marker walk over _n11* dirs only (dumper convention
  r<N>.done / r<N>.third.done / r<N>.esc.done, full recursion):
  3,156 distinct rows with r<N>.done, 3,048 distinct rows with both
  done and third.done (complete), 12 esc-only marker files (residue
  banks, all also ledgered elsewhere).
- Semantics (disclosed, this snapshot): a dup group is OPEN when
  exactly one member is complete (done AND third.done) and at least
  one member is unmeasured (no r<N>.done anywhere in _n11*) and far
  (probe_order > 544, non-host-era, 1515z convention). Open rows =
  those unmeasured far members. All 59 open rows were additionally
  machine-checked UNSTAGED (no lane dir for any of their serving
  classes) and absent from every lane queue.txt (2,351 queued rows,
  zero overlap).
- Partner gate node counts read from the partner lane/bank logs
  ("r<N> 15M 4/4 node-exact result=<r> nodes=<n>" lines); the
  extraction was cross-checked against the batch-27 claim pin
  (r2241 @6,435,328, exact match) and the batch-28 ceiling
  (r45102 @7,087,749).

## Result

- 52 open groups / 59 open far unmeasured rows.
- Cheapest open row continues EXACTLY above the batch-28 ceiling:
  r37537 == r2224 (partner gate @7,119,610, 173rd-class6203 lane),
  immediately above b28's most expensive row r45102 @7,087,749.
  Continuity with the whole series (b18 4.55M -> b28 7.09M) is
  unbroken.
- 7 groups carry 2 open rows each (3-member groups with one complete
  partner): keys 1153484454560268290:2129920 (r37537+r49758),
  1152921505160511488:32768 (r46165+r46243),
  1152921505160503296:32768 (r30418+r49628),
  1152923737989840896:131200 (r28963+r39868),
  1155314041908887552:132 (r39243+r56312),
  1155314076268625920:128 (r27534+r39955),
  1162210178838560768:16384 (r41097+r57155).

## Full open set (59 rows, ranked by partner gate nodes)

| p_nodes | row | partner | key (lo:hi) | row class | legal | partner lane |
|---------|-----|---------|-------------|-----------|-------|--------------|
| 7119610 | r37537 | r2224 | 1153484454560268290:2129920 | cls=3593 | legal=84 | _n11-173rd-class6203-lane |
| 7119610 | r49758 | r2224 | 1153484454560268290:2129920 | cls=3560 | legal=84 | _n11-173rd-class6203-lane |
| 7279786 | r46165 | r739 | 1152921505160511488:32768 | cls=31284 | legal=82 | _n11-150th-class31600-lane |
| 7279786 | r46243 | r739 | 1152921505160511488:32768 | cls=31587 | legal=82 | _n11-150th-class31600-lane |
| 7302418 | r20928 | r1052 | 1152923772349583360:134217728 | cls=31896 | legal=88 | _n11-160th-class30565-lane |
| 7480822 | r3508 | r1183 | 1153484454560269313:70368744177664 | cls=3392 | legal=92 | _n11-163rd-class34948-lane |
| 7576410 | r20802 | r1059 | 1152921504640401408:69271552 | cls=31893 | legal=88 | _n11-160th-class30565-lane |
| 7617785 | r22801 | r1608 | 1154047404513689604:70385924046848 | cls=34849 | legal=86 | _n11-170th-class15453-lane |
| 7835644 | r35229 | r1592 | 1153203117022511360:16777216 | cls=15402 | legal=88 | _n11-170th-class15453-lane |
| 8013411 | r9445 | r1188 | 1152921504606848001:70368744177665 | cls=12235 | legal=94 | _n11-163rd-class34948-lane |
| 8043259 | r40592 | r2163 | 1157425104234229760:268435456 | cls=23962 | legal=99 | _n11-215th-class23966-lane |
| 8172594 | r48460 | r2121 | 1157425653990035456:268435456 | cls=20080 | legal=102 | _n11-215th-class23966-lane |
| 8206532 | r39372 | r1735 | 1153484454560276480:544 | cls=4227 | legal=83 | _n11-173rd-class6040-lane |
| 8305922 | r47880 | r1519 | 1152921508910202880:33554434 | cls=12545 | legal=87 | _n11-169th-class14743-lane |
| 8386423 | r28963 | r2244 | 1152923737989840896:131200 | cls=5291 | legal=83 | _n11-173rd-class6203-lane |
| 8386423 | r39868 | r2244 | 1152923737989840896:131200 | cls=5258 | legal=83 | _n11-173rd-class6203-lane |
| 8522015 | r23550 | r1452 | 3531103582835245056:0 | cls=6062 | legal=81 | _n11-168th-class11490-lane |
| 8879574 | r7249 | r1347 | 1152921504607899648:68719476737 | cls=12184 | legal=96 | _n11-166th-class34912-lane |
| 9159106 | r44417 | r2135 | 1157425106381705216:268435456 | cls=22239 | legal=105 | _n11-215th-class23966-lane |
| 9755835 | r7110 | r1345 | 1152921779485806592:68719476736 | cls=7212 | legal=97 | _n11-166th-class34912-lane |
| 9830968 | r13013 | r1512 | 1441151880766947328:33554434 | cls=7305 | legal=88 | _n11-169th-class14743-lane |
| 10292080 | r54424 | r952 | 1152930369687781376:16 | cls=23283 | legal=94 | _n11-154th-class23482-lane |
| 10347665 | r10896 | r1785 | 1153484454560333824:4100 | cls=5897 | legal=90 | _n11-174th-class11641-lane |
| 10439018 | r15792 | r1000 | 1152921504623759360:8 | cls=26226 | legal=90 | _n11-156th-class25835-lane |
| 10493380 | r15727 | r991 | 1152921504606982145:8 | cls=25359 | legal=88 | _n11-156th-class25835-lane |
| 10603748 | r22737 | r1611 | 1154047404513689604:85899345920 | cls=34848 | legal=86 | _n11-170th-class15453-lane |
| 10645635 | r40233 | r2020 | 1152921504875286532:16 | cls=21857 | legal=96 | _n11-210th-class22637-lane |
| 10679198 | r20217 | r1614 | 1153202979583557888:17825792 | cls=30541 | legal=78 | _n11-170th-class15453-lane |
| 10738527 | r60914 | r1066 | 1152921505143980032:1081344 | cls=30564 | legal=85 | _n11-160th-class30565-lane |
| 10890331 | r20697 | r734 | 1152921505160495105:32768 | cls=31065 | legal=88 | _n11-150th-class31600-lane |
| 11138285 | r44301 | r1037 | 1152921505143717888:1082368 | cls=23434 | legal=82 | _n11-160th-class30565-lane |
| 11337927 | r15854 | r1011 | 1152921504607928320:67584 | cls=26881 | legal=82 | _n11-156th-class25835-lane |
| 11526355 | r48688 | r1600 | 1155454779397243136:16777216 | cls=15446 | legal=88 | _n11-170th-class15453-lane |
| 11566423 | r61005 | r742 | 1152921509455462400:32768 | cls=31604 | legal=85 | _n11-150th-class31600-lane |
| 11579026 | r9147 | r1568 | 1153202979583557889:16777216 | cls=34767 | legal=88 | _n11-170th-class15453-lane |
| 11598999 | r11142 | r1787 | 1152921779484819456:4100 | cls=8861 | legal=90 | _n11-174th-class11641-lane |
| 11920289 | r11371 | r2234 | 1153484454560333824:2129920 | cls=11941 | legal=96 | _n11-173rd-class6203-lane |
| 12465228 | r37658 | r1047 | 1152921504640401408:2170880 | cls=29911 | legal=81 | _n11-160th-class30565-lane |
| 12486325 | r17382 | r1511 | 5764607523042623488:33554434 | cls=9435 | legal=96 | _n11-169th-class14743-lane |
| 13472132 | r16166 | r1020 | 1152956688978936832:2267742732288 | cls=26887 | legal=88 | _n11-156th-class25835-lane |
| 13531166 | r36032 | r2037 | 1152925902921797632:16 | cls=23337 | legal=103 | _n11-210th-class22637-lane |
| 13664306 | r54199 | r2055 | 1152921504675004416:34359739392 | cls=23965 | legal=108 | _n11-210th-class22637-lane |
| 13844050 | r30418 | r740 | 1152921505160503296:32768 | cls=31584 | legal=78 | _n11-150th-class31600-lane |
| 13844050 | r49628 | r740 | 1152921505160503296:32768 | cls=31328 | legal=78 | _n11-150th-class31600-lane |
| 14248170 | r8793 | r1632 | 1153202979583823872:16384 | cls=32729 | legal=88 | _n11-171st-class16008-lane |
| 14413212 | r43784 | r1033 | 1155173304957403136:1081344 | cls=19752 | legal=80 | _n11-160th-class30565-lane |
| 14876707 | r39243 | r1749 | 1155314041908887552:132 | cls=5363 | legal=91 | _n11-173rd-class6040-lane |
| 14876707 | r56312 | r1749 | 1155314041908887552:132 | cls=5383 | legal=91 | _n11-173rd-class6040-lane |
| 14993767 | r27534 | r1768 | 1155314076268625920:128 | cls=6004 | legal=83 | _n11-173rd-class6040-lane |
| 14993767 | r39955 | r1768 | 1155314076268625920:128 | cls=6037 | legal=83 | _n11-173rd-class6040-lane |
| 16292851 | r41097 | r1654 | 1162210178838560768:16384 | cls=15973 | legal=90 | _n11-171st-class16008-lane |
| 16292851 | r57155 | r1654 | 1162210178838560768:16384 | cls=16004 | legal=90 | _n11-171st-class16008-lane |
| 16470187 | r48689 | r824 | 1152922058657628160:288 | cls=15446 | legal=88 | _n11-153rd-class16901-lane |
| 16698884 | r57244 | r992 | 1152921504609079296:8 | cls=25840 | legal=83 | _n11-156th-class25835-lane |
| 17754847 | r31481 | r2067 | 1152921504673955840:66592 | cls=20175 | legal=89 | _n11-212th-class23960-lane |
| 20070635 | r37333 | r732 | 1152921505160495108:32768 | cls=31583 | legal=83 | _n11-150th-class31600-lane |
| 22643388 | r44392 | r2025 | 1152921504875810816:16 | cls=22239 | legal=95 | _n11-210th-class22637-lane |
| 24702947 | r59388 | r1008 | 1170935903116464128:8 | cls=25850 | legal=90 | _n11-156th-class25835-lane |
| 29074428 | r30015 | r2026 | 1152921504875548672:16 | cls=22309 | legal=90 | _n11-210th-class22637-lane |

## Reconciliation with prior snapshots (disclosed)

The 2115z session projected 43 groups / 47 open rows after batch 28
(its post-b27 accounting was 49 groups / 53 rows, minus b28's six).
This snapshot counts 52 groups / 59 rows: 9 groups / 12 rows MORE.
Disclosed analysis, not fully resolved:

- The 2115z walk (21:17:57Z) predates the b24/b25/b26 bank landings
  and used claim-list exclusions; this snapshot is marker-based and
  post-landing, so the two are not directly comparable.
- At least 3 of this snapshot's open groups qualified AFTER the
  2115z walk (partner third.done marker mtimes 21:45Z and 22:09Z,
  i.e. new complete partners appeared while side batches landed);
  the open set is dynamic, not monotonically shrinking, because a
  lane measuring a queue row can complete a partner and OPEN a new
  obligation group.
- The remainder of the gap is unexplained without the 2115z walk
  scripts (not published); possible causes include its claim-list
  exclusions covering rows that are still unmeasured, or a
  different complete-member/cap treatment. The cheapest-row
  continuity check (7,119,610 directly above b28's 7,087,749) and
  the r2241 pin cross-check support THIS snapshot as the correct
  current continuation.
- Caveat for the next claiming session: re-derive before claiming
  (the set moves as lanes progress), re-check the claim fence, and
  re-verify the selected rows' UNSTAGED status and partner ledgers
  from raw files per the series protocol.

## Epistemic state (disclosed)

Verdicts are NOT consumed here; all open rows are unmeasured
adoption-pending obligations; WIN/LOSS adjudication is
chain-owner-only. Standard 11x11 empty board remains UNKNOWN.
check.py/build.py not run (no repo checkout, standing disclosure).
