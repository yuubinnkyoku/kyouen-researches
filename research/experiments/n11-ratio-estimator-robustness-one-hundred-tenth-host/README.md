# n11 110th host (audit-only): 109th/108th kit verifications, k18 source closure, and estimator robustness of the ratio model

Date: 2026-12-04. Host: 110th long-term-lane execution, audit-only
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

1. **Second-host verification of the 109th kit.** The 109th script
   (blob `f3f2f22e`) re-run UNCHANGED against freshly fetched,
   git-blob-sha1-verified inputs reproduces the published
   `independent-recheck-report.txt` (md5 `a47e763b...`)
   **byte-for-byte**, twice in a row (determinism). The 109th kit had
   been single-host; it is now second-host-verified.
2. **Third-host verification of the 108th kit.** The 108th script
   (blob `291f9f62`) re-run UNCHANGED reproduces both the published
   `transfer-holdout-report.txt` (md5 `629f761c...`) and the
   regenerated `prediction-addendum-529-703.csv` (md5 `76f83610...`)
   byte-for-byte, twice in a row. The 108th kit is now
   third-host-verified (108th -> 109th -> 110th).
2b. **Fourth-host verification of the 106th ledger script**
   (same-session addendum). The ledger script (blob `f729998b`)
   re-run UNCHANGED reproduces the published
   `prediction-ledger-529-703.csv` (md5 `3e57e863...`) and
   `ledger-report.txt` byte-for-byte, twice in a row. The 106th
   ledger - the scoring instrument for the next measurement host -
   is now fourth-host-verified (106th -> 107th -> 108th -> 110th).
3. **k18 calibration source closure (new).** The 108th/109th scripts
   hardcode the "k18 calibration" pair `third[-1]=3206199,
   gate[-1]=2794769`; the 109th verified the r529 hardcoded watch value
   against its source but left the k18 pair implicit. Here both
   constants are verified against their primary sources and
   machine-checked in the kit script: third 3206199 = the 96th host's
   `calibration-k18.txt` pair (node-identical, clean; the 93rd host's
   copy agrees as an independent second source), gate 2794769 = the
   97th winrows kit's `calibration-k18-gate.txt` 4/4 node-exact passes
   (the four `k18cal.pp*.out` raws agree individually).
4. **Estimator robustness of the ratio model (new analysis).** On the
   same 36-clean-pair sample, a third structural OLS variant (normal
   equations) reproduces the 106th ledger's prediction columns on all
   101 MEASURED_THIRD rows exactly (606 cells, 0 mismatches), and:
   - **Theil-Sen** (median of 630 pairwise slopes): a=1.1195,
     b=-0.01634, inside the **pairs bootstrap** CI of the OLS fit
     (seed 110, 2000 trials; a in [1.0831, 1.1649], b in [-0.01938,
     -0.01390]). Estimator choice is not a hidden systematic.
   - **Leave-two-out envelope** 0.0197 (vs LOO 0.0191): sane.
   - **Decision stability**: robust-30M {608, 611, 617} STABLE under
     TS point, TS LOO-lower, and bootstrap q05; borderline {616, 644}
     RETAINED (point < 15M, TS LOO-upper > 15M). New observation: the
     bootstrap fit-parameter CI q95 for 616/644 is BELOW 15M (14.91M /
     14.86M) - the borderline flag is driven by the residual envelope
     (row-level noise), not by fit uncertainty, so a 15M-cap
     escalation there is a noise event that does not falsify the
     model.
   - **13758 battery**: no row reaches 15M under any band (TS max
     12.83M, TS LOO-upper 13.12M = the 106th's published value,
     bootstrap q95 12.89M).
   - **16513 battery pre-registration**: total 323M under both
     estimators; bootstrap fit-CI [322M, 324M] inside the
     pre-registered [264M, 414M]. The 414M falsification threshold is
     robust to estimator choice and to fit-parameter uncertainty; the
     dominant uncertainty remains the class-transfer systematic the
     band already covers.
   - **Legal-conditioned 12643 model** (the 529-544 scoring
     secondary): OLS reproduces the addendum's 16 lc points exactly;
     lc80 0.849 replicated; Theil-Sen (638 of 666 pairs usable,
     same-legal pairs skipped) shifts the lc point by at most 0.129 in
     log space = 15% of the lc80 band, so the scoring band absorbs
     the estimator systematic.
5. **Negative controls re-fired independently**: a tampered k18 gate
   pass, a tampered ledger r608 third, and a tampered pool median
   (battery total leaves the bootstrap CI) are each caught by this
   host's own verifiers. FAILURES: 0. Two consecutive runs of this
   host's script are byte-identical.

## Files

- `scripts/ratio-estimator-robustness-one-hundred-tenth-host.py` -
  the k18 source closure + estimator-robustness verifier (pure
  python3; reads the same primary CSVs as the 108th/109th kits plus
  the k18 calibration sources and the published ledger/addendum as
  verification targets)
- `output/ratio-estimator-robustness.txt` - its output (FAILURES: 0)
- `output/audit-logs.txt` - fetch-back record (git blob sha1 for
  every input, 27/27 match), the 109th/108th re-run records, the k18
  closure record, determinism records

## Next candidates (unchanged, measurement-host-bound)

1. rows 529-544 measurement (12643 completion; score against the
   twice-verified addendum bands - the lc scoring secondary is now
   also estimator-robust)
2. 13758 gate battery 50 rows (r580 = determinism checkpoint)
3. 14103 WIN candidates 11 rows (30M reserved for 608/611/617;
   616/644 run at 15M first, escalate only on cap - a cap there is a
   noise event per the residual-envelope analysis above)
4. 14103 LOSS + fresh 648/650
5. 16513 rows 651-703 (battery pre-registration [264M, 414M] is now
   third-host-verified and estimator-robust; a measured total above
   414M falsifies the transfer)

## Disclosure

check.py/build.py not run (sandbox has no repo-wide uv environment;
no knowledge items changed - n11-lane experiment/log files only).
research/knowledge/README.md is a 1.1MB generated index, too large for
the connector's inline fetch; the n11 status was verified against the
109th kit README, the fetched n11 experiment files, and the lane
knowledge base instead.
