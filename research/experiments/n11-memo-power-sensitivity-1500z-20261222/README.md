# n11 memo-power (TT size) sensitivity â 1500z session, 2026-12-22

## Epistemic state (read first)

- 11x11 empty-board weak solution: **UNKNOWN**. This kit does not change that.
- This kit **consumes no verdicts** and adjudicates nothing. The four classes
  measured here (45072, 309954, 162806, k18cal) are already-solved classes
  (3 WIN children of the battery era + the k18cal LOSS bracket); their
  verdicts are re-emitted engine outputs, not new adjudications.
- No `check.py` run is included in this kit. This session's convention:
  the sensitivity measurement is a performance characterization of the
  pinned engine, not a certificate artifact; the underlying pw22 lineage
  rows it builds on are already check.py-covered in their own kits.
- **Lineage compatibility: pw != 22 rows are NOT lineage rows.** All
  certificate/lineage production remains at memo-power 22. The pw21/pw23
  runs exist only to characterize TT-size sensitivity.

## What was measured

`third_impl.js` (sha256 pinned in MANIFEST-sha256, identical to the engine
pinned in `n11-battery-winchildren-xcheck-1500z-20261222`) is run with
`--memo-power` in {21, 23} on the four input classes, and compared against
the published pw22 baselines (this kit, `output/baselines-pw22.csv`, all
four rows sourced from the xcheck kit's byte-exact xcA=xcB pairs and the
k18cal bracket PASS row).

The jsreplay gate replica is **not** measured: it hard-caps memo at 2^22
via `Math.min(memo, 22)` and cannot be sized up. Only `third_impl.js` has a
variable memo-power.

Class selection rationale: three battery-era WIN children spanning small
(45072, 92 legal), medium (309954, 90 legal) and large (162806, 100 legal,
solved at cap 30M) solved roots, plus the k18cal LOSS bracket (88 legal,
cap 15M) as a LOSS-side data point.

## Results

| key | cap | pw22 exp (baseline) | pw21 exp (Î%) | pw23 exp (Î%) | pw23 ttOv (Î%) |
|---|---|---|---|---|---|
| 45072 | 15M | 7,042,124 | 7,520,026 (+6.79%) | 6,879,847 (â2.30%) | â92.4% |
| 309954 | 15M | 5,262,380 | 5,572,805 (+5.90%) | 5,213,943 (â0.92%) | â97.9% |
| 162806 | 30M | 20,816,244 | 22,781,241 (+9.44%) | 18,902,758 (â9.19%) | â36.7% |
| k18cal | 15M | 3,206,199 | 3,318,815 (+3.51%) | 3,203,817 (â0.07%) | â99.6% |

Full rows: `output/raw/sensitivity-rows.txt`; deltas: `output/summary.csv`.

## Findings

1. **Verdict invariance.** Verdicts are identical across pw in {21, 22, 23}
   for all four classes (WIN 45072/309954/162806, LOSS k18cal): 12/12
   including the published pw22 rows. A soundness data point for the
   fail-closed slab TT: shrinking the TT by half or growing it 2x does not
   flip any measured verdict.
2. **The search is not overwrite-bound.** At pw23, ttOverwrites collapse
   (â36.7% to â99.6%, k18cal down to 253 total) yet expansion reduction is
   only 0.07%â9.19%. Overwrites at pw22 are mostly benign re-derivation,
   not lost work. Conversely, halving the TT (pw21) costs only
   3.5%â9.4% more expansions.
3. **Larger, deeper-solved roots benefit most from pw23.** 162806 (solved at
   30M cap) gains â9.19% expansions; the small roots gain â¤2.3%.
4. **Operational consequence.** pw22 (4M-entry TT) remains adequate for the
   current class sizes; a memo-power bump to 23 is a modest (~2â9%)
   expansion saving available for large roots if memory allows, and is
   *not* required for soundness. No change to lineage defaults is proposed
   by this kit.

## Reproducibility

```
bash scripts/run_sensitivity_1500z.sh
```

Single core, ~212 s total (8 runs). The script sha-pins `third_impl.js`
against the published MANIFEST pin and exits non-zero on drift. Each run is
a separate fresh process. Deterministic counters (verdict, expansion,
ttHits, ttOverwrites, hash, quads, memoPower) are byte-exact across
reruns; the wall-seconds field varies by run (observed 9.99â62.33 s per
run in the reproduction pass vs 10.02â61.60 s recorded here).

## Timeline (honest)

- 15:48Z â engine sha pin verified against published MANIFEST; measurement
  runs started (pw21, then pw23, sequential, 1 core).
- 15:52Z â 8/8 runs clean; summary deltas computed against published pw22
  baselines.
- 15:5xZ â runner script had a sed quoting bug (`s/^/$kid,pw$pw,)`); fixed
  to `s/^/$kid,pw$pw,/` before any publish; full 8-run reproduction pass
  then completed with counter-exact rows (only wall-seconds differ).
