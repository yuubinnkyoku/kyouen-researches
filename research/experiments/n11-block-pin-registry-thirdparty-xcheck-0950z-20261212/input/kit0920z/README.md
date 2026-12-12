# n11 block pin registry cross-check (0920z, 2026-12-12)

Machine extraction and cross-kit consistency audit of **every published
value pin of the 18683 / 19299 / 20417 / 20423 closeout block**: the 7
raw-grounded rows whose primary raws are published in repo kits, the 3
partners-gather rows of the 18683 prereg, and every prose pin statement
in the 9 published groundwork / claim / laneside documents.

Result: **REGISTRY0920Z_OK=98 REGISTRY0920Z_BAD=0, exit 0, two runs
byte-identical** (`output/run1.txt` == `output/run2.txt`,
`output/registry.csv` rewritten identically). Zero value conflicts
anywhere in the block's published pin surface.

## Why this kit exists

The four lanes of the block (18683 / 19299 / 20417 / 20423) exchange
value pins across classes: forward pins (a 18683/19299 lane row measured
early, to be reproduced node-exactly by the partner lane row), OB
obligations (18683 prereg vs partners-gather), and mutual pairs
(20417/20423). Every pin is currently stated in prose somewhere; only
some have published raws. Before the block's closeout, the whole pin
surface is extracted into one machine-readable registry and audited
cross-kit, so that a WIN/LOSS or node-count contradiction anywhere in
the published record would be caught mechanically, and so that the
remaining reproduction obligations are enumerable.

## Evidence tiers

- **T1 raw-grounded (10 rows)**: primary raws published in repo kits.
  Values extracted from the raws themselves:
  - r6701 / r6715 / r6717 / r6723 / r6832 / r6837 / r6838 (value-pin
    kits 0630z / 0700z / 0835z)
  - r1964 / r860 / r888 (18683 prereg partners-gather)
- **T2 prose (9 rows)**: pin statements in published READMEs / claims
  (r1973, r1994, r1995, r835, r842, r862, r894, r912, r914). These
  rows have no published raws yet; their values are preregistered
  expectations that the partner lanes must reproduce node-exactly.

## Checks (all OK, 98 checks, 0 BAD)

- **C1** raw-internal, per raw-grounded row (7 rows x 3): gate `.done`
  == pp1 replay fields; third.A == third.B on (result, nodes);
  third.done == third.A.
- **C2** obligations-18683.csv OB1/OB2/OB3 gate/third expectations ==
  the partner values parsed from the partners-gather primary raws
  (r1964 / r860 / r888).
- **C3** every T2 prose pin whose row is raw-grounded == the T1 value
  (e.g. r6715's 0700z README prose == the 0700z raws; r6838's 0840z
  claim prose == the 0835z raws). Prose-only rows are NOTEd, not BAD.
- **C4** every row stated in more than one T2 source has identical
  values in all of them.
- **C5** pair symmetry: the (A==B) pair set, collected from ALL source
  documents plus the obligations CSV, is contradiction-free: no row is
  ever paired with two different partners. **22 pairs**, listed in the
  transcript: r1964==r6675, r1973==r6791, r1994==r6909, r1995==r6851,
  r6677==r860, r6701==r6810, r6706==r888, r6715==r8225, r6717==r6927,
  r6723==r6869, r6793==r862, r6822==r894, r6832==r8232, r6837==r6936,
  r6838==r6876, r6849==r842, r6884==r912, r6894==r8248, r6896==r6951,
  r6907==r835, r6942==r914, r6952==r8252.
- **C6** parse completeness: every expected row lands in the registry
  from every expected source (19 registry rows >= 16 floor).

## Output

`output/registry.csv`: row, gate_result, gate_nodes, budget,
third_result, third_nodes, tier, sources -- one line per row, the
single machine-readable pin registry of the block.

## Registered values (raw-grounded rows)

