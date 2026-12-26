# neardefect-round10 (task-44)

Scratch-only round10 study of split defect and repair for round9 new m4 covers.
Read `REPORT.md` for full evidence; machine-readable summary is
`results_summary.json`.

Key facts:

- **No exact minimum split defect was proven.** CP-SAT (naive and tuned) gave
  only FEASIBLE incumbents with weak dual bounds, e.g. D=82 with bound D=8 on
  canonical idx0 after 25 s/8 workers.
- **Heuristic upper bounds only** from simulated annealing: intensive D=64..72
  on canonical idx0..3.  Partial scan of 241/835 canonical covers (indices
  0..240) gave D range 32..96, mean 76.99, median 78; four covers idx
  **35,128,190,229** reached **D=32 (E=16)** with loads {1:16,2:368,3:16}.
  These are best observed near-halves, not proven optima.
- **Repair produced one valid 2-cover** from idx1's near-half via CP-SAT
  exact-load model (30 s, 8 workers): 100 lines, all 400 loads exactly 2,
  Hamming distance 158 from H0, `|H cap C|=47`, `|H cap H0|=21`.  Its profile
  is known H_A, overlap Y0 = 28, not directly in known1428 or round6 files,
  but a random Sp-transvection walk hit a known1428 mask at step 251,226.
  Hence it is an **existing pseudo-involution orbit member, not new**, not
  disjoint from Y0, and not a split of C.
- Local search over all 400 lines from idx1 H0 reached P=D=48 in 7 s but no
  P=0 cover; bounded negative only.  Repair of the D=32 covers was not run
  before wrap-up.

Files:

- `defect_scan.py`, `cpsat_v2.py`, `maxsat_probe.py`, `rc2_tiny.py`: CP-SAT /
  MaxSAT defect formulations and probes (`bench8.jsonl`, `cpsat_probe.jsonl`).
- `local_defect.py`, `batch_sa.py`: SA upper-bound search
  (`sa_long4.json`, `sa_intensive4.json`, `sa_bench4.json`,
  `canonical835_sa_fixed.jsonl`).
- `repair_cpsat.py`, `repair_ls.py`: repair attempts (`repair_cpsat.jsonl`,
  `repair_ls_summary.jsonl`).
- `check_2cover.py`, `membership_check.py`, `sp_membership.py`: independent
  load/profile/Y0/membership checks.
- `pseudo1428_reconstruct.py`, `pseudo1428_masks.json`: scratch reconstruction
  of tracked known1428 masks (adapted from anchored2 `pseudo1428.py`; no
  tracked writes).
- `transvections_2400x400.npy`: byte-exact copy of the peer scratch table used
  for the Sp-walk membership test.
- `summarize.py`, `make_summary.py`: aggregation scripts.

All files are new under `scratch/neardefect-round10` (~2.24 MB), no commits,
no tracked edits.
