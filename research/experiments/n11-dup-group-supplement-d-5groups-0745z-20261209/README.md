# n11 dup-group supplement D: the last 5 census-closed dup groups verified from primary raws - 39/39 complete on this host (0745Z, third-party)

Session: 2026-12-09 ~07:45Z long-term-lane session (third party; all
lanes were measured by earlier owner sessions; this kit only reads
primary on-disk outputs and consumes no verdicts).

## Erratum to supplement C, and what this kit does

Supplement C
(`n11-dup-group-supplement-c-25groups-0730z-20261209`) verified 25
census-closed dup groups from primary raws but declared 5 groups
("r560==r1264, r696==r3014, r703==r1137, r845==r1998, r870==r1980")
to have partner raws absent from this host. **That was a host-scan
mapping defect, not a real absence.** A targeted re-probe (per-directory
`os.path.exists` over the 190 top-level lane dirs; no broad traversal)
found every marker and every primary raw on this host, outside the
class->lane map the scan used:

- `r560` (class 13758) lives in the **120th lane**
  (`_n11-120th-lane`, older generation; per-pass files named
  `rNNN.ppI.out` without the cap segment; replay line format
  identical to the current lanes).
- `r696`/`r703` (class 16513) have their gate 4-pass raws in the
  **143rd gate lane** (`_n11-143rd-gate-lane`), not the 209th
  class-16513 lane.
- `r1998`/`r1980` (class 16686) live in the **208th** class-16686
  lane; the host also carries an older 207th class-16686 lane, and a
  class->single-lane map picks the wrong one.

Lesson recorded: a class can have more than one lane directory on a
long-lived host, and gate-battery lanes can hold rows of classes they
are not named after. Row-level directory resolution (or per-row
probes) is required for completeness claims.

## Scope (5 groups)

**D-FULL (2 groups)** - both sides have gate 4-pass raws AND third
A/B raws. Checks: worklist key + legal pin; `input.csv` sha256
identity; gate 4/4 node-exact within each row and identical across
lanes; gate `.done` equality + pin; third `.done` equality + pin;
third A/B pair-identity within each lane; third A-side and B-side
cross-lane raw-field identity (row id and wall excluded by design).

- r845(16901)==r1998(16686) key 1153203529339371520:288
  gate WIN(1) @2,933,699 @15M; third WIN(1) @3,309,259 pair-identical
- r870(19749)==r1980(16686) key 1153203598058848256:32
  gate LOSS(2) @2,790,916 @15M; third LOSS(2) @3,151,299
  pair-identical

**D-GATE-1THIRD (3 groups)** - the 120th-lane / gate-lane sides
produced no third raws by design; the other side has full third
raws. Checks: key pin, input sha identity, gate 4/4 node-exact both
rows, gate `.done` equality + pin, third `.done` pin + A/B
pair-identity on the measured side.

- r560(13758)==r1264(12857) key 1188950370345291808:0
  gate LOSS(2) @2,314,940 @15M; third on r1264 LOSS(2) @2,611,493
- r696(16513)==r3014(34197) key 1152921505680588801:67109120
  gate WIN(1) @10,959,714 @15M; third on r3014 WIN(1) @13,066,851
- r703(16513)==r1137(34263) key 1152921505680592896:67109120
  gate WIN(1) @3,306,094 @15M; third on r1137 WIN(1) @3,804,765

All expected values are pinned from the census closed-groups.csv
(0545Z edition) and re-read from the lane `.done` markers before
pinning; the two sources agree on every field.

## Results (output/verify-run1.txt, verify-run2.txt)

- **40/40 PASS, SUPPD_BAD=0**, exit 0; 2-run byte-identical.
- No WIN/LOSS conflict, no node mismatch, no marker/raw discrepancy.

## Census effect (for the next census gather)

With D, **all 35 census-closed groups plus the 4 post-census
closures** (`r3058==r1175`, `r5911==r2777`, `r5947==r597`,
`r6409==r1898`, verified by supplements A/B and the dup-group kit)
**carry the from-primary-raws standard from this host: 39 of the 39
expected closed groups.** The next census gather should count 39
closed groups and may cite this kit and supplement C for the
raws-level verification of all of them. No closeout-queue reordering
is claimed; the census parser decides queue effects.

## Reproduction

- `supplement-dupgroups-0745z-d.py`: read-only, self-contained pinned
  verifier; handles both per-pass naming generations
  (`rNNN.ppI.out` and `rNNN.CAP.ppI.out`).
- Expected output: `output/verify-run1.txt` (41 lines, summary line
  `SUPPD_OK=40 SUPPD_BAD=0`).

## Epistemic status

Standard 11x11 empty board UNKNOWN. 19 roots, two-stone root {60,27},
third moves {100,108}, S2 and every closure class remain UNKNOWN at
all times. Verdicts are NOT consumed; all rows are adoption-pending
scratch; WIN/LOSS adjudication belongs to the chain owner only.
Nodes/wall_s are df-pn bookkeeping, not game outcomes or distances.

(check.py/build.py not run; no repo checkout; computer unreachable.)
