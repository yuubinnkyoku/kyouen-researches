# n11 108th host (audit-only): whole-class holdout validation of the class-transfer predictions + a falsifiable distribution prediction for the 16513 battery

Date: 2026-12-04. Host: 108th long-term-lane execution, audit-only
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

1. **Third-host re-run of the 106th ledger script (unchanged, blob
   `f729998b`).** Against freshly fetched, git-blob-sha1-verified
   bytes (14/14 inputs MATCH, including the two `bfaa04c5` kit
   inputs): the regenerated 175-row `prediction-ledger-529-703.csv`
   is **byte-identical** (md5 `3e57e863...`) and the stdout report is
   byte-identical to the published `ledger-report.txt` (diff empty,
   not even the output-path line differs on this host). The 106th's
   ledger is now **third-host-verified** (106 -> 107 -> 108).
2. **New: the 141-row measured third-cost dataset.** 37 x 12643
   (rows 492-528, the five 30M-rerun costs included as true costs),
   53 x 13758 (rows 545-597), 51 x 14103 (rows 598-649 EXCEPT 648 -
   the 96th's premeasure skips the fresh row). All 101 of the 106th
   ledger's MEASURED_THIRD third cells match the primary CSVs. The
   106th's two heuristic points replicate from its own script's
   definition: 4,915,606 = clean-32 upper median, 6,780,970 = the
   13-row legal>=95 median.
3. **New: legal predicts cost only inside 12643.** Per-class OLS
   R^2 of ln(third) ~ legal: 0.26 (12643) vs 0.02/0.02 (13758/14103).
   Consequence: per-row legal conditioning is honest for the
   12643-fresh rows (529-544) and NOT for 648/650 or 16513.
4. **New: whole-class holdout of the distribution transfer.** Each
   measured class is predicted from the pooled other two. Pooled
   [q10,q90] covers 56.8/90.6/78.4% of the held-out
   12643/13758/14103 (nominal 80); the class/pool median ratio spans
   **[0.816, 1.280]** - the honest size of the class-transfer
   systematic. A NON-CIRCULAR widened band (pooled q10-q90 scaled by
   the OTHER TWO holdouts' median-ratio range) covers
   89.2/90.6/82.4% - >=80% on every holdout, so the widening rule is
   validated before it is applied to 16513.
5. **New: the 106th's class-median procedure is calibrated.**
   Leave-one-out within class over all 141 rows: [q25,q75] covers
   46.8% (nominal 50), [q10,q90] covers 76.6% (nominal 80) - the
   procedure the 106th used for 529-544 is honest, not tight. The
   12643 legal-conditioned variant covers 81.1% at 80% nominal and
   is narrower, so it is USED for 529-544 (per-row secondary point).
6. **New: the 105th/106th high-legal point for 648/650 is within
   noise.** Deterministic bootstrap (LCG seed 12345, 2000
   permutations): high-legal(13) median 6.78M vs rest(38) 5.63M,
   p = 0.271. The validated 14103 class-history band (point 6.32M,
   q10-q90 [3.63M, 17.09M]) is published instead; the 106th's
   6.78M is retained as a within-noise alternative.
7. **New: ratio-model transfer holds on every available test
   point.** Fit on the 32 12643-only clean pairs, evaluate the four
   non-12643 clean pairs (k18/580/582/585): worst |residual| 0.0030
   vs the 12643-only LOO envelope 0.0191 - all INSIDE. The
   12643->13758/14103 transfer the ledger makes is directly
   evidenced, not assumed.
8. **New: a machine-scoreable addendum for the 71 weakest rows**
   (`prediction-addendum-529-703.csv`): 529-544 with the validated
   class-history band + per-row legal-conditioned secondary; 648/650
   with the validated class band; 651-703 with the
   transfer-widened band [2.13M, 19.17M] (pooled median 5.38M x
   the [0.82, 1.28] median-ratio range). Row 529 carries a watch
   flag: its single-pass (unpaired, not evidence) recovered third
   10,897,398 sits at p81 of the class history.
9. **New: battery-level falsifiable prediction for 16513 (rows
   651-703).** Expected battery gate total (4-pass) **323M nodes,
   transfer-widened band [264M, 414M]** (flat-rate ~3.63 h at the
   104th's 98,770 nodes/s - planning value only). Expected 15M-cap
   escalations 1.5 of 53 rows at the pooled rate (3.1 at the worst
   observed class rate, 14103-like). The 104th's uniform 15.41M
   per-row bound implies 817M; the transfer prediction is 2.5x
   lower, and **a measured battery total above 414M falsifies the
   transfer**.
10. **Negative controls** on every layer (tampered third value,
    tampered pooled median, tampered fit intercept) all fire.
    FAILURES: 0. Two consecutive runs of this host's script are
    byte-identical (determinism check).

## Files

- `reaudit/scripts/class-transfer-holdout-one-hundred-eighth-host.py` -
  the verifier (pure python3, reads a repo checkout: the 97th/96th
  output CSVs, the 99th frontier, the facts CSV, the 106th ledger)
- `reaudit/output/transfer-holdout-report.txt` - its output
  (FAILURES: 0)
- `reaudit/output/prediction-addendum-529-703.csv` - the 71-row
  scoreable addendum
- `reaudit/output/audit-logs.txt` - fetch-back record (git blob
  sha1 for every input), third-host re-run record, determinism
  record

## Next candidates (unchanged, measurement-host-bound)

1. rows 529-544 measurement (12643 completion; kit verified by the
   107th; this host adds the validated per-row bands to score
   against)
2. 13758 gate battery 50 rows (r580 = determinism checkpoint)
3. 14103 WIN candidates 11 rows (30M reserved for 608/611/617;
   616/644 run at 15M first, escalate only on cap)
4. 14103 LOSS + fresh 648/650
5. 16513 rows 651-703 (kit verified by the 107th; this host's
   battery prediction [264M, 414M] + escalation count is the
   falsifiable pre-registration for it)

## Disclosure

check.py/build.py not run (sandbox has no repo-wide uv environment;
no knowledge items changed - n11-lane experiment/log files only).
