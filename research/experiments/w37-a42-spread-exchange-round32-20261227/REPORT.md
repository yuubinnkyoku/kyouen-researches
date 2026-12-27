# Round32 REPORT — spread-exchange theorem, `a=42`/`a=49` trades, known-cover scan and anchored residual completion

Task: **task-151**, scratch directory `scratch/a42-spread-exchange-round32` only. No commits, no tracked edits. Inputs read-only: tracked `w37-spread-pack-round6-20261226/exactcover_all.json`, `w37-a42-restricted-trade-round31-20261227/{witness_lines.json,analytic_family.json,common.py}`, `w37-bfixed-normalizer-closure-round17-20261226/out/orbit_closure.json`, `w37-orbit-flips-round27-20261227/out/orbit_covers_main_validation.tsv`, and tracked `W(3,7)` geometry `wplane.build(7)` / `common.get_geom()`.

## 1. Spread-exchange theorem (verified independently for every partner of `S0=index8`)

Let `S0` be the tracked spread at index 8 (`exactcover_all.json`, 1176 spreads, 50 distinct isotropic lines each). For any other tracked spread `T` put

```
D = S0 ∩ T,   R = S0 \ T,   A = T \ S0.
```

Because `S0` and `T` are spreads (each partitions the 400 points into 50 pairwise skew 8-point lines):

* `R` and `A` are each subsets of spreads, hence **pairwise skew partial spreads**.
* The lines of `D` cover `8|D|` points exactly once; `R` covers exactly the other `400-8|D|` points exactly once; likewise `A`. Hence `inc(R) = inc(A)` as 400-point vectors, with histogram `{0: 8|D|, 1: 400-8|D|}`.
* `R∩A=∅` and `R∪D=S0`, `A∪D=T`.

So every ordered pair `(S0,T)` supplies a **restricted partial-spread trade** `R ↔ A` of volume `50-|D|` whose complement `D` is a tracked spread intersection. The global pair census already shows distinct spreads meet in only `|D| ∈ {1,8}` (no disjoint pair, K3536), giving only volumes **49** and **42**.

**Converse (classification of restricted trades).** Suppose `R ⊂ S0` is a nonempty partial spread, `A` is disjoint from `R`, `|A|=|R|`, `A` is a partial spread with `inc(A)=inc(R)` and `D=S0\R`. The support of `R` is the complement of the points covered by `D` (size `400-8|D|`). Any line of `S0` outside `R` is a line of `D`, whose points lie outside that support; since `A` covers only the support, `A∩S0=∅`. Moreover `A` covers exactly the complement of the `D`-points, so no line of `A` meets a line of `D`; together with pairwise skewness within `A` and `D`, `V=A∪D` is 50 pairwise skew lines covering all 400 points, i.e. a **spread**. By K3536 every spread is one of the tracked 1176, so `V` is tracked and `S0∩V=D`. Thus **all** restricted equal-incidence partial-spread trades `R⊂S0` correspond bijectively to tracked spreads `V`, with `|R|=50-|D|`; since tracked intersections are `1` or `8`, the only nontrivial possibilities are **`a=42` (`|D|=8`) and `a=49` (`|D|=1`)**. (The trivial `T=S0` gives `A=∅`; `D=∅` would require a disjoint tracked spread, none exists.)

### 1.1 Global counts (`verify_exchange.py`, 9.08 s for bitmask census)

All `C(1176,2)=690,900` unordered pairs were intersected as 400-bit masks:

| quantity | value |
|---|---:|
| intersection-8 unordered pairs | 514,500 |
| intersection-1 unordered pairs | 176,400 |
| disjoint pairs / other intersections | 0 / 0 |

For each unordered pair both orientations `(S,T)` and `(T,S)` were formed; `R=S\T`, `A=T\S`, `D=S∩T`, with 42/49-line side sizes confirmed. Results:

| | `a=42` (`|D|=8`) | `a=49` (`|D|=1`) |
|---|---:|---:|
| ordered spread pairs | 1,029,000 | 352,800 |
| distinct oriented trades `(R,A)` | 1,029,000 | 352,800 |
| distinct unordered trades `{R,A}` | 514,500 | 176,400 |
| distinct side masks (42- or 49-line) | 411,600 | 58,800 |

