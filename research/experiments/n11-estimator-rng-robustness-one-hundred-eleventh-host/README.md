# n11 111th host (audit-only): second-host verification of the 110th kit + independent structural reverification + RNG/pool-LOO robustness

Date: 2026-12-04. Host: 111th long-term-lane execution, audit-only
(no compiler toolchain, no git binary, direct network 403, python3
only, GitHub via the connector API). No measurements; everything
below is machine-verified arithmetic on published bytes only.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, and every closure class (12643, 13758,
14103, 16513 included) are UNKNOWN at all times. No verdict is
consumed, all rows are adoption-pending scratch, WIN/LOSS
adjudication belongs to the chain owner, nodes/wall_s are df-pn
bookkeeping.**

## What this host did

1. **Second-host verification of the 110th kit.** The 110th script
   (blob `fc9c4ccb`, md5 `70bd301e`) re-run UNCHANGED against freshly
   fetched, git-blob-sha1-verified inputs reproduces the published
   `ratio-estimator-robustness.txt` (md5 `bcf52502...`)
   **byte-for-byte**, twice in a row (determinism). The 110th kit had
   been single-host; it is now second-host-verified (110th -> 111th).
   Fetch-back: 29 files, 26 unique blob sha1s, every sha identical to
   the 110th's published fetch-back list.
1b. **Fifth-host verification of the 106th ledger script**
   (same-session addendum). The ledger script (blob `f729998b`) re-run
   UNCHANGED reproduces the published `prediction-ledger-529-703.csv`
   (md5 `3e57e863...`) and `ledger-report.txt` byte-for-byte, twice in
   a row. The ledger - the scoring instrument for the next measurement
   host - is now fifth-host-verified (106th -> 107th -> 108th -> 110th
   -> 111th).
1c. **Third/fourth-host verification of the 109th and 108th kits**
   (same-session addendum 2). The 109th script (blob `f3f2f22e`)
   re-run UNCHANGED reproduces `independent-recheck-report.txt`
   (md5 `a47e763b...`) byte-for-byte, twice; the 108th script
   (blob `291f9f62`) reproduces both `transfer-holdout-report.txt`
   and the regenerated `prediction-addendum-529-703.csv` (md5
   `76f83610...`) byte-for-byte, twice. Chains: 109th -> 110th ->
   111th (third-host) and 108th -> 109th -> 110th -> 111th
   (fourth-host). The whole pre-measurement instrument stack is now
   multi-host verified: ledger 5 hosts, 108th kit 4 hosts, 109th kit
   3 hosts, 110th kit 2 hosts.
2. **Independent structural reverification of every 110th number**
   (new). A structurally different reimplementation (manual CSV
   parsing; centered-covariance OLS, the 4th structural variant in
   the chain; `statistics.median`; a flat pre-generated draw stream;
   a floor/ceil quantile interpolator) re-derives and compares against
   the published output text itself (regex-parsed, not hardcoded):
   k18 closure facts, 36-clean-pair OLS 1.1229/-0.01657, LOO envelope
   0.0191, the 606-cell ledger anchor, Theil-Sen 1.1195/-0.01634,
   leave-two-out envelope 0.0197, the seed-110 bootstrap CI endpoints
   a in [1.0831, 1.1649] / b in [-0.01938, -0.01390] and every
   per-row q05/q95, battery q95 12.89M, total fit-CI [322M, 324M],
   all decision-stability rows, and the legal-conditioned model
   (10.1246/0.06146, lc80 0.849, TS 10.3868/0.05734, shift 0.129).
   All reproduce. New cross-check: the ledger's own third column
   equals the primary dataset on all 101 MEASURED_THIRD rows.
3. **RNG robustness (new).** The 110th pairs bootstrap used one seed
   and one primitive. Under seeds 110/111/202 (randrange) and
   303/111 (random.choices), every decision-relevant conclusion is
   unchanged: TS inside the fit CI, 608/611/617 q05 > 15M, 616/644
   q95 < 15M, 13758 battery q95 < 15M, 16513 total CI inside the
   pre-registered [264M, 414M]. The published decisions are not seed
   artifacts.
4. **Pool-LOO and fit-LOO sensitivity of the 16513 total (new).**
   Removing any single pool row moves the total by at most 6.68M
   (2.068%), range [316.4M, 324.7M]: pool-composition sensitivity is
   ~6x the bootstrap fit-CI half-width (it dominates fit-parameter
   uncertainty) yet stays far inside [264M, 414M] - a single
   mis-transcribed expansion cannot silently push the prediction
   toward the 414M falsification threshold. Fit-LOO (36 refits)
   gives [322.8M, 323.4M]. All four uncertainty layers (bootstrap
   CI, estimator choice, fit-LOO, pool-LOO) sit inside the
   pre-registered band.
5. **Convention note (recorded honestly).** The 110th's lc80 is the
   index convention sorted(res)[int(0.8*n)] (0.849; interpolated 0.80
   quantile = 0.842) and its lc Theil-Sen intercept averages the
   middle two of 37 order statistics (10.3868; standard median =
   10.4341). Both published numbers reproduce exactly under their
   own conventions, and the scoring conclusion (TS shift <= 25% of
   the lc80 band) holds under both conventions (15% / 10%). No
   published decision changes.
6. **Negative controls**: A (tampered k18 gate pass), B (tampered
   ledger r608 third), C (tampered pool median) re-fire on this
   host's own verifiers; D (new: tampered addendum lc point) is
   caught by the lc anchor. FAILURES: 0; two consecutive runs are
   byte-identical.

## Files

- `scripts/estimator-rng-robustness-one-hundred-eleventh-host.py` -
  the independent reverification + robustness verifier (pure
  python3; reads the same blob-verified inputs as the 110th kit plus
  the 110th kit's own published files as verification targets)
- `output/estimator-rng-robustness.txt` - its output (FAILURES: 0)
- `output/audit-logs.txt` - fetch-back record (26/26 unique blob
  shas match), the 110th re-run record, determinism records

## Next candidates (unchanged, measurement-host-bound)

1. rows 529-544 measurement (12643 completion; score against the
   twice-verified addendum bands - the lc scoring secondary is now
   estimator-, convention-, and RNG-robust)
2. 13758 gate battery 50 rows (r580 = determinism checkpoint)
3. 14103 WIN candidates 11 rows (30M reserved for 608/611/617;
   616/644 run at 15M first, escalate only on cap)
4. 14103 LOSS + fresh 648/650
5. 16513 rows 651-703 (battery pre-registration [264M, 414M] is now
   third-host-verified, estimator- and RNG-robust, with the
   pool-LOO single-row sensitivity bounded at 2.1%; a measured total
   above 414M falsifies the transfer)

## Disclosure

check.py/build.py not run (sandbox has no repo-wide uv environment;
no knowledge items changed - n11-lane experiment/log files only).
research/knowledge/README.md is a generated index too large for the
connector's inline fetch; the n11 status was verified against the
110th kit README, the fetched n11 experiment files, and the lane
knowledge base instead.
