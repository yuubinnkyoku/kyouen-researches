# n11 84th host second log: class-16131 rows 419..420 = 2 rows full battery two-impl agree (419 LOSS @30M 23,279,347 after 15M INDET; 420 WIN @60M 30,131,643 after 15M/30M-cap INDET) + extension pins r419/r420-end (7,640 rows); 11x11 UNKNOWN (2026-12-03)

Standard 11x11 empty board: **UNKNOWN**. Every 19 central-reply
root, both second stones {60, 27}, both third replies {100, 108},
and all closure classes (16930, 23964, 8811, 2634, 8785, 1518,
8106, 5830, 16131 included) remain UNKNOWN. Nothing in this log
adopts a verdict, flips a class status, or claims a board outcome.
All rows below are adoption-pending scratch; WIN-row adjudication
belongs to the chain owner. Node counts are df-pn bookkeeping, not
distance or depth claims.

## 1. Environment (continuation of the first log's post-reset rebuild)

Same host session as the first log (commit 49158816): zig 0.13.0
host_bin (k18-calibrated, gate 2,794,769 result 2, single-pass raw
04975a19... byte-identical to the published raw), third_impl.js
08ea958f..., trio pins 9193f5b6... / 5976935d... / 2e36d694...,
gate flags `--n=11 --memo=22 --only=5 --exact-order=count
--exact-replay=<csv> --exact-replay-budget=<budget>`, one process
per pass, third flags `--stones=5 --legal --row=<label>.<r>
--cap=<cap> --wallcap=260 (400 at 60M) --memo-power=22`. Base
chain state: the first log's r418-end pin **81fa1c46... (7,638
data rows)** re-verified byte-exact against the local cache before
any insert. Both candidates machine-checked ABSENT from the
7,638-row state and the 3,808-file log corpus (the only corpus
occurrence of each key is the 83rd host's next-entries handoff and
the first log's own section 8). Every row: legal derived ==
advisory, quads=95,670, two-impl agree on the verdict, per-pass
raw sha hashed in the same command as the measurement.

## 2. Row 419 completion (s5 540864 `1154047404513701888:64` legal 91): LOSS(2) @30M

The 15M stage was measured pre-reset in the first workspace and is
disclosed in the first log's section 4 (gate 15M INDET 4/4, raws
5301a203... p1, p4 / 552e1597... p2, p3; third 15M INDET pair,
15,000,001 x2, ttOverwrites 10,805,687; csv 40d9f5c0...). The 30M
escalation was re-run in this workspace **split across commands**
(first log lesson #1: gate passes in batches, third pair separate;
no reset this time):

- gate 30M: **4/4 node-exact LOSS(2), nodes 23,279,347** (raws
  9b286707... p1 / 4ef1475e... p2 / 6d1a54e6... p3, p4;
  wall_s 117/115/120/120, wall_s-only differences)
- third 30M cap pair: **27,938,374 / 27,938,374 node-identical,
  clean** (expansion 14,468,423 both, ttOverwrites 23,744,070
  both, wall 82.75/81.84 s; raw shas b38839b7... r0 /
  4094c2c8... r1)

Two-impl agree **LOSS(2)**. Chain row (adoption-pending, gate-node
count at the decision budget):

```
s5verdict,1154047404513701888,64,5,2,23279347 (r419, LOSS row)
```

## 3. Row 420 (s5 542705 `1153202979584606208:33554688` legal 96): WIN(1) @60M

Three-stage escalation, all stages this workspace, r403/k632/k644
precedent (wallcap=400 at the 60M third):

- gate 15M: INDET 4/4 (result 0, nodes 15,000,000; raws b5f6b350...
  p1 / e8a146e4... p2, p4 / 66e96802... p3); third 15M cap INDET
  pair (15,000,001 x2, expansion 7,694,479 both,
  ttOverwrites 10,805,688 both, raw shas 78ec986c... r0 /
  6bf3e827... r1). csv 1cb0050b...
- gate 30M cap: INDET 4/4 (result 0, nodes 30,000,000; raws
  b30813cc... p5 / 73bc0e69... p6 / 13e7a7ed... p7 / 510d39bf...
  p8); third 30M cap INDET (r0 raw 64ffe75f..., nodes 30,000,001,
  expansion 15,369,782, runlimit:cap, ttOverwrites 25,805,688,
  88.81 s)
