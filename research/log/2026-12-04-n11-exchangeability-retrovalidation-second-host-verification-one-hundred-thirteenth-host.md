# 2026-12-04 n11 113th host kit 3: second-host verification of the 112th kit 4 (exchangeability retro-validation)

Long-term lane, 113th host execution, audit-only profile (no
compiler toolchain, no git binary, direct network 403, python3
only, GitHub via the connector API). No measurements. Standard
11x11 empty board: UNKNOWN; 19 roots, two-stone root {60,27},
third move {100,108}, and every closure class (12643, 13758,
14103, 16513 included) UNKNOWN at all times; no verdict consumed;
all rows adoption-pending scratch; WIN/LOSS adjudication belongs
to the chain owner; nodes/wall_s are df-pn bookkeeping.

## What was done

The 112th host's kit 4 validated the exchangeability-band method
retrospectively on the published 95th-to-97th wave structure of
class 12643. Second-host treatment:

- 8/8 input blob sha1s re-verified at current HEAD.
- The 112th kit-4 script re-executed UNCHANGED twice: byte-
  identical to the published output (md5
  af3eb63793262a5078f44ad7b99a4d09). Two-host-verified.
- Sixth structural variant (manual parsing, centered-sum OLS,
  variant quantile, exact-Fraction binomial tail) reproduces
  every published number, regex-checked against the published
  text: history stats, actual 47.00M, fresh sum 54,514,975, the
  nine quantile positions, all three RNG band lines with INSIDE
  verdicts, percentile-21 note, retro cap-count (p=0.1786,
  P(X>=4)=0.0600 exact-Fraction, actual 0, band [0,3]).
- New layers: (a) fourth RNG xorshift64 retro band P5 36.8M /
  P95 79.2M - actual 47.00M INSIDE under the fourth generator
  too; (b) MT 5000-trial sensitivity: P5/P95 shift 0.81M, tail
  0.24M, actual stays inside; (c) exact-Fraction P(X>=4) ~=
  0.059989 reproduces the published 0.0600.
- Negative controls A/B re-fired.

FAILURES: 0; deterministic (two runs byte-identical).

## Draft bug caught by the kit's own checks

The quantile-position comparison initially compared full-precision
fractions against 2-decimal printed values and fired spuriously;
fixed by comparing at the printed precision.

## Next candidates (unchanged, measurement host required)

1. 529-544 measurement. 2. 13758 gate battery. 3. 14103 WIN.
4. 14103 LOSS + fresh 648/650. 5. 16513 651-703.

Remaining audit targets for this session: the 112th host's kits
5-6 (per-row rule retro-validation, cross-class transfer
retro-validation).
