# alt-round17 — B_pseudo normalizer orbit closure (scratch)

Round17 research teammate artifacts. Headline: the explicit symplectic
normalizer subgroup of order 5376 acts on the tracked old1428 B_pseudo-fixed
2-covers with 18 orbits (`14x672 + 4x168`) = **10080 distinct covers**
(old1428 + 8652 new).  This exactly matches the independent exhaustive C
census total10080 relayed by the lead, so the B-fixed family is fully
classified as normalizer transports of old1428.  All 10080 verified: profiles
only `H_A=4032, H_B=3024, Y0_type=3024`; Y0 overlap min5/max51; fixed-line
counts only f=2 (all Y0_type) and f=4.

See [REPORT.md](REPORT.md) for matrices, evidence and limits.

- `src/build_system.py` — rebuild 204-var 200-row quotient.
- `src/centralizer.py` — solve `MB=+/-BM`, sample symplectic elements.
- `src/orbits.py` — exact matrix closure (order5376), line permutations,
  18-orbit BFS from old1428.
- `src/analyze_orbits.py` — verify all10080, exact profiles/Y0 overlaps.
- `src/sat_enum.py`, `src/cpsat_enum.py`, `src/linear_rank.py` — abandoned
  fast-enumeration probes and GF(2)/mod-p rank check (rank113).
- `out/` — B_system, group, orbit closure masks, per-cover analysis,
  results_summary.json, f-stratum probe logs.

No tracked edits, no commits; total size ~4.3 MB.  Search/limits: SAT/CP-SAT
enumeration incomplete; f=0,6,8 first-model probes timed out; exact total is
from the independent C worker as relayed by lead, not reproduced here.