The oriented map is injective on these data (ordered count equals distinct oriented count); `side_mask_sizes` in `results/exchange_results.json` records the total occurrence counts `2,058,000` and `705,600`. These reproduce the lead's counts exactly.

### 1.2 Fixed `S0`: all 875 `a=42` partners

`S0` lines: `[0,57,67,77,80,90,93,103,106,116,126,129,139,142,152,155,165,175,178,188,191,201,204,214,224,227,237,240,250,253,263,273,276,286,289,299,302,312,322,325,335,338,348,351,361,371,374,384,387,397]`.

Partner intersection histogram excluding self: `{1:300, 8:875, 50:1(S0)}`.

For **each of 875 partners** `verify_partner` checked directly against the tracked geometry:

* `|R|=|A|=42`, `|D|=8`, all distinct line indices;
* explicit pairwise-disjointness of every pair of lines inside `R`, inside `A`, and inside `D` (set-disjointness of the 8-point lines);
* direct point loads of `R` and `A` computed from the geometry: both exactly `{0:64, 1:336}`, identical supports of 336 points, identical 400-point incidence vectors;
* `D` covers the complementary 64 points once; `R∪D=S0`, `A∪D=T`;
* tracked `common.verify(A,R,lines,through)`: `ok=true`, `equal_incidence=true`, `partial_spread=true`, `disjoint=true`, `distinct_each=true`, `incidence_hist={0:64,1:336}`, `n2=0`, `bipartite_edges=336`, `component_sizes=[[42,42]]`, `indecomposable=true`.

All 875 passed; total 32.08 s includes global census, all `a=42` + `a=49` checks.

Grouping by `D⊂S0` (`|D|=8`) gave:

* **350 distinct `D` sets**, **350 distinct `R` sets**, **875 distinct `A` sets**;
* partner multiplicity per `D`: `{2:175, 3:175}` (sum `175·2 + 175·3 = 875`, matching the 875 partners exactly; the earlier mixed-size grouping `400/{2,3,6}` was inconsistent, see correction note below);
* tracked spreads containing `D` including `S0`: `{3:175, 4:175}` (partner counts plus `S0`), verified by scanning all 1176 spreads for superset of each `D`;
* for each `D`, the tracked spreads containing `D` are exactly the partners `T` of that `D` plus index 8 (checked for all 350 `D`; five examples stored in `D_examples`).

**Correction note.** The lead's first quick grouping (`400 distinct D`, multiplicities `{2:175,3:175,6:50}`) mixed `|D|=8` and `|D|=1`: `350 + 50 = 400` distinct complement sets; the `{2,3,6}` counts combine `a42` partner multiplicities `{2:175,3:175}` with `a49` shared-line multiplicity `6:50`. Our independent data confirm the later correction: `a42` has 350 `D` with `{2:175,3:175}`; `a49` has 50 `D={ℓ}` each with 6 partners.

Witness `D = S0\R_wit = {0,57,126,188,250,263,325,387}` (`R_wit` exactly the tracked round31 `R` list); tracked spreads containing it are `[2,4,8,13]` (all checked).

### 1.3 Analytic family `c∈{0,2,5}` matched in the 875 partners

`analytic_family.json` line sets lifted to tracked indices were compared with all partners; each is a 42-line `A` with the same witness `R` and `D`:

| analytic `c` | tracked `T=A∪D` | contained-in spreads for `A` | equals partner `T\S0` | solver identity |
|---:|---:|---|---|---|
| 0 | **13** | `[13]` only | yes | third analytic `A` |
| 2 | **4** | `[4]` only | yes | CP-SAT `A` (`witness_lines.json.A`) |
| 5 | **2** | `[2]` only | yes | HiGHS `A` (`witness_lines.json.highs_A`) |

Each analytic `A` is contained in exactly one tracked spread, namely `T`; `c=0,2,5` are three distinct `A` sides among the `m_D-1=3` partners for witness `D` (`partners [2,4,13]`). No claim that these are the only `k=6` solutions is made here; the claim is only membership in the tracked 875 and exact index mapping.

### 1.4 Fixed `S0`: all 300 `a=49` partners and lead pair `(0,25)`

