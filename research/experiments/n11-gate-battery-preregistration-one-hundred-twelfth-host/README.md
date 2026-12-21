# n11 112th host (audit-only), kit 2: falsifiable gate-battery total pre-registrations

Experiment date: 2026-12-04. Long-term lane, 112th host execution,
second kit of the session. Profile identical to hosts 104-111:
audit-only (no compiler toolchain, no git binary, direct network
403, python3 only, GitHub via the connector API). No measurements
were made and none are claimed. **Standard 11x11 empty board:
UNKNOWN. 19 roots, two-stone root {60,27}, third move {100,108},
and every closure class (12643, 13758, 14103, 16513 included) are
UNKNOWN at all times. No verdict is consumed, all rows are
adoption-pending scratch, WIN/LOSS adjudication belongs to the
chain owner, nodes/wall_s are df-pn bookkeeping.**

## What this kit does

The 108th kit pre-registered one total: the 16513 battery
(323M point, falsified outside [264M, 414M]). The next
measurement candidates in the run order - the 13758 gate battery
(50 rows) and the 14103 WIN-11 / LOSS-40 sets - had per-row
anchors but no total pre-registration. This kit closes that gap
BEFORE any measurement host runs, so the falsification bands
exist on the record first.

For each set the kit:

1. re-verifies every input's git blob sha1 (16 checks; the
   shared inputs are the 111th's fetch-back list, plus the
   battery input artifacts newly registered this host:
   manifest-13758, manifest-14103, notes-14103, r580/r628
   input CSVs);
2. rebuilds the published model from the 36 clean pairs (OLS
   1.1229/-0.01657, Theil-Sen 1.1195/-0.01634, LOO envelope
   0.0191 - all reproducing the published values);
3. anchors the row sets across four artifacts (input manifest,
   ledger, premeasure CSV, worklist facts) on keys, legal
   conditions and basis - zero mismatches;
4. pre-registers, per set, an expected total with four
   uncertainty layers (bootstrap fit-CI under three RNG
   algorithms, fit-LOO, all-same-sign row-residual worst case,
   estimator OLS-vs-TS layer), an envelope band, and a
   falsification threshold at point +/- 2x the row-residual
   envelope x sum(thirds);
5. prints the full per-row table (third, pred_gate, per-row
   band) so that ANY decisive subset of a set can be scored
   post hoc, not just the full 50/11/40-row total.

## Pre-registered numbers (planning predictions, not evidence)

- **13758 battery, 50 rows** (sum thirds 289.9M): expected
  total **250.2M** (OLS 250.19M, TS 250.23M), envelope band
  **[244.6M, 255.7M]**, FALSIFICATION outside **[239.1M,
  261.3M]**. Largest row r597 pred 12.83M; r580 checkpoint pred
  2,206,495 (band [2158498, 2254493]).
- **14103 WIN, 11 rows** (sum thirds 136.4M): expected total
  **116.0M** (OLS 116.00M, TS 116.04M), envelope band
  **[113.4M, 118.6M]**, FALSIFICATION outside **[110.8M,
  121.2M]**. 30M pre-reserved rows r608 (pred 23.75M) and r617
  (pred 15.74M).
- **14103 LOSS, 40 rows** (sum thirds 282.0M): expected total
  **242.2M** (OLS 242.18M, TS 242.24M), envelope band
  **[236.8M, 247.6M]**, FALSIFICATION outside **[231.4M,
  253.0M]**. 30M pre-reserved row r611 (pred 17.00M);
  cap-conditional r616/r644 (point < 15M, LOO-hi > 15M).
- **Fresh 648/650** (no premeasure): heuristic third 6780970
  -> ledger pred 5,847,025 each; per-row scoring uses the
  108th's published 14103 class-history band (point 6.32M,
  q10-q90 [3.63M, 17.09M]). NO total pre-registration: the
  thirds are heuristic, not measured.

A capped/INDET row is excluded from a decisive-subset sum, not
scored. The falsification thresholds are falsifiable planning
predictions about df-pn bookkeeping totals only; breaching one
falsifies the transcription or the model, never decides a
verdict.

## Negative controls

A (tampered r580 third -> caught by the per-row ledger anchor),
B (tampered manifest legal -> caught by the 4-artifact
cross-check), C (largest battery row's third x3 -> total moves
outside the falsification band) all fire. Layering stated
honestly: small-row tampering is the per-row anchor's layer,
wholesale/large-row tampering the total's layer.

## Verdict-neutral statement

These pre-registrations qualify planning predictions only; they
are not evidence about any verdict. The 11x11 empty board remains
UNKNOWN.

## Reproduction

```sh
python3 research/experiments/n11-gate-battery-preregistration-one-hundred-twelfth-host/scripts/gate-battery-preregistration-one-hundred-twelfth-host.py <repo_root>
```

Inputs are blob-verified before analysis (16 git blob sha1
checks). Output: `output/gate-battery-preregistration.txt`
(md5 `5ede1d61566025a347c6f9af81952ba5`), deterministic across
runs. Session verifications are recorded in
`output/audit-logs.txt`.
