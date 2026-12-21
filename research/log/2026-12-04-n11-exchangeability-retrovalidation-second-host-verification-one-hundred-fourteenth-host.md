# 2026-12-04 n11 114th host kit 3: second-host verification of the 113th kit 3 (exchangeability retro-validation)

Long-term lane, 114th host execution, audit-only profile (no
compiler toolchain, no git binary, direct network 403, python3
only, GitHub via the connector API). No measurements. Standard
11x11 empty board: UNKNOWN; 19 roots, two-stone root {60,27},
third move {100,108}, and every closure class (12643, 13758,
14103, 16513 included) UNKNOWN at all times; no verdict consumed;
all rows adoption-pending scratch; WIN/LOSS adjudication belongs
to the chain owner; nodes/wall_s are df-pn bookkeeping.

## What was done

The 113th host's kit 3 verified the 112th kit-4 retro-validation
of the exchangeability method (history = 95th-wave rows 492-519,
fresh = 97th-wave rows 520-528; actual 9-row model-expected total
47.00M inside the retro-prediction band under MT/LCG64/SplitMix64,
percentile 21, retro cap-count [0, 3] holds with actual 0) and
added the xorshift64 / MT-5000 / exact-Fraction layers. This kit
gives that publication the same second-host treatment:

- 13/13 blob sha1s re-verified at current HEAD (8 shared inputs +
  the 113th kit-3 script/output/audit-log + the 112th kit-4
  script/output); the 113th script md5 ffbe1e1e..., the 113th
  output md5 7a587b06..., and the 112th output md5 af3eb637... all
  machine-checked against the published texts.
- The 113th kit-3 script re-executed UNCHANGED twice: both runs
  byte-identical to the published output. Two-host-verified; the
  112th kit-4 retro-validation is thereby re-confirmed on a third
  host.
- Eighth structural variant (regex-tokenized parsing,
  Kahan-compensated covariance-form OLS, exact-Fraction
  interpolated quantile, 60-digit Decimal binomial tail):
  reproduces, via regex on both published texts with no
  hardcoding, the 112th layer (model line, history stats, actual
  total 47.00M, fresh sum, 9 quantile positions, all three RNG
  band lines with INSIDE verdicts, percentile-21 note, retro
  cap-count p=0.1786 / P(X>=4)=0.0600 / actual 0) and the 113th
  layer (sixth-variant [2] line, xorshift64 band, MT 5000-trial
  line, exact-Fraction tail, with the Decimal cross-check agreeing
  to 1e-12).
- New robustness layers: (a) fifth RNG xoshiro256** (splitmix64
  seed): P5 36.8M / P95 79.5M / P0.5 28.9M / P99.5 91.6M -> actual
  47.00M INSIDE, so the retro verdict now holds under five
  independent generator families; (b) history leave-one-out retro
  sensitivity: 28 refits, refit P5 range [35.3M, 39.6M], P95 range
  [74.7M, 82.0M], actual inside every refit core band (28/28);
  (c) percentile-rank stability across trial counts
  1000/2000/5000/10000: 21.6 / 20.9 / 20.8 / 21.5 (spread 0.8);
  (d) Decimal cross-check of the exact tail to 1e-12.
- Negative controls A/B re-fired under the variant; new
  published-text controls C (112th "47.00M" -> "48.00M") and D
  (113th xorshift "P5 36.8M" -> "46.8M") both detected by the kit's
  own regex reverifier; both tamper applications carry no-op
  replace guards.

FAILURES: 0; the kit is deterministic (two runs byte-identical,
md5 ec673d89fa005876a36798da4f4747eb, 36 lines).

## Next candidates (measurement-host waiting, run order unchanged)

1. 529-544 measurement (12643 completion; scoring instruments all
   two-host verified)
2. 13758 gate battery 50 rows (r580 determinism checkpoint)
3. 14103 WIN 11 rows (30M pre-reserved for 608/611/617; 616/644
   cap-conditional)
4. 14103 LOSS + fresh 648/650
5. 16513 rows 651-703

Standard 11x11 empty board: UNKNOWN. No verdict consumed; all
rows adoption-pending scratch; WIN/LOSS adjudication belongs to
the chain owner; nodes/wall_s are df-pn bookkeeping.
