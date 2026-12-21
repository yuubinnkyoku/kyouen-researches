# n11 115th host (audit-only), kit 4: second-host verification of the 114th kit 4 (per-row rule retrovalidation second-host verification)

Experiment date: 2026-12-04. Long-term lane, 115th host execution,
fourth kit of the session. Profile identical to hosts 104-114:
audit-only (no compiler toolchain, no git binary, direct network
403, python3 only, GitHub via the connector API). No measurements
were made and none are claimed. **Standard 11x11 empty board:
UNKNOWN. 19 roots, two-stone root {60,27}, third move {100,108},
and every closure class (12643, 13758, 14103, 16513 included) are
UNKNOWN at all times. No verdict is consumed, all rows are
adoption-pending scratch, WIN/LOSS adjudication belongs to the
chain owner, nodes/wall_s are df-pn bookkeeping.**

## What this kit does

The 114th host's kit 4 verified the 113th per-row rule
retrovalidation publication (fit lines, Theil-Sen, jackknife,
leverage, critical envelope, fresh-row LOO, total rule). This kit
gives that publication the same second-host treatment:

1. re-verifies the 16 input git blob sha1s at current HEAD and
   the 114th kit-4 script/output/audit-log md5 and line-count
   claims;
2. re-executes the 114th kit-4 script UNCHANGED twice - both
   runs byte-identical to the published output;
3. rebuilds the analysis with a TWELFTH structural variant,
   exact rational (Fraction) arithmetic end-to-end, and
   regex-parses the 114th's published text;
4. adds an exact hat-matrix identity layer and a boundary-distance
   audit, and re-fires the negative controls plus two new
   published-text controls.

## New robustness layers (not in the 112th/113th/114th chain)

- **Exact-rational hat matrix**: trace(H) == 2 EXACTLY as a
  rational identity (not merely to 10 decimals), every leverage
  h_ii in (0, 1) (max 0.1973, min 0.0435) - the PRESS/leverage
  deletion route is mathematically exact for this design.
- **Boundary-distance audit**: min 1.05e-06 over the 6
  print-convention anchors (threshold 1e-7).

## Result

FAILURES: 0. Two consecutive runs of this kit are byte-identical
(deterministic). The 114th kit 4 is now two-host verified.

## Verdict-neutral statement

This kit verifies published arithmetic and adds robustness
layers only; the retro validation qualifies the RULES, not any
verdict. 9 rows is a small sample; this shows out-of-sample
credibility on the one published wave-to-wave test, not immunity
to misfire. No measurement was made. The 11x11 empty board
remains UNKNOWN.

## Reproduction

```sh
python3 research/experiments/n11-perrow-rule-retrovalidation-second-host-verification-one-hundred-fifteenth-host/scripts/perrow-rule-retrovalidation-second-host-verification-one-hundred-fifteenth-host.py <repo_root>
```

Output: `output/second-host-verification.txt`
(md5 `09a6fa1e918a16b7515dc16cfb551872`), deterministic across
runs. Session verifications are recorded in `output/audit-logs.txt`.
