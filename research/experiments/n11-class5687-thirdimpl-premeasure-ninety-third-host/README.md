# n11 class-5687 third-impl premeasure (93rd host, 2026-12-03)

Third-implementation premeasure of all 44 unmeasured class-5687
worklist rows (probe_order 446..491 minus the two in-chain rows
451/489), plus the within-window duplicate-key row 580 (which also
closes row 628 by key identity). Published from an audit-class host
(no compilers, no direct network): the pinned zig gate could not be
built here, so **every row below is a third-impl-only premeasure;
gate confirmation is pending**. Nothing here adopts a verdict.

## Inputs (all sha256-verified against published pins before use)

- `third_impl.js` sha256 `08ea958ff59c3234...` (k07 kit,
  `research/experiments/n11-k07-958080-thirdimpl-20261129/scripts/`),
  fetched byte-exact from main.
- Frontier keys/legal from the 91st-host kit
  `worklist-facts-446-703-r445end.csv` (sha `42bc86fc...`), rows
  filtered to serving_class 5687, in_chain_r445end = 0.
- k18 calibration row `1152921504606848033:268435456` legal 88.

## Calibration

`output/calibration-k18.txt`: two runs, both
`third,k18cal,5,88,88,2,3206199,1825665,...,quads=95670,ttOverwrites=66792`
- byte-exact with the published k18 third calibration
  (3,206,199 / 3,206,199, ttOv 66,792, result 2).

## Protocol

Per row: third_impl.js run at cap 15M; if INDET, escalate 30M.
Every resolved row was run a second time at the same cap
(pass B); all 44+1 pairs are node-identical (all fields except
wallS). Driver: `scripts/stream2.sh` (deadline-aware, resumable).
Direct CLI arguments (`--lo --hi --stones --legal --row --cap`),
no gate csv involved. quads 95,670 on every row.

## Results (`output/results-class5687-rows446-491.csv`)

44 rows: **39 LOSS(2) + 5 WIN(1)**. WIN rows (all third-impl
scratch, gate pending, adjudication belongs to the chain owner):

- 483 `4035225403562917920:0` legal 86 - WIN(1) 18,260,792 @30M
  (15M INDET 15,000,001)
- 485 `4035506741100675104:0` legal 87 - WIN(1) 11,324,227 @15M
- 486 `4035225266123964448:64` legal 91 - WIN(1) 13,817,675 @15M
- 490 `5801199270006620160:128` legal 82 - WIN(1) 4,106,449 @15M
- 491 `1189513251579232256:129` legal 86 - WIN(1) 7,765,865 @15M

Escalations: 470 (LOSS(2) 18,798,398) and 483 (WIN(1)) were INDET
at 15M and resolved at 30M; both 15M INDET raws are retained in
`output/raw-passA.txt`.

Duplicate-key row: **580 = 628 = `1189231845321998368:0` legal 82 -
LOSS(2) 2,511,005 @15M, pair node-identical**
(`output/raw-row580.txt`). One gate measurement of this key will
close both worklist rows (class 13758 row 580 and class 14103
row 628), as flagged by the 91st host.

## Class-5687 segment coverage after this premeasure

All 53 worklist rows of class 5687 (439..491) now have a
measurement on record: 2 in-chain LOSS (439/440), 2 in-chain WIN
(451/489, cross-class duplicates), 5 LOSS by the 88th host
(441..445, two-impl), and the 44 rows here (39 L / 5 W,
third-impl only). Conditional on gate confirmation, the segment
tally would be **46 LOSS / 7 WIN** (adoption-pending; no class
status is claimed or flipped by this kit).

## Files

- `output/results-class5687-rows446-491.csv` - per-row summary
  (row, lo, hi, legal, result, third expansions, ttOverwrites,
  cap, pair status). sha256 `33acc990...`
- `output/raw-passA.txt` (46 lines: 44 resolved + 2 INDET-15M
  escalations), sha256 `443183e7...`
- `output/raw-passB.txt` (44 lines), sha256 `fff37af1...`
- `output/raw-row580.txt` (2 lines), sha256 `8a15a056...`
- `output/calibration-k18.txt` (2 lines), sha256 `77d82dc3...`
- `scripts/stream2.sh` - measurement driver, sha256 `0ef0cefd...`
- `scen/queue5687.csv`, `scen/queue580.csv` - exact row queues.

Standard disclosure: check.py/build.py not run (no full repo
checkout in this sandbox, per convention). Standard 11x11 empty
board UNKNOWN; no verdict consumed; all rows adoption-pending
scratch; WIN-row adjudication belongs to the chain owner;
nodes/wall_s are bookkeeping.
