# 2026-12-04 n11 115th host kit 1: gate-battery pre-registration second-host verification (audit-only)

115th long-term-lane execution, first kit. Audit-only (no compiler
toolchain, no git binary, direct network 403, python3 only, GitHub
via the connector API). No measurements.

## What was done

Second-host verification of the 114th kit 1 (dir:
`research/experiments/n11-gate-battery-preregistration-second-host-verification-one-hundred-fifteenth-host/`):

- 24/24 input git blob sha1s exact at current HEAD (23 unique;
  r580/r628 byte-identical), 114th script/output md5 self-claims
  and the 39-line claim machine-checked.
- Unchanged re-execution of the 114th kit-1 script x2: both runs
  exit 0, byte-identical to the published output
  (md5 fcc1fbff5c1eb62f492f8ec4c3f21ee8).
- TWELFTH structural variant (exact rational, Fraction core:
  Cramer-rule OLS, exact Theil-Sen/Siegel medians, exact LOO
  envelope; float ingress ln() only) reproduces the 114th's
  published model line under print-convention string equality
  (OLS 1.1229 -0.01657, TS 1.1195 -0.01634, env 0.0191, RM
  1.1286 -0.01696), the three xorshift64 CI lines, three
  half-split lines and the RM-jackknife line under the chain's
  5e-3M RNG tolerance; domain anchors 50/11/40 row sets,
  4-artifact 0 mismatch, notes 51/51, ledger pred_gate 101/101.
- NEW layers: xoshiro256++ seventh generator fit-CI
  ([249.52M, 250.80M] / [115.41M, 116.53M] / [241.38M, 242.92M],
  dev vs published MT 0.031M/0.014M/0.032M), seed-111 MT fit-CI
  (dev vs seed-110 0.013M/0.008M/0.014M), rounding-boundary
  distance audit (min 6.91e-07 over 7 anchors, threshold 1e-7).
- Negative controls A/B/C re-fired; new published-text controls
  D (RM-jackknife 0.15M -> 0.16M) and E (xorshift64 CI endpoint)
  both detected by this kit's own reverifiers.

FAILURES: 0; two consecutive runs byte-identical (determinism).
Script md5 d2c3d9e7dda4ae35a9862be5a0c4e8c4, output md5
0b79f13235643f1d08d3054304f558a2 (39 lines).

**Standard 11x11 empty board: UNKNOWN.** 19 roots, two-stone root
{60,27}, third move {100,108}, and every closure class (12643,
13758, 14103, 16513 included) are UNKNOWN at all times. No verdict
is consumed; all rows are adoption-pending scratch; WIN/LOSS
adjudication belongs to the chain owner; nodes/wall_s are df-pn
bookkeeping. The pre-registrations verified here are falsifiable
planning predictions only; no measurement was made.