All 300 partners `T` with `|T∩S0|=1`: `D={ℓ}`, `R=S0\{ℓ}`, `A=T\{ℓ}`, sizes 49/49. Same direct checks (pairwise skew inside `R`, inside `A`; identical support 392 and loads `{0:8,1:392}`; explicit `common.verify`) passed **300/300**: `ok`, `partial_spread`, `n2=0`, `bipartite_edges=392`, `component_sizes=[[49,49]]`, `indecomposable=true`. Grouping: 50 distinct shared lines each with 6 partners; 50 distinct `R`; 300 distinct `A`.

Lead's explicit example: `U=tracked spread[0]`, `V=tracked spread[25]` share exactly line `0`. `R=U\{0}`, `A=V\{0}` matched the lead's two 49-line lists exactly (asserted elementwise). `common.verify` gave `ok=true`, `incidence_hist={0:8,1:392}`, `edges=392`, `component_sizes=[[49,49]]`, `indecomposable=true`. Note this example is based on `U=index0`, whereas the fixed-`S0` census uses `S0=index8`; both were verified.

## 2. Known-cover containment scan (`scan_known_full.py`)

Sources (read-only tracked):

* **Literal B-fixed known10080**: `orbit_closure.json` `mask_hex`, 10,080 distinct 400-bit masks, bit `i` = line index `i` (MSB convention `int(hex,16)`); all size100. Checked all `10,080 × 400` point loads =2: 0 failures.
* **Known Sp-orbit transports**: `orbit_covers_main_validation.tsv` from round27, 39,000 rows (38,996 distinct masks; 7 happen to be literal B-fixed). All 38,996 distinct masks checked against 400 point loads =2: 0 failures. Union distinct cover masks: **49,069** (`10080 + 38996 − 7`).

Both orientations were scanned for every pair:

* `contains_R & disjoint_A` (switch `C-R+A`);
* `contains_A & disjoint_R` (reverse switch `C-A+R`).

Results:

| family | pairs × orientations | contained hits (literal10080) | contained hits (orbit39000) | switches valid |
|---|---:|---:|---:|---:|
| `a42` | 875 `(R,A)` | 0 | 0 | 0 |
| `a49` | 300 `(R,A)` | 0 | 0 | 0 |
| `a49` lead pair `(0,25)` | 1 in both orientations | 0 | 0 | 0 |

Overlap extremes:

* `a42`: max `|C∩R|` over literal10080 = **23**; max `|C∩A|` = **29**. Over orbit39000: max overlap R or A = **29**. Full literal-10080 overlap histograms are in `results/known_containment_scan.json`; every partner had `contain_R=contain_A=0` in both sources (distributions `{0:875}`).
* `a49`: max literal `|C∩R|` = **23**, max literal `|C∩A|` = **30**; orbit max 30. Distributions `{0:300}` for both containment sides in both sources.

Thus **no tracked known-orbit 2-cover contains either side of any fixed-`S0` exchange trade**, so no single-exchange switch of a known/tracked-orbit cover yields a new 2-cover. This includes literal known10080 and the 39,000 explicit non-B-fixed known-orbit transports; it is not a claim over untracked 2-covers.

## 3. Anchored residual completion to any 2-cover (`residual.py`, `batch_residual.py`, `a49_residual.py`)

For a fixed `R` of size `r∈{42,49}`, a 2-cover `C` containing `R` exists iff among the `400-r` lines outside `R` one can choose `100-r` lines so that every point `p` is covered `2-inc_R(p)` times. On the support of `R` (`8r` points) `inc_R=1`, target **1** among the non-`R` lines through `p`; on the remaining `400-8r` points `inc_R=0`, target **2**. The cardinality `100-r` is implied by summing loads (`(8r + 2(400-8r))/8 =100-r`) and was not added to the lean SAT encoding.

**a42 (`r=42`)**: `R=S0\D`; the residual model depends only on `R`. The 875 partners collapse to **350 distinct `D` and 350 distinct `R`**; one representative per `D` was solved, covering all 875 partner instances. CNF: 358 Boolean variables; for each of 336 support points exactly-one among 7 candidate lines (pairwise `¬u∨¬v` plus one 7-clause); for each of 64 outside points exactly-two among 8 candidates (all `C(8,3)` negative 3-clauses + eight 6-clauses). Total 11,488 clauses. Solver PySAT 1.9.dev27 `cadical195`, 15 worker processes, each instance time limit 180 s.

