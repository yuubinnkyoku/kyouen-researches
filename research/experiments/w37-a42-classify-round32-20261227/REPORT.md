# Round32 task-155 report: exhaustive fixed-`y=T` classification for the canonical a42 trade

## 0. Bottom line

For the canonical restricted a42 trade of K3541 (`S0` = tracked spread index 8,
`R=T` its 42-line subset, `D=S0\R` the remaining 8 lines):

1. **Tracked spreads containing `D`**: all are `[2, 4, 8, 13]`. Index 8 is `S0`
   itself (`S0\S0` empty). The other three are the partner class
   `[2, 4, 13]`, all with `V∩S0=D` and `A=V\S0` of size 42:
   - `V=2`: `A=A_c5` (identical to the tracked `highs_A` side),
   - `V=4`: `A=A_c2` (identical to the tracked canonical CP-SAT `A` side),
   - `V=13`: `A=A_c0` (the third analytic side).
   Each `A_c∪D` is **exactly** the corresponding tracked 50-line spread.
2. **CP-SAT enumeration of all fixed-`y=T` solutions `x`**: complete
   (`OPTIMAL`, `enumerate_all_solutions=True`, 1 worker, seed 1), solver wall
   **0.080 s**, 1 conflict, 1852 branches, **exactly 3 solutions**, 3 distinct
   `x` sets, all valid on all 8 directions, **0 extras**. Mapping `x` through
   the tracked geometry gives exactly the three tracked sides `V\S0` above.
   Seeds 1..8 all returned the same unordered set of 3 solutions.
3. **Independent cross-check**: a pure-Python exact-cover DFS with its own F49
   arithmetic (no OR-Tools/tracked solver code) reduced the 246 variables and
   384 equations to 126 variables and 336 three-term exact-one rows, and
   exhaustively found the same **3** solutions (194 nodes, 0.062 s).
4. **Partner grouping (definition nuance)**: the 875 eight-line partners of S0
   give **350** distinct `D` sets with class-size histogram `{2:175, 3:175}`;
   the fixed `D` class has size 3. The counts **400 distinct intersections and
   `{2:175, 3:175, 6:50}`** refer to **all 1175 non-S0 tracked spreads**
   grouped by `S0∩V`: the extra 300 one-line partners form 50 singleton
   classes of size 6.
5. **Global counts reproduced**: pair histogram `{1:176400, 8:514500}` on
   690900 pairs; ordered intersection-8 pairs 1,029,000; unordered 514,500;
   distinct 42-line sides 411,600; distinct unordered side pairs 514,500;
   every one of the 1176 spreads has 875 intersection-8 partners.

No commits and no tracked edits. All new files are under
`scratch/a42-classify-round32` (about 0.35 MB).

## 1. Inputs, integrity, and geometry reconstruction

Read-only tracked inputs:

| input | sha256 |
|---|---|
| `research/experiments/w37-spread-pack-round6-20261226/exactcover_all.json` | `1a9720d0bc308764aa87daf88102d92608e9e1d356a4dcb408d77776dd1f11d9` |
| `research/experiments/w37-a42-restricted-trade-round31-20261227/witness_lines.json` | `18f6bcfc0b082f03b91d8430c98ba0b9260c5322018231dbad99f9e0db6a19cd` |
| `research/experiments/w37-a42-restricted-trade-round31-20261227/analytic_family.json` | `4324cb14611e82f72daf5751226c7a20756ee9659c8ff6df6b583ecfdd228294` |

`tracked_classify.py` checks `exactcover_all.json`: `n_spreads_found=1176`,
`all_verified_spreads`, `all_sizes_50`, `enumeration_complete` all true; every
spread has 50 distinct lines; all 1176 sets are distinct; the tracked flattened
hash `sha256_sorted_spreads` is recomputed and matches
`be36bd1ca1eaa22c99d25d5ddd59a48642823866ac0ec816246a108fd4794cbc`.

Geometry is reconstructed from the tracked `wplane.build(7)`/round31
`common.get_geom()` (400 lines, order verified equal):

