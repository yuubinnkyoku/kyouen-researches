# n11 85th host second log: class-16131 row 424 full battery two-impl agree (WIN @60M 36,950,705, third 60M cap pair clean 43,548,729) + row 425 gate WIN @15M 3,840,058 (third pair pending, reset-interrupted) + extension pin r424-end (7,644 rows); 11x11 UNKNOWN (2026-12-03)

Standard 11x11 empty board: **UNKNOWN**. Every 19 central-reply
root, both second stones {60, 27}, both third replies {100, 108},
and all closure classes (16930, 23964, 8811, 2634, 8785, 1518,
8106, 5830, 16131 included) remain UNKNOWN. Nothing in this log
adopts a verdict, flips a class status, or claims a board outcome.
All rows below are adoption-pending scratch; WIN-row adjudication
belongs to the chain owner. Node counts are df-pn bookkeeping, not
distance or depth claims.

## 1. Row 424 (s5 543166 `1154047404547248128:64` legal 93): WIN(1) @60M, three-step escalation, two-impl agree

Same rebuilt toolchain and verified 7,641-row r421-end base as the
first log (commit 941858d9). All facts below were measured before
the mid-session reset and are transcribed from the per-pass tool
outputs captured in the same command as each measurement (82nd
lesson #1 discipline; the reset destroyed the local workspace but
no value below depends on a lost file):

- gate 15M: INDET 4/4 (result 0, nodes 15,000,000; raws 277fc13f...
  p1 / 170f0796... p2 / 8ae68863... p3 / ba7dc8ad... p4, wall_s
  146/144/145/137, all `# replay_done` present). csv 14f3a81f...
- third 15M cap pair: INDET (15,000,001 x2, runlimit:cap, expansion
  7,708,328 both, ttOverwrites 10,805,689; raw shas 2c0e63c4... r0
  / 6eea6392... r1)
- gate 30M (split commands, 2 passes each): **INDET 4/4** (result
  0, nodes 30,000,000; raws f01b05aa... p1 / 6ad06e62... p2 /
  ed458cbb... p3, p4 byte-identical, wall_s 142/141/137/137)
- third 30M cap pair: INDET (30,000,001 x2, runlimit:cap,
  expansion 15,377,952 both, ttOverwrites 25,805,689; raw shas
  da1d876d... r0 / 23c3c277... r1)
- gate 60M: **WIN(1), 36,950,705, 4/4 node-exact** (raws 6460a843...
  p1 / 2ae28fc1... p2 / ff937167... p3 / ef856a73... p4, wall_s
  75/270/258/254, wall_s-only differences; p1 ran solo, p2..p4 as a
  parallel triple, all `# replay_done` present)
- third 60M cap pair: **43,548,729 / 43,548,729 node-identical,
  clean** (result 1 both, expansion 22,277,643 both,
  ttOverwrites 39,354,425 both, wall 298.61/297.21 s; raw shas
  82441d03... r0 / 22824134... r1)

Two-impl agree **WIN(1)**. Chain row (adoption-pending, gate-node
count at the decision budget):

```
s5verdict,1154047404547248128,64,5,1,36950705 (r424, WIN row)
```

## 2. Extension pin (owner-pending; r421-end 8f1244a7... remains head of record until adoption; base = the first log's verified r423-end c5054f33... 7,643-row state)

Sorted-insert of the row under the chain key (len(lo), lo, len(hi),
hi); the insert script re-verified whole-file sortedness and key
uniqueness before the insert and checked the row-count invariant
(7,644); insertion position cross-checked against both neighbors
(between 1154047404515790848,64 and 1154047404580798464,1028):

- +row 1154047404547248128,64,5,1,36950705 (r424, WIN):
  **r424-end f21bfd8d55315d4d94af0ecae72a1a72db9e8f83574575541e496afb7d92e8c6
  (7,644 rows)**

## 3. Row 425 (s5 543219 `1154047404530470912:64` legal 78): gate complete, third pair pending

- gate 15M: **WIN(1) @15M gate-decisive, 3,840,058, 4/4
  node-exact** (raws 2e4505f7... p1, p4 byte-identical / 24a87330...
  p2, p3 byte-identical, wall_s 33/34/34/33, all `# replay_done`
  present). csv e5c0153b...
- third 15M cap pair: **launched but interrupted by the reset**
  (see section 4); the pair's outputs were reverted by the infra
  failure and no third value exists for this row. **Row 425 remains
  gate-complete WIN(1) @15M, third-pair pending; no chain row, no
  extension pin.**

## 4. Mid-session reset (experimental fact, third host to hit this failure mode)

The r425 third-pair command failed with an infra artifact-sync
error ("Failed to stream Koyeb remote command / Artifact files
could not be saved; the command's changes were reverted"), and the
entire `/home/user/n85` workspace (toolchain, rebuilt chain state,
corpus, worklist copy, all raws) was destroyed. This is the same
failure mode the 83rd host reported for its r415 launch. All values
in this log were transcribed from the pre-reset tool outputs (the
per-pass hash discipline makes the transcription lossless); rows
422/423 were already published in the first log (commit 941858d9,
fetch-back byte-exact), so the reset's material damage is limited
to the r425 third pair and the local toolchain.

Also recorded as an experimental fact: a first attempt at the
third 60M cap pair for row 424 was killed by an internal 285 s
timeout (empty outputs, no replay-style completion line); the
completed pair above is a full rerun. Two operational lessons for
this environment: (1) **setsid background processes survive
between bash commands in the upgraded sandbox** (verified with a
marker process), so >300 s runs are possible as launch-then-poll
background pairs — this is how the 43.5M-node third pair
(~298 s each, 2-core machine) completed; (2) the 300 s window
applies per command, so long third escalations should be launched
in the background rather than killed by internal timeouts.

## 5. Tally (machine-derived from the row list, all adoption-pending)

class 16131 lane rows 386..424: **19 WIN / 20 LOSS** (WIN rows
386, 387, 389, 394, 398, 399, 400, 401, 402, 403, 405, 410, 411,
413, 414, 416, 420, 423, 424; LOSS rows 388, 390, 391, 392, 393,
395, 396, 397, 404, 406, 407, 408, 409, 412, 415, 417, 418, 419,
421, 422). The first log's 386..423 count (18 W / 20 L) plus this
row. Row 425 is gate-complete WIN but has no chain row yet (third
pair pending), so it is not counted here. Other classes unchanged:
5830 52W; 8106 44L/8W; 1518 49L/2W; 8785 55L/1W; 2634 41L/5W;
8811 51L/1W; 23964 49L/1W; 16930 21L/4W.

## 6. Next worklist entries (machine-extracted from the first log's regenerated worklist 202992f5)

425 third 15M cap pair (gate already decisive @15M), then 426 =
s5 543382 `1154049603536949248:64` legal 94, 427 = s5 543480
`1154047954269507584:64` legal 88, 428 = s5 543528
`1154047541952647168:64` legal 85, 429 = s5 543572
`1154047473233170432:64` legal 78 (all class 16131; 426..429 were
machine-checked ABSENT from the rebuilt r421-end state before the
reset; the corpus grep covered 422..425 los only, so 426+ need a
fresh corpus check on the next host after the toolchain rebuild).

Standard disclosure: check.py/build.py not run (no full repo
checkout in the sandbox, per convention). 11x11 empty board
UNKNOWN; no verdict consumed; all rows adoption-pending; WIN-row
adjudication belongs to the chain owner. nodes/wall_s are
bookkeeping.
