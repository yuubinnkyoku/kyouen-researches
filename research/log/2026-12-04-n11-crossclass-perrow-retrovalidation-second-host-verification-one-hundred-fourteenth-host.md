# 2026-12-04 n11 114th host kit 5: second-host verification of the 113th kit 5 (cross-class per-row transfer retro-validation)

Long-term lane, 114th host execution, audit-only profile (no
compiler toolchain, no git binary, direct network 403, python3
only, GitHub via the connector API). No measurements. Standard
11x11 empty board: UNKNOWN; 19 roots, two-stone root {60,27},
third move {100,108}, and every closure class (12643, 13758,
14103, 16513 included) UNKNOWN at all times; no verdict consumed;
all rows adoption-pending scratch; WIN/LOSS adjudication belongs
to the chain owner; nodes/wall_s are df-pn bookkeeping.

## What was done

The 113th host's kit 5 verified the 112th kit-6 cross-class
transfer retro-validation (the 12643-fit per-row instrument scored
against the four published 13758-class gate rows r580/r574/r582/
r585; 4/4 INSIDE with worst |rel| 0.0109 = 57% of envelope_h; r574
the only pure out-of-pool prediction target, extrapolating 13.9%
beyond the history log-range) and added the pool/extrapolation
map, Theil-Sen, and envelope_h-jackknife layers. This kit gives
that publication the same second-host treatment:

- 13/13 blob sha1s re-verified at current HEAD (8 shared inputs +
  the 113th kit-5 script/output/audit-log + the 112th kit-6
  script/output); the 113th script md5 2d787f64..., the 113th
  output md5 7c848867..., and the 112th output md5 a4f78ae7... all
  machine-checked against the published texts.
- The 113th kit-5 script re-executed UNCHANGED twice: both runs
  byte-identical to the published output. Two-host-verified; the
  112th kit-6 cross-class transfer retro-validation is thereby
  re-confirmed on a third host.
- Tenth structural variant (regex-tokenized parsing, raw-moment
  normal-equation OLS, adjugate-inverse leverage LOO via the
  PRESS identity, midpoint-margin band test): reproduces, via
  regex on both published texts under exact print-convention
  string equality (no numeric tolerances), the 112th layer (both
  fit lines, all 4 cross-class rows field-by-field, the 4/4
  summary, the r574 above-cap note, the 4 full-fit reference
  bands, the r580 checkpoint line +132 = +0.006%, the control-B
  refit numbers) and the 113th layer (fit line, pool/extrapolation
  map 0.146/1.139/0.717/0.329, Theil-Sen 253 slopes 1.1272/-0.01686
  worst 0.0117 = 61%, envelope_h jackknife [0.0143, 0.0203] with
  flips 0/23).
- New robustness layers: (a) transfer-anchored refit - the three
  in-pool cross-class rows join the 23-pair history (26 pairs,
  OLS 1.1375/-0.01751 env 0.0193) and r574, the only pure
  out-of-pool prediction target, is still scored INSIDE (pred
  15617269, band [15260568, 15973971], gate 15412011, |rel|
  0.0111 = 58% of the anchored envelope); (b)
  critical-envelope-scale margin - the per-row rule holds down to
  0.57x envelope_h on r574, 0.09x on r582, 0.07x on r585, 0.003x
  on r580, and at 0.5x envelope_h the rule already catches 1/4
  rows; (c) variance-stabilizing weighted-OLS history refit
  (weights 1/third): 1.1452/-0.01802, 4/4 INSIDE, worst 0.0102 =
  53% of envelope_h.
- Negative controls A/B/C re-fired under the variant (control-B
  numbers matching the published values by string equality); new
  published-text controls D (112th r574 IN tampered to OUT) and E
  (112th worst residual 0.0109 tampered to 0.0119) both detected
  by the string-equality reverifier; both carry no-op replace
  guards.

FAILURES: 0; the kit is deterministic (two runs byte-identical,
md5 1932675b29bb643604a64d97fb74d986, 43 lines).

## Session lesson

The first draft of the regex-tokenized parser required
len(fields) == len(header); the gate-segment CSV's quoted source
field contains a comma, so every row tokenized to 13 fields
against a 12-field header and was silently dropped, crashing the
run on a missing history row. Fixed by zip truncation (the same
behavior as every published split-based parser). The failure was
loud, not silent - the correct outcome for an integrity kit.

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
