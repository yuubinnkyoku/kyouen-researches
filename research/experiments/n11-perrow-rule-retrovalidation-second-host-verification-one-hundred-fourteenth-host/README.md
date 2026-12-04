# n11 114th host (audit-only), kit 4: second-host verification of the 113th kit 4 (per-row rule retro-validation)

Experiment date: 2026-12-04. Long-term lane, 114th host execution,
fourth kit of the session. Profile identical to hosts 104-113:
audit-only (no compiler toolchain, no git binary, direct network
403, python3 only, GitHub via the connector API). No measurements
were made and none are claimed. **Standard 11x11 empty board:
UNKNOWN. 19 roots, two-stone root {60,27}, third move {100,108},
and every closure class (12643, 13758, 14103, 16513 included) are
UNKNOWN at all times. No verdict is consumed, all rows are
adoption-pending scratch, WIN/LOSS adjudication belongs to the
chain owner, nodes/wall_s are df-pn bookkeeping.**

## What this kit does

The 113th host's kit 4 verified the 112th kit-5 retro-validation
of the per-row conditional scoring rule and the decisive-subset
total rule (history-only refit 1.1385/-0.01759 env_h 0.0192;
9/9 rows INSIDE with worst |rel| 0.0116 = 61% of envelope_h;
total actual 47,031,503 inside both bands) and added the
full-fit-replay / Theil-Sen / envelope_h-jackknife layers. This
kit gives that publication the same second-host treatment:

1. re-verifies 13 git blob sha1s at current HEAD and the
   published md5s;
2. re-executes the 113th kit-4 script UNCHANGED twice - both runs
   byte-identical to the published output;
3. rebuilds the analysis with a NINTH structural variant
   (str.partition parsing; Cramer-rule OLS; PRESS/leverage-identity
   LOO envelope with no refit loop; ratio-form band test) and
   regex-parses BOTH published texts under exact print-convention
   string equality (no numeric tolerances);
4. adds three NEW robustness layers and re-fires the negative
   controls A/B/C plus two new published-text controls D/E.

## New robustness layers (not in the 112th/113th chain)

- **Critical-envelope-scale detection margin**: the per-row rule
  holds down to 0.61x envelope_h, the total rule down to 0.05x;
  at 0.5x envelope_h the per-row rule already catches 1/9 rows.
  The bands are not vacuous and the two rules have quantified,
  different margins.
- **Fresh-row leave-one-out of the decisive subset**: 9 eight-row
  subsets; total verdict INSIDE in 9/9, per-row verdicts unchanged
  in 9/9 - no single fresh row carries the total verdict.
- **Leverage diagnostics**: max history h_ii 0.1973 < 1 and
  trace(H) = 2 exactly, so the PRESS route is mathematically
  exact for this design.

## Result

FAILURES: 0. Two consecutive runs of this kit are byte-identical
(deterministic). The 113th kit 4 is now two-host verified, and the
112th kit-5 rule retro-validation is re-confirmed on a third host.

## Verdict-neutral statement

This kit verifies published arithmetic and adds robustness layers
only; it validates the RULES' out-of-sample credibility and is not
evidence about any verdict. No measurement was made. The 11x11
empty board remains UNKNOWN.

## Reproduction

```sh
python3 research/experiments/n11-perrow-rule-retrovalidation-second-host-verification-one-hundred-fourteenth-host/scripts/perrow-rule-retrovalidation-second-host-verification-one-hundred-fourteenth-host.py <repo_root>
```

Output: `output/second-host-verification.txt`
(md5 `8adbc3dff56863d12b8ea438e466d788`), deterministic across
runs. Session verifications are recorded in `output/audit-logs.txt`.
