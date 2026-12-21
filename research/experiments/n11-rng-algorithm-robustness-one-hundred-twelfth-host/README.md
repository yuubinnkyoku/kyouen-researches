# n11 112th host (audit-only): second-host verification of the 111th kit + RNG-algorithm robustness

Experiment date: 2026-12-04. Long-term lane, 112th host execution.
Profile identical to hosts 104-111: audit-only (no compiler
toolchain, no git binary, direct network 403, python3 only, GitHub
via the connector API). No measurements were made and none are
claimed. **Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone
root {60,27}, third move {100,108}, and every closure class (12643,
13758, 14103, 16513 included) are UNKNOWN at all times. No verdict is
consumed, all rows are adoption-pending scratch, WIN/LOSS
adjudication belongs to the chain owner, nodes/wall_s are df-pn
bookkeeping.**

## What this host did

1. **Second-host verification of the 111th kit.** The 111th script
   (md5 `3bfc519a...`, matching its own audit-log claim) re-run
   UNCHANGED against freshly fetched, git-blob-sha1-verified inputs
   reproduces the published `estimator-rng-robustness.txt` (md5
   `8aadadbd...`) **byte-for-byte**, twice in a row (determinism).
   The 111th kit had been single-host; it is now second-host-verified
   (111th -> 112th). Fetch-back: all 29 entries of the 111th's
   published fetch-back list reproduced at current HEAD with
   identical git blob sha1s; the 26-unique-blob claim is
   machine-verified (pp1 = pp3 = pp4, r580 = r628). Wording erratum
   recorded in the audit log: r628.input.csv lives under the 14103
   battery input dir; the 111th log's "(= r628.input.csv)" is a
   blob-sharing note, not a path.
2. **Independent structural reverification of every 111th number**
   (new). A structurally different reimplementation (csv-module
   parsing; `statistics.linear_regression`, the 5th structural OLS
   variant in the chain after the 106th centered-sum, 109th Pearson,
   110th normal equations and 111th covariance; hand-indexed sorted
   medians; an i/j/w quantile interpolator; `math.fsum` pool
   summation) re-derives and compares against the published output
   text itself (regex-parsed, not hardcoded): k18 closure facts,
   36-clean-pair OLS 1.1229/-0.01657, LOO envelope 0.0191, the
   606-cell ledger anchor, the ledger-third-column cross-check,
   Theil-Sen 1.1195/-0.01634, leave-two-out envelope 0.0197, the
   seed-110 bootstrap CI endpoints, all five RNG-sweep lines
   value-by-value, decision stability, the 13758 battery and 16513
   total, pool-LOO 6.68M (2.068%) with range [316.4M, 324.7M],
   fit-LOO [322.8M, 323.4M], and the legal-conditioned model
   (10.1246/0.06146, lc80 0.849, TS 10.3868/0.05734, shift 0.129).
   All reproduce.
3. **RNG-algorithm robustness (new).** The 110th/111th bootstraps
   lived entirely inside Python's Mersenne Twister. The same pairs
   bootstrap under two hand-rolled non-MT generators (a 64-bit LCG
   and SplitMix64, 2000 trials each) and under a 5000-trial LCG run:
   every decision-relevant conclusion is unchanged (TS inside the
   fit CI; 608/611/617 q05 > 15M; 616/644 q95 < 15M; battery q95 <
   15M; total CI inside [264M, 414M]). The published conclusions
   are not Mersenne-Twister artifacts and not trial-count artifacts.
4. **Negative controls.** A (tampered k18 gate pass), B (tampered
   ledger r608 third), C (tampered pool median), D (tampered
   addendum lc point) re-fire on this host's verifiers. New controls
   E and F: a tampered pool-LOO bound and a tampered RNG-sweep q05
   value inside a copy of the 111th's published output text are both
   caught by the regex reverifier, proving it reads the published
   bytes rather than agreeing with itself.

## Verdict-neutral statement

The robustness results qualify the published planning predictions
only; they are not evidence about any verdict. The 11x11 empty
board remains UNKNOWN.

## Reproduction

```sh
python3 research/experiments/n11-rng-algorithm-robustness-one-hundred-twelfth-host/scripts/rng-algorithm-robustness-one-hundred-twelfth-host.py <repo_root>
```

Inputs are the same blob-verified tree the 111th used (the script
re-checks all 29 fetch-back git blob sha1s before analyzing).
Output: `output/rng-algorithm-robustness.txt` (md5
`ea02dc338d39e577b0e733eab4a21aed`), deterministic across runs.
Session verifications are recorded in `output/audit-logs.txt`.
