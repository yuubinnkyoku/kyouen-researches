# n11 118th host (audit-only), kit 2: second-host verification of the 117th kit 2 (12643-completion pre-registration second-host verification)

Experiment date: 2026-12-04. Long-term lane, 118th host execution,
second kit of the session. Profile identical to hosts 104-117:
audit-only (no compiler toolchain, no git binary, direct network
403, python3 only, GitHub via the connector API). No measurements
were made and none are claimed. **Standard 11x11 empty board:
UNKNOWN. 19 roots, two-stone root {60,27}, third move {100,108},
and every closure class (12643, 13758, 14103, 16513 included) are
UNKNOWN at all times. No verdict is consumed, all rows are
adoption-pending scratch, WIN/LOSS adjudication belongs to the
chain owner, nodes/wall_s are df-pn bookkeeping.**

## What this kit does

The 117th host's kit 2 verified the 112th 12643-completion
pre-registration publication via the 116th chain (model line,
exact binomial tails, PCG32 band, SplitMix64 ninth generator).
This kit gives that publication the same second-host treatment:

1. re-verifies the 22 input git blob sha1s (22 unique) at current
   HEAD - the 19 the 117th kit-2 verified plus the 117th kit-2
   script/output/audit-log blobs - and the 117th script/output
   md5 and 39-line output claims;
2. re-executes the 117th kit-2 script UNCHANGED twice - both runs
   byte-identical to the published output (each run internally
   re-fires the 116th, 115th, 114th, 113rd and 112th chains once
   more);
3. rebuilds the analysis with a SIXTEENTH structural variant,
   integer-domain core (csv module reader, pure-rational
   artanh-series ln with base-2 range reduction as the only
   transcendental ingress, fraction-free Bareiss-style OLS,
   quickselect medians) plus a DOWNWARD-RECURRENCE route for the
   exact binomial tails, and regex-parses the 117th's published
   text under print-convention string equality and the chain's own
   tolerance convention;
4. adds four NEW layers and re-fires the negative controls plus
   three new published-text controls.

## New robustness layers (not in the 112th-117th chain)

- **xoshiro256** (starstar) as a TENTH generator (splitmix64-seeded,
  starstar scrambler rotl(s1*5,7)*9, high-32 index, 10000-trial
  band): P5 77.1M P50 100.5M P95 126.7M P0.5 65.3M P99.5 141.7M
  vs MT 76.9/100.2/126.7/66.5/141.6 - core dev 0.311M, tail dev
  1.184M, inside the pre-registered band.
- **Five-route exact identity**: P(X>=5/6/7) of Binomial(15, 5/37)
  agree exactly across the downward-recurrence, term-recurrence,
  Pascal, comb and complement routes.
- **Transcendental-ingress cross-audit**: the 16th variant's
  rational-series ln vs the 15th variant's Decimal prec-60 ln over
  all 36 third values, max |delta| 3.41e-49 < 1e-48; model-line
  digits identical under both ingresses.
- **Rounding-boundary distance audit under the integer-domain
  core**: min print-boundary distance 1.05e-06 over the 3 anchors
  (above the 1e-7 threshold), matching the 117th's published value.

## Result

FAILURES: 0. Two consecutive runs of this kit are byte-identical
(deterministic). The 117th kit 2 is now two-host verified.

## Verdict-neutral statement

This kit verifies published arithmetic and adds robustness layers
only; the pre-registration verified here is a falsifiable planning
prediction and is not evidence about any verdict. No measurement
was made. The 11x11 empty board remains UNKNOWN.

## Reproduction

```sh
python3 research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-eighteenth-host/scripts/prereg-12643-completion-second-host-verification-one-hundred-eighteenth-host.py <repo_root>
```

Output: `output/second-host-verification.txt`
(md5 `198e26620ca47263fbf41c2c5e878e30`), deterministic across
runs (one run takes about 2 minutes on this 2-core host when
sharing the CPU with the session's parallel kit runs). Session
verifications are recorded in `output/audit-logs.txt`.
