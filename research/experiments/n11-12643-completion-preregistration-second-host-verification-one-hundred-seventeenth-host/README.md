# n11 117th host (audit-only), kit 2: second-host verification of the 116th kit 2 (12643-completion pre-registration second-host verification)

Experiment date: 2026-12-04. Long-term lane, 117th host execution,
second kit of the session. Profile identical to hosts 104-116:
audit-only (no compiler toolchain, no git binary, direct network
403, python3 only, GitHub via the connector API). No measurements
were made and none are claimed. **Standard 11x11 empty board:
UNKNOWN. 19 roots, two-stone root {60,27}, third move {100,108},
and every closure class (12643, 13758, 14103, 16513 included) are
UNKNOWN at all times. No verdict is consumed, all rows are
adoption-pending scratch, WIN/LOSS adjudication belongs to the
chain owner, nodes/wall_s are df-pn bookkeeping.**

## What this kit does

The 116th host's kit 2 verified the 112th 12643-completion
pre-registration publication via the 115th chain (model line,
exact binomial tails, xoshiro256++ band, PCG32 eighth generator).
This kit gives that publication the same second-host treatment:

1. re-verifies the 19 input git blob sha1s (19 unique) at current
   HEAD, the 116th kit-2 script/output/audit-log blobs (22 checks,
   22 unique), and the 116th script/output md5 and 39-line output
   claims;
2. re-executes the 116th kit-2 script UNCHANGED twice - both runs
   byte-identical to the published output (each run internally
   re-fires the 115th, 114th, 113th and 112th chains once more);
3. rebuilds the analysis with a FIFTEENTH structural variant,
   exact-rational fractions.Fraction core (state-machine CSV
   splitter, raw-moment elimination OLS, statistics.median,
   Decimal.ln() prec-60 ingress) plus a TERM-RECURRENCE route for
   the exact binomial tails, and regex-parses the 116th's published
   text under print-convention string equality and the chain's own
   tolerance convention;
4. adds three NEW layers and re-fires the negative controls plus
   three new published-text controls.

## New robustness layers (not in the 112th-116th chain)

- **SplitMix64 as a ninth generator** (10000-trial band vs the MT
  10000-trial band): P5 76.5M P50 100.1M P95 126.6M P0.5 65.1M
  P99.5 142.5M vs MT 76.9/100.2/126.7/66.5/141.6 - core dev
  0.377M, tail dev 1.333M, inside the pre-registered band.
- **Four-route exact identity**: P(X>=5/6/7) of Binomial(15, 5/37)
  agree exactly across the term-recurrence, Pascal-recurrence,
  math.comb and complement routes.
- **Rounding-boundary distance audit under the exact-rational
  core**: min print-boundary distance 1.05e-06 over the 3 anchors
  (above the 1e-7 threshold), matching the 116th's published value.

## Result

FAILURES: 0. Two consecutive runs of this kit are byte-identical
(deterministic). The 116th kit 2 is now two-host verified.

## Verdict-neutral statement

This kit verifies published arithmetic and adds robustness layers
only; the pre-registration verified here is a falsifiable planning
prediction and is not evidence about any verdict. No measurement
was made. The 11x11 empty board remains UNKNOWN.

## Reproduction

```sh
python3 research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-seventeenth-host/scripts/prereg-12643-completion-second-host-verification-one-hundred-seventeenth-host.py <repo_root>
```

Output: `output/second-host-verification.txt`
(md5 `86489b1a4281ed0a16b99fc3e9a4dafd`), deterministic across
runs (one run takes about 13 seconds). Session verifications are
recorded in `output/audit-logs.txt`.
