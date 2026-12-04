# n11 117th host (audit-only), kit 4: second-host verification of the 116th kit 4 (per-row rule retro-validation second-host verification)

Experiment date: 2026-12-04. Long-term lane, 117th host execution,
fourth kit of the session. Profile identical to hosts 104-116:
audit-only (no compiler toolchain, no git binary, direct network
403, python3 only, GitHub via the connector API). No measurements
were made and none are claimed. **Standard 11x11 empty board:
UNKNOWN. 19 roots, two-stone root {60,27}, third move {100,108},
and every closure class (12643, 13758, 14103, 16513 included) are
UNKNOWN at all times. No verdict is consumed, all rows are
adoption-pending scratch, WIN/LOSS adjudication belongs to the
chain owner, nodes/wall_s are df-pn bookkeeping.**

## What this kit does

The 116th host's kit 4 verified the 115th per-row rule
retro-validation publication (decimal core, hat-matrix audit,
PRESS identity, three-estimator containment). This kit gives that
publication the same second-host treatment:

1. re-verifies the 16 input git blob sha1s (16 unique) at current
   HEAD, the 116th kit-4 script/output/audit-log blobs (19 checks,
   19 unique), and the 116th script/output md5 and 44-line output
   claims;
2. re-executes the 116th kit-4 script UNCHANGED twice - both runs
   byte-identical to the published output;
3. rebuilds both fits with a FIFTEENTH structural variant,
   exact-rational fractions.Fraction core (state-machine CSV
   splitter, raw-moment elimination OLS, statistics.median,
   Decimal.ln() prec-60 ingress), and regex-parses the 116th's
   published text under print-convention string equality (fit
   lines, hat-matrix line, three-estimator line, total-rule line);
4. adds three NEW layers and re-fires the negative controls plus
   four new published-text controls.

## New robustness layers (not in the 112th-116th chain)

- **Exact hat-matrix + PRESS identities**: over the rationals the
  23-term sum of h_ii equals 2 EXACTLY (dev 0, versus the decimal
  1.66e-57) and the PRESS identity holds EXACTLY for all 23
  history rows (max dev 0, versus the decimal 6.80e-60) - the
  1e-50 tolerances of the decimal core are closed exactly.
- **Exact ANOVA decomposition**: SST == SSR + SSE identically
  (dev 0), R^2 0.7126, plus a 36/36 in-sample containment identity
  under the full fit.
- **Three-estimator total-rule containment**: point totals under
  the history OLS (46.98M), Theil-Sen (46.99M) and Siegel RM
  (46.97M) refits all inside the OLS falsification band
  [44.88M, 49.08M]; per-row containment 9/9 under all three.

## Result

FAILURES: 0. Two consecutive runs of this kit are byte-identical
(deterministic). The 116th kit 4 is now two-host verified.

## Verdict-neutral statement

This kit verifies published arithmetic and adds robustness layers
only; the retro-validation verified here is a method check and is
not evidence about any verdict. No measurement was made. The 11x11
empty board remains UNKNOWN.

## Reproduction

```sh
python3 research/experiments/n11-perrow-rule-retrovalidation-second-host-verification-one-hundred-seventeenth-host/scripts/perrow-rule-retrovalidation-second-host-verification-one-hundred-seventeenth-host.py <repo_root>
```

Output: `output/second-host-verification.txt`
(md5 `3abc825cb12fa2642063570aee959422`), deterministic across
runs (one run takes about 5 seconds). Session verifications are
recorded in `output/audit-logs.txt`.
