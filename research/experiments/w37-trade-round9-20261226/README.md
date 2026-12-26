# trade-round9 — multiplicity patterns, local GQ bounds, and fixed-pattern CP-SAT for W(3,7) trades

Scratch-only (no commits, no tracked edits). Line/point indices are the canonical
`wplane.build(7)` / `quotient.geometry(7)` ordering (same as rounds 7–8).
A trade is `t=1_A-1_R`, `|A|=|R|=a`, `A∩R=∅`, equal point incidence
`k_p=inc_A(p)=inc_R(p)`.  Put `n_j=#{p:k_p=j}`, `I=Σ_p C(k_p,2)=n2+3n3+6n4`.

**No trade with a<24 was found here.**  The contribution is rigorous bounds
plus exact CP-SAT exclusions for partial-spread trades a=15..19.

## 1. Rigorous results (proofs)

### 1.1 GQ adjacency fact (verified computationally too)

In W(3,7)=GQ(7,7): if two isotropic lines `l1,l2` meet at `p`, any isotropic
line `m≠l1,l2` meeting both meets them at `p`. Otherwise `m∩l1=x`, `m∩l2=y`
with `p,x,y` distinct; `x∉l2` is collinear with both `p∈l2` (line `l1`) and
`y∈l2` (line `m`), contradicting the GQ axiom. Equivalently the line-intersection
SRG(400,56,6,8) has `λ=6`: the six common neighbours of adjacent `l1,l2` are
exactly the other lines through `p`.  `check_gq.py` checks all
`400*C(8,2)=11200` adjacent pairs directly from the geometry: `bad=0`.

### 1.2 Local bound: `k_p=j≥2` implies `a≥8j`

Fix `p` with `k_p=j≥2`; let `A_p` be the `j` A-lines through `p`, `R_p` the
`j` R-lines through `p`.  For `a0∈A_p`,
`d(a0)=#{R-lines meeting a0}=Σ_{q∈a0}k_q`.
Exactly the `j` lines of `R_p` are accounted at `p`; each of the other seven
points of `a0` lies on a unique R-line (not through `p`, distinct for distinct
points), so `d(a0)-j≥7`.  For two distinct `a0,a0'∈A_p`, their sets of
R-neighbours outside `R_p` are disjoint by §1.1 (an outside line meeting both
would give a non-concurrent pairwise-intersecting triple).  Hence
`7j ≤ |R\R_p| = a-j`, i.e. `a≥8j`.

Consequences for `a≤23`:
- `k_p∈{0,1,2}` only (`k=3` needs `a≥24`, `k=4` needs `a≥32`).
- `a=15`: no `k=2` either, so every a=15 trade is a partial spread `k∈{0,1}`.
- `a=16`: for every double point both incident A-lines have
  `r=d-8=1`; hence `Γ_A` and `Γ_R` are **matchings**.
- `a=17`: edge inequality below gives degrees≤2 and every degree-2 vertex has
  both neighbours of degree 1; components are `K2` and `K_{1,2}`.

### 1.3 Triple-transversal inequality and `a≥15` for ALL trades

For `m∈R` all eight points have `k_p≥1`; write `k=1+x`, `r_m=Σ_{p∈m}x_p`.
Then
`e3(k|m):=Σ_{p<q<r∈m} k_pk_qk_r = 56+21r_m+6e2(x)+e3(x) ≥ 56+21r_m`.
`Σ_m e3(k|m)` counts pairs `(m,T)` where `T` is a pairwise-skew triple of
A-lines and `m∈R` is an isotropic common transversal meeting the three lines at
three distinct points of `m`.
- Each such `T` has total isotropic common-transversal count `λ_T∈{0,2}`
  (round7 exhaustive triple census, `analyze_triples.py`); hence the count is
  at most `2*C(a,3)`.
- `Σ_{m∈R}r_m = Σ_p k_p(k_p-1) = 2I`.

Therefore **`56a+42I ≤ 2*C(a,3)`**.  For `a=14`: `784 > 728=2*C(14,3)`, so
**no trade of any kind exists for a≤14**.  (Previously only the CP-SAT dual
bound `a≥14` was known; this proves `a≥15` rigorously, conditional only on the
round7 exhaustive `λ_T≤2` census.)  For a=15 the inequality leaves only
`I=0` (partial spread) or `(n2=1,n3=n4=0)`; §1.2 eliminates the latter.

### 1.4 Refined inequality for `k_p∈{0,1,2}`

Assume `a≤23`, so `k_p∈{0,1,2}`.  Let `Γ_A` have vertex set `A`, edge `ll'`
iff the two A-lines meet.  Double points are in bijection with edges (a double
point gives a unique pair of A-lines; two lines meet in at most one point), so
`Γ_A` is a simple graph with `n:=n2` edges.  It is triangle-free: three
pairwise-intersecting lines in a GQ are concurrent, which would force
`k_p≥3`.  For `l∈A` let `r_l=deg_{Γ_A}(l)=Σ_{p∈l}(k_p-1)`.  Similarly `Γ_R`
has degrees `s_m`, `m∈R`.

