# two-color-round7 (task-24)

**Outcome: NO CANDIDATE FOUND — no disjoint pair of W(3,7) 2-covers was found
and no local-search state reached E=0. CP-SAT was UNKNOWN after 300 s.**
No non-existence claim; no tracked edits/commits/pushes. Scratch size ~2.4 MB.

Read [REPORT.md](REPORT.md) for full methods, exact statuses, energies, logs and limits.
Machine-readable aggregate: [output/summary.json](output/summary.json).

Quick facts:

* Direct coupled CP-SAT (800 BoolVars, per-point sum_X=sum_Y=2, x_l+y_l<=1,
  redundant cardinalities, symmetry x_0=1 valid for existence by verified
  Sp(4,7) line transitivity): **UNKNOWN at 300.239 s**, 12 workers, seed 1,
  921,543 conflicts, 3,407,351 branches, 103,727,820 propagations. No solution.
* Own C coupled engine `twocolor.c` (state 0/X/Y, energy
  `sum_p[(LX-2)^2+(LY-2)^2]`, E=0 iff disjoint 2-cover pair; same-colour swaps,
  cross-colour swaps, general add/remove/recolour; tabu): incremental energy
  agreed with full rebuilds; all saved best states recomputed independently.
  Closest overlay seeds from the two known overlap-2 pairs have E=16
  (sizes 100/98 or 99/99) and are local minima/plateaus with no improving balanced
  move. Greedy balanced 100/100 padding gives seeds down to E=24; 12 completed
  25 s balanced-tabu pilot runs reached best E=24 (9 improved their seed), final
  E drifted to 74..102. **No E=0, no candidate.**
* Anchored single-colour wave (tracked round-5 `ls.c` copied read-only, 10
  round-5-only anchor covers kept fixed, 25 s each): best I(Y)=414 (E_total=28);
  0 valid disjoint covers.
* Known-catalogue analysis: 75 unique known covers (H_A 49, H_B 15, Y0_type 11);
  minimum pairwise overlap **2** (six pairs <=3, all with Y0). Catalogue fact only.

Files: `geom.py`, `export_seeds.py`, `twocolor.c`, `batch_local.py`, `plan_runs.py`,
`run_single.py`, `ls_single.c`, `cpsat_direct.py`, `check_transitive.py`,
`output/` (logs, parsed results, CP-SAT console, transitivity, summary),
`candidates/NONE.md` (zero candidates; `CANDIDATES.jsonl` absent).
