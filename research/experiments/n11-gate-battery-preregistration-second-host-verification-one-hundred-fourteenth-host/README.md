# n11 114th host (audit-only), kit 1: second-host verification of the 113th kit 1

Experiment date: 2026-12-04. Long-term lane, 114th host execution,
first kit of the session. Profile identical to hosts 104-113:
audit-only (no compiler toolchain, no git binary, direct network
403, python3 only, GitHub via the connector API). No measurements
were made and none are claimed. **Standard 11x11 empty board:
UNKNOWN. 19 roots, two-stone root {60,27}, third move {100,108},
and every closure class (12643, 13758, 14103, 16513 included) are
UNKNOWN at all times. No verdict is consumed, all rows are
adoption-pending scratch, WIN/LOSS adjudication belongs to the
chain owner, nodes/wall_s are df-pn bookkeeping.**

## What this kit does

The 113th host verified the 112th kit-2 gate-battery
pre-registrations (the scoring instrument for the next measurement
host) and added three robustness layers. Those publications now get
the same second-host treatment from this session:

1. re-verifies 21 git blob sha1s at current HEAD (the 16 shared
   inputs plus the 113th kit-1 script/output/audit-log and the
   112th kit-2 script/output), the 20-unique-blob claim, the
   r580/r628 byte-identity, and the published md5s (including the
   113th audit-log's "28 lines" claim);
2. re-executes the 113th kit-1 script UNCHANGED twice - both runs
   byte-identical to the published output (md5
   6182609a3680f424f597177ac6619640, exit 0);
3. rebuilds the entire analysis with a SEVENTH structural variant
   (csv.reader parsing; normal-equation OLS via Gaussian
   elimination; manual-expression medians; divmod-expressed
   quantile; fsum primary summation);
4. regex-parses BOTH published outputs (no hardcoding) and
   compares every printed number against the variant: the 112th
   layer (model, 101 per-row cells, 9 fit-CI endpoints, 3 fit-LOO
   ranges, 3 totals + estimator layers, 3 bands + falsification
   thresholds, 648/650) and the 113th layer (sixth-variant model
   line, Siegel RM model/totals/layers/inside-band, MT 5000-trial
   CI pairs and shifts);
5. adds three NEW robustness layers and re-fires the negative
   controls A/B/C plus two new published-text controls D/E.

## New robustness layers (not in the 112th/113th chain)

- **xorshift64 fourth generator** (2000 trials, all three
  sections): fit-CIs within 0.029M of the published MT endpoints.
- **Half-split stability of the 5000-trial MT set**: first 2500
  vs last 2500 trials reproduce the full-set endpoints within
  0.013M on all three sections.
- **Siegel RM jackknife**: 36 leave-one-out refits; all 36 x 3
  refit totals stay inside the pre-registered envelope bands
  (max movement 0.15M).

## Result

FAILURES: 0. Two consecutive runs of this kit are byte-identical
(deterministic). The 113th kit 1 is now two-host verified: unchanged
re-execution reproduces the published bytes exactly on an
independent host, and every number in both published layers
survives a seventh structural rebuild plus three new robustness
layers.

## Verdict-neutral statement

This kit verifies published arithmetic and adds robustness layers
only; it is not evidence about any verdict and no measurement was
made. The 11x11 empty board remains UNKNOWN.

## Reproduction

```sh
python3 research/experiments/n11-gate-battery-preregistration-second-host-verification-one-hundred-fourteenth-host/scripts/gate-battery-preregistration-second-host-verification-one-hundred-fourteenth-host.py <repo_root>
```

Output: `output/second-host-verification.txt`
(md5 `fcc1fbff5c1eb62f492f8ec4c3f21ee8`), deterministic across
runs. Session verifications are recorded in `output/audit-logs.txt`.
