# 2026-12-04 n11 113th host kit 5: second-host verification of the 112th kit 6 (cross-class per-row transfer retro-validation)

Long-term lane, 113th host execution, audit-only profile (no
compiler toolchain, no git binary, direct network 403, python3
only, GitHub via the connector API). No measurements. Standard
11x11 empty board: UNKNOWN; 19 roots, two-stone root {60,27},
third move {100,108}, and every closure class (12643, 13758,
14103, 16513 included) UNKNOWN at all times; no verdict consumed;
all rows adoption-pending scratch; WIN/LOSS adjudication belongs
to the chain owner; nodes/wall_s are df-pn bookkeeping.

## What was done

The 112th host's kit 6 scored the four published 13758-class gate
rows against the kit-5 history-only instrument (23 clean
95th-wave 12643 pairs). Second-host treatment:

- 8/8 input blob sha1s re-verified at current HEAD.
- The 112th kit-6 script re-executed UNCHANGED twice: byte-
  identical to the published output (md5
  a4f78ae72c7fd3ff28b471372c7d0755). Two-host-verified.
- Sixth structural variant (manual parsing, centered-sum OLS,
  algebraic-deletion LOO envelope, squared-difference band test)
  reproduces every published number with NO numeric tolerances
  (print-convention string equality, the discipline introduced
  in this session's kit 4): both fit lines, all 4 cross-class
  rows field-by-field, the 4/4 summary (worst 0.0109 = 57% of
  envelope_h), the r574 above-cap note, the 4 full-fit reference
  bands, the r580 checkpoint line (2208151 vs 2208019, +132 =
  +0.006%) and the control-B refit numbers.
- New layers: (a) pool-membership and extrapolation map - r574 is
  the only pure out-of-pool prediction target and extrapolates to
  log-position 1.139 (13.9% beyond the clean history log-range);
  r580/r582/r585 are inside the history log-range (0.146/0.717/
  0.329) and in-sample only for the full fit; (b) Theil-Sen
  history refit (median of 253 pairwise slopes, OLS-free):
  1.1272/-0.01686, 4/4 INSIDE, worst 0.0117 = 61% of env_h; (c)
  envelope_h jackknife over the 23 history pairs: env_h range
  [0.0143, 0.0203], cross-class verdict flips 0/23.
- Negative controls A/B/C re-fired, control-B numbers matched by
  string equality (1.1883/-0.02070 env 0.0472).

FAILURES: 0; deterministic (two runs byte-identical).

## Session status after this kit

All six 112th-host kits (gate-battery pre-registration, 12643
completion pre-registration, exchangeability retro-validation,
per-row rule retro-validation, cross-class transfer
retro-validation, and their kit-1 audit trail) are now
second-host verified by the 113th host (kits 1-5 of this
session). The pre-measurement scoring instruments for the next
measurement waves are two-host-verified publications.

## Next candidates (unchanged, measurement host required)

1. 529-544 measurement. 2. 13758 gate battery. 3. 14103 WIN.
4. 14103 LOSS + fresh 648/650. 5. 16513 651-703.