- `F49=F7[w]/(w²-3)`, `λ(x0+x1 w)=x0+x1`, `T=F49\H` with `H=ker λ`, size 42.
- `t ↦ L_t` is reconstructed from `T`; the resulting 42 lines equal
  `witness_lines.json` `R` exactly.
- `S0 = {L_t : t∈F49}∪{L∞}` is reconstructed and equals tracked spread
  **index 8** exactly. `L∞=0`, `L0=57`, neither is in `R`.
- All 246 nonsingular cells `(s,a)` map injectively to 246 distinct non-S0
  tracked lines under `φ_{a,s}(x)=a x+s x^7` and the tracked `Tmap`.

Fixed sets:

- `R` (42): `[67,77,80,90,93,103,106,116,129,139,142,152,155,165,175,178,191,201,204,214,224,227,237,240,253,273,276,286,289,299,302,312,322,335,338,348,351,361,371,374,384,397]`
- `D=S0\R` (8): `[0, 57, 126, 188, 250, 263, 325, 387]` (contains `L∞=0`,
  `L0=57` plus six lines).

## 2. Tracked spreads containing D and the analytic sides

There are **4** tracked spreads containing all 8 lines of `D`:

| tracked index | `|V∩S0|` | `|V\S0|` | matching analytic side | note |
|---:|---:|---:|---|---|
| 2 | 8 | 42 | `c=5` | `A=V\S0=A_c5=highs_A`; `A∪D=V` |
| 4 | 8 | 42 | `c=2` | `A=V\S0=A_c2`=canonical CP-SAT `A`; `A∪D=V` |
| 8 | 50 | 0 | none | `S0` itself; `V\S0` empty, not a trade side |
| 13 | 8 | 42 | `c=0` | third analytic side; `A∪D=V` |

Thus `[2,4,13]` are exactly the non-S0 tracked spreads with `V∩S0=D`; all
three pairs among them intersect in exactly 8 lines (their common `D`).

For each `c∈{0,2,5}`, the `A_s` parameter sets from `analytic_family.json`
were mapped independently to tracked lines and matched the stored analytic
line lists, `witness_lines.json` (`c=2` = `A`, `c=5` = `highs_A`), and
`V_c\S0`. Each `V_c=A_c∪D` is exactly a tracked spread, and a direct geometry
check confirms it is a genuine spread: 50 lines pairwise skew covering all
400 points.

`common.verify(A_c,R)` (the tracked round31 verifier) for all three `c`:
`ok=true`, `a=42`, `sizes=[42,42]`, `equal_incidence=true`,
`incidence_hist={0:64, 1:336}`, `partial_spread=true`, `n2=0`,
`disjoint=true`, `distinct_each=true`, `bipartite_edges=336`,
`component_sizes=[[42,42]]`, `indecomposable=true`, both gamma matchings true.
Full outputs are in `results/tracked_classification.json`.

The three `A` line sets (also in the JSON):

- `c=0` / `V=13`: `[68,72,83,87,98,102,111,115,130,134,145,149,158,162,173,177,192,203,205,216,220,231,235,239,259,267,278,282,293,297,306,310,321,336,340,344,353,364,368,372,383,398]`
- `c=2` / `V=4`: `[66,75,84,86,95,104,108,117,128,137,146,148,159,168,170,179,190,199,210,212,221,230,232,241,254,272,274,283,292,301,305,314,316,334,343,345,356,358,367,376,385,396]`
- `c=5` / `V=2`: `[65,73,81,89,97,105,110,118,127,135,143,151,156,164,172,180,196,197,209,217,218,226,234,242,255,271,279,287,288,296,308,309,317,333,341,349,354,362,370,378,379,395]`

## 3. CP-SAT all-solutions enumeration for fixed `y=T`

Model (`scripts/cpsat_enum.py`, OR-Tools `9.15.6755`), exactly the corrected
round31 direct model with `k=6` all-one histogram and `y` fixed to `T`:

