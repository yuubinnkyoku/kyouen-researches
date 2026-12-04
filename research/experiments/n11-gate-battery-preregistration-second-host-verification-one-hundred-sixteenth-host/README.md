# n11 116th host (audit-only), kit 1: second-host verification of the 115th kit 1 (gate-battery pre-registration second-host verification)

Experiment date: 2026-12-04. Long-term lane, 116th host execution,
first kit of the session. Profile identical to hosts 104-115:
audit-only (no compiler toolchain, no git binary, direct network
403, python3 only, GitHub via the connector API). No measurements
were made and none are claimed. **Standard 11x11 empty board:
UNKNOWN. 19 roots, two-stone root {60,27}, third move {100,108},
and every closure class (12643, 13758, 14103, 16513 included) are
UNKNOWN at all times. No verdict is consumed, all rows are
adoption-pending scratch, WIN/LOSS adjudication belongs to the
chain owner, nodes/wall_s are df-pn bookkeeping.**

## What this kit does

The 115th host's kit 1 verified the 114th gate-battery
pre-registration publication (three pre-registered gate-node
fit bands, xoshiro256++ seventh generator, seed-111 MT,
boundary-distance audit). This kit gives that publication the
same second-host treatment:

1. re-verifies the 24 input git blob sha1s (23 unique) at
   current HEAD, the r580/r628 byte-identity, and the 115th
   kit-1 script/output/audit-log md5 and line-count claims;
2. re-executes the 115th kit-1 script UNCHANGED twice - both
   runs byte-identical to the published output;
3. rebuilds the analysis with a FOURTEENTH structural variant,
   decimal.Decimal arithmetic end-to-end at prec 60 (regex-based
   CSV splitting, centered-moment OLS, bisect-insort medians,
   Decimal.ln() as the only transcendental ingress), and
   regex-parses the 115th's published text under
   print-convention string equality and the chain's own RNG
   tolerance convention;
4. adds three NEW layers and re-fires the negative controls
   plus three new published-text controls.

## New robustness layers (not in the 112th-115th chain)

- **PCG32 as an eighth generator** (canonical 64-bit LCG state,
  multiplier 6364136223846793005, default odd increment
  1442695040888963407, XSH-RR 32-bit output, splitmix64-seeded
  state), 2000 trials per pre-registration: fit-CI
  [249.51M, 250.83M], [115.42M, 116.53M], [241.36M, 242.95M];
  deviations vs the published MT bands 0.013M / 0.021M / 0.007M -
  all inside the pre-registered bands.
- **Cross-generator dev matrix**: the fit-CI deviations of
  seed-111 MT, xorshift64, xoshiro256++ and PCG32 against the
  published MT bands, recomputed under one decimal fit - 12
  cells, max dev 0.032M, all inside 0.15M.
- **Rounding-boundary distance audit under the decimal core**:
  min print-boundary distance 6.91e-07 over the 7 deterministic
  anchors (all above the 1e-7 threshold), matching the 115th's
  published value, so no published digit is a rounding coin flip
  away from flipping.

## Result

FAILURES: 0. Two consecutive runs of this kit are byte-identical
(deterministic). The 115th kit 1 is now two-host verified.

## Verdict-neutral statement

This kit verifies published arithmetic and adds robustness
layers only; the pre-registrations verified here are falsifiable
planning predictions and are not evidence about any verdict. No
measurement was made. The 11x11 empty board remains UNKNOWN.

## Reproduction

```sh
python3 research/experiments/n11-gate-battery-preregistration-second-host-verification-one-hundred-sixteenth-host/scripts/gate-battery-preregistration-second-host-verification-one-hundred-sixteenth-host.py <repo_root>
```

Output: `output/second-host-verification.txt`
(md5 `75ab747facd2000dacc1eda063f7f65d`), deterministic across
runs. Session verifications are recorded in `output/audit-logs.txt`.
