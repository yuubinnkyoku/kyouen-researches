# n11 115th host (audit-only), kit 5: second-host verification of the 114th kit 5 (cross-class per-row retrovalidation second-host verification)

Experiment date: 2026-12-04. Long-term lane, 115th host execution,
fifth kit of the session. Profile identical to hosts 104-114:
audit-only (no compiler toolchain, no git binary, direct network
403, python3 only, GitHub via the connector API). No measurements
were made and none are claimed. **Standard 11x11 empty board:
UNKNOWN. 19 roots, two-stone root {60,27}, third move {100,108},
and every closure class (12643, 13758, 14103, 16513 included) are
UNKNOWN at all times. No verdict is consumed, all rows are
adoption-pending scratch, WIN/LOSS adjudication belongs to the
chain owner, nodes/wall_s are df-pn bookkeeping.**

## What this kit does

The 114th host's kit 5 verified the 113th cross-class per-row
transfer publication (fit lines, transfer-anchored r574 line,
critical envelope, weighted OLS, cross-class 4/4). This kit gives
that publication the same second-host treatment:

1. re-verifies the 16 input git blob sha1s at current HEAD and
   the 114th kit-5 script/output/audit-log md5 and line-count
   claims;
2. re-executes the 114th kit-5 script UNCHANGED twice - both
   runs byte-identical to the published output;
3. rebuilds the analysis with a TWELFTH structural variant,
   exact rational (Fraction) arithmetic end-to-end, and
   regex-parses the 114th's published text;
4. adds an exact 12-cell estimator-by-row verdict matrix and a
   boundary-distance audit, and re-fires the negative controls
   plus two new published-text controls.

## New robustness layers (not in the 112th/113th/114th chain)

- **Exact 12-cell estimator-by-row verdict matrix**
  (history/anchored/weighted x r574/580/582/585, exact rational
  interval containment): 12/12 INSIDE - the transfer verdicts do
  not depend on the estimator choice, including r574, the only
  pure out-of-pool target.
- **Boundary-distance audit**: min 1.05e-06 over the 11
  print-convention anchors (threshold 1e-7).

## Result

FAILURES: 0. Two consecutive runs of this kit are byte-identical
(deterministic). The 114th kit 5 is now two-host verified.

## Verdict-neutral statement

This kit verifies published arithmetic and adds robustness
layers only; the cross-class validation qualifies the RULES'
TRANSFER, not any verdict. Four rows is a small sample; r574 is
a single above-cap-third test point; the rules' misfire
probability on the battery is not bounded by this kit. No
measurement was made. The 11x11 empty board remains UNKNOWN.

## Reproduction

```sh
python3 research/experiments/n11-crossclass-perrow-retrovalidation-second-host-verification-one-hundred-fifteenth-host/scripts/crossclass-perrow-retrovalidation-second-host-verification-one-hundred-fifteenth-host.py <repo_root>
```

Output: `output/second-host-verification.txt`
(md5 `3d1ddee3f4108750a457f096edb5ee76`), deterministic across
runs. Session verifications are recorded in `output/audit-logs.txt`.
