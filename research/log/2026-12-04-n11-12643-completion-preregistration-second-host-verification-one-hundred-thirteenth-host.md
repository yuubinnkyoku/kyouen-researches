# 2026-12-04 n11 113th host kit 2: second-host verification of the 112th kit 3 (12643 completion pre-registration)

Long-term lane, 113th host execution, audit-only profile (no
compiler toolchain, no git binary, direct network 403, python3
only, GitHub via the connector API). No measurements. Standard
11x11 empty board: UNKNOWN; 19 roots, two-stone root {60,27},
third move {100,108}, and every closure class (12643, 13758,
14103, 16513 included) UNKNOWN at all times; no verdict consumed;
all rows adoption-pending scratch; WIN/LOSS adjudication belongs
to the chain owner; nodes/wall_s are df-pn bookkeeping.

## What was done

The 112th host's kit 3 pre-registered the scoring apparatus for
run-order candidate 1 (12643 completion, rows 529-544): the r529
determinism checkpoint (fresh pair A=B=10,897,398 exactly), the
heuristic provenance closure (4,915,606 == r522's measured third),
the exchangeability band [76.9M, 127.9M] with falsification
outside [67.5M, 143.3M], and the cap-count band [0,5]. This kit
gives it the second-host treatment:

- 11/11 input blob sha1s re-verified at current HEAD.
- The 112th kit-3 script re-executed UNCHANGED twice: byte-
  identical to the published output (md5
  9c5fb506bd4e35dfe73c1c30585201b5). Two-host-verified.
- Sixth structural variant (manual parsing, centered-sum OLS,
  statistics.median, variant quantile, exact-Fraction binomial
  tail) reproduces every published number, regex-checked against
  the published text with no hardcoding: model, history stats,
  r529 rank 30/37, provenance (pred 4,264,780 == fit(HEUR),
  rank 16/37), 16-row anchoring, all 3 bootstrap lines, band +
  falsification threshold, heuristic contrast 68.2M, cap-count
  (p=0.1351, E[X]=2.03, P(X>=6)=0.0102 exact-Fraction).
- New layers: (a) fourth RNG xorshift64 band P5 76.7M / P95
  126.5M / P0.5 65.5M / P99.5 140.5M, inside the published
  falsification threshold's neighbourhood; (b) MT 5000-trial
  sensitivity: P5/P95 shift 0.76M, tail 1.11M, 5000-trial band
  inside the published falsification interval - with the honest
  finding that the published 2000-trial P95 endpoint carries
  ~0.8M Monte-Carlo noise (absorbed by the interval's width by
  design); (c) exact-Fraction tail reproduces the published
  float 0.0102.
- Negative controls A/B/C/D re-fired.

FAILURES: 0; deterministic (two runs byte-identical).

## Draft bugs caught by the kit's own checks

(1) findall unpack arity; (2) a 0.005M tolerance against a
0.1M-precision printed value; (3) an initially too-tight
trial-count threshold (0.5M) that the measured P95 Monte-Carlo
movement (0.76M) breached - reframed honestly rather than
threshold-shopped, and the MC noise of the published P95
endpoint is recorded as a finding.

## Next candidates (unchanged, measurement host required)

1. 529-544 measurement (12643 completion; scoring apparatus now
   two-host verified).
2. 13758 gate battery 50 rows (total pre-registration
   two-host verified by this session's kit 1).
3. 14103 WIN 11 rows. 4. 14103 LOSS + fresh 648/650.
5. 16513 651-703.

Remaining audit targets for this session: the 112th host's kits
4-6 (exchangeability retro-validation, per-row rule
retro-validation, cross-class transfer retro-validation).