- 246 Boolean `x[s,a]`, `s∈{1..6}`, `a∈F49\sμ8` (41 nonsingular cells/class).
- Six class rows `Σ_a x[s,a]=7`, one per `s`.
- For every `t∈F49*` (48) and `u∈μ8` (8): 384 rows
  `Σ_{s: t-su∈VALID[s]} x[s,t-su] = 1[t∈T]`.
  There are 48 zero-RHS rows (`t∉T`) and 336 one-RHS rows; original length
  histogram `{5:336, 6:48}`. No objective.
- `CpSolver.parameters.enumerate_all_solutions=True`,
  `num_search_workers=1`, `random_seed=1`,
  `max_time_in_seconds=120`, solution cap 100000.

Primary run (`results/cpsat_enumeration.json`, `.out`):

| quantity | value |
|---|---|
| status | `OPTIMAL` (all-solutions search completed; timeout/cap not hit) |
| solutions | **3** (distinct `x` sets: 3, duplicates: 0) |
| matched analytic `c` | `c=5`:1, `c=2`:1, `c=0`:1 |
| extras not matching `c∈{0,2,5}` | **0** |
| multiset validation on all 8 `u` | 3/3 ok, failures none |
| solver wall | 0.0800263 s (0.101637 s including model build) |
| conflicts / branches | 1 / 1852 |

Mapping each CP-SAT `x` to tracked lines via the injective cell→line map:

| CP-SAT solution (primary seed-1 order) | analytic `c` | tracked `V=A∪D` | `A=V\S0` exact | `common.verify` |
|---:|---:|---:|:---:|:---:|
| 0 | 5 | 2 | true | ok |
| 1 | 2 | 4 | true | ok |
| 2 | 0 | 13 | true | ok |

All three mapped `A` sets satisfy `common.verify(A,R)` with the same
`ok/partial/hist` values as section 2. The set of solver `A` line sets
**equals** `{V\S0 : tracked V with V∩S0=D}`. No extra solution exists for this
fixed `T`.

Stability (`results/cpsat_seed_stability.json`): seeds 1..8 each completed with
`OPTIMAL`, 3 solutions, 0 extras, all valid, branches 1852, conflicts in
`{1,2}`, solver wall 0.064–0.091 s; the unordered set of three `x` solutions
was identical every time (only enumeration order varied). Raw runs are under
`results/cpsat_seed_runs/`.

## 4. Independent pure-Python exhaustive cross-check

`scripts/independent_enum.py` does not import OR-Tools or any tracked solver/
field module. It rebuilds F49 arithmetic, `μ8`, `VALID[s]` and the fixed-`T`
equations from scratch, reading only the 42 coordinate pairs `T` from the
statement:

- 48 zero-RHS rows force all their terms to zero: **120 of 246** variables
  are forced zero.
- **126** variables remain, 21 per class. The 336 one-RHS rows all reduce to
  **3-term** exact-one rows over the remaining variables (`{3:336}`).
- Every remaining variable occurs in exactly **8** rows; total incidences
  1008 = 126×8 = 336×3.
- Exact cover of all 336 rows selects `336/8=42` variables. With every class
  count capped at 7, any complete exact cover automatically has all six class
  counts equal to 7.

Bitmask DFS picks the uncovered row with the fewest available non-conflicting
variables and branches on all of them. It is exhaustive: no heuristic
discarding, no solver, no time cutoff. Result:

- nodes 194, dead ends 3, forced single-candidate steps 184;
- **3 solutions**, wall 0.062 s, each with class counts `[7,7,7,7,7,7]`;
- each solution validated directly against the **original 384 fixed-`y=T`
  equations** and six class sums;
- the three `x` sets are **identical** to the CP-SAT solutions (`same_solution_sets=true`).

Details in `results/independent_enumeration.json`, `.out`.

## 5. Grouping all other tracked spreads by intersection with S0

For each `i≠8`, group `i` by `D_i=S0∩V_i`; `exactcover_all.json` gives only
intersection sizes 8 or 1.

