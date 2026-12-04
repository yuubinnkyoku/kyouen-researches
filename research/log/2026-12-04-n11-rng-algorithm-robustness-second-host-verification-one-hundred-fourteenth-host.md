# 2026-12-04 n11 114th host kit 6: second-host verification of the 113th kit 6 (RNG-algorithm robustness second-host verification)

Long-term lane, 114th host execution, audit-only profile (no
compiler toolchain, no git binary, direct network 403, python3
only, GitHub via the connector API). No measurements. Standard
11x11 empty board: UNKNOWN; 19 roots, two-stone root {60,27},
third move {100,108}, and every closure class (12643, 13758,
14103, 16513 included) UNKNOWN at all times; no verdict consumed;
all rows adoption-pending scratch; WIN/LOSS adjudication belongs
to the chain owner; nodes/wall_s are df-pn bookkeeping.

## What was done

The 113th host's kit 6 verified the 112th kit-1 RNG-algorithm
robustness publication (LCG64/SplitMix64 non-MT generators,
LCG@5000 trial-count stability) and added the xorshift64 third
generator, SplitMix64@5000, and seed-110 half-split layers. This
kit gives that publication the same second-host treatment:

- 37 blob sha1s re-verified at current HEAD (29 fetch-back entries,
  26 unique blobs as published, plus 8 kit-chain blobs: the 113th
  kit-6 script/output/audit-log, the 112th kit-1 script/output,
  the 111th script/output/audit-log); the 113th kit-6 script md5
  06f04229..., output md5 a2c023c7..., the 111th chain
  3bfc519a.../8aadadbd..., and the 112th output md5 ea02dc33...
  all machine-checked against the published texts. 19 files were
  fetched fresh from main for this verification.
- The 113th kit-6 script re-executed UNCHANGED twice: both runs
  byte-identical to the published output. Two-host-verified; the
  112th kit-1 script thereby re-executed 4 more times on this host,
  all byte-identical - the 112th kit 1 is re-confirmed on a third
  host.
- Eleventh structural variant (bytes-level comma splitting,
  Givens-rotation OLS, per-fold refit LOO/leave-two-out envelopes,
  statistics.quantiles inclusive-method quantiles, two-heap
  streaming medians, plain-sum pool totals): reproduces, via
  regex on the 113th's published text under the chain's own
  tolerance convention, every published number: k18 closure,
  36-pair OLS 1.1229/-0.01657, LOO env 0.0191, the 606-cell ledger
  anchor and third-column cross-check, Theil-Sen 1.1195/-0.01634,
  leave-two-out env 0.0197, seed-110 bootstrap CIs
  [1.0831, 1.1649] x [-0.01938, -0.01390], all five seed/method
  sweep lines, the LCG64/SplitMix64/LCG@5000 lines, the 113th's
  own xorshift64/SplitMix64@5000/seed-110-half-split layer lines,
  decision stability (r608/611/617 STABLE, r616/644 borderline
  RETAINED, battery 12.83M/13.12M/12.89M, 16513 total 323.1M with
  fit-CI [321.9M, 324.1M] inside [264M, 414M]), pool-LOO worst
  move 6.68M (2.068%) range [316.4M, 324.7M], fit-LOO
  [322.8M, 323.4M], and the legal-conditioned model
  (10.1246/0.06146, lc80 0.849/0.842, TS 10.3868/0.05734, std
  median 10.4341, max shift 0.129/0.082, 16-row addendum anchor
  exact).
- New robustness layers: (a) xoroshiro128** as a fourth non-MT
  generator (2000 trials, battery q95 12.889M, all conclusions
  hold); (b) xorshift64 at 5000 trials (battery q95 12.892M,
  completing trial-count stability across all three non-MT
  generators of the 113th kit); (c) seed-110 odd/even interleave
  split (odd/even 1000 trials each keep every decision conclusion,
  battery q95 12.893M/12.887M); (d) nine-stream cross-generator
  battery-q95 dispersion: MT 110/111/202/303c/111c, LCG64,
  SplitMix64, xorshift64, xoroshiro128** span [12.888M, 12.893M]
  (spread 0.0047M), every stream >= 2.107M below the 15M cap -
  generator choice moves the battery statistic 447x less than the
  decision margin.
- Negative controls A/B/C/D re-fired under the variant; E
  (tampered pool-LOO bound) and F (tampered seed-202 sweep q05)
  re-fired against the 113th's published text; NEW control G
  (tampered xorshift64 layer q05 in the 113th's published text)
  caught by the layer reverifier. E/F/G all carry no-op replace
  guards.

FAILURES: 0; the kit is deterministic (two runs byte-identical,
md5 509e95902f5a476f60cf222a6bdea3ec, 57 lines).

## Next candidates (measurement-host waiting, run order unchanged)

1. 529-544 measurement (12643 completion; scoring instruments all
   two-host verified)
2. 13758 gate battery 50 rows (r580 determinism checkpoint)
3. 14103 WIN 11 rows (30M pre-reserved for 608/611/617; 616/644
   cap-conditional)
4. 14103 LOSS + fresh 648/650
5. 16513 rows 651-703

Standard 11x11 empty board: UNKNOWN. No verdict consumed; all rows
adoption-pending scratch; WIN/LOSS adjudication belongs to the
chain owner; nodes/wall_s are df-pn bookkeeping.
