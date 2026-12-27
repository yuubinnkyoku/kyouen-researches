# kernel-circuits-round33 (task-160, scratch only)

See [REPORT.md](REPORT.md). One-line result:

Spread-exchange trade vectors `v=1_U-1_V=1_R-1_A` (tracked1176 spreads,
1,381,800 oriented) span the full trade kernel `ker(N)` (dim 175) over
**F2, F3, F5, F13, F257 and Q**, but over **F7** they span only a
**140-dimensional** subspace (codim 35). An explicit 25-support mod-7 dual
functional `w` annihilates all 1,381,800 exchange vectors, yet
`w·D[0]=4 mod 7` for a tracked K3430 integer trade difference; 10079/10080
nonzero known B-fixed cover differences and all 1620 tracked K3430 `D` rows
are outside the exchange F7 span. Hence `7^35 | [K_Z:L_ex]` and the exchange
integer lattice is not `K_Z`; exact integer index/equality was not computed.

Files: `REPORT.md` (details), `results/*.json` (certificates),
`scripts/01..06` (reproducers). Scratch only; no commits or tracked edits.
