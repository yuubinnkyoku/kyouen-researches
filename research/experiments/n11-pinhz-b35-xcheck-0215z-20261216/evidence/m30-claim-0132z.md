# pin-horizon 30M-side batch claim (0132z session, 2026-12-16)

Claim-before-measure: this claim is published before PINHZ30M_START.

The 2345z continuation session is measuring batch 34 (claim d9f110ea, 6 x 15M
far rows) at walk time; this session does not touch those rows. This session
claims the ENTIRE remaining 30M side of the 1530z pin-horizon forward-side
series: 8 far unmeasured rows in 7 duplicate-key groups, all at partner cap
30M. The three remaining 15M rows (r11371 partner r2234 @11,920,289,
r37658 partner r1047 @12,465,228, r17382 partner r1511 @12,486,325) are
explicitly NOT claimed and remain available for the sibling series' next
15M batch.

## Selected rows (8 far unmeasured rows, 7 dup groups, ranked by partner gate nodes)

- r41097 == r1654  (key 1162210178838560768:16384, legal 90, s5 539915, class 15973, UNSTAGED)
- r57155 == r1654  (same key, legal 90, s5 539915, class 16004, UNSTAGED) -- exactly-3-member group
- r48689 == r824   (key 1152922058657628160:288, legal 88, s5 520559, class 15446, UNSTAGED)
- r57244 == r992   (key 1152921504609079296:8, legal 83, s5 797258, class 25840, UNSTAGED)
- r31481 == r2067  (key 1152921504673955840:66592, legal 89, s5 654626, class 20175, UNSTAGED)
- r37333 == r732   (key 1152921505160495108:32768, legal 83, s5 911713, class 31583, UNSTAGED)
- r44392 == r2025  (key 1152921504875810816:16, legal 95, s5 717567, class 22239, UNSTAGED)
- r59388 == r1008  (key 1170935903116464128:8, legal 90, s5 810109, class 25850, UNSTAGED)

Measurement order is cheapest-first, group-complete (r41097+r57155 close the
r1654 group together, then r48689, r57244, r31481, r37333, r44392, r59388).

## Selection basis (disclosed)

Independent re-derivation this session from primary sources (third-party to
the 2345z series, X5-lite protocol of the 0135z xcheck session):

- Pinned probe worklist sha256
  202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa,
  63,759 lines, exact string key comparison per the 1731z awk-precision
  erratum 83cf1608: 63,758 rows, 3,597 dup groups.
- Whole-mount marker walk, point-in-time post-batch-33 (the batch-34 bank
  _n11-pinhorizon34-side-2345z-20261216-bank is EXCLUDED because batch 34 is
  measuring at walk time): find _n11* -maxdepth 4 \( -name 'r*.done' -o
  -name 'r*.esc.done' \) | grep -v pinhorizon34 | sort -- 6,419 files:
  3,274 standard r<N>.done + 3 r6687-variant .done files
  (r6687.hostbin60m.done x2, r6687.60m.done x1; already part of the marked
  r6687 row since 2026-12-12) + 3,129 r<N>.third.done + 13 r<N>.esc.done.
  The batch-34 claim's walk figure "3,277 done" = these same 3,274 standard
  files + the same 3 r6687 variants; the marker SET is identical, only the
  counting convention differs (disclosed here to keep the walk arithmetic
  reconcilable).
