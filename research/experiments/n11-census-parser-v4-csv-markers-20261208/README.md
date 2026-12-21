# n11 census parser v4: CSV-format done-marker recognition (2026-12-08)

Structural fix recommended by the 1730Z census kit's done-marker
format audit (addendum, commit fc204ea6): the indef-100M battery
gate markers are CSV-formatted `legal,0,cap,result,nodes` (written
by the 170th-pattern battery100m.sh drivers), while the census
ledger/planner parsers only recognized the space-separated lane
format `result nodes cap ...`. v2 silently skipped the CSV markers
(`line.split()` yields 1 part, `len(parts) < 3` -> continue). This
kit publishes the v4 parsers that recognize both formats,
fail-closed, with a full regression on the pinned 1730Z census
inputs.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class are
UNKNOWN at all times. No verdict is consumed; every row remains
adoption-pending scratch; WIN/LOSS adjudication belongs to the
chain owner.**

## The fix (minimal diff, fail-closed)

Both `scripts/dupkey_ledger_v4.py` and `scripts/class_planner_v4.py`
add one branch inside the existing `len(parts) < 3` early-continue
of the raw-snapshot parse loop: a line that splits on `,` into
exactly 5 non-negative integers, in an `r<row>.done` section, is
parsed as `legal,0,cap,result,nodes` -> `add_gate(row, result,
nodes, cap, src)` (ledger) / `raw_rows.add(row)` (planner), with the
source tagged `[csv-marker]` in the ledger. Fail-closed: the
marker's legal field must equal the worklist legal of the row;
mismatches are PRINTED (CSV-LEGAL-MISMATCH) and the record is NOT
added. Everything else is byte-identical to v2.

## Regression on the pinned 1730Z census inputs (no search re-run)

Inputs: byte-identical copy of the published 1730Z census kit
`input/` (raw-done-snapshot parts sha256-verified against the kit
MANIFEST; probe-worklist.csv = fleet pin 202992f5434aeeaa...).
Evidence: `output/regression-1730z.txt`.

- v4 recognizes exactly **3** CSV markers that v2 silently skipped:
  - r3005: `99,0,100000000,2,41580593` (LOSS(2) @41,580,593 @100M,
    232nd-kit battery, class 34197)
  - r985: `91,0,100000000,1,33210132` (WIN(1) @33,210,132 @100M,
    235th-kit battery, class 25835)
  - r1009: `92,0,100000000,1,31555497` (WIN(1) @31,555,497 @100M,
    235th-kit battery, class 25835)
  All three agree with the published kit results and with the
  rows' other records (lane indef@30M + battery third.done
  space-format pairs); same-row true conflicts remain 0.
- **No published 1730Z number changes**: `closed-groups.csv`,
  `class-planner.csv`, `closeout-queue.csv` and
  `key-secured-gain.txt` are BYTE-IDENTICAL to the published 1730Z
  outputs; the ledger report differs only in the version banner
  and the 3 added csv-marker lines. The 1730Z census conclusions
  (measured keys 2,277, 23 closed dup groups, secured classes 37,
  queue head 25835 rem 5) are therefore unaffected by the v2 skip
  - the audit's "influence zero this time" assessment is now
  machine-confirmed, and the residual risk for FUTURE censuses
  (whose gathers include more battery dirs) is closed.
- Negative test (fail-closed): with r985's marker legal corrupted
  91 -> 99, v4 prints `CSV-LEGAL-MISMATCH r985: marker legal 99 !=
  worklist legal 91`, recognizes only the other 2 markers, and
  leaves every output unchanged. No silent adoption of a
  wrong-facts marker is possible.

## Adoption

Future censuses (1900Z onward) should copy
`scripts/dupkey_ledger_v4.py` and `scripts/class_planner_v4.py`
in place of the v2 scripts (same CLI shape: no arguments, kit-dir
relative input/output, same asserts and outputs, plus the
csv-marker report lines). The 1900Z census staging (observed
18:09-18:18Z) copied the v2 scripts; if it runs v2, its CSV-marker
rows remain covered by their lane indef markers (measured-set
unchanged, as this regression shows), and v4 applies from the next
staging. The gather side needs no change (gather v3 already
captures the CSV marker text verbatim).

## Epistemic state

Standard 11x11 empty board: **UNKNOWN**. No verdict is consumed; all
rows remain adoption-pending scratch; WIN/LOSS adjudication belongs
to the chain owner. nodes figures are df-pn bookkeeping, not
win/loss distance. check.py/build.py not run (no repo checkout on
this host; standing disclosure).
