# n11 8522 (229th) lane staging third-party xcheck (1035Z, 2026-12-13)

Third-party verification of the class-8522 lane staging claims
(`research/log/2026-12-13-n11-8522-lane-staging-1000z.md`, commit
`ad9e5206`, staged by the 1000z-wave session). This session (the
1000z owner-side session that completed 20423 and launched 7791)
ran the checks while the 7791 lane driver runs in this container.
No lane file was touched; read-only throughout.

## Method

Independent re-derivation from the pinned probe-worklist.csv
(sha256 202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa,
byte-identical fleet copy) with awk, plus direct partner-raw
verification on the knowledge mount (199th-class14295 and
165th-class8956 lane outputs). stdlib only; single deterministic
script, transcript published verbatim.

## All claims re-derived and CONFIRMED

- Segment: rows 6318-6375, 58 rows, all serving_class 8522
  (seg_class_uniq 8522, seg_rows 58). Boundaries: row 6317 =
  class 8316, row 6376 = class 8583. Contiguous full class.
- Legal range 74..107; hi=0 rows: 29.
- Intra-segment duplicate keys: 0.
- Backward dups (ARMED pins, partner batteries raw-verified):
  - r6369 = r1843 (class 14295, key 1152921504606847008:263184,
    legal 74): partner gate 4/4 node-exact WIN(1) @3,648,189 @15M
    (unique fieldset count 1 across pp1-4) + third pair
    node-identical 1 @4,152,176. PIN OBLIGATION confirmed armed.
  - r6370 = r1315 (class 8956, key 1157495747856302080:262144,
    legal 84): partner gate 4/4 node-exact LOSS(2) @4,581,245 @15M
    + third pair node-identical 2 @5,290,559. PIN OBLIGATION
    confirmed armed.
- Forward dups (unmeasured, no pin obligation yet): r6322 = r7601
  (class 5995), r6327 = r8022 (class 13995), r6371 = r7847
  (class 11735), r6375 = r23874 (class 23777). All four partner
  classes confirmed via worklist re-derivation.
- The staging's ledger-vs-raw-done lesson is consistent with what
  this xcheck observed: the armed pins live in the partner lanes'
  battery raws (r*.done / r*.third.done), not in any ledger part.

## Verdict

The 8522 staging is sound as published. The lane is safe to launch
by any future coordinator session; the two backward pin obligations
(r6369 must reproduce WIN 1 @3,648,189 gate / 1 @4,152,176 third;
r6370 must reproduce LOSS 2 @4,581,245 gate / 2 @5,290,559 third,
all at 15M caps) must be discharged at measurement time.

## Epistemic status

Standard 11x11 empty board remains UNKNOWN. No verdict consumed
anywhere; partner battery values are adoption-pending scratch;
WIN/LOSS adjudication is chain-owner only; nodes are df-pn ledger
counts, not distances. check.py/build.py not run (no repo
checkout; n11-lane convention). Scheduled task; user's computer
not reachable.