| partner family | number of partners | distinct intersection sets | class-size histogram |
|---|---:|---:|---|
| `|S0∩V|=8` | 875 | **350** (all size-8 `D⊂S0`) | `{2:175, 3:175}` |
| `|S0∩V|=1` | 300 | **50** (singleton S0 lines) | `{6:50}` |
| **all non-S0 spreads** | **1175** | **400** | `{2:175, 3:175, 6:50}` |

So the lead's `400 / {2:175,3:175,6:50}` is exactly confirmed when "all
partners of S0" means all **1175 other tracked spreads**. If restricted to the
**875 intersection-8 partners**, the count is **350 / {2:175,3:175}**; the
`6:50` portion is the 300 singleton-intersection spreads. Example singleton
class for line 0: `[33,57,82,85,110,136]`. The full 350 size-8 classes and 50
singleton classes are listed in `results/tracked_classification.json`.

The fixed `D=[0,57,126,188,250,263,325,387]` has size-8 partner class
`[2,4,13]` (size 3), and the only other tracked spread containing it is `S0`
itself (index 8). This is the "3 tracked sides vs exactly 3 CP-SAT solutions"
correspondence.

## 6. Global tracked counts reproduced

Computed from the 1176 tracked spread line sets via 400-bit masks
(`results/tracked_classification.json`, `global_pair_and_trade_side_counts`):

- all `C(1176,2)=690900` unordered pairs: intersection sizes
  `{1:176400, 8:514500}`, matching `exactcover_all.json`;
- ordered intersection-8 spread pairs: `2×514500=1,029,000`; unordered
  intersection-8 pairs: `514500`;
- each of the 1176 spreads has exactly **875** intersection-8 partners (and
  300 intersection-1 partners);
- distinct 42-line sides `U\(U∩V)` over all ordered intersection-8 pairs:
  **411,600**;
- distinct unordered side pairs: **514,500** (each unordered spread pair
  gives a distinct unordered pair of sides).

These are exactly the lead's global numbers under these definitions.

## 7. Scope and limits

- The CP-SAT statement is computational and conditional on OR-Tools correctness
  and the round31 direct model equivalence; there is no DRAT/Farkas/Lean proof.
  The pure-Python DFS is an independent exhaustive confirmation of the same
  fixed-`y=T`, six-class all-one model, not a separate mathematical proof of
  model equivalence beyond the explicitly checked reduction (forced zeros and
  three-term rows).
- Enumeration is for the **fixed canonical `T`** and the **k6 all-one
  histogram** (`B={1..6}`, `m_s=1` each). It does not enumerate `y≠T`,
  other `R`/`D` classes, other `a42` histograms, other spread orbits,
  nonpartial/general trades, or new geometric objects. Round31's scan is
  relied on only for the statement that this is the sole feasible a42
  histogram.
- Geometry/incidence/common-verifier checks are exact over the tracked
  W(3,7) line lists. Global counts concern the tracked 1176-spread pack.

## 8. Reproduce and files

From repo root:

```powershell
python scratch/a42-classify-round32/scripts/cpsat_enum.py --time-limit 120 --max-solutions 100000 --workers 1 --seed 1
python scratch/a42-classify-round32/scripts/tracked_classify.py
python scratch/a42-classify-round32/scripts/independent_enum.py
```

Scripts are deterministic (tracked classification also loads the CP-SAT JSON,
so run CP-SAT first). `results/cpsat_seed_runs` was produced by repeating the
first command with `--seed 2..8 --out .../seedN.json`.

- `results/cpsat_enumeration.json/.out`: CP-SAT model, 3 `x` solutions,
  validation, status, hashes.
- `results/tracked_classification.json/.out`: all tracked classes, geometry
  reconstruction, analytic/CP mapping, common.verify outputs, global counts.
- `results/independent_enumeration.json/.out`: independent reduction and DFS.
- `results/cpsat_seed_stability.json`: seeds 1..8 comparison.
- `scripts/`: the three scripts above.
