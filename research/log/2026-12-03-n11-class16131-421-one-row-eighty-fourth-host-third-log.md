# n11 84th host third log: class-16131 row 421 full battery two-impl agree (421 LOSS @15M gate-decisive 4,748,557) + extension pin r421-end (7,641 rows); 11x11 UNKNOWN (2026-12-03)

Standard 11x11 empty board: **UNKNOWN**. Every 19 central-reply
root, both second stones {60, 27}, both third replies {100, 108},
and all closure classes (16930, 23964, 8811, 2634, 8785, 1518,
8106, 5830, 16131 included) remain UNKNOWN. Nothing in this log
adopts a verdict, flips a class status, or claims a board outcome.
All rows below are adoption-pending scratch; WIN-row adjudication
belongs to the chain owner. Node counts are df-pn bookkeeping, not
distance or depth claims.

## 1. Environment (same host session as the first and second logs)

Same rebuilt toolchain as the first log (commit 49158816): zig
0.13.0 host_bin k18-calibrated (gate 2,794,769 result 2, single
raw 04975a19... byte-identical), third_impl.js 08ea958f..., trio
pins 9193f5b6... / 5976935d... / 2e36d694..., gate flags
`--n=11 --memo=22 --only=5 --exact-order=count
--exact-replay=<csv> --exact-replay-budget=<budget>`, one process
per pass, 4 passes in parallel. Base chain state: the second log's
r420-end pin **9900e359... (7,640 data rows)** (built in-session
from the verified r418-end 81fa1c46...). The candidate key was
carried in the first log's section 8 (worklist probe_order 421,
machine-extracted pre-reset); it was machine-checked ABSENT from
the 7,640-row state and the 3,808-file log corpus before
measurement. legal derived == advisory (94), quads=95,670,
per-pass raw sha hashed in the same command as the measurement.
Gate and third ran as separate commands (first log lesson #1).

## 2. Row 421 (s5 `1154047405050564608:64` legal 94): LOSS(2) @15M gate-decisive

- gate 15M: **4/4 node-exact LOSS(2), nodes 4,748,557** (raws
  6918c9bd... p1, p2 byte-identical / 2b553d6c... p3, p4
  byte-identical, wall_s 48/48/47/47, wall_s-only differences;
  all four `# replay_done` present). csv 5d3234a9...
- third 15M cap pair: **5,495,233 / 5,495,233 node-identical,
  clean** (result 2 both, expansion 2,980,835 both,
  ttOverwrites 1,359,480 both, wall 16.93/16.59 s; raw shas
  33324fa8... r0 / bc651a03... r1)

Two-impl agree **LOSS(2)**. Chain row (adoption-pending, gate-node
count at the decision budget):

```
s5verdict,1154047405050564608,64,5,2,4748557 (r421, LOSS row)
```

## 3. Extension pin (owner-pending; r414-end e16a4d91 remains head of record until adoption; base = the verified 7,640-row state)

Sorted-insert of the row under the chain key (len(lo), lo,
len(hi), hi) into the r420-end state 9900e359...; the insert script
re-verified whole-file sortedness and key uniqueness before the
insert and checked the row-count invariant (7,641); insertion
position cross-checked against both neighbors (between
1154047404916342784,16 and 1154047406661177344,64):

- +row 1154047405050564608,64,5,2,4748557 (r421, LOSS):
  **8f1244a7b58a2b0967d467c1fe32f78af2c80e0675c345c01463b5d122196375
  (7,641 rows)**

## 4. Tally (machine-derived from the row list, all adoption-pending)

class 16131 lane rows 386..421: **17 WIN / 19 LOSS** (WIN rows
386, 387, 389, 394, 398, 399, 400, 401, 402, 403, 405, 410, 411,
413, 414, 416, 420; LOSS rows 388, 390, 391, 392, 393, 395, 396,
397, 404, 406, 407, 408, 409, 412, 415, 417, 418, 419, 421). The
second log's 386..420 count (17 W / 18 L) is unchanged plus this
row. Other classes unchanged: 5830 52W; 8106 44L/8W; 1518 49L/2W;
8785 55L/1W; 2634 41L/5W; 8811 51L/1W; 23964 49L/1W; 16930 21L/4W.
Derived by script over the row list (coverage, duplicate, and
overlap assertions all pass), not hand-counted.

## 5. Next worklist entries

The worklist copy was destroyed by the first-log reset and the
carried handoff (first log section 8) is now exhausted at 421.
Keys beyond 421 require the worklist regeneration (55th kit
script + the five planning-input pins 54f9c364... / b658290a... /
954d3a10... / 78655e94... / 81d23160... + k314-end 81bd431e...,
all recoverable from the repo tarball); that regeneration is the
next host's first task, followed by probe_order 422 onward.

Pre-push re-fetch: main HEAD unchanged at this session's own
second-log commit 7fd6e811 (no concurrent n11-lane commits); this
log adds one new file only.

Standard disclosure: check.py/build.py not run (no full repo
checkout in the sandbox, per convention). 11x11 empty board
UNKNOWN; no verdict consumed; all rows adoption-pending; WIN-row
adjudication belongs to the chain owner. nodes/wall_s are
bookkeeping.
