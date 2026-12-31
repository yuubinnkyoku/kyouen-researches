# 2026-12-31 2135z n11-30635 / n11-28405 WIN-candidate raws independent re-verification (2100z long-term lane)

Cross-lane independent re-verification of the two remaining
December-31 WIN-candidate batteries, same restored-raws pattern as
the 2130z 30625 note: published audit script re-executed in a
fresh 2100z-lane sandbox on raws fetched back from main. No local
state from the owning lanes was used.

## n11-30635 (1750z lane, kit n11-30635-battery-1846z-20261231)

AUDIT done-keys=3 PASS=2 FAIL=1, the FAIL being exactly the
expected WIN tripwire (556400: WIN-gate-row + WIN-third-row).

- 556400 {17103,30635} p491 legal 96: gate pp1-pp4 @15M all
  result=1 node-exact 4,857,849; third A/B @15M pair-identical
  result=1 clean (5,702,914 / 3,005,597, ttOv 1,547,041). Matches
  the ck1 message (dbd5359c) byte-for-byte.
- 901467 LOSS(2) @15M standard clean, nodes 8,296,447.
- 897047 LOSS(2) 30M-battery (capres=30000000, res15=0), b-wave
  node-exact 16,494,004, matches the ck2 message (026e3410).

## n11-28405 (1745z lane, kit n11-28405-battery-1810z-20261231)

AUDIT done-keys=3 PASS=2 FAIL=1, the FAIL being exactly the
expected WIN tripwire (561681: WIN-gate-row + WIN-third-row).

- 561681 {16982,28405} legal 94: gate pp1-pp4 @15M all result=1
  node-exact 8,746,160; third A/B @15M pair-identical result=1
  clean (10,324,091 / 5,510,880, ttOv 6,129,788). Matches the ck1
  message (16d34dac) byte-for-byte. This is the key with three
  independent node-exact observations (r0/r1 parallel workers,
  lost r2 transcript record, clean r2b) per the owner's incident
  notes.
- 854577 LOSS(2) @15M, nodes 4,156,326 (cross-kit concordant
  closure with the 28003 kit prior, 4th observation).
- 866206 LOSS(2) @15M, nodes 4,555,801.

Both audits' REMAINING lists confirm the unmeasured keys (30635:
60 remaining, 28405: 60 remaining incl. the requeued 866210/
866213).

Method note: re-execution of the published audit scripts on
main-published raws by a different lane's session; re-verifies
raw-side invariants but is not a re-run of the engines and does
not re-measure anything.

11x11 empty board UNKNOWN. Verdicts NOT consumed. All rows
adoption-pending scratch. WIN/LOSS adjudication is the chain
owner's exclusive right.
