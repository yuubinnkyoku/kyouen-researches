# 2026-12-04 n11 111th host (audit-only): 110th kit second-host verified, all 110th numbers independently reproduced, RNG/pool-LOO robustness added

Host: 111th long-term-lane execution. Audit-only profile (no compiler
toolchain, no git binary, direct network 403, python3 only, GitHub via
the connector API). Session-start HEAD `79442d8b`; the eight commits
since the 110th publication (`52b64102`) are all geometry/ovoid-lane
work (K1649/K1650/K1651, Singer probes, local search), zero n11-lane
movement - and the per-file blob verification below is the stronger
guarantee.

**Epistemic state (unchanged): standard 11x11 empty board UNKNOWN. 19
roots, two-stone root {60,27}, third move {100,108}, and every closure
class (12643, 13758, 14103, 16513 included) are UNKNOWN at all times.
No verdict consumed, all rows adoption-pending scratch, WIN/LOSS
adjudication belongs to the chain owner, nodes/wall_s are df-pn
bookkeeping.**

## What was done

1. **110th kit second-host verified**: script blob `fc9c4ccb` (md5
   `70bd301e`) re-run UNCHANGED twice; stdout byte-identical to the
   published `ratio-estimator-robustness.txt` (md5 `bcf52502`
   reproduced); deterministic. Fetch-back: 29 files, 26 unique blob
   sha1s, every sha identical to the 110th's published list.
1b. **106th ledger script fifth-host verified** (same-session
   addendum): script blob `f729998b` re-run UNCHANGED twice;
   regenerated ledger CSV md5 `3e57e863` and stdout ledger-report
   both byte-identical; deterministic. Chain: 106th -> 107th ->
   108th -> 110th -> 111th. The ledger is the scoring instrument
   for the next measurement host.
1c. **109th kit third-host and 108th kit fourth-host verified**
   (same-session addendum 2): 109th script blob `f3f2f22e` re-run
   UNCHANGED twice, report md5 `a47e763b` byte-identical,
   deterministic (chain 109th -> 110th -> 111th); 108th script
   blob `291f9f62` re-run UNCHANGED twice, report and regenerated
   addendum md5 `76f83610` both byte-identical, deterministic
   (chain 108th -> 109th -> 110th -> 111th). The whole
   pre-measurement instrument stack is multi-host verified:
   ledger 5 hosts, 108th kit 4 hosts, 109th kit 3 hosts, 110th
   kit 2 hosts.
2. **Independent structural reverification of every 110th number**,
   published as
   `research/experiments/n11-estimator-rng-robustness-one-hundred-eleventh-host/`:
   a 4th structural OLS variant (centered covariance, after the 106th
   centered-sum, 109th Pearson, 110th normal equations) plus manual
   CSV parsing, `statistics.median`, a flat pre-generated draw
   stream, and a floor/ceil quantile interpolator re-derive every
   number in the 110th's published output (targets regex-parsed from
   that file, not hardcoded): k18 closure, OLS 1.1229/-0.01657, LOO
   envelope 0.0191, 606-cell ledger anchor, Theil-Sen
   1.1195/-0.01634, LTO 0.0197, seed-110 bootstrap CI endpoints and
   all per-row/battery/total quantiles, decision stability, and the
   lc model (10.1246/0.06146, lc80 0.849, TS 10.3868/0.05734, shift
   0.129). All reproduce. New cross-check: the ledger's own third
   column equals the primary dataset on all 101 MEASURED_THIRD rows.
3. **RNG robustness (new)**: the 110th bootstrap conclusions hold
   under seeds 110/111/202 (randrange) and 303/111 (random.choices)
   - TS inside the fit CI, 608/611/617 q05 > 15M, 616/644 q95 < 15M,
   battery q95 < 15M, total CI inside [264M, 414M]. Not seed
   artifacts.
4. **Pool-LOO / fit-LOO sensitivity (new)**: removing any single pool
   row moves the 16513 total by at most 6.68M (2.068%), range
   [316.4M, 324.7M] - ~6x the bootstrap fit-CI half-width, so pool
   composition dominates fit-parameter uncertainty, yet stays far
   inside the pre-registered band. Fit-LOO (36 refits): [322.8M,
   323.4M]. A single mis-transcribed expansion cannot silently move
   the prediction toward the 414M falsification threshold.
5. **Convention note (honest disclosure)**: the 110th's lc80 is the
   index convention `sorted(res)[int(0.8*n)]` (0.849; interpolated
   0.842) and its lc TS intercept averages the middle two of 37
   order statistics (10.3868; standard median 10.4341). Both
   reproduce exactly under their own conventions; the <=25%
   scoring conclusion holds under both (15% / 10%). No decision
   changes.
6. **Negative controls**: A/B/C re-fire on this host's verifiers;
   D (new: tampered addendum lc point) fires. FAILURES: 0; the
   script is deterministic across two runs.

## Lessons

- A "median" over an odd-length list has two defensible conventions
  (middle element vs. average of the middle pair); the 110th used
  the latter for the 37-intercept lc model. Reproduction requires
  reading the convention from the code, and the honest way to report
  it is to verify the published number under its own convention and
  then show the conclusion survives the other one.
- The 16513 total's dominant *computable* uncertainty is pool
  composition (single-row LOO 2.1%), not fit parameters (0.3%): when
  pre-registering falsification thresholds, the pool-transcription
  integrity matters more than estimator choice. Both remain an
  order of magnitude below the [264M, 414M] class-transfer band.
- The 110th's fetch-back log says "27 files" while listing 29
  entries (26 unique blobs: pp1=pp3=pp4, r580=r628). Every sha
  matches; the count wording is bookkeeping only, recorded here so
  the next host does not misread it as a mismatch.

## Next candidates (unchanged, measurement-host-bound, run order preserved)

1. rows 529-544 measurement (12643 completion; the lc scoring
   secondary is now estimator-, convention-, and RNG-robust)
2. 13758 gate battery 50 rows (r580 = determinism checkpoint)
3. 14103 WIN candidates 11 rows (30M reserved for 608/611/617;
   616/644 at 15M first, escalate only on cap)
4. 14103 LOSS + fresh 648/650
5. 16513 rows 651-703 (pre-registration [264M, 414M] now verified
   across estimators, seeds, conventions, fit-LOO, and pool-LOO;
   >414M falsifies the transfer)
