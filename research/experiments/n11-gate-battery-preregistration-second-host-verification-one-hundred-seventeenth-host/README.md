# n11 117th host (audit-only), kit 1: second-host verification of the 116th kit 1 (gate-battery pre-registration second-host verification)

Experiment date: 2026-12-04. Long-term lane, 117th host execution,
first kit of the session. Profile identical to hosts 104-116:
audit-only (no compiler toolchain, no git binary, direct network
403, python3 only, GitHub via the connector API). No measurements
were made and none are claimed. **Standard 11x11 empty board:
UNKNOWN. 19 roots, two-stone root {60,27}, third move {100,108},
and every closure class (12643, 13758, 14103, 16513 included) are
UNKNOWN at all times. No verdict is consumed, all rows are
adoption-pending scratch, WIN/LOSS adjudication belongs to the
chain owner, nodes/wall_s are df-pn bookkeeping.**

## What this kit does

The 116th host's kit 1 verified the 114th gate-battery
pre-registration publication via the 115th chain (three
pre-registered gate-node fit bands, PCG32 eighth generator,
cross-generator dev matrix, boundary-distance audit). This kit
gives that publication the same second-host treatment:

1. re-verifies the 24 input git blob sha1s (23 unique) at
   current HEAD, the 116th kit-1 script/output/audit-log blobs
   (27 checks, 26 unique), the r580/r628 byte-identity, and the
   116th script/output md5 and 37-line output claims;
2. re-executes the 116th kit-1 script UNCHANGED twice - both runs
   byte-identical to the published output (each run internally
   re-fires the 115th, 114th, 113rd and 112th chains once more);
3. rebuilds the analysis with a FIFTEENTH structural variant,
   exact-rational fractions.Fraction arithmetic end-to-end
   (state-machine CSV splitter, raw-moment normal equations by
   one-step Gaussian elimination, statistics.median, Decimal.ln()
   at prec 60 as the only transcendental ingress), and regex-parses
   the 116th's published text under print-convention string
   equality and the chain's own RNG tolerance convention;
4. adds three NEW layers and re-fires the negative controls plus
   four new published-text controls.

## New robustness layers (not in the 112th-116th chain)

- **SplitMix64 as a ninth generator** (state +=
  0x9E3779B97F4A7C15, standard finalizer, high-32 index
  (z >> 33) % 36), 2000 trials per pre-registration: fit-CI
  [249.50M, 250.81M], [115.41M, 116.52M], [241.34M, 242.93M];
  deviations vs the published MT bands 0.022M / 0.016M / 0.009M -
  all inside the pre-registered bands.
- **Five-generator CI-midpoint dispersion**: fit-CI midpoints of
  seed-111 MT, xorshift64, xoshiro256++, PCG32 and SplitMix64 under
  one exact fit - 15 midpoints, max midpoint spread 0.024M, all
  inside 0.15M.
- **Rounding-boundary distance audit under the exact-rational
  core**: min print-boundary distance 6.91e-07 over the 7
  deterministic anchors (all above the 1e-7 threshold), matching
  the 116th's published value, so no published digit is a rounding
  coin flip away from flipping.

## Result

FAILURES: 0. Two consecutive runs of this kit are byte-identical
(deterministic). The 116th kit 1 is now two-host verified.

## Verdict-neutral statement

This kit verifies published arithmetic and adds robustness layers
only; the pre-registrations verified here are falsifiable planning
predictions and are not evidence about any verdict. No measurement
was made. The 11x11 empty board remains UNKNOWN.

## Reproduction

```sh
python3 research/experiments/n11-gate-battery-preregistration-second-host-verification-one-hundred-seventeenth-host/scripts/gate-battery-preregistration-second-host-verification-one-hundred-seventeenth-host.py <repo_root>
```

Output: `output/second-host-verification.txt`
(md5 `b8e89de8378655624235ecf7051780e6`), deterministic across
runs (one run takes about 3.5 minutes; the in-kit x2 cascade of
the 116th script dominates). Session verifications are recorded in
`output/audit-logs.txt`.
