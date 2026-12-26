# asym-audit-round10 — asymmetric m4 covers among round9's 1670 new masks

Scratch-only audit (`task-41`), no tracked edits/commits.  See `REPORT.md` for
the full methods, proof, tables and limitations.

## Bottom line

* **164 of the 1670 round9 new m4 masks (82 complement pairs) have trivial
  automorphism group** on both the 200-vertex line-collinearity graph and the
  colored bipartite line-point incidence graph; hence trivial setwise
  stabilizer in `Aut(W(3,7))` (proof in REPORT §3).  These are certified
  genuinely asymmetric exact m4 covers, not fixed by any involution or other
  nontrivial collineation.
* Remaining census: 1340 masks order2 (670 pairs), 166 masks order4 (83 pairs),
  all exhaustive-complete.  Line-graph and colored-incidence orders agree on
  1670/1670 masks.
* The asymmetric masks are exactly the masks of ten new-only skew-CN profile
  classes `14,15,24,25,28,29,44,45,48,51`; Aut order is constant on each of
  the 76 true profile classes.  Trivial masks have Y0 overlap in [36,64].
* Ten detailed canonical witnesses (one per trivial class):
  `witnesses/witness_row{2,17,28,34,100,104,122,180,183,189}.json`.
  Row2 `0xeab89ccd...` (class44, ovY0 45) and row100 `0x1f6b0b5a...`
  (class24, ovY0 50) are the first highlighted witnesses.
* Independent NetworkX GraphMatcher full exhaustion by this worker confirms
  **8 of the 10** trivial-class representatives (classes
  14,15,24,25,28,29,44,45; counts 1 identity only) and an order4 cover
  (row15, count4), matching the custom enumerator.  NetworkX jobs for classes
  48/51 and the slow colored-bipartite NX exhaustion were stopped at timebox;
  all 1670 colored-bipartite counts are from our exhaustive custom IR.

## Key results files

| file | content |
|---|---|
| `results/summary.json` | authoritative totals, per-class table, 10 reps, all 82 trivial pairs |
| `results/class_census.json` | per true profile class: total/canonical/complement, Aut order, overlap range |
| `results/classification_all1670.tsv` | one row per mask: order tags, hex, true class, overlaps, Aut orders/nodes/times |
| `results/asymmetric_164_masks.jsonl.gz` | all 164 asymmetric masks: hex, sha256, 200 lines, class, overlap, Aut records |
| `results/asymmetric_164_hex.txt` | all 164 mask hex, one per line |
| `results/ir_scan_fixed.jsonl` | full raw classification with true class ids |
| `results/nx_row*_line.json` | completed independent NX line-graph checks |
| `witnesses/summary.json` | table of ten detailed witness files |

## Reproduce

```powershell
python scratch/asym-audit-round10/ir_scan.py            # ~575 s, 16 workers
python scratch/asym-audit-round10/fix_complement_classes.py
python scratch/asym-audit-round10/summarize.py
python scratch/asym-audit-round10/make_witness.py 17 180 100 28 122 2 183 34 104 189
python scratch/asym-audit-round10/nx_verify.py 2 line scratch/asym-audit-round10/results/nx_row2_line.json
```

Geometry is rebuilt from tracked
`research/experiments/w37-3ovoid-plane-20261205/wplane.py`; inputs are read
only from the tracked round9 experiment `w37-automorphic-switch-round9-20261226`.
Size of this scratch directory: ~4 MB.  No commits, no tracked edits.
