# scratch/a42-classify-round32

Task-155 round32 scratch: exhaustive classification of the canonical a42
restricted trade (`R=T42⊂S0`, `D=S0\R` eight lines) against the tracked
1176-spread pack, plus all-solutions enumeration for fixed `y=T`.
Read-only tracked inputs; no commits/tracked edits; total footprint <0.5 MB.

## Headline results

- `D=[0,57,126,188,250,263,325,387]`.
- Tracked spreads containing `D`: `[2,4,8,13]`; index 8 is `S0` itself, and
  the non-S0 partners `[2,4,13]` have `V∩S0=D`, `|V\S0|=42`:
  `V2→c5 (highs_A)`, `V4→c2 (canonical CP-SAT A)`, `V13→c0`; each
  `A_c∪D` equals the tracked spread exactly and passes `common.verify`
  (`ok`, partial spread, hist `{0:64,1:336}`, indecomposable).
- CP-SAT `SearchForAllSolutions`, fixed `y=T`, corrected round31 direct model:
  status **OPTIMAL**, **exactly 3** solutions `x`, **0 extras**, all valid on
  all 8 directions; 0.080 s solver wall, 1 conflict, 1852 branches. Mapping to
  lines gives exactly `[V2\S0, V4\S0, V13\S0]`.
- Seeds 1..8: same complete result and same unordered set of 3 `x` sets.
- Independent pure-Python exact-cover DFS (own F49 arithmetic, no OR-Tools):
  246 vars → 120 forced zero → 126 vars, 384 rows → 336 three-term exact-one
  rows, each variable covers 8 rows; exhaustive DFS (194 nodes) finds the same
  **3** solutions and validates all original 384 equations.
- All 875 intersection-8 partners of S0 grouped by `D=S0∩V`: **350** classes,
  class-size histogram `{2:175, 3:175}`; fixed `D` class is `[2,4,13]`.
  Grouping **all 1175 non-S0 spreads** gives 400 distinct intersections and
  `{2:175, 3:175, 6:50}`: the extra 300 one-line partners form 50 singleton
  classes of size 6. (So the lead's 400/hist is reproduced for all 1175;
  strictly the 875 eight-line partners give 350/`{2:175,3:175}`.)
- Global tracked counts reproduced: pair hist `{1:176400,8:514500}`; ordered
  intersection-8 pairs 1,029,000; unordered 514,500; distinct 42-line sides
  411,600; distinct unordered side pairs 514,500; 875 intersection-8 partners
  for each of 1176 spreads.

## Files

| file | role |
|---|---|
| `REPORT.md` | full report: methods, tables, evidence, scope/limits |
| `scripts/cpsat_enum.py` | CP-SAT all-solutions fixed-`y=T` enumeration, exact validation, extras capture |
| `scripts/tracked_classify.py` | tracked pack/S0/D classification, geometry reconstruction and line mapping, `common.verify`, partner classes, global counts |
| `scripts/independent_enum.py` | independent F49 + exact-cover bitmask DFS exhaustive enumeration |
| `results/cpsat_enumeration.json/.out` | primary CP-SAT run: model, status, 3 `x` solutions, counts, verdict |
| `results/tracked_classification.json/.out` | full tracked classification and certificates |
| `results/independent_enumeration.json/.out` | independent enumeration and CP-SAT set comparison |
| `results/cpsat_seed_stability.json` | seeds 1..8 identical unordered solution set |
| `results/cpsat_seed_runs/` | raw seed 1..8 runs/logs |

## Reproduce

```powershell
python scratch/a42-classify-round32/scripts/cpsat_enum.py --time-limit 120 --max-solutions 100000 --workers 1 --seed 1
python scratch/a42-classify-round32/scripts/tracked_classify.py
python scratch/a42-classify-round32/scripts/independent_enum.py
```

Run order matters only for `tracked_classify.py`, which loads the CP-SAT
result JSON. All scripts write only under this scratch directory and read
tracked files read-only. See `REPORT.md` for exact hashes, line lists,
definitions, and limitations.