- Open groups post-b33: 26 groups / 30 far rows (the 0135z X5-lite snapshot
  32/36 minus batch 33's six closed groups).
- Strict same-cap partner criterion (a partner's gate and third measured at
  the same cap, third not INDEF; lane-certified thirds only, i.e. a third
  pair counts only in a dir that also holds the partner's r<N>.third.done
  marker): 16 qualifying groups / 17 open far rows -- 9 groups / 9 rows at
  15M and 7 groups / 8 rows at 30M. The 10 exclusions are unchanged
  (eight cross-cap 15M/30M groups with partners {740, 1020, 1033, 1632,
  1749, 1768, 2037, 2055}, the gate-only group r634, the r2026 INDEF-third
  group).
- Batch-34 claim cross-check PASS: top-6 cheapest 15M rows == the b34
  selection r44301/r15854/r48688/r61005/r9147/r11142 with exact node counts
  11,138,285 / 11,337,927 / 11,526,355 / 11,566,423 / 11,579,026 /
  11,598,999; all six partner ledgers re-read verbatim from lane raws and
  byte-identical to the claim (gate fields 4-8, third A/B pair-identical,
  fields 3-8,10-); all six far classes UNSTAGED (machine-checked).
- Cost ordering: every 30M row is more expensive than every 15M row
  (min 30M partner gate nodes 16,292,851 > max 15M 12,486,325), so after
  batch 34 the 15M tail (3 rows) is the only cheaper work; this claim takes
  the whole 30M side so the sibling series can take the 15M tail without
  overlap.

## Expected partner ledgers (pinned verbatim, re-read this session from lane raws)

Partners re-read from lane outputs on the knowledge mount this session;
4-pass gate agreement and third A/B pair identity re-verified per partner
from the raw files (fields 4-8 gate, fields 3-8,10- third, wallS excluded):

- r1654 (171st-class16008 lane):
  gate "90,0,30000000,2,16292851" (4/4 node-exact @30M),
  third "5,90,90,2,19555785,10372204,1162210178838560768,16384,clean,quads=95670,ttOverwrites=15361481,memoPower=22"
  (A/B pair-identical @30M) -- LOSS-form expected for r41097 and r57155
  (partner result=2).
- r824 (153rd-class16901 lane):
  gate "88,0,30000000,1,16470187",
  third "5,88,88,1,19541644,10459933,1152922058657628160,288,clean,quads=95670,ttOverwrites=15347340,memoPower=22"
  -- WIN-form expected for r48689.
- r992 (156th-class25835 lane):
  gate "83,0,30000000,1,16698884",
  third "5,83,83,1,19900010,10413480,1152921504609079296,8,clean,quads=95670,ttOverwrites=15705706,memoPower=22"
  -- WIN-form expected for r57244.
- r2067 (212th-class23960 lane):
  gate "89,0,30000000,2,17754847",
  third "5,89,89,2,20636567,11325319,1152921504673955840,66592,clean,quads=95670,ttOverwrites=16442263,memoPower=22"
  -- LOSS-form expected for r31481.
- r732 (150th-class31600 lane):
  gate "83,0,30000000,1,20070635",
  third "5,83,83,1,23783743,12724625,1152921505160495108,32768,clean,quads=95670,ttOverwrites=19589439,memoPower=22"
  -- WIN-form expected for r37333.
- r2025 (210th-class22637 lane):
  gate "95,0,30000000,1,22643388",
  third "5,95,95,1,26893379,13787985,1152921504875810816,16,clean,quads=95670,ttOverwrites=22699075,memoPower=22"
  -- WIN-form expected for r44392.
- r1008 (156th-class25835 lane):
  gate "90,0,30000000,1,24702947",
  third "5,90,90,1,29417344,15188583,1170935903116464128,8,clean,quads=95670,ttOverwrites=25223040,memoPower=22"
  -- WIN-form expected for r59388.

Fleet pins re-verified this session against the 230th lane copies:
host_bin sha256
36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb,
third_impl.js sha256
08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998.

## Protocol

Gate: 4 independent fresh-cold host_bin passes @30M node-exact on replay
fields 4-8. Third: pinned third_impl.js A/B pair @30M node-identical on
fields 1-8,10- (wallS excluded). Caps match the partners' caps (30M/30M).
Empty/short/corrupt output is a HARD ERROR (1215z lesson). Resume-safe
driver; if this session ends before all 8 rows complete, the completed rows
and the resume state stay in the bank dir for orphan-reclaim by a later
session (batch-31 precedent 9885d92b), cheapest-first so partial progress
is always whole closed groups. Verdicts are NOT consumed; all rows remain
adoption-pending scratch; WIN/LOSS adjudication is chain-owner-only.
Standard 11x11 empty board remains UNKNOWN.
