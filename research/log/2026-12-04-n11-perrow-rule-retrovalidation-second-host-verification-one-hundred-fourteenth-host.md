# 2026-12-04 n11 114th host kit 4: second-host verification of the 113th kit 4 (per-row rule retro-validation)

Long-term lane, 114th host execution, audit-only profile (no
compiler toolchain, no git binary, direct network 403, python3
only, GitHub via the connector API). No measurements. Standard
11x11 empty board: UNKNOWN; 19 roots, two-stone root {60,27},
third move {100,108}, and every closure class (12643, 13758,
14103, 16513 included) UNKNOWN at all times; no verdict consumed;
all rows adoption-pending scratch; WIN/LOSS adjudication belongs
to the chain owner; nodes/wall_s are df-pn bookkeeping.

## What was done

The 113th host's kit 4 verified the 112th kit-5 retro-validation
of the per-row conditional scoring rule and the decisive-subset
total rule (history-only refit 1.1385/-0.01759 env_h 0.0192; 9/9
rows INSIDE with worst |rel| 0.0116 = 61% of envelope_h; total
actual 47,031,503 inside both the envelope and falsification
bands) and added the full-fit-replay / Theil-Sen /
envelope_h-jackknife layers. This kit gives that publication the
same second-host treatment:

- 13/13 blob sha1s re-verified at current HEAD (8 shared inputs +
  the 113th kit-4 script/output/audit-log + the 112th kit-5
  script/output); the 113th script md5 701823ce..., the 113th
  output md5 a86b4e1b..., and the 112th output md5 556e6f63... all
  machine-checked against the published texts.
- The 113th kit-4 script re-executed UNCHANGED twice: both runs
  byte-identical to the published output. Two-host-verified; the
  112th kit-5 rule retro-validation is thereby re-confirmed on a
  third host.
- Ninth structural variant (str.partition parsing, Cramer-rule
  OLS on the intercept-augmented design, PRESS/leverage-identity
  LOO envelope with no refit loop, ratio-form band test):
  reproduces, via regex on both published texts under exact
  print-convention string equality (no numeric tolerances), the
  112th layer (both fit lines, drift line, all 9 per-row lines
  field-by-field, the 9/9 summary, the total-rule line, the
  reference band, all three published controls) and the 113th
  layer (fit line, full-fit replay worst 0.0110 = 58%, Theil-Sen
  253 slopes 1.1272/-0.01686 worst 0.0113 = 59%, envelope_h
  jackknife env range [0.0143, 0.0203] with flips 0/23).
- New robustness layers: (a) critical-envelope-scale detection
  margin - the per-row rule holds down to 0.61x envelope_h, the
  total rule down to 0.05x, and at 0.5x envelope_h the per-row
  rule already catches 1/9 rows (the bands are not vacuous and
  the two rules have quantified, different margins); (b)
  fresh-row leave-one-out of the decisive subset - total verdict
  INSIDE in 9/9 eight-row subsets, per-row verdicts unchanged in
  9/9, so no single fresh row carries the total verdict; (c)
  leverage diagnostics - max history h_ii 0.1973 < 1 and
  trace(H) = 2 exactly, so the PRESS route is mathematically exact
  for this design.
- Negative controls A/B/C re-fired under the variant (each
  matching the published control numbers by string equality); new
  published-text controls D (112th per-row IN tampered to OUT on
  r520) and E (112th actual 47031503 tampered to 47031504) both
  detected by the string-equality reverifier; both carry no-op
  replace guards.

FAILURES: 0; the kit is deterministic (two runs byte-identical,
md5 8adbc3dff56863d12b8ea438e466d788, 41 lines).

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
