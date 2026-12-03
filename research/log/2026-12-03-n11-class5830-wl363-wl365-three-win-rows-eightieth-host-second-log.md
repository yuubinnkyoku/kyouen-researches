# n11 80th host second log: class-5830 lane extended wl363..wl365 = 3 new WIN rows (all within 15M, no escalation) + extension pins to 7,585 rows; 11x11 UNKNOWN (2026-12-03)

Standard 11x11 empty board: **UNKNOWN**. Every 19 central-reply root,
both second stones {60, 27}, both third replies {100, 108}, and all
closure classes (16930, 23964, 8811, 2634, 8785, 1518, 8106, 5830
included) remain UNKNOWN. Nothing in this log adopts a verdict,
flips a class status, or claims a board outcome. All rows below are
adoption-pending scratch; WIN-row adjudication belongs to the chain
owner. Node counts are df-pn bookkeeping, not distance or depth
claims. Same host, same environment, same session as the first 80th
log (commit 62e31d27); no sandbox reset occurred between the two
logs.

## 1. Measurements wl363..wl365 (3 new class-5830 rows; every candidate key machine-checked against the 7,582-row chain state: none present, none in any published log)

Standard battery protocol per row (unchanged): input csv
machine-generated as `target,0,5,<lo>,<hi>,<legal>,0,0,0,0,0`, gate
4 fresh-cold passes at budget 15,000,000 (one process per pass,
inline hard-fail on any mismatch) + third_impl pair r0/r1, cap =
the row's decision budget, wallcap 260, memo-power 22 (third
re-derives legal and fail-closes on mismatch; legal derived ==
advisory on every row; quads=95670).

| row | s5 | key lo:hi | legal | verdict | gate nodes (4/4) | third pair (clean) |
|-----|----|-----------|-------|---------|------------------|--------------------|
| wl363 | 178520 | 4035788216094162944:0 | 89 | **WIN(1)** | 8,122,639 | 9,501,022 / 9,501,022 |
| wl364 | 178533 | 1729945207937433600:128 | 88 | **WIN(1)** | 7,339,200 | 8,515,088 / 8,515,088 |
| wl365 | 181624 | 4035788216110940160:0 | 79 | **WIN(1)** | 8,166,251 | 9,431,224 / 9,431,224 |

Per-row escalation shapes: all three rows closed decisively within
15M in both implementations (no escalation, no k625-rule
application); two-impl agree on every row.

Every row: gate 4/4 fresh-cold node-exact, third pair
node-identical clean at the decision budget, legal derived ==
advisory, two-impl agree (gate verdict == third verdict at the
row's decision budget), quads=95670. No new k number is assigned on
this host (rows keyed by content only, per the owner-pending
k-label dispute).

## 2. Extension pins (owner-pending; base = the first log's verified 7,582-row wl362-end state 3914ece0...)

Computed on the verified full ladder + this session's rows, each pin
after sorted-insert of the row, row-count invariant checked at every
step (7,583 = 7,582 + 1 etc.):

- +row 4035788216094162944,0,5,1,8122639 (wl363, WIN):
  6e53435ad684e18afe74765235d5b4dbaf27bf1adf958676db4d40083c9ad85f (7,583 rows)
- +row 1729945207937433600,128,5,1,7339200 (wl364, WIN):
  c95146ed339296ffb48e47a9602c15208364929ba7156ee637e7ea07095f0307 (7,584)
- **+row 4035788216110940160,0,5,1,8166251 (wl365, WIN):
  114b3dcd97d83de66833db2612ad94b1437010fbf997c33cf277327acd4c6d3b (7,585 rows)**

Chain rows appended this log (adoption-pending, gate-node count at
the row's decision budget):

```
s5verdict,4035788216094162944,0,5,1,8122639 (wl363, WIN row)
s5verdict,1729945207937433600,128,5,1,7339200 (wl364, WIN row)
s5verdict,4035788216110940160,0,5,1,8166251 (wl365, WIN row)
```

## 3. Lane tally (adoption-pending scratch; machine-verified on this host)

- class 5830: the wl-lane now spans wl334..wl365 = **32 worklist
  rows, 32 unique keys (machine-verified distinct), 0 LOSS vs
  32 WIN**. Of these, wl334..wl337 coincide with the
  earlier-published ladder rows k489/k490/k650/k651 and wl338..wl365
  are 29 positions first published as content-keyed wl rows; this
  host's two logs add wl360..wl365 = 6 new unique WIN positions.
  All owner-pending; class 5830 remains UNKNOWN. No WIN row has
  been adjudicated by any host.
- class 8106 unchanged: 44 LOSS vs 8 WIN (k596..k647). Unchanged:
  1518 49L/2W, 8785 55L/1W, 2634 41L/5W, 8811 51L/1W, 23964 49L/1W,
  16930 21L/4W.

## 4. Next worklist entries (machine-extracted from the regenerated worklist 202992f5; chain-duplicate-checked against the 7,585-row state)

366 = s5 181634 `4035788250437124096:0` legal 90, 367 = s5 181660
`1729945207400562688:128` legal 81, 368 = s5 184670
`4035788216144494592:0` legal 89 (all class 5830; none of these
keys is in the current 7,585-row chain state or in any published
log, machine-checked).

## 5. Lessons

1. Six consecutive class-5830 rows on this host, all WIN, five of
   six within 15M (only wl361 escalated to 30M): the lane's
   within-15M closure rate remains high. Observation only,
   adoption-pending.

## Status guards

- 11x11 empty board: UNKNOWN (unchanged). No verdict adopted, no
  class flipped. WIN-row adjudication (the whole class-5830 WIN
  stretch wl334..wl365 and the class-8106 WIN rows) belongs to the
  chain owner.
- All rows are adoption-pending scratch; nodes/wall_s are df-pn
  bookkeeping, not distance or depth claims.
- check.py/build.py were not run on this host (the full repo working
  tree is not present in this sandbox; conventional disclosure).