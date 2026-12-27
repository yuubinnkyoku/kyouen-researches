# snf-lattice-round35 — task-165 (scratch only)

**Headline:** exact index **`[K_Z : L_ex] = 7^35`**, quotient **`K_Z/L_ex ≅ (Z/7)^35`**;
nonzero Smith invariants of the 1175×400 spread-difference generator matrix are
`1^140, 7^35` (plus 225 zeros). The 30 round34 c52 candidates additionally have **30/30
distinct F7^35 fingerprints**, with **0** collisions against literal10080, orbit39000, or
K3550 fingerprints; `w25` histogram `{0:6,1:7,2:3,3:1,4:4,5:4,6:5}`.

- Full proof, evidence, scope: [`REPORT.md`](REPORT.md)
- Part 1 certificate: [`results/c52_f7_fingerprints.json`](results/c52_f7_fingerprints.json)
- Part 2 certificate: [`results/index_snf_certificate.json`](results/index_snf_certificate.json)
- Compact rollup: [`summary.json`](summary.json)
- Reproducers: `scripts/01_fingerprints_c52.py`, `scripts/04_build_certificate.py`
  (plus `02_select_minor.py`, `03_sample_minors.py`, `det_tool.exe`, `rankmod_multi.exe`).

No tracked edits, no commits. Reads tracked round34 `bases_f7.npz` / `c52_outside_candidates.json`
and tracked spreads/N.npy read-only. Total scratch size ~3.3 MB.
