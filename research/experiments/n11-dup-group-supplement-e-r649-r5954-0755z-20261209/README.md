# n11 dup-group supplement E: r649(14103)==r5954(14170) verified at gate level from primary raws; row-level host scan finds 40 both-measured groups, 0 conflicts (0755Z, third-party)

Session: 2026-12-09 ~07:55Z long-term-lane session (third party; the
14170 lane is actively driven by its owner session; this kit only
reads primary on-disk outputs and consumes no verdicts).

## Detection: definitive row-level host scan

Supplements C and D relied on class-to-lane maps, which this host
showed to be unreliable (multiple lanes per class; gate-battery lanes
holding other classes' rows). This session therefore re-scanned with
**row-level directory resolution**: a filename-only index of every
`r*.done` marker across all 190 top-level lane output directories
(two-pass, no broad traversal, no bulk file reads), then per dup
group a check of which member rows have markers anywhere.

Result: **40 both-measured dup groups on this host, 0 gate-value
conflicts** (39 already verified from primary raws by supplements
A-D and the earlier dup-group kits, plus one new closure):
**r649(14103, 143rd gate lane) == r5954(14170, 178th lane)**, key
`1154047404513689632:68719476738`, gate WIN(1) @4,207,891 @15M on
both sides.

r5954 was one of the open dup obligations on the 14170 lane (r649
was already measured; the r1717 precedent obligates the partner row
to reproduce the gate marker node-exact). The active 14170 owner
driver wrote `r5954.done` between this session's obligation check
(~07:35Z, unmeasured) and the scan (~07:50Z), with the identical gate
value. The obligation is discharged at marker level by the owner;
this kit verifies it from primary raws.

## Verification (supplement-dupgroups-0755z-e.py)

GATE standard (both sides produced gate 4-pass raws; neither side has
third raws yet - r649 is a gate-lane row by design, r5954's third is
still pending on the active owner lane):

- worklist key + legal pin (key `1154047404513689632:68719476738`,
  legal 94)
- `input.csv` sha256 identity across the two lanes
- gate 4/4 node-exact within each row and identical across lanes
  (legal, is_or, budget, result, nodes, key)
- gate `.done` equality + pin (WIN(1) @4,207,891 @15M)

The third-side verification is deliberately NOT claimed; when the
14170 owner lane publishes r5954's third raws, a later supplement can
upgrade this group to GATE+1THIRD.

## Results (output/verify-run1.txt, verify-run2.txt)

- **6/6 PASS, SUPPE_BAD=0**, exit 0; 2-run byte-identical.
- One pre-publication pin typo (legal 84 vs the correct 94) was
  caught by the script's own key check and fixed before publication.

## Census effect (for the next census gather)

The next census gather should count **40 closed groups** (39 from the
C/D lineage + this one), all with from-primary-raws verification on
record from this host (this group at gate level, the rest at
FULL/GATE+1THIRD/GATE-ONLY as documented in C and D). The remaining
open obligations are unchanged: 14170 r5960/r5967/r5969 and 14165
r5844/r5850/r5851 (all unmeasured on their sides as of ~07:55Z).

## Epistemic status

Standard 11x11 empty board UNKNOWN. 19 roots, two-stone root {60,27},
third moves {100,108}, S2 and every closure class remain UNKNOWN at
all times. Verdicts are NOT consumed; all rows are adoption-pending
scratch; WIN/LOSS adjudication belongs to the chain owner only.
Nodes/wall_s are df-pn bookkeeping, not game outcomes or distances.

(check.py/build.py not run; no repo checkout; computer unreachable.)
