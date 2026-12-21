# n11 class-13758 third-impl premeasure (96th host, 2026-12-03)

Third-implementation premeasure of all 53 unmeasured class-13758
worklist rows (probe_order 545..597, the class that follows the
class-12643 segment the 95th host was gate-measuring concurrently
during this window; no row overlap with any running host). This is
an audit-class premeasure: every row below is third-impl-only,
**gate confirmation is pending**, and nothing here adopts a
verdict. WIN/LOSS adjudication belongs to the chain owner
(r423-end `c5054f33` remains head of record until adoption).

## Inputs (all sha256-verified against published pins before use)

- `third_impl.js` sha256 `08ea958ff59c3234...` (same pinned file as
  the 93rd/94th/95th hosts; fetched byte-exact from the k07 kit).
- Frontier keys/legal from the 95th-host kit
  `worklist-facts-492-703-r491end.csv` (sha256 `33adf009...`,
  git blob `134b3e73...`; re-downloaded and verified byte-exact on
  this host before queue construction).
- k18 calibration row `1152921504606848033:268435456` legal 88.

## Calibration

`output/calibration-k18.txt`: two runs, both
`third,k18cal,5,88,88,2,3206199,1825665,...,quads=95670,ttOverwrites=66792`
- byte-exact with the published k18 third calibration
  (3,206,199 / 3,206,199, ttOv 66,792, result 2).

## Protocol

Per row: third_impl.js at cap 15M; if INDET, escalate 30M (60M
ladder available, not needed). Every resolved row was run a second
time at the same cap (pass B); all 53 pairs are node-identical
(all fields except wallS; machine check 53/53 OK, 0 mismatch).
Driver: `scripts/stream96.sh` (93rd-host stream2 protocol, made
explicitly resumable; two single-threaded node workers on
interleaved queue halves, i.e. 2 processes total). Direct CLI
arguments (`--lo --hi --stones --legal --row --cap`), no gate csv
involved. quads 95,670 on every row.

## Results (`output/results-class13758-rows545-597.csv`)

53 rows: **50 LOSS(2) + 3 WIN(1)**. WIN rows (third-impl scratch,
gate pending, adjudication belongs to the chain owner):

- 574 `1188950507784241184:0` legal 84 - WIN(1) 18,493,080 @30M
  (15M INDET 15,000,001, runlimit:cap)
- 582 `1188950370345287712:2` legal 78 - WIN(1) 7,907,274 @15M
- 585 `1152922604118474784:70368744177666` legal 82 - WIN(1)
  3,628,170 @15M

Escalations: 574 (WIN, above) and 597 (LOSS(2) 15,109,428 @30M
after 15M INDET); both 15M INDET raws are retained inline in row
order in `output/raw-passA-13758.txt` (55 lines = 53 resolved
+ 2 INDET-15M).

Duplicate-key cross-check: row 580 = 628 =
`1189231845321998368:0` legal 82 - this host's pair is
**node-identical to the 93rd-host published pair** (LOSS(2)
2,511,005 / ttHits 1,460,277 / ttOv 9,397), giving a two-host
third-impl agreement on the cross-class duplicate key flagged by
the 91st host. One gate measurement of this key closes both
worklist rows (class 13758 row 580 and class 14103 row 628).

## Coverage after this premeasure

All 53 worklist rows of class 13758 (545..597) now have a
third-impl measurement on record (gate pending). Conditional on
gate confirmation, the segment tally would be 50 LOSS / 3 WIN
(adoption-pending; no class status is claimed or flipped by this
kit). Rows 583..597 form the `1152922604118474784:*` family
(15 rows sharing lo with varying hi); all 15 measured here
(14 LOSS + 1 WIN: 585).

## Files

- `output/results-class13758-rows545-597.csv` - per-row summary
  (row, lo, hi, legal, result, third expansions, ttOverwrites,
  cap, pair status).
- `output/raw-passA-13758.txt` (55 lines: 53 resolved + 2
  INDET-15M escalation raws), LF endings.
- `output/raw-passB-13758.txt` (53 lines), LF endings.
- `output/calibration-k18.txt` (2 lines).
- `scripts/stream96.sh` - measurement driver (resumable,
  deadline-aware, pair-verify).
- `scen/queue13758.csv` - exact 53-row queue (row,lo,hi,legal).

Standard disclosure: check.py/build.py not run (no full repo
checkout in the measurement sandbox, per convention). Standard
11x11 empty board UNKNOWN; no verdict consumed; all rows
adoption-pending scratch; WIN-row adjudication belongs to the
chain owner; nodes/wall_s are bookkeeping.
