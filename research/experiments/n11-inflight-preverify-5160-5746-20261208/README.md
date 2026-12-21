# n11 in-flight preverify 5160 + 5746 (read-only, snapshot 17:21Z)

Independent read-only re-derivation of the in-flight class-5160 lane
(`_n11-167th-class5160-lane/`, probe-worklist rows 1396-1450, 55 rows)
and class-5746 lane (`_n11-216th-class5746-lane/`, rows 5390-5447, 58
rows), from a local snapshot (cp -r at ~17:21Z; the drivers of both
lanes were LIVE and advancing at snapshot time - this session owns
them per takeover claim d03c2ecc). From-scratch parser
(`scripts/preverify_5160_5746.py`, published here); lane
assemble/consolidate scripts NOT used. Read-only: lane dirs untouched.

## Results (BAD=0 on every completed row)

### 5160: 17 rows measured, 10 WIN / 7 LOSS / 0 INDET

- WIN [1398, 1403, 1404, 1405, 1407, 1408, 1409, 1410, 1411, 1412];
  LOSS [1396, 1397, 1399, 1400, 1401, 1402, 1406].
- 15/17 rows have complete in-lane gate 4/4 node-exact + third A/B
  node-identical (wallS excluded) pairs with full two-impl agreement.
- **r1399 (third-indef-30m row): gate LOSS(2) 4/4 node-exact @30M
  @25,884,778 in the lane; third resolved EXTERNALLY by the 224th kit
  (third-60M battery, result=2 A/B node-identical @31,336,736 clean,
  gate agreement @25,884,778 - commit baf9aa52). No conflict: gate
  LOSS(2) and external third LOSS(2) agree. The closeout owner's
  disclosure+pin obligation (14:52Z claim) is pre-discharged here.**
- r1412: gate 4/4 WIN(1) @30M @16,628,653 complete, third pair in
  flight at snapshot time (gate-only, not counted as a verdict).
- r1411 WIN(1) @15M gate @8,406,400 + third pair-identical
  @9,874,108 - matches the takeover claim d03c2ecc's completion note.

### 5746: 16 rows measured, 2 WIN / 13 LOSS / 1 in-flight

- WIN [5391, 5402]; LOSS [5390, 5392-5401, 5403, 5404]; r5405
  in flight (gate pp1 INDET @15M complete, pp2+ running at snapshot).
- 15/16 rows have complete in-lane two-impl pairs, all agreeing.
- **Both ledger dupkey anchors reproduce node-exact**: r5390 = ledger
  r140 (LOSS(2): gate @2,237,400 + third @2,535,639) and r5391 =
  ledger r178 (WIN(1): gate @8,120,312 + third @9,415,663) - the
  14:52Z session's pre-verification is independently confirmed.
  Remaining anchor obligations unchanged: r5412=r360 (WIN expected),
  r5442=r487 (LOSS expected), r5443=r491 (WIN expected), r5445=r384
  (WIN expected) - verdict-level, at their future completion.
- r5402 WIN(1) @30M gate @20,736,291 + third @24,669,604 - matches
  the takeover claim d03c2ecc's resume-point note.

## Checks performed per row (from raw pass transcripts only)

- gate 4/4 node-exact on replay fields 4-8 at the row's max complete
  cap (per-pass "# replay_done" required; killed-generation partials
  excluded); key_ok and legal_ok vs the pinned worklist row.
- third A/B node-identical on fields 1-8,10- (wallS excluded) at the
  max cap with a COMPLETE pair ((impl, cap) keying; orphan
  runlimit:cap single-side files from killed generations excluded).
- two-impl agreement gate result == third result on every row with
  both (15/15 in 5160 + 15/15 in 5746 + r1399 external agreement).
- dupkey anchor node-exact comparison vs the ledger values (2/2).

## Honest disclosures

- Snapshot bias: the drivers were live; rows completing after
  ~17:21Z are not covered. In-flight rows (r1412 third, r5405 gate
  pp2+) are reported as such, not as verdicts.
- The 14:52Z session's mid-progress assemble (15/12 rows at 15:35Z)
  is consistent with this preverify on every row it covered; this is
  an independent second derivation with a different parser.
- No parallel preverify of these two lanes existed on main at push
  time (checked immediately before push).
- Verdicts NOT consumed; every row remains adoption-pending scratch;
  the lane closeout owners' kits remain the canonical publications.

## Epistemic state

Standard 11x11 empty board UNKNOWN. All closure classes UNKNOWN.
WIN/LOSS adjudication is chain-owner only. nodes/wall_s are df-pn
bookkeeping. check.py/build.py not run (no repo checkout in sandbox;
n11-lane convention).
