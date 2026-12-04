# n11 116th host (audit-only), kit 4: second-host verification of the 115th kit 4 (per-row rule retro-validation second-host verification)

Experiment date: 2026-12-04. Long-term lane, 116th host execution,
fourth kit of the session. Profile identical to hosts 104-115:
audit-only (no compiler toolchain, no git binary, direct network
403, python3 only, GitHub via the connector API). No measurements
were made and none are claimed. **Standard 11x11 empty board:
UNKNOWN. 19 roots, two-stone root {60,27}, third move {100,108},
and every closure class (12643, 13758, 14103, 16513 included) are
UNKNOWN at all times. No verdict is consumed, all rows are
adoption-pending scratch, WIN/LOSS adjudication belongs to the
chain owner, nodes/wall_s are df-pn bookkeeping.**

## What this kit does

The 115th host's kit 4 gave the per-row rule retro-validation
publication (full fit + history refit, total-rule line, exact
hat-matrix identity, boundary-distance audit) its second-host
treatment. This kit gives the 115th publication the same
treatment:

1. re-verifies the 16 input git blob sha1s at current HEAD and the
   115th kit-4 script/output/audit-log md5 and line-count claims;
2. re-executes the 115th kit-4 script UNCHANGED twice - both runs
   byte-identical to the published output;
3. rebuilds both fits with a FOURTEENTH structural variant:
   decimal.Decimal at prec 60 (regex CSV splitting,
   centered-moment OLS, bisect-insort medians, Decimal.ln()
   ingress), then regex-parses the 115th's published fit lines,
   total-rule line, hat-matrix line and boundary-distance line
   under print-convention string equality and the chain tolerance
   convention;
4. re-fires the domain anchors: total-rule line (actual 47031503,
   point_h 46.98M, envelope [45.93M, 48.03M], falsification
   [44.88M, 49.08M]), per-row 9/9 INSIDE, total INSIDE;
5. adds three NEW layers and re-fires the negative controls plus
   three new published-text controls.

## New robustness layers (not in the 112th-115th chain)

- **Decimal hat-matrix audit**: the 23-term Decimal sum of h_ii
  equals 2 within 1e-50 (dev 1.66e-57), every h_ii in (0, 1)
  (max 0.1973, min 0.0435, string-equal to the 115th's published
  values).
- **PRESS identity**: for every one of the 23 history rows the
  leave-one-out refit residual equals resid_i / (1 - h_ii) under
  the decimal core (max dev 6.80e-60) - the PRESS route is
  numerically exact for this design, not just algebraically.
- **Three-estimator per-row containment**: the per-row rule holds
  9/9 under the history OLS (1.1385 -0.01759), Theil-Sen
  (1.1272 -0.01686) and Siegel repeated-median (1.1357 -0.01742)
  refits alike.

## Result

FAILURES: 0. Two consecutive runs of this kit are byte-identical
(deterministic). The 115th kit 4 is now two-host verified.

## Verdict-neutral statement

This kit verifies published arithmetic and adds robustness
layers only; the retro-validation verified here is a retrospective
validation of the RULES, not evidence about any verdict. 9 rows is
a small sample; this shows out-of-sample credibility on the one
published wave-to-wave test, not immunity to misfire. No
measurement was made. The 11x11 empty board remains UNKNOWN.

## Reproduction

```sh
python3 research/experiments/n11-perrow-rule-retrovalidation-second-host-verification-one-hundred-sixteenth-host/scripts/perrow-rule-retrovalidation-second-host-verification-one-hundred-sixteenth-host.py <repo_root>
```

Output: `output/second-host-verification.txt`
(md5 `29da21395302b41159ed12e28d39b23d`), deterministic across
runs. Session verifications are recorded in `output/audit-logs.txt`.
