# f7-module-round34 (task-161, scratch only)

See [REPORT.md](REPORT.md) and [results/summary.json](results/summary.json).

One-line: exact F7 linear algebra on the tracked W(3,7) trade kernel shows
`E ⊂ K ⊂ E⊥`, `E⊥ = K + rowspace(N)`, `E = K ∩ K⊥ = rad(K)` (E dim140 totally
isotropic), quotient `K/E` dim35 is an **absolutely irreducible** F7
PSp(4,7)-module (generated matrix algebra rank1225=35²), each transvection has
order7, trace0, Jordan partition `5+4²+3³+2⁴+1⁵`; w25 is non-lifted with
value distributions reproduced for literal known10080 / orbit39000 / K3550
A1–A3; 35-coordinate quotient fingerprints inject on each sampled set; K3430
D rows give 1620 distinct nonzero classes spanning the 35-dim quotient,
disjoint from all 10080 known-difference classes (which span only19 dims).

Files: `scripts/01_dual_fingerprints.py`, `scripts/02_psp_quotient.py`,
`results/dual_fingerprints.json`, `results/psp_quotient.json`,
`results/summary.json`, `results/bases_f7.npz`, `results/01_run.log`,
`results/02_run.log`. No tracked edits or commits.
