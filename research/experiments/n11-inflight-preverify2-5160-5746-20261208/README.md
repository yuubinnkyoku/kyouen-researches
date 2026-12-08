# n11 in-flight preverify #2: 5160 + 5746 (read-only, snapshot ~17:44Z)

Second independent read-only re-derivation of the in-flight class-5160
lane (`_n11-167th-class5160-lane/`, probe-worklist rows 1396-1450, 55
rows) and class-5746 lane (`_n11-216th-class5746-lane/`, rows
5390-5447, 58 rows), from a local snapshot (cp at ~17:43-44Z; both
drivers LIVE and advancing - this session owns them per takeover
claim d03c2ecc). This extends the first preverify
(`n11-inflight-preverify-5160-5746-20261208`, commit 1e745dba,
snapshot 17:21Z) with every row completed between the two snapshots.
From-scratch parser (`scripts/preverify2_5160_5746.py`, published
here); lane assemble/consolidate scripts NOT used. Read-only: lane
dirs untouched.

## Results (BAD=0 on every completed row)

### 5160: 21 completed rows, 13 WIN / 8 LOSS / 0 INDET (+r1417 in flight)

- WIN [1398, 1403, 1404, 1405, 1407, 1408, 1409, 1410, 1411, 1412,
  1414, 1415, 1416]; LOSS [1396, 1397, 1399, 1400, 1401, 1402, 1406,
  1413].
- 20/21 rows have complete in-lane gate 4/4 node-exact + third A/B
  node-identical (wallS excluded) pairs with full two-impl agreement;
  r1399's third is external (224th kit third-60M battery, LOSS(2)
  A/B @31,336,736 clean, agreeing with the lane gate LOSS(2)
  @25,884,778 - unchanged from preverify #1).
- **r1412 two-impl closure (new since preverify #1)**: gate 4/4
  node-exact WIN(1) @30M @16,628,653 + third A/B pair node-identical
  WIN(1) @19,797,202 @30M. Preverify #1 had this row gate-only.
- New rows since preverify #1: r1413 LOSS(2) @15M (gate @4,037,170 +
  third @4,654,773), r1414 WIN(1) @15M (gate @4,840,738 + third
  @5,558,062), r1415 WIN(1) @15M (gate @4,318,696 + third
  @5,010,375), r1416 WIN(1) @15M (gate @4,005,442 + third
  @4,619,627) - all two-impl complete.
- r1417 IN FLIGHT at snapshot: 15M 4/4 node-exact INDET -> 30M
  escalation; 30M pp1 result=1 @19,965,303 complete (wall_s=99),
  pp2+ running. NOT a verdict.

### 5746: 18 completed rows, 3 WIN / 15 LOSS / 0 INDET (+r5408 in flight)

- WIN [5391, 5402, 5405]; LOSS [5390, 5392-5401, 5403, 5404, 5406,
  5407].
- 18/18 rows have complete in-lane two-impl pairs, all agreeing.
- **r5405 30M WIN flip (new since preverify #1)**: preverify #1
  caught this row mid 30M gate escalation; now gate 4/4 node-exact
  WIN(1) @30M @15,607,905 + third A/B node-identical WIN(1)
  @18,638,653 @30M.
- Other new rows: r5403 LOSS(2) @15M (gate @8,606,353 + third
  @10,048,773), r5404 LOSS(2) @15M (gate @6,186,233 + third
  @7,232,904), r5406 LOSS(2) @15M (gate @4,031,012 + third
  @4,682,247), r5407 LOSS(2) @15M (gate @5,472,462 + third
  @6,362,576).
- **Both ledger dupkey anchors re-confirmed node-exact**: r5390 =
  ledger r140 (LOSS(2): gate @2,237,400 + third @2,535,639), r5391 =
  ledger r178 (WIN(1): gate @8,120,312 + third @9,415,663). Remaining
  anchor obligations unchanged: r5412=r360 (WIN expected), r5442=r487
  (LOSS expected), r5443=r491 (WIN expected), r5445=r384 (WIN
  expected) - verdict-level, at their future completion.
- r5408 IN FLIGHT at snapshot: gate 15M pp1 result=2 @5,885,787
  complete, pp2+ running. NOT a verdict.

## Checks performed per row (from raw pass transcripts only)

- gate 4/4 node-exact on replay fields 4-8 at the row's max complete
  cap (per-pass "# replay_done" required; killed-generation partials
  excluded); key_ok and legal_ok vs the pinned worklist row.
- third A/B node-identical on fields 1-8,10- (wallS excluded) at the
  max cap with a COMPLETE pair; orphan single-side files from killed
  generations excluded.
- two-impl agreement gate result == third result on every completed
  row with both (20/20 in-lane in 5160 + 18/18 in 5746; r1399 external
  agreement).
- dupkey anchor node-exact comparison vs the ledger values (2/2).

## Honest disclosures

- Snapshot bias: the drivers were live; rows completing after
  ~17:44Z are not covered. In-flight rows (r1417, r5408) are reported
  as such, not as verdicts; the parser's summary lists include them
  (verdict of the single complete pass) - see output/header.txt.
- The parser is a close sibling of preverify #1's
  (1e745dba) with the same check set; it is a second independent
  derivation at a later snapshot, not a structurally new verifier.
- No parallel preverify #2 of these two lanes existed on main at push
  time (checked immediately before push).
- Verdicts NOT consumed; every row remains adoption-pending scratch;
  the lane closeout owners' kits remain the canonical publications.

## Epistemic state

Standard 11x11 empty board UNKNOWN. All closure classes UNKNOWN.
WIN/LOSS adjudication is chain-owner only. nodes/wall_s are df-pn
bookkeeping. check.py/build.py not run (no repo checkout in sandbox;
n11-lane convention).
