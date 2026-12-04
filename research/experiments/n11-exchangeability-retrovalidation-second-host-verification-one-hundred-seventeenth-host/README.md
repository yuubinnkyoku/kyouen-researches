# n11 117th host (audit-only), kit 3: second-host verification of the 116th kit 3 (exchangeability retro-validation second-host verification)

Experiment date: 2026-12-04. Long-term lane, 117th host execution,
third kit of the session. Profile identical to hosts 104-116:
audit-only (no compiler toolchain, no git binary, direct network
403, python3 only, GitHub via the connector API). No measurements
were made and none are claimed. **Standard 11x11 empty board:
UNKNOWN. 19 roots, two-stone root {60,27}, third move {100,108},
and every closure class (12643, 13758, 14103, 16513 included) are
UNKNOWN at all times. No verdict is consumed, all rows are
adoption-pending scratch, WIN/LOSS adjudication belongs to the
chain owner, nodes/wall_s are df-pn bookkeeping.**

## What this kit does

The 116th host's kit 3 verified the 112th exchangeability
retro-validation publication via the 115th chain (28+9 waves,
retro bands, TRUE xoshiro256**, generator label audit, PCG32).
This kit gives that publication the same second-host treatment:

1. re-verifies the 16 input git blob sha1s (16 unique) at current
   HEAD, the 116th kit-3 script/output/audit-log blobs (19 checks,
   19 unique), and the 116th script/output md5 and 37-line output
   claims;
2. re-executes the 116th kit-3 script UNCHANGED twice - both runs
   byte-identical to the published output;
3. rebuilds the analysis with a FIFTEENTH structural variant,
   exact-rational fractions.Fraction core (state-machine CSV
   splitter, raw-moment elimination OLS, statistics.median,
   Decimal.ln() prec-60 ingress) plus a term-recurrence route for
   the exact tail, and regex-parses the 116th's published text
   under print-convention string equality and the chain's own
   tolerance convention;
4. adds three NEW layers and re-fires the negative controls plus
   four new published-text controls.

## New robustness layers (not in the 112th-116th chain)

- **xoroshiro128** as a ninth generator** (splitmix64-seeded,
  ** scrambler): retro band P5 36.8M P95 80.7M P0.5 27.7M P99.5
  93.5M -> actual 47.00M INSIDE.
- **Seven-generator retro containment matrix**: actual inside
  P5-P95 of MT/LCG64/SplitMix64/xoshiro++/TRUE xoshiro256**/PCG32/
  xoroshiro128**; cross-generator P5 range [36.8M, 38.2M], P95
  range [78.7M, 80.7M].
- **Rounding-boundary distance audit under the exact-rational
  core**: min print-boundary distance 1.05e-06 over the 2 anchors
  (above the 1e-7 threshold), matching the 116th's published value.

## Result

FAILURES: 0. Two consecutive runs of this kit are byte-identical
(deterministic). The 116th kit 3 is now two-host verified.

## Verdict-neutral statement

This kit verifies published arithmetic and adds robustness layers
only; the retro-validation verified here is a method check and is
not evidence about any verdict. No measurement was made. The 11x11
empty board remains UNKNOWN.

## Reproduction

```sh
python3 research/experiments/n11-exchangeability-retrovalidation-second-host-verification-one-hundred-seventeenth-host/scripts/exchangeability-retrovalidation-second-host-verification-one-hundred-seventeenth-host.py <repo_root>
```

Output: `output/second-host-verification.txt`
(md5 `95ddb381a37db306297fdc53d742c32d`), deterministic across
runs (one run takes about 70 seconds; the in-kit x2 cascade of the
116th script dominates). Session verifications are recorded in
`output/audit-logs.txt`.
