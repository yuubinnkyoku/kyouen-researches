# n11 105th host: second-host verification of the 104th gate-cost preview (re-run byte-identical, independent implementation FAILURES: 0) + magnitude-conditioned ratio model (drift Pearson -0.84, held-out validated, refined 30M set r608/r611/r617) + row-580 determinism checkpoint; 11x11 UNKNOWN (2026-12-04)

Standard 11x11 empty board: **UNKNOWN**. Every 19 central-reply
root, both second stones {60, 27}, both third replies {100, 108},
and all closure classes (12643, 13758, 14103, 16513 included)
remain UNKNOWN. Nothing in this log adopts a verdict, flips a
class status, or claims a board outcome. All rows are
adoption-pending scratch; WIN/LOSS adjudication belongs to the
chain owner. Node counts are df-pn bookkeeping, not distance or
depth claims.

Audit-only host (no toolchain, no direct network, python3 only,
GitHub via connector API). No measurements were made; everything
below is machine-verified arithmetic on published bytes.

## 1. Fetch-back and blob verification

16 published files re-fetched from main (HEAD `899ba3f4` at
session start) and verified against the git blob sha1 reported by
the API: 16/16 MATCH. Sources: the 97th gate-cost raw set (4 raw
files + 3 CSVs + 30M reruns + 14103 premeasure), the 96th 13758
premeasure, the 103rd battery-cost-preview, the 99th
frontier-inputs-529-703.csv, the 102nd-kit r580 input, and the
104th kit (script blob `8803d073...` post-fixup + published
output).

## 2. Second-host re-run of the 104th's gate-cost preview

`gate-cost-preview-one-hundred-fourth-host.py` re-run unchanged
against the fetched, blob-verified bytes: exit 0, output
**byte-identical** (diff) to the published `gate-cost-preview.txt`
(kept in this kit as
`reaudit/output/rerun-gate-cost-preview-104th-script.txt`). The
104th's gate-side preview (throughput 98,770 nodes/s; ratio
0.8446/0.8677/0.8842; 2.83h/1.33h/2.75h budgets; five-row 30M
set) is now second-host-verified.

## 3. Independent implementation

`independent-gate-cost-verification-one-hundred-fifth-host.py`
(one generic raw parser with per-line layout auto-detection -
12-field id-bearing vs 11-field key-bearing lines - instead of
per-file hardcoded indices; integrated 42/42 per-row CSV
cross-checks; own arithmetic) reproduces **every** published
number, FAILURES: 0. New structural checks: the five 30M-rerun
rows all carried the cap sentinel `15000001` in the CSVs before
replacement, and no unexplained >=15M third value remains outside
the rerun rows and r574. Two negative controls (tampered raw node
count -> FAILURES: 3; tampered CSV gate_nodes_4of4 -> FAILURES: 1)
confirm detection power.

## 4. New: the gate/third ratio is not magnitude-free

Pearson(ratio, ln third) = **-0.8410** over the 36 clean pairs,
**-0.8331** within class 12643 alone (not a class-composition
artifact). Fitted line: ratio(t) = 1.1229 - 0.01657 ln(t)
(0.8558 @10M, 0.8443 @20M, 0.8386 @28.3M). Per-class (12643 n=32
med 0.8674; 13758 n=3 med 0.8743) and per-verdict (WIN n=4 med
0.8647; LOSS n=32 med 0.8688) effects are small next to the
magnitude effect (larger half med 0.8623 vs smaller half 0.8783).

**Held-out validation** on the only available held-out data - the
six rows the 104th excluded from the ratio sample: r504 0.8470
(resid -0.0000), r508 0.8545 (+0.0060), r509 0.8444 (-0.0028),
r517 0.8591 (+0.0101), r518 0.8507 (+0.0028), r574 0.8334
(-0.0123). All six lie below the clean-sample median 0.8677 and
within +-0.013 of the fitted line.

## 5. Consequence: refined falsifiable 30M-escalation set

The 104th's median-based set {r608, r611, r616, r617, r644}
refines to:

- **30M needed: r608 (cond 23.75M), r611 (17.00M), r617
  (15.74M)** - also robust across the whole observed ratio band
  (min-ratio lower bounds 23.92M / 17.01M / 15.72M).
- **Predicted to fit @15M: r616 (cond 14.83M), r644 (14.78M)**,
  ~1.5% margin - genuinely borderline; run at 15M first,
  escalate only if capped.
- 13758 battery: no 30M row at any observed ratio (max
  conditioned 12.83M at r597; max-ratio bound 13.36M).

Conditioned battery budgets move only 0.6-2.0% below the
median-based ones (2.81h / 1.30h / 2.72h vs 2.83h / 1.33h /
2.75h), so the 104th's ~8.3h ready-to-run total stands; the
refinement is about which rows need the 30M budget, not the
total.

## 6. New: free determinism checkpoint (row 580)

13758 gate-battery row 580 (key_lo 1189231845321998368, legal
82) is the only row inside the ready-to-run backlog with an
existing published 4/4 gate measurement: gate 2,208,019 nodes
4/4 node-exact @15M (95th-host raws, recovered in the 97th kit)
plus third pair 2,511,005 clean @15M. The 102nd-kit input
`r580.input.csv` carries the same key_lo (verified this host),
so the battery run must reproduce both node-exactly or something
is wrong - a free cross-host determinism test embedded in the
next measurement batch.

## 7. Fresh-row planning heuristics (labeled heuristic)

Rows 530-544 legal med 87 vs class-12643 history med 89
(similar); typical-of-class third ~74M (~0.14h) + gate ~0.68h if
the class distribution transfers. Rows 648/650 both legal 100 -
the top of the class-14103 range (78-100, med 91); high-legal
class rows (n=13) have third med 6.78M (class med 6.32M), so
typical-of-high-legal ~13.6M for the pair; legal is only a weak
cost predictor (Pearson(ln third, legal) = 0.50 in 12643). 16513
rows 651-703 (x53): no class history; only the 104th per-row
bound applies (15.41M nodes/pass gate, ~624 s/row 4-pass).
Frontier row indexing pinned at three independent points (r545 /
r580 / r598 keys). Coordinator-selected rows may be atypically
hard; these are planning hints, not measurements.

## 8. Next-host guidance

Run order unchanged (12643 rows 529-544, then 13758 gate
battery, then 14103 WIN candidates, then 14103 LOSS + fresh
648/650, then 16513 rows 651-703). Gate budgets: start at 15M;
pre-budget 30M only for r608/r611/r617; run r616/r644 at 15M and
escalate only if capped. Row 580 in the 13758 battery is the
embedded determinism checkpoint. The first measured 14103 gate
row tests the magnitude-conditioned ratio per row size; the
104th's 0.8677 median checkpoint stands.

Kit: `research/experiments/n11-gate-cost-second-host-verification-one-hundred-fifth-host/`
(README + independent verifier + 3 outputs). check.py/build.py
not run (no repo-wide checkout on this host; conventional
disclosure).

**Epistemic state: standard 11x11 empty board UNKNOWN; 19 roots,
two-stone root {60,27}, third move {100,108}, all closure classes
(12643, 13758, 14103, 16513) UNKNOWN at all times; verdict not
consumed; all rows adoption-pending scratch; WIN/LOSS adjudication
belongs to the chain owner; nodes/wall_s are df-pn bookkeeping.**