| row | gate | third | tier |
|-----|------|-------|------|
| r6701 | 2 @ 4,223,674 | 2 @ 4,901,213 | raw |
| r6715 | 2 @ 9,845,678 | 2 @ 11,644,822 | raw |
| r6717 | 2 @ 12,132,825 | 2 @ 14,301,147 | raw |
| r6723 | 2 @ 4,719,242 | 2 @ 5,449,443 | raw |
| r6832 | 2 @ 5,752,841 | 2 @ 6,767,729 | raw |
| r6837 | 2 @ 5,494,263 | 2 @ 6,297,139 | raw |
| r6838 | 2 @ 5,873,953 | 2 @ 6,805,505 | raw |
| r1964 | 2 @ 4,808,485 | 2 @ 5,579,860 | raw |
| r860  | 1 @ 5,041,501 | 1 @ 5,829,819 | raw (WIN) |
| r888  | 2 @ 4,569,398 | 2 @ 5,261,541 | raw |

(all at budget 15,000,000; third side pair-identical)

Prose-tier rows and their pending reproduction obligations:
r1973==r6791, r862==r6793, r894==r6822 (19299 lane, in flight);
r1994==r6909, r1995==r6851, r842==r6849, r912==r6884, r835==r6907,
r914==r6942 (20417/20423 lanes, in flight); r8248==r6894,
r8252==r6952, r6951==r6896 (20418 lane, not yet staged).

## Erratum connection

While constructing this registry, the 0910z session log's "Next
candidates" prose was found to misstate the r6715 pin (it quoted the
r6677==r860 OB2 WIN values `1 5041501 / 1 5829819` as r6715's). The
correct raw-grounded r6715 pin is gate `2 9845678 15000000` / third
`2 11644822 15000000 pair-identical`, as this kit's C3 axis confirms
(0700z README prose == 0700z raws). The erratum was published as commit
`4b4f780c` (0925z). No other published source in this audit contains
that error; all 9 audited sources are internally consistent.

## Provenance (fetch integrity)

All 46 input files are byte-exact copies of files on `main` at the
time of assembly (HEAD `4b4f780c`, 09:25Z); every file's GitHub git
blob SHA was compared to the local copy: **46/46 match**.

- `input/raws/r6701.*` (5) from
  `n11-19299-groundwork-r6701-valuepin-0630z-20261212/input/`
- `input/raws/r67{15,17,23}.*` (15) from
  `n11-20417-20423-groundwork-r6717-r6723-valuepins-0700z-20261212/input/`
- `input/raws/r68{32,37,38}.*` (15) from
  `n11-19299-forward-valuepins-0835z-20261212/input/`
- `input/obligations-18683.csv`, `input/partners-gather-18683.txt`
  from `n11-18683-prereg-obligations-0450z-20261212/input/`
- `input/sources/` (9): READMEs of the 0630z / 0700z / 0835z value-pin
  kits, the 0530z / 0535z prereg groundworks, the 0810z laneside xcheck,
  the 0640z laneside addendum, and the 20417 (0840z) / 20423 (0850z)
  lane launch claims (repo log files, renamed locally).

## Reproduce

```
python3 scripts/build_pin_registry.py
```

from the kit root. stdlib only, no clock, no network, deterministic;
exit 0 iff BAD == 0. Writes `output/registry.csv` and prints the
transcript ending `REGISTRY0920Z_OK=... REGISTRY0920Z_BAD=...`.

## Epistemic status

- **11x11 empty board: UNKNOWN.** Nothing in this kit is a verdict.
  r860's WIN(1) is a class-row df-pn ledger value pinned for
  reproduction, not the empty-board result and not a distance.
- Verdicts NOT consumed; WIN/LOSS adjudication is the chain owner's
  exclusive call. Nodes are df-pn ledger counts.
- check.py / build.py not executed (no repo checkout; standing
  disclosure).
- User's computer unreachable (scheduled task execution).
