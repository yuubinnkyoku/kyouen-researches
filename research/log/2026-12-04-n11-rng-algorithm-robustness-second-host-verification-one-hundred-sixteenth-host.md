# 2026-12-04 n11 116th host kit 6: RNG-algorithm robustness second-host verification (audit-only)

116th long-term-lane execution, sixth kit. Audit-only (no compiler
toolchain, no git binary, direct network 403, python3 only, GitHub
via the connector API). No measurements.

## What was done

Second-host verification of the 115th kit 6 (dir:
`research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-sixteenth-host/`):

- 40/40 input git blob sha1s exact at current HEAD (37 unique),
  115th script/output md5 self-claims and the 62-line claim
  machine-checked; the 115th's own [0] chain claims re-verified.
- Unchanged re-execution of the 115th kit-6 script x2: both runs
  exit 0, byte-identical to the published output (md5
  85f52e9830a392806cbb39b3e49e65f5); the recursive cascade
  re-executed the 114th kit-6 script 4 more times, the 113th 8
  more, the 112th kit-1 16 more, all byte-identical.
- FOURTEENTH structural variant (regex CSV, decimal prec-60
  deterministic core, fsum-centered float stream OLS, bisect
  medians, Decimal-weight quantiles) reproduces the 115th's
  published seed/method sweep (5/5), RNG-algorithm lines (LCG64,
  SplitMix64, LCG64@5000), re-derived 114th layers (xorshift64,
  SplitMix64@5000, seed-110 first/last 1000), [11](a)-(c) layers
  (xoroshiro128**, xorshift64@5000, odd/even-index) and the
  xoshiro256++ layer, all reproduced OK. Decision stability
  (r608/r611/r617 robust 30M STABLE, r616/r644 borderline
  RETAINED, 13758 battery max 12.83M, 16513 total 323.1M within
  [321.9M, 324.1M] vs pre-registered [264M, 414M]), pool-LOO
  (worst single-row move 6.68M = 2.068%) and the legal-conditioned
  model re-derived.
- NEW layers: PCG32 as a sixth non-MT generator (TS-in-CI True,
  battery q95 12.887M, total CI [321.9M, 324.1M]); decimal-core
  envelopes (LOO 0.0191147529, leave-two-out 0.0197344434, 36 +
  630 Decimal refits, string-equal to the 115th's exact-rational
  prints); eleven-stream cross-generator dispersion (range
  [12.887M, 12.893M], spread 0.0055M, every stream >= 2.107M below
  the 15M cap, 380x under the decision margin; the ten-stream
  display ratio is route-unstable at integer precision, so it is
  checked as a robust inequality >= 400x with the range/spread/
  margin at the chain's 0.005M tolerance, disclosed in the check
  label); boundary-distance audit (4.82e-07 over 17 anchors,
  3.95e-04 over 606 ledger cells, both > 1e-7, string-equal).
- Negative controls A-I re-fired; new published-text controls J
  (tampered [11](b) exact envelope) and K (tampered xoshiro256++
  battery q95) both detected by this kit's own reverifier; the
  reverifier accepts the untampered 115th text.

FAILURES: 0; two consecutive runs byte-identical (determinism,
~39 s per run on this host). Script md5
81cf88b8201d11100027f4565a5eb5be, output md5
8dde541de7ce1dd7b5fa4cd0070bca41 (65 lines).

**Standard 11x11 empty board: UNKNOWN.** 19 roots, two-stone root
{60,27}, third move {100,108}, and every closure class (12643,
13758, 14103, 16513 included) are UNKNOWN at all times. No verdict
is consumed; all rows are adoption-pending scratch; WIN/LOSS
adjudication belongs to the chain owner; nodes/wall_s are df-pn
bookkeeping. The robustness results qualify the published
planning predictions only; no measurement was made.
