# 2026-12-04 n11 115th host kit 3: exchangeability retrovalidation second-host verification (audit-only)

115th long-term-lane execution, third kit. Audit-only (no compiler
toolchain, no git binary, direct network 403, python3 only, GitHub
via the connector API). No measurements.

## What was done

Second-host verification of the 114th kit 3 (dir:
`research/experiments/n11-exchangeability-retrovalidation-second-host-verification-one-hundred-fifteenth-host/`):

- 16/16 input git blob sha1s exact at current HEAD (16 unique),
  114th script/output md5 self-claims and the 36-line claim
  machine-checked.
- Unchanged re-execution of the 114th kit-3 script x2: both runs
  exit 0, byte-identical to the published output
  (md5 ec673d89fa005876a36798da4f4747eb).
- TWELFTH structural variant (exact rational, Fraction core)
  reproduces the 114th's published model line, xoshiro band,
  history-LOO line, percentile-rank line and Decimal tail (P(X>=4)
  = 22663900625/377801998336); domain anchors: waves 28+9,
  recovered premeasure 9/9, actual 9-row total 47.00M, fresh sum
  54514975, history min/median/max 1870383/5760788.0/17033104,
  caps 5/28, three RNG bands INSIDE, cap-count 0.
- NEW layers: (a) GENERATOR LABEL AUDIT - the 114th kit-3 class
  named "xoshiro256**" implements the ++ scrambler
  rotl(s0+s3,23)+s0 (label misnomer); verbatim reproduction is
  exact so no published number or verdict is affected; the TRUE
  xoshiro256** (rotl(s1*5,7)*9) band P5 37.6M P95 79.5M P0.5
  29.5M P99.5 95.5M -> actual 47.00M INSIDE; (b)
  boundary-distance audit (min 1.05e-06 over 2 anchors).
- Negative controls A/B re-fired; new published-text controls C
  (actual 47.00M -> 48.00M) and D (xoshiro P5 36.8M -> 46.8M)
  both detected by this kit's own reverifiers.

FAILURES: 0; two consecutive runs byte-identical (determinism).
Script md5 3c0bd5140ab96f008c688db41bce410a, output md5
ce4b6e949a00d079e0a7ceec5025713e (37 lines).

**Standard 11x11 empty board: UNKNOWN.** 19 roots, two-stone root
{60,27}, third move {100,108}, and every closure class (12643,
13758, 14103, 16513 included) are UNKNOWN at all times. No verdict
is consumed; all rows are adoption-pending scratch; WIN/LOSS
adjudication belongs to the chain owner; nodes/wall_s are df-pn
bookkeeping. Retrospective validation of the METHOD only; no
measurement was made.
