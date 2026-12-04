# 2026-12-04 n11 116th host kit 1: gate-battery pre-registration second-host verification (audit-only)

116th long-term-lane execution, first kit. Audit-only (no compiler
toolchain, no git binary, direct network 403, python3 only, GitHub
via the connector API). No measurements.

## What was done

Second-host verification of the 115th kit 1 (dir:
`research/experiments/n11-gate-battery-preregistration-second-host-verification-one-hundred-sixteenth-host/`):

- 24/24 input git blob sha1s exact at current HEAD (23 unique;
  r580/r628 byte-identical), 115th script/output md5 self-claims
  and the 39-line claim machine-checked.
- Unchanged re-execution of the 115th kit-1 script x2: both runs
  exit 0, byte-identical to the published output
  (md5 0b79f13235643f1d08d3054304f558a2).
- FOURTEENTH structural variant (decimal core, prec 60:
  regex-driven CSV splitting, centered-moment OLS,
  bisect-insort medians, Decimal.ln() ingress) reproduces the
  115th's published model line under print-convention string
  equality (OLS 1.1229 -0.01657, TS 1.1195 -0.01634, env 0.0191,
  RM 1.1286 -0.01696), the three xoshiro256++ CI lines, three
  seed-111 CI lines and the boundary-distance line under the
  chain's 5e-3M / 5e-9 tolerance convention; domain anchors
  50/11/40 row sets, 4-artifact 0 mismatch, notes 51/51, ledger
  pred_gate 101/101.
- NEW layers: PCG32 eighth generator fit-CI
  ([249.51M, 250.83M] / [115.42M, 116.53M] / [241.36M, 242.95M],
  dev vs published MT 0.013M/0.021M/0.007M), cross-generator dev
  matrix (seed-111 MT / xorshift64 / xoshiro256++ / PCG32 x 3
  sections, max dev 0.032M, all inside 0.15M),
  rounding-boundary distance audit under the decimal core (min
  6.91e-07 over 7 anchors, threshold 1e-7, matching the 115th's
  published value).
- Negative controls A/B/C re-fired; new published-text controls
  D (xoshiro256++ CI endpoint), E (boundary-distance min) and
  F (model-line OLS intercept) all detected by this kit's own
  reverifiers; the reverifier accepts the untampered 115th text.

FAILURES: 0; two consecutive runs byte-identical (determinism).
Script md5 d111e536671bce631a8897d9d5a8ed36, output md5
75ab747facd2000dacc1eda063f7f65d (37 lines).

**Standard 11x11 empty board: UNKNOWN.** 19 roots, two-stone root
{60,27}, third move {100,108}, and every closure class (12643,
13758, 14103, 16513 included) are UNKNOWN at all times. No verdict
is consumed; all rows are adoption-pending scratch; WIN/LOSS
adjudication belongs to the chain owner; nodes/wall_s are df-pn
bookkeeping. The pre-registrations verified here are falsifiable
planning predictions only; no measurement was made.
