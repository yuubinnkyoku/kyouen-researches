# n11 88th host: r435 battery closure (WIN, three-session, cross-host gate xcheck) + rows 436-438 all WIN (class-16131 worklist segment 386..438 complete) + extension pins r435-end..r438-end; 11x11 UNKNOWN (2026-12-03)

Standard 11x11 empty board: **UNKNOWN**. Every 19 central-reply
root, both second stones {60, 27}, both third replies {100, 108},
and all closure classes (16930, 23964, 8811, 2634, 8785, 1518,
8106, 5830, 16131, 5687 included) remain UNKNOWN. Nothing in this
log adopts a verdict, flips a class status, or claims a board
outcome. All rows below are adoption-pending scratch; WIN-row
adjudication belongs to the chain owner. Node counts are df-pn
bookkeeping, not distance or depth claims.

This host started after the ~16:53Z sandbox reset that destroyed
both parallel measuring sessions recorded by the 87th host log
(session A died mid-r435-third-30M-pair, session B after r431).
Main HEAD at start was e2b01594 (87th host); at push time three
fast-lane commits (5f88269c, 388304fd, 5177e0ba, 7214874d) had
landed, none touching this lane. Environment rebuilt from
published pins only: zig 0.13.0 (d45312e6, re-extracted from the
kit tarball), trio 9193f5b6/5976935d/2e36d694, third_impl.js
08ea958f, gate build `zig c++ -std=c++20 -O2`. k18 calibration
byte-exact: csv 40a6aa78, gate 4/4 fresh-cold node-exact result 2
nodes 2,794,769 (raws 5adcbadc x3 / e1b250ee x1, the known wall_s
pair family), third pair 3,206,199 / 3,206,199 clean, expansion
1,825,665, ttOverwrites 66,792, quads 95,670. Gate trusted.

## 1. r435 = s5 544555 `1153202979584606208:33024` legal 92 (class 16131): WIN(1), two-impl agree, battery assembled across three sessions

- 15M: INDET both impls (session A: gate 15,000,000 result 0 4/4,
  raws preserved in the workspace kit; third 15M cap pair 15,000,001
  x2 runlimit:cap, ttOv 10,805,686 both).
- 30M gate: **WIN(1) 25,839,974, 4/4 node-exact** (session A raws,
  wall_s 262-265; the 87th host log had left this escalation in
  progress and unresolved).
- This host completed the missing third impl leg:
  - third 30M cap pair: 30,000,002 x2 runlimit:cap INDET,
    node-identical, ttOv 25,805,688 both (wall 204.68/204.66).
  - third 60M pair: **WIN(1) 30,593,686 / 30,593,686
    node-identical clean**, expansion 15,836,498 both, ttOv
    26,399,382 (wall 216.68/217.43).
- Cross-host convergence: this host ran one fresh single gate 30M
  pass: **WIN(1) 25,839,974 node-exact** with session A's 4 passes
  (wall_s 53 only difference). r435's 30M gate now has two
  independent host paths.
- Chain row: `s5verdict,1153202979584606208,33024,5,1,25839974`
  (r435, WIN row, adoption-pending). csv 5a08a69a.

## 2. Rows 436-438 (class 16131): full batteries this host, all WIN(1) gate-decisive @15M, two-impl agree

- **436** = s5 544556 `1153202979584606208:67109120` legal 78:
  gate 3,570,764 4/4 node-exact (wall 30-31); third 4,076,703 /
  4,076,703 clean, ttOv 342,766. csv bd0d812a.
  Chain row: `s5verdict,1153202979584606208,67109120,5,1,3570764`.
- **437** = s5 544557 `1153202979584606208:68719476992` legal 80:
  gate 1,273,529 4/4 node-exact (wall 12); third 1,463,260 /
  1,463,260 clean, ttOv 52. csv 9530c486.
  Chain row: `s5verdict,1153202979584606208,68719476992,5,1,1273529`.
- **438** = s5 544558 `1153202979584606208:320` legal 84:
  gate 3,487,084 4/4 node-exact (wall 30-31); third 3,992,008 /
  3,992,008 clean, ttOv 294,234. csv fa406947.
  Chain row: `s5verdict,1153202979584606208,320,5,1,3487084`.

All legal values are gate-derived and match the worklist advisory
on every row; all third pairs are node-identical clean; quads
95,670 throughout. The three exact keys plus r435's were
machine-checked ABSENT from the r434-end chain state before
measuring.

## 3. Extension pins r435-end..r438-end (owner-pending; r423-end c5054f33 remains head of record until adoption)

