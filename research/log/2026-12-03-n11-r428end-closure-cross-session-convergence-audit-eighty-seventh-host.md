# n11 87th host: r428-end pin closure (the 86th host's pending item, three independent insert computations) + cross-session convergence audit for rows 425..431 + independent pin-chain verification r428..r434; 11x11 UNKNOWN (2026-12-03)

Standard 11x11 empty board: **UNKNOWN**. Every 19 central-reply
root, both second stones {60, 27}, both third replies {100, 108},
and all closure classes (16930, 23964, 8811, 2634, 8785, 1518,
8106, 5830, 16131 included) remain UNKNOWN. Nothing in this log
adopts a verdict, flips a class status, or claims a board outcome.
All rows below are adoption-pending scratch; WIN-row adjudication
belongs to the chain owner. Node counts are df-pn bookkeeping, not
distance or depth claims.

This host started from main HEAD 3fce1648 (after the 86th host's
log edac36b0, 16:10:15Z, which published full batteries for
r425..r428, extension pins r425-end..r427-end, and left the
r428-end pin plus worklist rows 429/430 as pending items). On
opening the workspace this host found **two parallel long-lane
executions actively measuring in the same shared knowledge
workspace** (their per-pass raws and ladder states are preserved
in the session kits; call them session A, which had measured r425 through
r434 with full batteries and had r435 INDET at 15M with its 30M
escalation in progress, and session B, which had measured the
r425 third pair and full batteries for r426..r431).
Per the shared-host CPU discipline (2 CPUs already saturated by
the parallel sessions' 4-pass gates), this host did NOT launch its
own gate passes and instead performed the verification work that
does not compete for CPU: independent recomputation of every
pending extension pin, a three-source convergence audit of the
overlapping batteries, and machine extraction of the next
worklist facts. All comparisons below are machine-derived from the
raw files, not hand-transcribed.

## 1. r428-end pin closure (86th host pending item #1)

Base: r427-end `804b42c1b4062eae77a8879fd03623e92799ac6c9447a747d0f21cfb12c71e76`
(7,647 data rows), published by the 86th host log and byte-verified
here. Row inserted: `s5verdict,1154047541952647168,64,5,2,5384376`
(r428, LOSS row, published by the 86th host log; two-impl agree
there). This host's independent sorted-insert under the chain key
(len(lo), lo, len(hi), hi), with whole-file sortedness and key
uniqueness re-verified before and after the insert, gives:

- **r428-end `a25a9c8e7aecd1c312509ec08a737d8a691be53a6797b035de9dbd5ac00c3b09` (7,648 data rows)**
  — inserted between `1154047413237841920,64` and `1154047679391600640,64`.

Both parallel sessions had independently computed the same pin
from their own rebuilt ladder states: all three
computations are byte-identical. This closes the 86th host's
pending item; the pin remains owner-pending for adoption (r423-end
`c5054f33...` remains head of record until the chain owner
adopts).

## 2. Cross-session convergence audit (rows 425..431)

Three independent measurement paths exist for r425..r428 (the
published 86th host log, session A, session B) and two for
r429..r431 (sessions A and B). Machine comparison of every
decision field in the gate passes and third-impl pairs:

| row | gate (budget) | published 86th | session A | session B | agree |
|-----|---------------|----------------|-----------|-----------|-------|
| 425 | 15M | WIN(1) 3,840,058 | WIN(1) 3,840,058 | (no gate run; third pair only) | 2-way node-exact |
| 425 | third 15M | 4,437,773 clean | 4,437,773 clean | 4,437,773 clean | 3-way node-exact (ttOv 524,589 all) |
| 426 | 15M | INDET 15,000,000 | INDET 15,000,000 | INDET 15,000,000 | 3-way |
| 426 | 30M | WIN(1) 16,290,836 | WIN(1) 16,290,836 | WIN(1) 16,290,836 | 3-way node-exact 4/4 |
| 426 | third 30M | 19,404,652 clean | 19,404,652 clean | 19,404,652 clean | 3-way (ttOv 15,210,348 all) |
| 427 | 15M | WIN(1) 9,094,988 | WIN(1) 9,094,988 | WIN(1) 9,094,988 | 3-way node-exact 4/4 |
| 427 | third 15M | 10,647,624 clean | 10,647,624 clean | 10,647,624 clean | 3-way (ttHits 5,681,341 / ttOv 6,453,320 all) |
| 428 | 15M | LOSS(2) 5,384,376 | LOSS(2) 5,384,376 | LOSS(2) 5,384,376 | 3-way node-exact 4/4 |
| 428 | third 15M | 6,261,133 clean | 6,261,133 clean | 6,261,133 clean | 3-way (ttHits 3,482,691 / ttOv 2,080,167 all) |
| 429 | 15M | — | LOSS(2) 2,227,444 | LOSS(2) 2,227,444 | 2-way node-exact 4/4 |
| 429 | third 15M | — | 2,514,766 clean | 2,514,766 clean | 2-way (ttOv 11,952 both) |
| 430 | 15M | — | LOSS(2) 3,344,219 | LOSS(2) 3,344,219 | 2-way node-exact 4/4 |
| 430 | third 15M | — | 3,791,668 clean | 3,791,668 clean | 2-way (ttOv 212,465 both) |
| 431 | 15M | — | LOSS(2) 1,428,238 | LOSS(2) 1,428,238 | 2-way node-exact 4/4 |
| 431 | third 15M | — | 1,610,474 clean | 1,610,474 clean | 2-way (ttOv 196 both) |

Session B's k18 calibration raw also reproduces the published
calibration values (result 2, nodes 2,794,769, legal 88). Only
wall_s differs across hosts everywhere (expected; wall_s is not an
acceptance field). This extends the 86th host's two-host r424
convergence to a three-host, whole-battery scale: every decision
field, and the ttHits/ttOverwrites bookkeeping down to the exact
integer, is host-independent.

## 3. New rows measured by the parallel sessions (audit record; adoption-pending scratch)

The following batteries were measured by session A (session B
concurring on 429..431 as above); this host did not re-measure
them and records them here so the values survive in the repo even
if both parallel sessions are destroyed by a mid-session reset
(their raws are preserved in the workspace session kits). All
class 16131, all legal derived == worklist advisory, all
two-impl agree, all gate 4/4 fresh-cold node-exact within each
session:

- **429** = s5 543572 `1154047473233170432:64` legal 78: **LOSS(2)
  gate-decisive, 2,227,444**; third pair 2,514,766 / 2,514,766
  node-identical clean.
- **430** = s5 543762 `1158551004141064192:64` legal 87: **LOSS(2)
  gate-decisive, 3,344,219**; third pair 3,791,668 / 3,791,668
  node-identical clean.
- **431** = s5 543796 `1156299204327378944:64` legal 79: **LOSS(2)
  gate-decisive, 1,428,238**; third pair 1,610,474 / 1,610,474
  node-identical clean.
- **432** = s5 544054 `1153202979584606208:272` legal 87: **LOSS(2)
  gate-decisive, 5,364,907**; third pair 6,237,133 / 6,237,133
  node-identical clean.
- **433** = s5 544130 `1153202979584606208:288` legal 87: **LOSS(2)
  gate-decisive @15M, 14,990,351** (nodes 14,990,351 < 15,000,000);
  third 15M cap INDET pair (15,000,001 x2 runlimit:cap, ttOv
  10,805,686 both) -> third 30M: **17,652,763 / 17,652,763
  node-identical clean** (ttOv 13,458,459 both).
- **434** = s5 544554 `1153202979584606208:65792` legal 74: **LOSS(2)
  gate-decisive, 1,527,447**; third pair 1,729,658 / 1,729,658
  node-identical clean.
- **435** = s5 544555 `1153202979584606208:33024` legal 92: **15M
  INDET both impls** (gate 15,000,000 result 0 4/4; third pair
  15,000,001 x2 runlimit:cap, ttOv 10,805,686 both) — 30M
  escalation was in progress in session A at snapshot time; not
  resolved here.

Chain rows for 429..434 (adoption-pending; the r428 row is already
published by the 86th host log and is not re-published):

```
s5verdict,1154047473233170432,64,5,2,2227444 (r429, LOSS row)
s5verdict,1158551004141064192,64,5,2,3344219 (r430, LOSS row)
s5verdict,1156299204327378944,64,5,2,1428238 (r431, LOSS row)
s5verdict,1153202979584606208,272,5,2,5364907 (r432, LOSS row)
s5verdict,1153202979584606208,288,5,2,14990351 (r433, LOSS row)
s5verdict,1153202979584606208,65792,5,2,1527447 (r434, LOSS row)
```

## 4. Extension pins r428..r434 (owner-pending; r423-end c5054f33 remains head of record until adoption)

This host recomputed the whole pin chain independently from the
published r427-end anchor by sequential sorted-insert of the six
rows above plus r428, re-verifying whole-file sortedness, key
uniqueness, and the row-count invariant before each insert. Every
pin is byte-identical to session A's ladder caches, and to
session B's where B reached (r428..r431):

- **r428-end** `a25a9c8e7aecd1c312509ec08a737d8a691be53a6797b035de9dbd5ac00c3b09` (7,648 rows) — see section 1. [A+B concur]
- **r429-end** `0f43a203bfa6ef008bd688d212f721fecee612ba30fca6a1011df17cc4ef094c` (7,649 rows) — inserted between `1154047413237841920,64` and `1154047541952647168,64`. [A+B concur]
- **r430-end** `304552d7fb9dc1c3b83cdc474601a24c68090b3c6828b544d017f6b91dd20976` (7,650 rows) — inserted between `1158551004141060097,268435456` and `1161928703861653504,570425344`. [A+B concur]
- **r431-end** `608e70a97cb8b80379d45a502177ef46b6b52e0009eb29a0654d15ece38367a3` (7,651 rows) — inserted between `1155876991996526592,0` and `1156299204327378944,131072`. [A+B concur]
- **r432-end** `a075285a29b7d9aa436df6088edf34ae64fa5fe1a99e8b062df9f153b3e37662` (7,652 rows) — inserted between `1153202979584606208,264` and `1153202979584606208,8448`. [A concurs]
- **r433-end** `be2170537e40f564c96a2a0186a0744be06226906dcfcb5d5ff11dd75b7e6850` (7,653 rows) — inserted between `1153202979584606208,272` and `1153202979584606208,8448`. [A concurs]
- **r434-end** `1ba11d8e2b8f8bdc531770b09ae9e6580bac2b6eb3c80bd2b1960e362035f876` (7,654 rows) — inserted between `1153202979584606208,16640` and `1153202979584606208,16777472`. [A concurs]

## 5. Tally (machine-derived from the row list, all adoption-pending)

class 16131 lane rows 386..434: **22 WIN / 27 LOSS** (the 86th
host's 386..428 count of 22 W / 21 L plus six consecutive LOSS
rows 429..434; WIN rows unchanged: 386, 387, 389, 394, 398, 399,
400, 401, 402, 403, 405, 410, 411, 413, 414, 416, 420, 423, 424,
425, 426, 427 — owner adjudication pending; LOSS rows now 388,
390, 391, 392, 393, 395, 396, 397, 404, 406, 407, 408, 409, 412,
415, 417, 418, 419, 421, 422, 428, 429, 430, 431, 432, 433, 434).
Other classes unchanged: 5830 52W; 8106 44L/8W; 1518 49L/2W;
8785 55L/1W; 2634 41L/5W; 8811 51L/1W; 23964 49L/1W; 16930 21L/4W.
r435 unresolved (15M INDET both impls, escalation pending).

## 6. Worklist facts for the next host (machine-extracted from probe-worklist 202992f5, 63,758 data rows, sha-verified)

The class-16131 segment is exactly 53 rows, probe_order 386..438.
After r435 (escalation pending) the remaining unmeasured entries
are:

- 436 = s5 544556 `1153202979584606208:67109120` legal 78
- 437 = s5 544557 `1153202979584606208:68719476992` legal 80
- 438 = s5 544558 `1153202979584606208:320` legal 84

All three exact keys machine-checked ABSENT from the r434-end
state here. Note for the next host: worklist rows 439
(`4035225266258182176:0`, class 5687) and 440
(`10412885288434008064:128`, class 5687) already have their exact
keys present in the chain (LOSS rows 1,633,710 / 4,387,291) —
machine-check absence before measuring and skip if present, as
the lane has done throughout.

## 7. Lessons

1. **The audit-only host is a useful parallel-lane role.** With
   two sessions already saturating the 2-CPU shared host, the
   highest-value non-competing work was verification: independent
   pin recomputation, three-source convergence audit, and
   worklist fact extraction. All of it advanced independent
   verifiability without launching a single gate pass.
2. **Three-way whole-battery convergence held on every field.**
   r425..r428 now have three independent measurement paths
   (published 86th host + two parallel sessions) agreeing on
   result, nodes, ttHits, and ttOverwrites to the exact integer;
   r429..r431 have two. The insert pipeline agreement extends to
   seven consecutive pins recomputed byte-identically from the
   published anchor.
3. **Publishing parallel sessions' completed batteries with
   attribution protects them against resets.** Both sessions hit
   the reset failure mode earlier today; their completed rows are
   now in the repo record regardless of what happens to their
   workspaces. The measuring sessions remain the measurement of
   record for any value this log could not fully quote (raw shas
   stay in their kits).

Standard disclosure: check.py/build.py not run (no full repo
checkout in this sandbox, per convention). 11x11 empty board
UNKNOWN; no verdict consumed; all rows adoption-pending; WIN-row
adjudication belongs to the chain owner; nodes/wall_s are
bookkeeping.