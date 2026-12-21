# 2026-12-04 n11 114th host kit 1: second-host verification of the 113th kit 1 (gate-battery pre-registrations)

Long-term lane, 114th host execution, audit-only profile (no
compiler toolchain, no git binary, direct network 403, python3
only, GitHub via the connector API). No measurements. Standard
11x11 empty board: UNKNOWN; 19 roots, two-stone root {60,27},
third move {100,108}, and every closure class (12643, 13758,
14103, 16513 included) UNKNOWN at all times; no verdict consumed;
all rows adoption-pending scratch; WIN/LOSS adjudication belongs
to the chain owner; nodes/wall_s are df-pn bookkeeping.

## What was done

The 113th host's kit 1 verified the 112th kit-2 gate-battery
pre-registrations (13758 battery 50 rows: expected 250.2M, band
[244.6M, 255.7M], falsification outside [239.1M, 261.3M]; 14103
WIN 11 rows: 116.0M, [113.4M, 118.6M], [110.8M, 121.2M]; 14103
LOSS 40 rows: 242.2M, [236.8M, 247.6M], [231.4M, 253.0M]) and
added the Siegel-RM / MT-5000 / summation layers. This kit gives
that publication the same second-host treatment:

- 21/21 blob sha1s re-verified at current HEAD (16 shared inputs +
  the 113th kit-1 script/output/audit-log + the 112th kit-2
  script/output); 20 unique blobs; r580/r628 byte-identical; the
  113th script md5 38ec9da8..., output md5 6182609a... with the
  audit-log's 28-line claim, and the 112th output md5
  5ede1d61... all machine-checked.
- The 113th kit-1 script re-executed UNCHANGED twice: both runs
  byte-identical to the published output. Two-host-verified; the
  112th kit-2 pre-registrations are thereby re-confirmed on a
  third host.
- Seventh structural variant (csv.reader parsing, normal-equation
  OLS via Gaussian elimination, manual-expression medians,
  divmod-expressed quantile, fsum primary): reproduces, via
  regex on both published texts with no hardcoding, the 112th
  layer (model OLS 1.1229/-0.01657, TS 1.1195/-0.01634, env
  0.0191, 101 per-row cells, 9 fit-CI endpoints, 3 fit-LOO
  ranges, 3 totals + estimator layers, 3 bands + falsification
  thresholds, 648/650) and the 113th layer (sixth-variant model
  line, Siegel RM 1.1286/-0.01696, RM totals 250.10M/115.91M/
  242.06M with layers 0.09/0.08/0.12M and inside-band True x3,
  MT 5000-trial CI pairs [249.50M, 250.81M]/[115.40M, 116.54M]/
  [241.34M, 242.95M] with shifts 0.018/0.002/0.009M).
- New robustness layers: (a) xorshift64 fourth generator (2000
  trials): fit-CIs within 0.029M of the published MT endpoints on
  all three sections; (b) half-split stability of the 5000-trial
  MT set: first/last 2500 trials reproduce the full-set endpoints
  within 0.013M; (c) Siegel RM jackknife: 36 leave-one-out
  refits, all 36 x 3 totals inside the pre-registered bands, max
  movement 0.15M.
- Negative controls A/B/C re-fired under the variant; new
  published-text controls D (113th "Siegel RM total 250.10M" ->
  250.11M) and E ("shift 0.018M" -> 0.081M) both detected by the
  kit's own regex reverifier.

FAILURES: 0; the kit is deterministic (two runs byte-identical,
md5 fcc1fbff5c1eb62f492f8ec4c3f21ee8, 39 lines).

## Session lesson

Three draft bugs were caught by the kit's own checks before
publication: an operator-precedence bug in the draft xorshift
index (>> 33 % 36 parses as >> (33 % 36) and silently drops the
modulo), a swapped divmod unpack in the draft quantile (the
fractional part int()-cast as the index), and a hand-written
unique-blob count (18) that disagreed with the mechanical count
(20). The first two would have corrupted a new layer silently if
the layer's numbers had looked plausible; the guard was that the
tampered-text controls D/E and the published-number comparisons
all run on the same code path, so a broken generator or quantile
would have failed the published-endpoint comparisons first.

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
