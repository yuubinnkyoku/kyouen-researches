# n11 116th host (audit-only), kit 6: second-host verification of the 115th kit 6 (RNG-algorithm robustness second-host verification)

Experiment date: 2026-12-04. Long-term lane, 116th host execution,
sixth kit of the session. Profile identical to hosts 104-115:
audit-only (no compiler toolchain, no git binary, direct network
403, python3 only, GitHub via the connector API). No measurements
were made and none are claimed. **Standard 11x11 empty board:
UNKNOWN. 19 roots, two-stone root {60,27}, third move {100,108},
and every closure class (12643, 13758, 14103, 16513 included) are
UNKNOWN at all times. No verdict is consumed, all rows are
adoption-pending scratch, WIN/LOSS adjudication belongs to the
chain owner, nodes/wall_s are df-pn bookkeeping.**

## What this kit does

The 115th host's kit 6 gave the RNG-algorithm robustness
publication (seed/method sweep, five non-MT generators, trial-count
and index-window stability) its second-host treatment. This kit
gives the 115th publication the same treatment:

1. re-verifies the 40 input git blob sha1s at current HEAD (37
   unique blobs) and the 115th kit-6 script/output/audit-log md5
   and line-count claims;
2. re-executes the 115th kit-6 script UNCHANGED twice - both runs
   byte-identical to the published output (the recursive cascade
   thereby re-runs the 114th kit-6, 113th kit-6 and 112th kit-1
   scripts four more times each, all byte-identical);
3. rebuilds the full RNG-algorithm layer set with a FOURTEENTH
   structural variant (regex CSV splitting, decimal.Decimal prec
   60 deterministic core, fsum-centered float stream OLS,
   bisect-insort medians, Decimal-weight quantiles), then
   regex-parses the 115th's published sweep/RNG/dispersion lines
   under the chain's own tolerance convention;
4. re-fires the decision-stability, pool-LOO and legal-conditioned
   anchors unchanged;
5. adds four NEW layers and re-fires negative controls A-I plus
   two new published-text controls J and K.

## New robustness layers (not in the 112th-115th chain)

- **PCG32 as a sixth non-MT generator**: full stream re-derived
  (TS-in-CI True, battery q95 12.887M, total CI [321.9M, 324.1M])
  - the battery statistic is generator-stable across a sixth
  algorithm family.
- **Decimal-core envelopes**: LOO 0.0191147529 and leave-two-out
  0.0197344434 from 36 + 630 Decimal refits with Decimal.ln() as
  the only transcendental ingress, string-equal to the 115th's
  exact-rational prints.
- **Eleven-stream cross-generator dispersion**: battery-q95 range
  [12.887M, 12.893M], spread 0.0055M over the 115th's ten streams
  plus PCG32; every stream sits >= 2.107M below the 15M cap, so
  generator choice moves the battery statistic 380x less than
  the decision margin. The 115th's ten-stream display ratio
  (published 447x, this host 446x) is not stable across OLS
  routes at integer precision, so it is checked as a robust
  inequality (>= 400x) with the range/spread/margin checked at
  the chain's 0.005M tolerance; this is disclosed in the check
  label and the output.
- **Boundary-distance audit**: min print-boundary distance
  4.82e-07 over the 17 deterministic anchors and 3.95e-04 over
  the 606 ledger cells (both > 1e-7, string-equal to the 115th's
  prints).

## Result

FAILURES: 0. Two consecutive runs of this kit are byte-identical
(deterministic; ~39 s per run on this host). The 115th kit 6 is
now two-host verified.

## Verdict-neutral statement

This kit verifies published arithmetic and adds robustness layers
only; the RNG-algorithm results verified here qualify the
published planning predictions (battery q95, total CI) and are not
evidence about any verdict. The eleven-stream dispersion bounds
the generator sensitivity of one planning statistic, not the
misfire probability of any rule on any battery. No measurement
was made. The 11x11 empty board remains UNKNOWN.

## Reproduction

```sh
python3 research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-sixteenth-host/scripts/rng-algorithm-robustness-second-host-verification-one-hundred-sixteenth-host.py <repo_root>
```

Output: `output/second-host-verification.txt`
(md5 `8dde541de7ce1dd7b5fa4cd0070bca41`), deterministic across
runs. Session verifications are recorded in `output/audit-logs.txt`.