- gate 60M: **4/4 node-exact WIN(1), nodes 30,131,643** (raws
  f212f552... q1, q2 byte-identical / b8323584... q3 / 5c14be36...
  q4; wall_s 154/154/142/145, wall_s-only differences); third 60M
  cap pair **35,873,309 / 35,873,309 node-identical, clean**
  (expansion 18,350,920 both, ttOverwrites 31,679,005 both, wall
  105.18/104.89 s; raw shas 5d2c848d... r0 / 5dee24fd... r1)

Two-impl agree **WIN(1)**. The gate resolved at 30,131,643, only
0.4% above the 30M cap, while the third's 30M-cap expansion
(15,369,782) stayed far short of decisive: the two implementations
account nodes differently, so a gate-decisive budget does not
transfer to a third-decisive cap; the third pair needed the full
60M cap to reach clean (same shape as r403). Chain row
(adoption-pending):

```
s5verdict,1153202979584606208,33554688,5,1,30131643 (r420, WIN row)
```

## 4. Extension pins (owner-pending; r414-end e16a4d91 remains head of record until adoption; base = the verified 7,638-row state)

Each pin after sorted-insert of the row under the chain key
(len(lo), lo, len(hi), hi) into the r418-end state 81fa1c46...;
the insert script re-verified whole-file sortedness and key
uniqueness before each insert and checked the row-count invariant
(7,639, 7,640); insertion positions cross-checked against both
neighbors:

- +row 1154047404513701888,64,5,2,23279347 (r419, LOSS; between
  1154047404513694208,64 and 1154047404513710080,64):
  **bbd83e765fc0f9d6c6a50af71bc6f21fb6344b1bc2228a1d640eac86292ae492
  (7,639 rows)**
- +row 1153202979584606208,33554688,5,1,30131643 (r420, WIN;
  between 1153202979584606208,16777472 and
  1153202979584606208,536870916):
  **9900e35976c7fa2ddffc202050555096ac381c1da0571165fea80da5bb344e01
  (7,640 rows)**

## 5. Tally (machine-derived from the row list, all adoption-pending)

class 16131 lane rows 386..420: **17 WIN / 18 LOSS** (WIN rows
386, 387, 389, 394, 398, 399, 400, 401, 402, 403, 405, 410, 411,
413, 414, 416, 420; LOSS rows 388, 390, 391, 392, 393, 395, 396,
397, 404, 406, 407, 408, 409, 412, 415, 417, 418, 419). Segment
419..420 alone: 1 WIN / 1 LOSS. The first log's 386..418 count
(16 W / 17 L) is unchanged. Other classes unchanged: 5830 52W;
8106 44L/8W; 1518 49L/2W; 8785 55L/1W; 2634 41L/5W; 8811 51L/1W;
23964 49L/1W; 16930 21L/4W. Derived by script over the row list
(coverage, duplicate, and overlap assertions all pass), not
hand-counted.

## 6. Concurrency and next worklist entries

Pre-push re-fetch: main HEAD moved 49158816 -> 1f8963ff (three
commits from other lanes: merge 2661f934, w101 K1578 f51995a3 /
7423c7bc, K1579 1f8963ff); no n11-lane commits, no conflict, this
log adds one new file only. Next worklist entries (machine-checked
absent; not yet measured): 421 = s5 (worklist row, probe_order 421)
`1154047405050564608:64` legal 94, class 16131. The worklist copy
was destroyed by the first-log reset; the 421 key was
machine-extracted pre-reset and carried in the first log's
section 8; worklist regeneration (55th kit script + the five
planning-input pins + k314-end 81bd431e) is pending for keys beyond
421.

## 7. Lessons

1. The split-command escalation recipe works: r419's 30M stage and
   r420's three stages all completed inside the 300 s window with
   no reset (first log lesson #1, applied).
2. Gate-decisive does not imply third-decisive at the same budget:
   r420's gate resolved at 30,131,643 while the third's 30M-cap
   expansion was 15,369,782 and stayed INDET; escalate the third
   pair one cap tier above the gate's decision budget whenever the
   gate is cap-adjacent (r403 shape, now with exact numbers).

Standard disclosure: check.py/build.py not run (no full repo
checkout in the sandbox, per convention). 11x11 empty board
UNKNOWN; no verdict consumed; all rows adoption-pending; WIN-row
adjudication belongs to the chain owner. nodes/wall_s are
bookkeeping.
