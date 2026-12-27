# Round28 spread-pairs (task-131): internal spread-partition census of known10080

Scratch-only work for task-131; **no tracked edits or commits**. All outputs
stay under `scratch/spread-pairs-round28/` (~4.4 MB, well below 200 MB).

## Result in one line

**Exhaustive negative:** all 10080 tracked known10080 2-covers have a
**connected, simple, 8-regular, triangle-free line-intersection graph with an
explicit odd 5-cycle**, hence none is bipartite, **0 covers are decomposable
into two spreads, 0 internal spreads S exist, and 0 spread pairs exist**.
Because there is no internal spread S, the conditional disjoint-partner-spread
enumeration branch was not launched.

## Files

- `REPORT.md` — proof of the equivalence, exact census tables, certificates,
  provenance, verification and limits.
- `results_summary.json` — compact machine-readable summary (census + independent
  verification + verdict).
- `src/census.py` — first exact pass: builds G_s from the 400 point pairs and
  runs BFS components/2-colouring, odd-cycle-witness extraction and check,
  degree check, full orientation subset-sum DP (used only if a cover is
  bipartite), and spread/partition tallies. ~15.5 s.
- `src/verify.py` — independent second pass: builds the full line-meeting
  matrix from the point pencils, induced adjacency via bitmasks, bitset flood
  fill, an independent bitset 2-colouring with conflict certificate,
  triangle-free check, stored-witness geometry check, and a networkx
  `is_bipartite` / `is_connected` check for every cover. ~34 s.
- `out/census_summary.json` — census aggregates (from `src/census.py`).
- `out/census_per_cover.json` — per-cover record for all 10080: mask, component
  sizes, bipartite flags, odd 5-cycle line witnesses, profile, old1428 flag.
- `out/independent_verify.json` — independent pass aggregates + three sample
  verified geometry 5-cycles.
- `out/internal_spreads.json` — `{}` (zero internal spreads).
- `out/census_run.log`, `out/verify_run.log` — stdout of the two runs.

## Reproduce (from repo root)

```powershell
python scratch/spread-pairs-round28/src/census.py
python scratch/spread-pairs-round28/src/verify.py
```

Requires the tracked W(3,7) geometry helper
`research/experiments/w37-3ovoid-plane-20261205/wplane.py` and `networkx`
(3.7 used here) for the independent verifier. Read-only inputs are the tracked
round17 closure
`research/experiments/w37-bfixed-normalizer-closure-round17-20261226/out/orbit_closure.json`
and its `analysis_orbits.json`.
