# 2026-12-04 n11 116th host kit 3: exchangeability retro-validation second-host verification (audit-only)

116th long-term-lane execution, third kit. Audit-only (no compiler
toolchain, no git binary, direct network 403, python3 only, GitHub
via the connector API). No measurements.

## What was done

Second-host verification of the 115th kit 3 (dir:
`research/experiments/n11-exchangeability-retrovalidation-second-host-verification-one-hundred-sixteenth-host/`):

- 16/16 input git blob sha1s exact at current HEAD (16 unique),
  115th script/output md5 self-claims and the 37-line claim
  machine-checked.
- Unchanged re-execution of the 115th kit-3 script x2: both runs
  exit 0, byte-identical to the published output
  (md5 ce4b6e949a00d079e0a7ceec5025713e).
- FOURTEENTH structural variant (decimal core prec 60 + Pascal-
  recurrence exact tail) reproduces the 115th's published [2] line
  under print-convention string equality (model OLS 1.1229
  -0.01657, waves 28+9, actual 9-row total 47.00M, fresh sum
  54514975, history min 1870383 / median 5760788.0 / max 17033104
  / caps 5/28), the TRUE xoshiro256** band line (P5 37.6M P95
  79.5M P0.5 29.5M P99.5 95.5M -> actual 47.00M INSIDE, all
  endpoints within 0.055M) and the boundary-distance line (min
  1.05e-06 within 5e-9); the 115th's generator label audit
  re-verified from its own published script bytes (verbatim class
  = ++ scrambler, TRUE class = ** scrambler). Domain anchors:
  waves 28+9, recovered premeasure 9/9, the 112th's three RNG
  bands with INSIDE verdicts, percentile note, exact tail
  P(X>=4) = 22663900625/377801998336 via the Pascal route, cap-
  count 0.
- NEW layers: PCG32 eighth generator retro band (P5 37.5M P95
  79.4M P0.5 29.2M P99.5 93.0M -> actual 47.00M INSIDE),
  six-generator retro containment matrix (actual inside P5-P95 of
  MT/LCG64/SplitMix64/xoshiro++/TRUE xoshiro256**/PCG32;
  cross-generator P5 range [36.8M, 38.2M], P95 range [78.7M,
  80.4M]), boundary-distance audit under the decimal core (min
  1.05e-06 over 2 anchors, threshold 1e-7).
- Negative controls A/B re-fired; new published-text controls C
  (TRUE-xoshiro band P5 37.6M -> 47.6M), D (actual 47.00M ->
  48.00M) and E (boundary min 1.05e-06 -> 1.15e-06) all detected
  by this kit's own reverifier; the reverifier accepts the
  untampered 115th text.

FAILURES: 0; two consecutive runs byte-identical (determinism).
Script md5 1f9386339b410ef12b877f23dc336ecc, output md5
5131485d4fd790441ba8ac3638639a6e (37 lines).

**Standard 11x11 empty board: UNKNOWN.** 19 roots, two-stone root
{60,27}, third move {100,108}, and every closure class (12643,
13758, 14103, 16513 included) are UNKNOWN at all times. No verdict
is consumed; all rows are adoption-pending scratch; WIN/LOSS
adjudication belongs to the chain owner; nodes/wall_s are df-pn
bookkeeping. The retro-validation verified here is a retrospective
validation of the METHOD only; no measurement was made.
