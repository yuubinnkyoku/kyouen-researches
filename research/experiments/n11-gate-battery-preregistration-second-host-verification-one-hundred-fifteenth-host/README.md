# n11 115th host (audit-only), kit 1: second-host verification of the 114th kit 1 (gate-battery pre-registration second-host verification)

Experiment date: 2026-12-04. Long-term lane, 115th host execution,
first kit of the session. Profile identical to hosts 104-114:
audit-only (no compiler toolchain, no git binary, direct network
403, python3 only, GitHub via the connector API). No measurements
were made and none are claimed. **Standard 11x11 empty board:
UNKNOWN. 19 roots, two-stone root {60,27}, third move {100,108},
and every closure class (12643, 13758, 14103, 16513 included) are
UNKNOWN at all times. No verdict is consumed, all rows are
adoption-pending scratch, WIN/LOSS adjudication belongs to the
chain owner, nodes/wall_s are df-pn bookkeeping.**

## What this kit does

The 114th host's kit 1 verified the 113th gate-battery
pre-registration publication (three pre-registered gate-node
fit bands, xorshift64 generator, half-splits, RM jackknife).
This kit gives that publication the same second-host treatment:

1. re-verifies the 24 input git blob sha1s (23 unique) at
   current HEAD, the r580/r628 byte-identity, and the 114th
   kit-1 script/output/audit-log md5 and line-count claims;
2. re-executes the 114th kit-1 script UNCHANGED twice - both
   runs byte-identical to the published output;
3. rebuilds the analysis with a TWELFTH structural variant,
   exact rational (Fraction) arithmetic end-to-end (Cramer-rule
   OLS, exact Theil-Sen and Siegel repeated medians, exact LOO
   envelope; the only float ingress is ln()), and regex-parses
   the 114th's published text under print-convention string
   equality and the chain's own RNG tolerance convention;
4. adds three NEW layers and re-fires the negative controls
   plus two new published-text controls.

## New robustness layers (not in the 112th/113th/114th chain)

- **xoshiro256++ as a seventh generator** (canonical ++
  scrambler rotl(s0+s3, 23)+s0, SplitMix64-seeded), 2000 trials
  per pre-registration: fit-CI [249.52M, 250.80M],
  [115.41M, 116.53M], [241.38M, 242.92M]; deviations vs the
  published MT bands 0.031M / 0.014M / 0.032M - all inside the
  pre-registered bands.
- **seed-111 MT fit-CI** (a second Mersenne stream): deviations
  vs the published seed-110 bands 0.013M / 0.008M / 0.014M.
- **Rounding-boundary distance audit**: min print-boundary
  distance 6.91e-07 over the 7 deterministic anchors (all above
  the 1e-7 threshold), so no published digit is a rounding coin
  flip away from flipping.

## Result

FAILURES: 0. Two consecutive runs of this kit are byte-identical
(deterministic). The 114th kit 1 is now two-host verified.

## Verdict-neutral statement

This kit verifies published arithmetic and adds robustness
layers only; the pre-registrations verified here are falsifiable
planning predictions and are not evidence about any verdict. No
measurement was made. The 11x11 empty board remains UNKNOWN.

## Reproduction

```sh
python3 research/experiments/n11-gate-battery-preregistration-second-host-verification-one-hundred-fifteenth-host/scripts/gate-battery-preregistration-second-host-verification-one-hundred-fifteenth-host.py <repo_root>
```

Output: `output/second-host-verification.txt`
(md5 `0b79f13235643f1d08d3054304f558a2`), deterministic across
runs. Session verifications are recorded in `output/audit-logs.txt`.