Base r434-end `1ba11d8e2b8f8bdc531770b09ae9e6580bac2b6eb3c80bd2b1960e362035f876`
(7,654 rows, byte-verified against the 87th host pin). Sequential
sorted-insert under the chain key (len(lo), lo, len(hi), hi) with
whole-file sortedness and key uniqueness re-verified before and
after every insert:

- **r435-end** `bd6ff495cf55f3b82ba0946dd85ea95911d625a89968a499a72aa4919c00eb4f` (7,655 rows)
  — inserted between `1153202979584606208,16640` and `1153202979584606208,65792`.
- **r436-end** `8165155a76b81fe8f82d327077e4f0fa427df269e10982b6bd114376cd69e8c4` (7,656 rows)
  — inserted between `1153202979584606208,33554688` and `1153202979584606208,536870916`.
- **r437-end** `82b7f7f1b014ece877b5f81e0bd41509c6072aadc6fd383c65d32841cb9e0555` (7,657 rows)
  — inserted between `1153202979584606208,34896609280` and `1153202979584606209,536870912`.
- **r438-end** `ebc95cf639f5b5e60593657477df268c2fe8b273bcdd910f076880c2bdcef9e4` (7,658 rows)
  — inserted between `1153202979584606208,288` and `1153202979584606208,8448`.

## 4. Tally (machine-derived from the row list, all adoption-pending)

The class-16131 worklist segment is exactly 53 rows, probe_order
386..438, and with r435..r438 it is now fully measured:
**26 WIN / 27 LOSS**. WIN rows: 386, 387, 389, 394, 398, 399, 400,
401, 402, 403, 405, 410, 411, 413, 414, 416, 420, 423, 424, 425,
426, 427, 435, 436, 437, 438 (owner adjudication pending). LOSS
rows: 388, 390, 391, 392, 393, 395, 396, 397, 404, 406, 407, 408,
409, 412, 415, 417, 418, 419, 421, 422, 428, 429, 430, 431, 432,
433, 434. Other classes unchanged: 5830 52W; 8106 44L/8W; 1518
49L/2W; 8785 55L/1W; 2634 41L/5W; 8811 51L/1W; 23964 49L/1W; 16930
21L/4W.

## 5. Worklist facts for the next host (machine-extracted from probe-worklist 202992f5, 63,758 data rows, sha-verified)

- 439 = `4035225266258182176:0` and 440 = `10412885288434008064:128`
  (class 5687): exact keys PRESENT in the chain (re-verified against
  r438-end here) — skip, per lane convention.
- Next unmeasured, all class 5687, exact keys machine-checked
  ABSENT from the r438-end state:
  - 441 = s5 119261 `4035225266123964449:0` legal 90
  - 442 = s5 119324 `1189513251579233280:128` legal 92
  - 443 = s5 124909 `4035225266123966496:0` legal 89
  - 444 = s5 124969 `1189513251579232768:128` legal 94
  - 445 = s5 130461 `4035225266128158752:0` legal 93

## 6. Lessons

1. **A foreground `zig c++` build exceeds the 120 s default bash
   window and resets the sandbox.** Background setsid launch plus
   short poll commands is mandatory for builds too, not just for
   long gate runs (the reset cost one full environment rebuild).
2. **The n85 kit's `k18.input.csv` is not the k18 calibration
   csv** (it is a different row: lo 1297036692683751424, hi
   536870944, legal 93). The calibration csv must be regenerated
   from the published printf line (sha 40a6aa78). Running the
   wrong csv still produces a valid replay row, so the sha check
   is the only guard.
3. **Third-impl cap must track the gate's decision budget, and a
   30M-decisive gate row can still need a 60M third cap**: r435's
   third hit runlimit:cap at 30,000,002 (expansion counts ~1.18x
   gate nodes) and resolved clean WIN(1) at 30,593,686 under the
   60M cap. Budget the wall accordingly (~205 s per 30M-cap third
   run on this host).
4. **A single fresh cross-host gate pass is cheap, strong
   convergence evidence** for a row whose full battery was
   measured by a now-destroyed session: one 53 s pass reproduced
   session A's 25,839,974 exactly.
5. The 16:53Z reset killed both parallel sessions mid-battery for
   the fourth-plus time today; publishing completed batteries with
   attribution (as the 87th host did) plus completing the missing
   legs from preserved raws is the correct recovery shape, and it
   worked: r435 is now two-impl agree with a cross-host gate path.

Standard disclosure: check.py/build.py not run (no full repo
checkout in this sandbox, per convention). Standard 11x11 empty
board UNKNOWN; no verdict consumed; all rows adoption-pending;
WIN-row adjudication belongs to the chain owner; nodes/wall_s are
bookkeeping.

