# n11 114th host (audit-only), kit 2: second-host verification of the 113th kit 2

Experiment date: 2026-12-04. Long-term lane, 114th host execution,
second kit of the session. Profile identical to hosts 104-113:
audit-only (no compiler toolchain, no git binary, direct network
403, python3 only, GitHub via the connector API). No measurements
were made and none are claimed. **Standard 11x11 empty board:
UNKNOWN. 19 roots, two-stone root {60,27}, third move {100,108},
and every closure class (12643, 13758, 14103, 16513 included) are
UNKNOWN at all times. No verdict is consumed, all rows are
adoption-pending scratch, WIN/LOSS adjudication belongs to the
chain owner, nodes/wall_s are df-pn bookkeeping.**

## What this kit does

The 113th host's kit 2 verified the 112th kit-3 pre-registration
for the 12643 completion rows 529-544 (exchangeability band
[76.9M, 127.9M], falsification outside [67.5M, 143.3M], cap-count
band [0, 5], r529 determinism checkpoint 10897398) and added the
xorshift64 / MT-5000 / exact-Fraction layers. This kit gives that
publication the same second-host treatment:

1. re-verifies 16 git blob sha1s at current HEAD and the
   published md5s (113th script 94705dc9..., 113th output
   101a53a1..., 112th output 9c5fb506...);
2. re-executes the 113th kit-2 script UNCHANGED twice - both runs
   byte-identical to the published output;
3. rebuilds the analysis with a SEVENTH structural variant
   (csv.reader parsing; normal-equation OLS; divmod quantile;
   complement-route exact-Fraction tail) and regex-parses BOTH
   published texts, comparing every printed number;
4. adds three NEW robustness layers and re-fires the negative
   controls A/B/C/D plus two new published-text controls E/F.

## New robustness layers (not in the 112th/113th chain)

- **History leave-one-out sensitivity**: 37 refits of the
  exchangeability band (each dropping one history row); refit
  P5 range [73.7M, 79.4M], P95 range [121.4M, 129.0M]; every
  refit core band stays inside the published falsification
  interval [67.5M, 143.3M].
- **Half-split stability of the 5000-trial MT set**: first/last
  2500 trials give P5-P95 [77.2M, 127.9M] each (dev 0.71M).
- **Exact neighbour tails**: P(X>=5) ~= 0.041890 and P(X>=7) ~=
  0.001951 as exact rationals, bracketing the pre-registered
  [0, 5] cap-count band.

## Result

FAILURES: 0. Two consecutive runs of this kit are byte-identical
(deterministic). The 113th kit 2 is now two-host verified, and the
112th kit-3 pre-registration is re-confirmed on a third host.

## Verdict-neutral statement

This kit verifies published arithmetic and adds robustness layers
only; it is not evidence about any verdict and no measurement was
made. The 11x11 empty board remains UNKNOWN.

## Reproduction

```sh
python3 research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-fourteenth-host/scripts/prereg-12643-completion-second-host-verification-one-hundred-fourteenth-host.py <repo_root>
```

Output: `output/second-host-verification.txt`
(md5 `2366f0140241b6e13d11d10236067f3e`), deterministic across
runs. Session verifications are recorded in `output/audit-logs.txt`.
