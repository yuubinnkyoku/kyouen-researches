# n11 116th host (audit-only), kit 3: second-host verification of the 115th kit 3 (exchangeability retro-validation second-host verification)

Experiment date: 2026-12-04. Long-term lane, 116th host execution,
third kit of the session. Profile identical to hosts 104-115:
audit-only (no compiler toolchain, no git binary, direct network
403, python3 only, GitHub via the connector API). No measurements
were made and none are claimed. **Standard 11x11 empty board:
UNKNOWN. 19 roots, two-stone root {60,27}, third move {100,108},
and every closure class (12643, 13758, 14103, 16513 included) are
UNKNOWN at all times. No verdict is consumed, all rows are
adoption-pending scratch, WIN/LOSS adjudication belongs to the
chain owner, nodes/wall_s are df-pn bookkeeping.**

## What this kit does

The 115th host's kit 3 gave the exchangeability retro-validation
publication (retro bands of the 9-row wave total under six
generators, generator label audit, TRUE xoshiro256** band,
boundary-distance audit) its second-host treatment. This kit gives
the 115th publication the same treatment:

1. re-verifies the 16 input git blob sha1s at current HEAD and the
   115th kit-3 script/output/audit-log md5 and line-count claims;
2. re-executes the 115th kit-3 script UNCHANGED twice - both runs
   byte-identical to the published output;
3. rebuilds the retro-validation with a FOURTEENTH structural
   variant: decimal.Decimal at prec 60 (regex CSV splitting,
   centered-moment OLS, bisect-insort medians, Decimal.ln()
   ingress) and the Pascal-recurrence exact route for the
   binomial tail, then regex-parses the 115th's published [2]
   line, TRUE xoshiro256** band line and boundary-distance line
   under print-convention string equality and the chain tolerance
   convention, and re-verifies the 115th's generator label audit
   against its own published script bytes;
4. adds three NEW layers and re-fires the negative controls plus
   three new published-text controls.

## New robustness layers (not in the 112th-115th chain)

- **PCG32 as an eighth generator** retro band (2000 trials, mod
  28 pool): P5 37.5M P95 79.4M P0.5 29.2M P99.5 93.0M -> actual
  47.00M INSIDE.
- **Six-generator retro containment matrix**: the actual 9-row
  total sits inside the P5-P95 band of every generator (MT seed
  110, LCG64, SplitMix64, the verbatim ++-scrambler class, TRUE
  xoshiro256**, PCG32); cross-generator P5 range [36.8M, 38.2M],
  P95 range [78.7M, 80.4M].
- **Rounding-boundary distance audit under the decimal core**:
  min print-boundary distance 1.05e-06 over the 2 deterministic
  anchors (threshold 1e-7), matching the 115th's published value.

## Result

FAILURES: 0. Two consecutive runs of this kit are byte-identical
(deterministic). The 115th kit 3 is now two-host verified.

## Verdict-neutral statement

This kit verifies published arithmetic and adds robustness layers
only; the retro-validation verified here is a retrospective
validation of the METHOD (sampling adequacy of the wave history),
not evidence about any verdict. No measurement was made. The 11x11
empty board remains UNKNOWN.

## Reproduction

```sh
python3 research/experiments/n11-exchangeability-retrovalidation-second-host-verification-one-hundred-sixteenth-host/scripts/exchangeability-retrovalidation-second-host-verification-one-hundred-sixteenth-host.py <repo_root>
```

Output: `output/second-host-verification.txt`
(md5 `5131485d4fd790441ba8ac3638639a6e`), deterministic across
runs. Session verifications are recorded in `output/audit-logs.txt`.
