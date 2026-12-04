# 2026-12-04 n11 114th host kit 2: second-host verification of the 113th kit 2 (12643 completion 529-544 pre-registration)

Long-term lane, 114th host execution, audit-only profile (no
compiler toolchain, no git binary, direct network 403, python3
only, GitHub via the connector API). No measurements. Standard
11x11 empty board: UNKNOWN; 19 roots, two-stone root {60,27},
third move {100,108}, and every closure class (12643, 13758,
14103, 16513 included) UNKNOWN at all times; no verdict consumed;
all rows adoption-pending scratch; WIN/LOSS adjudication belongs
to the chain owner; nodes/wall_s are df-pn bookkeeping.

## What was done

The 113th host's kit 2 verified the 112th kit-3 pre-registration
for the 12643 completion rows 529-544 (exchangeability band
[76.9M, 127.9M], falsification outside [67.5M, 143.3M], cap-count
band [0, 5], r529 determinism checkpoint 10897398) and added the
xorshift64 / MT-5000 / exact-Fraction layers. This kit gives that
publication the same second-host treatment:

- 16/16 blob sha1s re-verified at current HEAD (11 shared inputs +
  the 113th kit-2 script/output/audit-log + the 112th kit-3
  script/output); the 113th script md5 94705dc9... and output md5
  101a53a1..., and the 112th output md5 9c5fb506... all
  machine-checked against the published texts.
- The 113th kit-2 script re-executed UNCHANGED twice: both runs
  byte-identical to the published output. Two-host-verified; the
  112th kit-3 pre-registration is thereby re-confirmed on a third
  host.
- Seventh structural variant (csv.reader parsing, normal-equation
  OLS via Gaussian elimination, divmod-expressed quantile,
  complement-route exact-Fraction tail P(X>=6) = 1 - P(X<=5)):
  reproduces, via regex on both published texts with no
  hardcoding, the 112th layer (exchangeability band endpoints,
  falsification interval, cap-count band, r529 checkpoint,
  P(X>=6) exact tail) and the 113th layer (sixth-variant model
  line, xorshift64/MT-5000 CI endpoints, exact-Fraction tail
  values).
- New robustness layers: (a) history leave-one-out sensitivity -
  37 refits of the exchangeability band, each dropping one
  history row; refit P5 range [73.7M, 79.4M], P95 range
  [121.4M, 129.0M]; every refit core band stays inside the
  published falsification interval [67.5M, 143.3M]; (b) half-split
  stability of the 5000-trial MT set: first/last 2500 trials
  reproduce the full-set endpoints within 0.71M; (c) exact
  neighbour tails P(X>=5) ~= 0.041890 and P(X>=7) ~= 0.001951 as
  exact rationals, bracketing the pre-registered [0, 5] cap-count
  band.
- Negative controls A/B/C re-fired under the variant; new
  published-text controls D/E (112th and 113th printed numbers
  tampered) both detected by the kit's own regex reverifier;
  control F (no-op replace) confirms tampered != original.

FAILURES: 0; the kit is deterministic (two runs byte-identical,
md5 2366f0140241b6e13d11d10236067f3e, 34 lines).

## Session lesson

The first draft of the history-LOO layer applied the published
tail-inclusion requirement to all 37 refits and failed 32/37:
dropping one history row legitimately moves the fitted band, and a
naive "refit band must equal the published band" check is
statistically wrong. The layer was redesigned to test the
statistically defensible claim - every refit core band (P5-P95)
stays inside the published falsification interval - and passes
37/37. Lesson: sensitivity layers must assert what the statistics
actually guarantee (containment within the falsification
interval), not equality with the published point estimate.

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
