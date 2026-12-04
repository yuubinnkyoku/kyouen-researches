# 2026-12-04 n11 112th host (audit-only): 111th kit second-host verified, all 111th numbers independently reproduced, RNG-algorithm robustness added

Host: 112th long-term-lane execution. Audit-only profile (no compiler
toolchain, no git binary, direct network 403, python3 only, GitHub via
the connector API). Session-start HEAD `cc205fd2`; the eight commits
since the 111th publication (`b0289efb`) are all geometry/ovoid,
mu(3,m) and local-search lane work (K1652/K1653/K1654/K1655, Q9.1 SAT
encoding), zero n11-lane movement - and the per-file blob verification
below is the stronger guarantee.

**Epistemic state (unchanged): standard 11x11 empty board UNKNOWN. 19
roots, two-stone root {60,27}, third move {100,108}, and every closure
class (12643, 13758, 14103, 16513 included) are UNKNOWN at all times.
No verdict consumed, all rows adoption-pending scratch, WIN/LOSS
adjudication belongs to the chain owner, nodes/wall_s are df-pn
bookkeeping.**

## What was done

1. **111th kit second-host verified**: script md5 `3bfc519a`
   (matching its own audit-log claim) re-run UNCHANGED twice; stdout
   byte-identical to the published `estimator-rng-robustness.txt`
   (md5 `8aadadbd` reproduced); deterministic; FAILURES: 0 both runs.
   Fetch-back: all 29 entries of the 111th's published fetch-back
   list reproduced at HEAD with identical git blob sha1s, and the
   26-unique-blob claim machine-verified (pp1 = pp3 = pp4,
   r580 = r628). Wording erratum (no impact): r628.input.csv lives
   under `n11-next-battery-input-kits-one-hundred-second-host/input/
   14103-battery-598-650/`, not next to r580.input.csv; the 111th
   log's "(= r628.input.csv)" is a blob-sharing note. Chain:
   111th -> 112th. Instrument stack after this session: ledger 5
   hosts, 108th kit 4, 109th kit 3, 110th kit 2, 111th kit 2.
2. **Independent structural reverification of every 111th number**,
   published as
   `research/experiments/n11-rng-algorithm-robustness-one-hundred-twelfth-host/`:
   a 5th structural OLS variant (`statistics.linear_regression`,
   after the 106th centered-sum, 109th Pearson, 110th normal
   equations, 111th covariance) plus csv-module parsing, hand-indexed
   sorted medians, an i/j/w quantile interpolator and `math.fsum`
   pool summation re-derive every number in the 111th's published
   output (targets regex-parsed from that file, not hardcoded): k18
   closure, OLS 1.1229/-0.01657, LOO envelope 0.0191, 606-cell
   ledger anchor, ledger-third-column cross-check, Theil-Sen
   1.1195/-0.01634, leave-two-out 0.0197, seed-110 bootstrap CI
   [1.0831, 1.1649] x [-0.01938, -0.01390], all five RNG-sweep lines
   value-by-value (seeds 110/111/202 per-trial, 303/111 choices,
   verdicts included), decision stability (608/611/617 robust-30M
   STABLE; 616/644 borderline RETAINED, boot-fit q95 < 15M), 13758
   battery max 12.83M / TS LOO-hi 13.12M / boot q95 12.89M, 16513
   total 323.1M with fit-CI [321.9M, 324.1M] inside [264M, 414M],
   pool-LOO worst move 6.68M (2.068%) with range [316.4M, 324.7M],
   fit-LOO [322.8M, 323.4M], and the legal-conditioned model
   (10.1246/0.06146, lc80 0.849 index convention with interpolated
   0.842, TS 10.3868/0.05734 even-style with standard median
   10.4341, max shift 0.129/0.082, conclusion holding under both
   conventions). All reproduce; FAILURES: 0.
3. **RNG-algorithm robustness (new layer)**: the 110th/111st
   bootstraps lived entirely inside Python's Mersenne Twister (the
   111th varied seeds and the resampling primitive only). The same
   pairs bootstrap under two hand-rolled non-MT generators (64-bit
   LCG, SplitMix64; 2000 trials each) and a 5000-trial LCG run for
   Monte-Carlo trial-count sensitivity: every decision-relevant
   conclusion unchanged (TS inside the fit CI; 608/611/617 q05 >
   15M; 616/644 q95 < 15M; battery q95 < 15M; total CI inside
   [264M, 414M]). The published conclusions are neither
   Mersenne-Twister artifacts nor trial-count artifacts.
4. **Negative controls**: A/B/C/D re-fire on this host's verifiers;
   new E (tampered pool-LOO bound 6.68M -> 6.69M inside a copy of
   the published output text) and F (tampered seed-202 sweep q05(617)
   15.64M -> 16.64M) are caught by the regex reverifier, proving it
   reads the published bytes rather than agreeing with itself.

## Honest observations

- The 111th's manual parser read
  `third-30m-reruns-deferred-rows.txt` with header=True and so
  skipped its first line (r504.t30.A). Every key in that file
  appears twice with node-identical pairs, so the 111th's dataset
  was unaffected; this host's csv parser reads all ten rows and the
  606-cell ledger anchor plus the 141-row dataset checks pass under
  both parsers, which is the machine proof that the datasets agree.
- The LCG index takes the high 31 bits mod 36 (tiny modulo bias,
  irrelevant for these threshold conclusions).
- First draft of this host's sweep regex used `\w+` for the method
  name and silently matched only the two `choices` lines; the
  line-count check ("5 lines, got 2") caught it before any
  conclusion was drawn. Count checks on regex-parsed published text
  are cheap and catch parser drift; keep them.

## Kit

- `research/experiments/n11-rng-algorithm-robustness-one-hundred-twelfth-host/`
  (README, script md5 `4ad42441`, output md5 `ea02dc33`,
  audit log). Deterministic across runs; all randomness seeded or
  hand-rolled deterministic.

## Next candidates (measurement host pending, run order unchanged)

1. 529-544 measurement (12643 complete; lc scoring secondary is
   estimator/convention/RNG-robust now including non-MT generators).
2. 13758 gate battery 50 rows (r580 is the determinism checkpoint).
3. 14103 WIN 11 rows (30M pre-reserved for 608/611/617; 616/644
   promoted at 15M only on cap, cap being residual-noise events).
4. 14103 LOSS + fresh 648/650.
5. 16513 651-703 (battery total [264M, 414M] verified under
   estimator, seed, convention, fit-LOO, pool-LOO and now
   RNG-algorithm layers; >414M falsifies the transcription).

**Standard 11x11 empty board: UNKNOWN. No verdict is consumed; all
rows are adoption-pending scratch; WIN/LOSS adjudication belongs to
the chain owner; nodes/wall_s are df-pn bookkeeping.**
