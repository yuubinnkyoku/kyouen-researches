# n11 113th host (audit-only), kit 1: second-host verification of the 112th kit 2

Experiment date: 2026-12-04. Long-term lane, 113th host execution,
first kit of the session. Profile identical to hosts 104-112:
audit-only (no compiler toolchain, no git binary, direct network
403, python3 only, GitHub via the connector API). No measurements
were made and none are claimed. **Standard 11x11 empty board:
UNKNOWN. 19 roots, two-stone root {60,27}, third move {100,108},
and every closure class (12643, 13758, 14103, 16513 included) are
UNKNOWN at all times. No verdict is consumed, all rows are
adoption-pending scratch, WIN/LOSS adjudication belongs to the
chain owner, nodes/wall_s are df-pn bookkeeping.**

## What this kit does

The 112th host pre-registered the gate-battery totals for the next
measurement candidates (13758 battery 50 rows, 14103 WIN 11 rows,
14103 LOSS 40 rows) in its kit 2. Those pre-registrations are the
scoring instrument for the next measurement host, so they get the
same second-host treatment the 111th kit received from the 112th:

1. re-verifies the 16 input git blob sha1s at current HEAD and
   machine-checks the 15-unique-blob claim (r580.input.csv and
   r628.input.csv share one blob, byte-compared directly);
2. re-executes the 112th kit-2 script UNCHANGED twice - both runs
   byte-identical to the published output (md5
   5ede1d61566025a347c6f9af81952ba5, exit 0);
3. rebuilds the entire analysis with a SIXTH structural variant
   (manual comma parsing instead of the csv module; centered-sum
   OLS instead of statistics.linear_regression; statistics.median
   for the Theil-Sen slope and intercept; a differently-expressed
   quantile of the same published i/j/w convention; plain sum()
   totals cross-checked against math.fsum and sorted summation);
4. regex-parses the PUBLISHED output text (no hardcoding) and
   compares every printed number against the variant: the model
   line, all 101 per-row cells (third, pred, band, cap flags),
   all nine bootstrap fit-CI endpoints, the three fit-LOO ranges,
   the three totals, the three pre-registered bands and
   falsification thresholds, and the 648/650 predictions;
5. re-fires the negative controls A/B/C under the variant code.

## New robustness layers (not in the 112th chain)

- **Third estimator (Siegel repeated median, 1.1286/-0.01696)**:
  the three pre-registered totals become 250.10M / 115.91M /
  242.06M under RM; the OLS-vs-RM layer is 0.09M / 0.08M /
  0.12M and every RM total stays INSIDE its pre-registered
  envelope band - the estimator layer absorbs the choice.
- **MT trial-count sensitivity**: 5000-trial fit-CI endpoints
  shift by 0.018M / 0.002M / 0.009M versus the published
  2000-trial endpoints - the CIs are not a trial-count artifact.
- **Summation-algorithm layer**: fsum / plain sum / sorted sum
  agree within 1 node on all three totals.

## Result

FAILURES: 0. Two consecutive runs of this kit are byte-identical
(deterministic). The 112th kit 2's pre-registrations are now
two-host verified: unchanged re-execution reproduces the published
bytes exactly on an independent host, and every number survives a
sixth structural rebuild plus three new robustness layers.

## Verdict-neutral statement

This kit verifies published arithmetic and adds robustness layers
only; it is not evidence about any verdict and no measurement was
made. The 11x11 empty board remains UNKNOWN.

## Reproduction

```sh
python3 research/experiments/n11-gate-battery-preregistration-second-host-verification-one-hundred-thirteenth-host/scripts/gate-battery-preregistration-second-host-verification-one-hundred-thirteenth-host.py <repo_root>
```

Output: `output/second-host-verification.txt`
(md5 `6182609a3680f424f597177ac6619640`), deterministic across
runs. Session verifications are recorded in `output/audit-logs.txt`.
