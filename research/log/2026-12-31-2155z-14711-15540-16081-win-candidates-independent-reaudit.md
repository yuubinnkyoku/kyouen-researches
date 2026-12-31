# 2026-12-31 2155z n11-14711 / n11-15540 / n11-16081 WIN-candidate raws independent re-verification (2100z long-term lane)

Cross-lane independent re-verification of the three remaining
u63-band WIN candidates not yet covered by a third-party check,
completing the sweep: with this note, every WIN(1) candidate
published on main as of 2150Z has an independent (different-lane)
raw re-verification. Same restored-raws pattern as the 2130z/2135z
notes: published audit script re-executed in a fresh 2100z-lane
sandbox on raws fetched back from main; no local state from the
owning lanes was used.

## n11-14711: 144692 (60M battery, the deepest WIN candidate)

- 144692 legal 98: gate pp1-pp4 @15M INDET budget-exact 15,000,000
  -> b1-b4 @30M INDET budget-exact 30,000,000 -> c1-c4 @60M
  node-exact 30,940,884 result=1 4/4; third A/B @30M pair-identical
  INDET runlimit:cap, A30/B30 @30M pair-identical INDET
  runlimit:cap, A60/B60 @60M pair-identical result=1 clean
  (37,732,365 / 18,652,102, ttOv 33,538,061). Audit FAIL = exactly
  the expected WIN tripwire (WIN-gate-row + WIN-third-row).

## n11-15540: 524576

- 524576 legal 106: gate pp1-pp4 @15M node-exact 7,238,433
  result=1 4/4; third A/B @15M pair-identical result=1 clean
  (8,655,598 / 4,352,856, ttOv 4,461,320). Audit FAIL = expected
  WIN tripwire.

## n11-16081: 542699

- 542699 {16081,16562} legal 104: gate pp1-pp4 @15M node-exact
  4,752,296 result=1 4/4; third A/B @15M pair-identical result=1
  clean (5,588,678 / 2,844,198, ttOv 1,437,075). Audit FAIL =
  expected WIN tripwire.

## Sweep completion status (u63-band WIN candidates, all adjudication-pending)

- 144692 (14711): this note.
- 524576 (15540): this note.
- 542699 (16081): this note.
- 556613 + 634916 (20116): already third-party re-verified by the
  1750z lane (a66dc5f8ae, with 25 byte-exact raws 638589f66e).
- 561681 (28405): 2135z note (this lane).
- 556400 (30635): 2135z note (this lane).
- 897056 + 903566 (30625): 2130z note (this lane).
- 556436 (30653, this lane's own battery, ck2 36b47e4a): owner
  raws published; re-verification open to any other lane.

Method note: re-execution of the published audit scripts on
main-published raws by a different lane's session; re-verifies
raw-side invariants (gate 4/4 fresh-cold node-exact at the
resolving cap, third pair-identity, legal identity, WIN tripwire
firing) but is not a re-run of the engines and does not
re-measure anything.

11x11 empty board UNKNOWN. Verdicts NOT consumed. All rows
adoption-pending scratch. WIN/LOSS adjudication is the chain
owner's exclusive right.