* **350/350 `UNSAT`**; per-instance solver wall min `2.221 s`, mean `3.893 s`, max `8.345 s`; no `UNKNOWN`, no solutions. Process wall `103.27 s` (includes geometry build per worker).
* Therefore **no 100-line 2-cover contains any of the 350 fixed-`S0` `R42`** (and hence none contains any of the 875 partner `R` instances). In particular anchored completion starting from any exchange `R42`, and any single-exchange switch requiring a 2-cover containing `R42`, is impossible for fixed `S0`.

**a49 (`r=49`)**: `R=S0\{line}` for all 50 lines of `S0`. CNF: 351 variables; 392 support points exactly-one among 7 lines; 8 outside points exactly-two among 8 lines; 9,136 clauses. **50/50 `UNSAT`**; per-row wall `0.932–2.245 s`, mean `1.371 s`; total process wall `17.15 s`. Lead pair `R=U0\{0}` also `UNSAT` (`1.229 s`). Therefore **no 2-cover contains any fixed-`S0` `R49`**.

**Independent engine cross-checks (a42 sampled `R`)**:

| partner `k` | CP-SAT (workers 2, tl 20 s unless noted) | HiGHS / CaDiCaL |
|---:|---|---|
| 0 | `INFEASIBLE` 19.00 s | CaDiCaL `UNSAT` 3.39 s |
| 1 | `UNKNOWN` 20.01 s | CaDiCaL `UNSAT` 6.17 s |
| 2 | `INFEASIBLE` 1.49 s (trial, 8 workers, tl30) | HiGHS `infeasible` 49.29 s; CaDiCaL `UNSAT` 2.97 s (lean, 1 proc) / 3.76 s (batch) |
| 3 | `INFEASIBLE` 13.66 s | CaDiCaL `UNSAT` 3.33 s |
| 4,9,11,14,21,22,23,24,26,27 | `UNKNOWN` at 20 s | CaDiCaL `UNSAT` 2.65–4.83 s |
| 25 | `INFEASIBLE` 9.16 s | CaDiCaL `UNSAT` 2.65 s |

CP-SAT (OR-Tools 9.15.6755, 400 equality rows + redundant cardinality, no objective), HiGHS (SciPy 1.18.0 `milp`, same equality system) and CaDiCaL195 are independently implemented models; every instance decided by more than one engine agreed. HiGHS was not run on all350 (only `k=2`, exact status2 infeasible, 49.3 s); CP-SAT's 15-task sample yielded 4 exact `INFEASIBLE`, 11 time-limited `UNKNOWN` at 20 s, but the full lean SAT run decides all350.

**Consequence and limits.** For fixed tracked `S0=index8`, the exchange R-sides are exactly 350 `R42` and 50 `R49`; the UNSAT results rule out **any** 2-cover (known or unknown, symmetric or not) that contains one of these R-sides. Hence no switch `C-R+A` exists for them, and no residual completion from those anchors exists. We make no claim about a general 2-cover that shares no such side, about other spread bases unless carried by a verified transitivity/conjugacy argument, or about new 2cover orbits; no new 2-cover was found. UNSAT is CaDiCaL's exact answer on directly specified CNFs; no DRAT/LRAT/formal proof was exported. Inputs are tracked exact-cover/spread data; the exchange and geometry checks use both tracked `wplane` and `common.get_geom` with line/incidence equality asserted.

## 4. Reproducibility / artifact map

All code and results are new under `scratch/a42-spread-exchange-round32`; no tracked files modified by this task. `results/summary.json` records SHA-256 of every result artifact. Raw partner lists: `results/partner_witness_lists.json` (`a42` 875 records, `a49` 300 records, each `T,R,A,D`). Early exploratory probes `explore.py`, `explore2.py`, `scan_known.py`, `trial_*.json` are retained; `scan_known_full.py` supersedes `scan_known.py` by adding the `A` orientation and orbit39000.