Counting independent triples (= pairwise-skew triples) in the triangle-free
graph `Γ_A`:
`#indep = C(a,3) - [n(a-2) - Σ_l C(r_l,2)]`.
Also, for `m∈R` with `s_m` double points, `e3(k|m)=56+21s_m+6C(s_m,2)+C(s_m,3)`.
Using `λ_T≤2` again:
```
56a + 42n + Σ_{m∈R}[6C(s_m,2)+C(s_m,3)]
   ≤ 2[ C(a,3) - n(a-2) + Σ_{l∈A} C(r_l,2) ].          (★)
```
Edge inequality: for a double point `p` with A-lines `u,v` and R-lines
`x,y`, each of `u,v` has `d=8+r` R-neighbours, `2` at `p`; the outside
R-neighbours of `u` and `v` are disjoint by §1.1 and total
`(6+r_u)+(6+r_v) ≤ a-2`, hence **`r_u+r_v≤a-14`**.  Same for `Γ_R`.
Consequences: positive degrees `≤a-15`; and summing over edges
`Σ_i d_i^2 = Σ_{uv∈E}(d_u+d_v) ≤ n(a-14)`.

`pattern_bounds.py` enumerates all arithmetic patterns and applies:
- arithmetic `n1+2n2+3n3+4n4=8a`,
- for `a≤23` the rigorous `n3=n4=0`, and for `a=15` only `n2=0`,
- for nonpartial `(n2=n≥1)` the necessary inequality (★): LHS minimized by
  balanced degrees (convexity of `6C(s,2)+C(s,3)`), RHS maximized by a bitset
  DP over degree multisets with `Σd=2n`, `0≤d≤a-8`, `Σd²≤n(a-14)` (relaxed:
  graphicality/triangle-free are NOT imposed, so the bound is necessary only).
  The DP can only underestimate the maximum achievable `Σd²` below the cap
  `n(a-14)`; a feasible multiset always gives a valid upper bound on RHS.

Result (`output/pattern_bounds.json`):

| a | all arithmetic patterns | pass crude triple bound | max n2 for nonpartial | surviving patterns (all have n3=n4=0) |
|---:|---:|---:|---:|---|
| 14 | 11120 | 0 | – | none (rigorous) |
| 15 | 13561 | 2 | – | partial `n1=120` only; nonpartial impossible rigorously |
| 16 | 16335 | 9 | 3 | partial + n2=1..3 |
| 17 | 19464 | 27 | 5 | partial + n2=1..5 |
| 18 | 22969 | 66 | 8 | partial + n2=1..8 |
| 19 | 26871 | 150 | 11 | partial + n2=1..11 |
| 20 | 31192 | 315 | 14 | partial + n2=1..14 |
| 21 | 35953 | 609 | 18 | partial + n2=1..18 |
| 22 | 41175 | 1116 | 22 | partial + n2=1..22 |
| 23 | 46880 | 1845 | 26 | partial + n2=1..26 |

For a=16 matching restriction gives directly `ΣC(r_l,2)=ΣC(s_m,2)=0`,
`Σh2(s_m)=0`, and (★) becomes `896+42n≤1120-28n`, i.e. `n≤3`.

## 2. Computational status (OR-Tools CP-SAT 9.15.6755)

All runs: `scratch/trade-round9/runs/*.json`, solver logs `*.json.log`.
UNKNOWN is a time limit, never a negative.

### 2.1 Partial-spread trades (`k_p∈{0,1}`, `n2=0`)

Model `k2_trade.py --partial --n2 0`: `P_l,N_l` binary, `P_l+N_l≤1`,
`P_0=1,N_0=0`, point sums equal and `≤1`, `ΣP=ΣN=a`.  The extra degree
constraints are vacuous here (`R_l=ZP_l=ZN_l=0`).  The model accepts the known
a=24 first trade as a complete hint (`validate_model2.py`, 8 workers:
`OPTIMAL`/FEASIBLE satisfaction in 4.9 s), confirming no overconstraint in
partial mode.

| a | status | wall s | conflicts | branches | file |
|---:|---|---:|---:|---:|---|
| 15 | **INFEASIBLE** | 1.33 | 14 | 4445 | `k2_a15_partial.json` |
| 16 | **INFEASIBLE** | 2.26 | 41 | 2935 | `partial_a16.json` |
| 17 | **INFEASIBLE** | 19.33 | 224 | 19744 | `partial_a17.json` |
| 18 | **INFEASIBLE** | 35.31 | 500 | 11622 | `partial_a18.json` |
| 19 | **INFEASIBLE** | 46.33 | 739 | 10268 | `partial_a19.json` |
| 20 | UNKNOWN | 90.25 | 1132 | 30037 | `partial_a20.json` (2 workers, 90 s) |
| 21 | UNKNOWN | 90.24 | 1489 | 13424 | `partial_a21.json` |
| 22 | UNKNOWN | 90.25 | 1280 | 27059 | `partial_a22.json` |
| 23 | UNKNOWN | 90.26 | 1224 | 13423 | `partial_a23.json` |
| 20 | UNKNOWN | 180.28 | 3176 | 112663 | `partialL_a20.json` (2 workers, 180 s, seed 320) |
| 21 | UNKNOWN | 180.26 | 2296 | 36874 | `partialL_a21.json` |
| 22 | UNKNOWN | 180.29 | 2371 | 30792 | `partialL_a22.json` |
| 23 | UNKNOWN | 180.29 | 1947 | 32728 | `partialL_a23.json` |

