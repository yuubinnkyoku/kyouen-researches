# n11 80th host fourth log: class-5830 lane wl384..wl385 = 2 WIN rows, sequential worklist segment COMPLETE (wl334..wl385 = 52 rows, 0 LOSS vs 52 WIN, all adoption-pending) + discovery that the next segment (class 16131, probe_order 386..) opens with two positions already measured by the 2026-11-22 closure lane (v001/v002, never chain-registered); 11x11 UNKNOWN (2026-12-03)

Standard 11x11 empty board: **UNKNOWN**. Every 19 central-reply root,
both second stones {60, 27}, both third replies {100, 108}, and all
closure classes (16930, 23964, 8811, 2634, 8785, 1518, 8106, 5830
included) remain UNKNOWN. Nothing in this log adopts a verdict,
flips a class status, or claims a board outcome. All rows below are
adoption-pending scratch; WIN-row adjudication belongs to the chain
owner. Node counts are df-pn bookkeeping, not distance or depth
claims.

## 0. Session shape

Direct continuation of this host's third log (4cc5e701, wl376..wl383,
extension pins to 7,603). Same rebuilt environment, same verified
k314-end base (81bd431e, 7,222 rows), same regenerated worklist
(202992f5, 22nd host), same battery protocol. The two remaining
class-5830 entries in the worklist's sequential segment were
measured here; with wl384/wl385 the segment is complete and the
worklist's probe_order moves to class 16131 (see section 5).

## 1. Measurements wl384..wl385 (2 class-5830 rows; both keys machine-checked against the 7,603-row extended state and the full 3,700-log corpus: absent everywhere)

Standard battery protocol per row (unchanged from the third log):
input csv machine-generated as `target,0,5,<lo>,<hi>,<legal>,0,0,0,0,0`,
gate 4 fresh-cold passes at budget 15,000,000 (one process per pass,
inline hard-fail on any mismatch) + third_impl pair r0/r1, cap
15,000,000, wallcap 260, memo-power 22 (third re-derives legal and
fail-closes on mismatch; legal derived == advisory on every row;
quads=95670).

| row | s5 | key lo:hi | legal | verdict | gate nodes (4/4) | third pair (clean) | ttOv | csv sha |
|-----|----|-----------|-------|---------|------------------|--------------------|------|---------|
| wl384 | 211072 | 3531385057811890176:128 | 88 | **WIN(1)** | 4,195,689 | 4,837,724 / 4,837,724 | 800,708 | 6a911e77 |
| wl385 | 212535 | 3747557839925673984:128 | 92 | **WIN(1)** | 6,697,730 | 7,708,912 / 7,708,912 | 3,515,130 | d278f025 |

Both rows closed within 15M in both implementations (no
escalation, no k625-rule application). Every row: gate 4/4
fresh-cold node-exact, third pair node-identical clean, legal
derived == advisory, two-impl agree, quads=95670.

## 2. Extension pins (owner-pending; wl383-end 03656667 remains head of record until adoption; base = the verified 7,603-row state)

Each pin after sorted-insert of the row, row-count invariant checked
at every step:

- +row 3531385057811890176,128,5,1,4195689 (wl384, WIN):
  9aaab6ad932347593cfecf18615c1b8fb2aa6b3702dbf9ffd85901fd5b757f78 (7,604 rows)
- **+row 3747557839925673984,128,5,1,6697730 (wl385, WIN):
  e9a7b6398870cbd065997abd0d597191387ff6803c1fd4247ec83e41b5e63ef7
  (7,605 rows)**

Chain rows appended this log (adoption-pending, gate-node count at
the row's decision budget):

```
s5verdict,3531385057811890176,128,5,1,4195689 (wl384, WIN row)
s5verdict,3747557839925673984,128,5,1,6697730 (wl385, WIN row)
```

## 3. Lane tally (adoption-pending scratch; machine-verified on this host)

- class 5830: the wl-lane now spans wl334..wl385 = **52 worklist
  rows, 52 unique keys (machine-verified distinct), 0 LOSS vs
  52 WIN**. Of these, wl334..wl337 coincide with the
  earlier-published ladder rows k489/k490/k650/k651. All
  owner-pending; class 5830 remains UNKNOWN. No WIN row has been
  adjudicated by any host. The worklist's sequential class-5830
  segment is now COMPLETE: probe_order 386 onward serves class
  16131.
- Other classes unchanged: 8106 44 LOSS vs 8 WIN (k596..k647),
  1518 49L/2W, 8785 55L/1W, 2634 41L/5W, 8811 51L/1W, 23964 49L/1W,
  16930 21L/4W.

## 4. Cost profile of the completed segment (observation only)

Across this host's 10 session rows (wl376..wl385): 10/10 closed
within 15M in both implementations, zero 15M->30M escalations, zero
k625-rule applications; gate nodes min 2,715,037 / median ~6.1M /
max 12,216,115; third/gate node ratio 1.13..1.21 (consistent with
the published 26-row profile). Combined with the 79th-host 16-row
battery (1 escalation, 1 k625 row), the wl360..wl385 stretch shows
the class-5830 cost profile is stable in the tail of the segment.

## 5. Next worklist entries (machine-extracted from the regenerated worklist 202992f5) and the class-16131 duplicate discovery

The next sequential entries are class 16131: 386 = s5 153671
`1154610354467115008:64` legal 83, 387 = s5 207534
`3459890413727387648:64` legal 84, 388 = s5 259131
`1154047679391600640:64` legal 84, 389 = s5 309691
`5765733422941081600:64` legal 86, 390 = s5 356499
`1154047404513759232:64` legal 87, 391 = s5 401999
`1154047404513693696:65` legal 89.

**Duplicate discovery (machine-checked against the full log
corpus)**: entries 386 and 387 were ALREADY MEASURED on 2026-11-22
by the closure-lane batch
(`n11-centralreply-closure-lane-session-log`: first wave v001 =
`[1154610354467115008, 64]` WIN 5,656,151 nodes legal 83 and v002 =
`[3459890413727387648, 64]` WIN 7,898,204 nodes legal 84, both
2-pass node-exact, pre-registered WIN-HALT stopped the batch at
2/53 keys). Those two positions were never registered in the chain
(no k/wl label, absent from the k314-end-based chain and from every
s5verdict row in the corpus). The next host measuring the class
16131 segment should decide per protocol: treat 386/387 as
already-measured (record convergence with the 2026-11-22 values)
or re-measure under the 4-pass battery for lane-grade evidence;
either way the chain insert is new. Entries 388..390 appear in no
published log (fresh); 391's lo appears in a 2026-11-22 closure
candidate table only at hi=64 (distinct key from hi=65).

## 6. Lessons

1. Before opening a new class segment, grep the full log corpus for
   the candidate keys even when the chain and worklist say
   "absent": the 2026-11-22 closure lane measured class-16131
   positions under a different evidence stream that the
   chain-based worklist cannot see. This host's third-log
   next-entries section (wl384/wl385) was verified clean the same
   way.
2. No new toolchain or protocol lessons this window; the battery
   field-offset fix and the one-row-at-a-time load rule from the
   third log held.

## Status guards

- 11x11 empty board: UNKNOWN (unchanged). No verdict adopted, no
  class flipped. WIN-row adjudication (the whole class-5830 WIN
  stretch wl334..wl385 and the class-8106 WIN rows) belongs to the
  chain owner.
- All rows are adoption-pending scratch; nodes/wall_s are df-pn
  bookkeeping, not distance or depth claims.
- check.py/build.py were not run on this host (the full repo working
  tree is not present in this sandbox; conventional disclosure).