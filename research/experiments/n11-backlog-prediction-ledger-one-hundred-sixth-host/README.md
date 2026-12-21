# n11 106th host (audit-only): LOO-calibrated per-row prediction ledger for the ready-to-run backlog (rows 529-703)

Date: 2026-12-04. Host: 106th long-term-lane execution, audit-only
(no compiler toolchain, no git binary, direct network 403, python3
only, GitHub via the connector API). No measurements; everything
below is machine-verified arithmetic on published bytes only.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, and every closure class (12643, 13758,
14103, 16513 included) are UNKNOWN at all times. No verdict is
consumed, all rows are adoption-pending scratch, WIN/LOSS
adjudication belongs to the chain owner, nodes/wall_s are df-pn
bookkeeping.**

## What this host did

1. **Third-host re-runs (all unchanged, all byte-identical).** The
   104th's `gate-cost-preview-one-hundred-fourth-host.py` (blob
   `8803d073`) re-run against freshly fetched, git-blob-sha1-verified
   bytes: output byte-identical to the published
   `gate-cost-preview.txt` (third host: 104th -> 105th -> 106th).
   The 105th's `independent-gate-cost-verification...py` and
   `throughput-magnitude-addendum...py`: both byte-identical to
   their published outputs, FAILURES: 0 (second host each). All 27
   unique input files blob-verified at HEAD `2a94d7a3`; the three
   commits since the 105th host touch only w139/w142 paths.
2. **New: leave-one-out calibration of the ratio model.** Over the
   36 clean pairs: LOO residual max |r| = **0.0191** (row 512),
   RMS 0.0063, median 0.0037, p90 0.0118 - a +-2.2% node-level
   envelope. The 105th's six held-out rows (max |resid| 0.0123) all
   sit INSIDE the LOO envelope: the envelope is honest, not tight.
3. **New: the 30M-escalation set refines again.** Under the LOO
   band, {r608, r611, r617} robustly need 30M (entire band above
   15M), but {r616, r644} have LOO upper bands of 15.17M / 15.12M:
   the 105th's "~1.5% margin" is INSIDE the model's own error bar,
   so "fits @15M" is NOT a robust prediction for these two. The
   105th's run-at-15M-first protocol stands; an escalation there
   would not falsify the model. 13758 battery: no row reaches 15M
   even at the LOO upper band (max r597 13.12M).
4. **New: per-row prediction ledger (CSV, 175 rows 529-703).** 101
   measured-third rows with conditioned gate prediction, observed-
   ratio band, LOO band, 4-pass totals and escalation flag; 3
   already-gate-measured rows (574/582/585); 18 heuristic
   class-transfer rows (529-544 via 12643, 648/650 via 14103
   legal>=95); 53 bound-only rows (651-703). A `--score` mode scores
   future measurements against the ledger per row (demo: r580's
   published gate 2,208,019 vs prediction 2,206,495, dev +0.07%,
   in-sample sanity check).
5. **New: position-level dedup accounting.** The one cross-class
   duplicate (row 580 == row 628, s5 index 473519, byte-identical
   kit inputs, node-identical premeasure 2,511,005) is re-derived
   independently and matches the 102nd's published finding; the
   published battery sums count it twice. Dedup-adjusted backlog:
   gate/pass 606M (4-pass 2.42G, ~6.82 h flat-rate) vs 608M with
   the double count. Row identity requires (lo,hi): 7 lo values
   collide across 492-703 (33 extra rows).

## Contents

- `reaudit/scripts/backlog-prediction-ledger-one-hundred-sixth-host.py`
  - the ledger builder + LOO calibration + integrity checks +
    negative controls + `--score` mode (published bytes only, no
    verdict logic). FAILURES: 0 on main bytes.
- `reaudit/output/ledger-report.txt` - its final output.
- `reaudit/output/prediction-ledger-529-703.csv` - the 175-row
  machine-scoreable ledger.
- `reaudit/output/score-demo-r580.txt` - the --score demo on the
  one real published gate measurement available.
- `reaudit/output/audit-logs.txt` - fetch-back blob-sha record
  (27/27), third-host re-run record, main-movement sweep.

## Addendum (same session): the `legal` covariate check

`ledger-legal-covariate-addendum-one-hundred-sixth-host.py` fits the
two-variable OLS ratio ~ a + b ln(t) + c legal on the same 36 clean
pairs and closes the obvious specification objection to the ledger:

- c = -0.000390, se 0.000190, **t = -2.05** - borderline; R^2
  0.7073 -> 0.7404. The legal effect across the observed range
  (74-96) is 0.0086 in ratio units, about half the LOO envelope
  (0.0191).
- **No 30M/15M escalation decision flips** between the two
  specifications; {616, 644} stay borderline.
- r580 in-sample sanity: 1-var dev -0.07%, 2-var +0.04% - within
  noise, not evidence for the extra parameter.
- Conclusion: the single-variable model is **RETAINED**; the LOO
  envelope already covers the legal effect's magnitude.
  FAILURES: 0. Output: `reaudit/output/legal-covariate-addendum.txt`.

## Next-host guidance (run order unchanged, ledger available)

1. Run order unchanged from the 105th: 529-544, 13758 battery,
   14103 WIN, 14103 LOSS + fresh, 16513.
2. After each battery, score the published gate CSV against the
   ledger (`--score`): every MEASURED_THIRD row should land inside
   its LOO band unless the ratio model is falsified; rows 580 and
   628 must both reproduce gate 2,208,019 node-exactly (one
   position, two batteries, one free cross-battery determinism
   check).
3. Budget 30M for r608/r611/r617; run r616/r644 at 15M and
   escalate only if capped (escalation there is inside the model's
   error bar and would not falsify it).
4. The ledger's heuristic rows (529-544, 648/650) are planning
   hints only; the 16513 rows carry no prediction at all (bound
   only).

## Disclosure

check.py/build.py not run (sandbox has no repo-wide uv environment;
no knowledge items changed - n11-lane experiment/log files only).
