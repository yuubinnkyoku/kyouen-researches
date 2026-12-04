# 2026-12-04 n11 112th host kit 2 (audit-only): falsifiable gate-battery total pre-registrations for the 13758 battery and the 14103 WIN/LOSS sets

Host: 112th long-term-lane execution, second kit of the session.
Audit-only profile (no compiler toolchain, no git binary, direct
network 403, python3 only, GitHub via the connector API).
Session-start HEAD `cc205fd2`; kit 1 of this session (111th
second-host verification + RNG-algorithm robustness) published at
`c50cb407`.

**Epistemic state (unchanged): standard 11x11 empty board UNKNOWN. 19
roots, two-stone root {60,27}, third move {100,108}, and every closure
class (12643, 13758, 14103, 16513 included) are UNKNOWN at all times.
No verdict consumed, all rows adoption-pending scratch, WIN/LOSS
adjudication belongs to the chain owner, nodes/wall_s are df-pn
bookkeeping.**

## What was done

The 108th kit pre-registered exactly one total (16513: 323M point,
falsified outside [264M, 414M]). The next measurement candidates in
the run order - 13758 gate battery 50 rows, 14103 WIN 11 rows, 14103
LOSS 40 rows - had per-row anchors but no total pre-registration.
This kit closes that gap BEFORE any measurement host runs, published
as
`research/experiments/n11-gate-battery-preregistration-one-hundred-twelfth-host/`
(script md5 `eff0d904`, output md5 `5ede1d61`, deterministic,
FAILURES: 0):

1. **Input integrity**: 16/16 git blob sha1 checks exact. Shared
   inputs are the 111th's fetch-back list (second-host verified in
   kit 1); newly registered this host: manifest-13758 (blob
   `8007ff53`), manifest-14103 (blob `5f471073`), notes-14103
   (blob `6fc37726`), r580/r628 input CSVs (shared blob
   `bfaa04c5`).
2. **Row-set anchoring**: 13758 battery 50 rows and 14103 measured
   51 rows agree on keys/legal/basis across four artifacts (input
   manifest, ledger, premeasure CSV, worklist facts), 0 mismatches;
   notes-14103 matches the premeasure CSV on all 51 verdict rows;
   r580/r628 input spot checks pass; 606-cell ledger anchor and
   101-cell pred_gate anchor re-verified exactly.
3. **Model rebuild from raws** (6th structural rebuild in the
   chain): OLS 1.1229/-0.01657, Theil-Sen 1.1195/-0.01634, LOO
   envelope 0.0191 - all reproduce the published values.
4. **Total pre-registrations** (planning predictions, falsifiable,
   NOT evidence about any verdict):
   - 13758 battery 50 rows (sum thirds 289.9M): expected 250.2M
     (OLS 250.19M, TS 250.23M), fit-CI [249.50M, 250.83M] (MT)
     with LCG64/SplitMix64 variants within 0.03M, fit-LOO
     [250.03M, 250.38M], all-same-sign worst +/-5.54M, envelope
     band **[244.6M, 255.7M]**, FALSIFICATION outside
     **[239.1M, 261.3M]**. Largest row r597 pred 12.83M; r580
     checkpoint pred 2,206,495.
   - 14103 WIN 11 rows (sum thirds 136.4M): expected 116.0M,
     fit-LOO [115.84M, 116.17M], worst +/-2.61M, band
     **[113.4M, 118.6M]**, FALSIFICATION outside **[110.8M,
     121.2M]**. 30M pre-reserved r608 (23.75M) / r617 (15.74M).
   - 14103 LOSS 40 rows (sum thirds 282.0M): expected 242.2M,
     fit-LOO [241.98M, 242.41M], worst +/-5.39M, band
     **[236.8M, 247.6M]**, FALSIFICATION outside **[231.4M,
     253.0M]**. 30M pre-reserved r611 (17.00M); cap-conditional
     r616/r644 (point < 15M, LOO-hi > 15M).
   - Fresh 648/650: heuristic third 6780970 -> ledger pred
     5,847,025 each; per-row scoring via the 108th's published
     class-history band (point 6.32M, q10-q90 [3.63M, 17.09M]);
     NO total pre-registration (thirds heuristic, not measured).
   Full per-row tables (101 rows: third, pred_gate, per-row band)
   are in the published output, so any decisive subset can be
   scored post hoc; a capped/INDET row is excluded from a subset
   sum, not scored.
5. **Negative controls**: A (tampered r580 third -> per-row ledger
   anchor), B (tampered manifest legal -> 4-artifact cross-check),
   C (largest battery row third x3 -> total outside the
   falsification band) all fire. Layering stated honestly:
   small-row tampering is the per-row anchor's layer,
   wholesale/large-row tampering the total's layer.

## Honest observations

- The first run of this host's script reported FAILURES: 3, all
  draft-script convention bugs caught by the kit's own checks
  before publication: (1) TS intercept used the upper-middle
  intercept instead of the published average-of-middle-two
  convention; (2) the notes-14103 parser expected lines to start
  with "r" but the file starts with the bare row number, so 0/51
  rows parsed; (3) the bootstrap unpacked ols() as (slope,
  intercept) instead of (intercept, slope), inflating the fit-CI
  to ~20x the point. All fixed; the fixed script reproduces the
  pre-computed pre-registration numbers exactly. The check
  discipline did its job on its own author.
- An earlier draft of control C tampered a small row (r545) and
  correctly did NOT fire - a single small-row error sits inside
  the total's threshold by design; that is the per-row anchor's
  layer. The control was retargeted to the largest row and the
  layering is stated in the output rather than hidden.
- TS point totals moved 0.05-0.06M vs the pre-computation in the
  session notes (250.29M -> 250.23M etc.) purely because of the
  intercept-convention fix; the bands and falsification
  thresholds are unchanged and the estimator layer (OLS vs TS)
  covers the difference by design.

## Next candidates (measurement host pending, run order unchanged)

1. 529-544 measurement (12643 complete).
2. 13758 gate battery 50 rows (r580 checkpoint pred 2,206,495,
   band [2158498, 2254493]; total now pre-registered).
3. 14103 WIN 11 rows (30M pre-reserved for 608/617; total now
   pre-registered).
4. 14103 LOSS + fresh 648/650 (total now pre-registered for the
   40 measured rows).
5. 16513 651-703 (total [264M, 414M] pre-registered by the
   108th; >414M falsifies the transcription).

**Standard 11x11 empty board: UNKNOWN. No verdict is consumed; all
rows are adoption-pending scratch; WIN/LOSS adjudication belongs to
the chain owner; nodes/wall_s are df-pn bookkeeping.**