A second, independent encoding (`pattern_trade.py --a 15 --partial`, k indicators
for j=0..4 and exact n_j counts) also returned **INFEASIBLE** for a=15 partial
in 16.96 s (90 conflicts, `pattern_partial_a15.json`), corroborating
`k2_a15_partial.json`.

Thus **partial-spread trades require a≥20 computationally** (a≤14 proved
above, a=15..19 UNSAT); a=20..23 remain UNKNOWN here (round8 also had a=23
partial UNKNOWN 600 s with a different encoding).  Together with §1.2-1.3,
a=15 has no trade of any kind, so no trade exists for a≤15 (the a≤14 part
rigorous, a=15 via the exact CP-SAT UNSAT).

### 2.2 Nonpartial trades `k∈{0,1,2}`, fixed `n2=n≥1`

Model `k2_trade.py --a A --n2 n`: core disjointness/incidence/`ΣP=ΣN=a`,
`k_q∈{0,1,2}`, `x_q=1 iff k_q=2`, `Σx_q=n`, `R_l=Σ_{q∈l}x_q`,
selected-line cap `R_l≤a-15` (proved §1.4), `ZP_l=P_l R_l` linearized,
`ΣZP=ΣZN=2n`, and local double-point inequality
`Σ_{l∋q}ZP_l≤a-14` when `x_q=1` (and same for N).  All extra constraints
are implied by the proofs in §1.4.  No hints were used.

| a | n2 | workers | limit s | status | wall s | conflicts | branches | file |
|---:|---:|---:|---:|---|---:|---:|---:|---|
| 15 | 1 | 4 | 15 | INFEASIBLE | 1.26 | 0 | 0 | `k2_a15_n2_1.json` |
| 16 | 1 | 3 | 150 | UNKNOWN | 150.54 | 907 | – | `k2_a16_n1.json` |
| 16 | 2 | 3 | 150 | UNKNOWN | 150.52 | 260 | – | `k2_a16_n2.json` |
| 16 | 3 | 3 | 150 | UNKNOWN | 150.55 | 309 | – | `k2_a16_n3.json` |
| 16 | 4 | 3 | 150 | UNKNOWN | 150.48 | 152 | – | `k2_a16_n4.json` (now excluded by (★), n≤3) |
| 16 | 1,2,3 | 3 | 150 | UNKNOWN | 150.31–150.93 | 539,58,139 | – | `k2b_a16_n1/2/3.json` (seed changed, stronger cap) |
| 17 | 1,2 | 3 | 150 | UNKNOWN | 150.40–150.41 | 861,164 | – | `k2_a17_n1/2.json` |
| 17 | 3,4,5 | 3 | 150 | UNKNOWN | 150.31–150.33 | 210,126905,112 | – | `k2b_a17_n3/4/5.json` |

No feasible solution was found in any nonpartial run.  a16 n2=1..3 and
a17 n2=1..5 remain UNKNOWN.  An exploratory `pattern_trade.py` run (general
k≤4 with n_j indicators, no local constraints) at a15 n2=1 was UNKNOWN 20 s
(`smoke_a15_n2_1.json`) and is superseded by the k2 exact INFEASIBLE.

## 3. Honest open range after round9

- **General trades:** a≤14 impossible rigorously; a=15 impossible (CP-SAT
  UNSAT on the only surviving partial-spread pattern); so **a≥16
  computationally** (a≥15 rigorous).  Open: a=16..23.  Nonpartial a≤23 must
  have only double points `k=2`, with `n2≤3,5,8,11,14,18,22,26` for
  a=16..23; partial-spread a=20..23 remain UNKNOWN (a16..19 UNSAT).
- Explicit trades still only: two partial-spread a=24, partial-spread a=25
  (three types), and nonpartial a=28 (`n2=16`).
- The refined (★) inequality, local edge inequality, and pattern restrictions
  are necessary conditions only; they do not prove existence or nonexistence
  of the remaining nonpartial patterns.

## 4. Files / reproduce

- `pattern_bounds.py` → `output/pattern_bounds.json` (pattern tables, bounds).
- `check_gq.py`: direct SRG/common-neighbour verification of §1.1.
- `k2_trade.py`: CP-SAT model for k∈{0,1,2}/partial; `--log` writes solver log.
- `pattern_trade.py`: general k≤4 indicator model (legacy/smoke only).
- `validate_model2.py`: known a=24 hint acceptance by the k=2 model.
- `runs/`: all JSON summaries and solver logs; `partialL_a20..23` are the
  second, longer (2 workers, 180 s) partial runs.
- `runs_summary.py` → `output/runs_summary.json`: consolidated status table of
  all 28 result JSONs; `any_found=false`.
