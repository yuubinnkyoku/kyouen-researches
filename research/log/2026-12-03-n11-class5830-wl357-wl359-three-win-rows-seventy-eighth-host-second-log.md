# n11 78th host second log: class-5830 lane extended wl357..wl359 = 3 new WIN rows (1 within 15M, 2 k625-rule third-only-25M resolutions = 6th/7th applications) + extension pins to 7,579 rows; 11x11 UNKNOWN (2026-12-03)

Standard 11x11 empty board: **UNKNOWN**. Every 19 central-reply root,
both second stones {60, 27}, both third replies {100, 108}, and all
closure classes (16930, 23964, 8811, 2634, 8785, 1518, 8106, 5830
included) remain UNKNOWN. Nothing in this log adopts a verdict,
flips a class status, or claims a board outcome. All rows below are
adoption-pending scratch; WIN-row adjudication belongs to the chain
owner. Node counts are df-pn bookkeeping, not distance or depth
claims. Same host, same environment, same session as the first 78th
log (commit c261b012); no sandbox reset occurred between the two
logs.

## 1. Measurements wl357..wl359 (3 new class-5830 rows; every candidate key machine-checked against the 7,576-row chain state: none present, none in any published log)

Standard battery protocol per row (unchanged): input csv
machine-generated as `target,0,5,<lo>,<hi>,<legal>,0,0,0,0,0`, gate
4 fresh-cold passes at budget 15,000,000 (one process per pass,
inline hard-fail on any mismatch) + third_impl pair r0/r1, cap =
the row's decision budget, wallcap 260, memo-power 22 (third
re-derives legal and fail-closes on mismatch; legal derived ==
advisory on every row; quads=95670). Gate-decisive 15M rows with a
15M third cap INDET resolve by third-only re-run at 25M (k625 rule,
6th and 7th applications; gate not re-run).

| row | s5 | key lo:hi | legal | verdict | gate nodes (4/4) | third pair (clean) |
|-----|----|-----------|-------|---------|------------------|--------------------|
| wl357 | 166171 | 4035788216077418496:0 | 91 | **WIN(1)** | 10,679,721 | 12,472,512 / 12,472,512 |
| wl358 | 166175 | 4035823400449474560:0 | 93 | **WIN(1)** | 13,211,087 (gate-decisive @15M) | 15,460,303 / 15,460,303 @25M |
| wl359 | 166211 | 4035788216077385728:8 | 98 | **WIN(1)** | 13,565,442 (gate-decisive @15M) | 15,968,349 / 15,968,349 @25M |

Per-row escalation shapes (all node-identical pairs at every level):

- wl357: both implementations decisive within 15M; two-impl agree.
- wl358 (k625-rule row): gate decisive WIN(1) 13,211,087 within
  15M, third 15M runlimit:cap 15,000,001 / 15,000,001
  node-identical INDET pair -> third-only 25M decisive clean WIN(1)
  pair 15,460,303 / 15,460,303 (ttOverwrites 11,265,999). Sixth
  application of the k625 rule (k625, wl338, wl341, wl347, wl355,
  wl358).
- wl359 (k625-rule row): gate decisive WIN(1) 13,565,442 within
  15M, third 15M runlimit:cap 15,000,001 / 15,000,001
  node-identical INDET pair -> third-only 25M decisive clean WIN(1)
  pair 15,968,349 / 15,968,349 (ttOverwrites 11,774,045). Seventh
  application. Note wl359 shares its lo with wl347
  (4035788216077385728) but hi=8 vs hi=4: a distinct key,
  machine-verified absent from the chain state and every published
  log before this measurement.

Every row: gate 4/4 fresh-cold node-exact, third pair
node-identical clean at the decision budget, legal derived ==
advisory, two-impl agree, quads=95670. No new k number is assigned
on this host (rows keyed by content only, per the owner-pending
k-label dispute).

## 2. Extension pins (owner-pending; base = the first log's verified 7,576-row wl356-end state dfcbd57d...)

Computed on the verified full ladder + this session's rows, each pin
after sorted-insert of the row, row-count invariant checked at every
step (7,577 = 7,576 + 1 etc.):

- +row 4035788216077418496,0,5,1,10679721 (wl357, WIN):
  7040fc0b19b0bfb950909f99db99c0c3d481ef7d3bb0b84cb62ddee692a39a36 (7,577 rows)
- +row 4035823400449474560,0,5,1,13211087 (wl358, WIN):
  3171d3d8760eb78eb55c1e47d133f7c959b607043394f71229710623ec3b5d0a (7,578)
- **+row 4035788216077385728,8,5,1,13565442 (wl359, WIN):
  17ffd1139de55ee60de670d350b24a258512d24be894d5f7bc7888b66806ac22 (7,579 rows)**

Chain rows appended this log (adoption-pending, gate-node count at
the row's decision budget):

```
s5verdict,4035788216077418496,0,5,1,10679721 (wl357, WIN row)
s5verdict,4035823400449474560,0,5,1,13211087 (wl358, WIN row)
s5verdict,4035788216077385728,8,5,1,13565442 (wl359, WIN row)
```

## 3. Lane tally (adoption-pending scratch; machine-verified on this host)

- class 5830: the wl-lane now spans wl334..wl359 = **26 worklist
  rows, 26 unique keys (machine-verified distinct), 0 LOSS vs
  26 WIN**. Of these, wl334..wl337 coincide with the
  earlier-published ladder rows k489/k490/k650/k651 and wl338..wl359
  are 22 positions first published as content-keyed wl rows; this
  host's two logs add wl351..wl359 = 9 new unique WIN positions.
  All owner-pending; class 5830 remains UNKNOWN. No WIN row has
  been adjudicated by any host.
- class 8106 unchanged: 44 LOSS vs 8 WIN (k596..k647). Unchanged:
  1518 49L/2W, 8785 55L/1W, 2634 41L/5W, 8811 51L/1W, 23964 49L/1W,
  16930 21L/4W.

## 4. Next worklist entries (machine-extracted from the regenerated worklist 202992f5; chain-duplicate-checked against the 7,579-row state)

360 = s5 167914 `4035788216077451264:0` legal 88, 361 = s5 171811
`1729945211158659072:128` legal 98, 362 = s5 175418
`1729945209011175424:128` legal 90 (all class 5830; none of these
keys is in the current 7,579-row chain state or in any published
log, machine-checked).

## 5. Lessons

1. Two consecutive k625-rule rows (wl358, wl359) in a single
   three-row batch: the class-5830 lane's gate-decisive-15M +
   third-15M-cap-INDET shape is now the most common resolution
   pattern after plain within-15M closure (7 applications total).
   Observation only, adoption-pending.
2. The wl359/wl347 lo-collision (same lo, different hi) produced no
   chain ambiguity because keys are (lo, hi) pairs; the
   chain-duplicate check must always match the full pair, which the
   machine check does.

## Status guards

- 11x11 empty board: UNKNOWN (unchanged). No verdict adopted, no
  class flipped. WIN-row adjudication (the whole class-5830 WIN
  stretch wl334..wl359 and the class-8106 WIN rows) belongs to the
  chain owner.
- All rows are adoption-pending scratch; nodes/wall_s are df-pn
  bookkeeping, not distance or depth claims.
- check.py/build.py were not run on this host (the full repo working
  tree is not present in this sandbox; conventional disclosure).
