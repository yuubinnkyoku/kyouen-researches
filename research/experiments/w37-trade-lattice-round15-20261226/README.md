# trade-lattice-round15 (task-66, scratch only)

**Result: `[K_Z:L]=1` — known 1620 two-cover differences generate the entire integer kernel `K_Z=ker_Z(A)`.**

See [REPORT.md](REPORT.md) for the full proof/evidence and [results_summary.json](results_summary.json) for
machine-readable data. Files here are scratch/untracked; no tracked edits or commits.

Quick reproduction outline:

1. `python build_matrices.py` — builds `A` from tracked `wplane.build(7)` and validates all 1621 tracked
   masks as 2-covers; checks `A D^T=0`.
2. `python minors_gcd.py 20261226` — computes six exact 175×175 maximal minors of `D^T` via GMP Bareiss
   (`det_tool.exe`); their gcd is `G=11260921191492538648198114957579310560205790`.
3. `lattice_tool.exe rankmod data/DT.txt p` for every prime `p | G` gives rank 175 (table in REPORT).
   Hence the true gcd `d` of all maximal minors divides `G` but has no prime divisor, so `d=1`.
   `d = |tors(Z^400/L)| = [K_Z:L]` since `L⊆K_Z` and `K_Z` is primitive.
