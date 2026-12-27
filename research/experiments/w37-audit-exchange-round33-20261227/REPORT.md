# Independent adversarial audit — task-157 / K3553

**Verdict: VALID. No mathematical gap or counterexample found within the stated scope.**

The spread-exchange classification `a ∈ {42,49}` is a short, sound consequence of the
tracked 1176-spread census (K3536). Every cited count, the explicit `a=49` common-verifier
run, and the all-solutions evidence were independently reproduced. The only issues found
are non-mathematical: (i) the tracked fixed-`y=T` CP-SAT script does not run in place at
its tracked depth (a verbatim staged copy does); (ii) that CP-SAT artifact enumerates only
the `k=6, m_s=1` direct-model histogram, so its scope wording should stay narrow. My own
model-free, histogram-free exact-cover enumeration closes the fixed-`R` statement anyway.

All new files are under `scratch/audit-exchange-round33/`; no tracked edits, no commits.
Inputs were read-only. Total scratch footprint is about 80 KB.

## 1. Inputs and integrity

| tracked input | SHA-256 |
|---|---|
| `research/experiments/w37-spread-pack-round6-20261226/exactcover_all.json` | `1a9720d0bc308764aa87daf88102d92608e9e1d356a4dcb408d77776dd1f11d9` |
| `research/experiments/w37-spread-exchange-round32-20261227/root_exchange_census.json` | `221290b619937f15b5f8609fbe2c8cb8edcf1169cb8261f66d9ee2c46786a379` |
| `research/experiments/w37-spread-exchange-round32-20261227/root_exchange_census.py` | `72fa504e3871ba742e17d1f427620a3a4b4d437496d65bfb289c6a17a01bbe27` |
| `research/experiments/w37-spread-exchange-round32-20261227/root_a49_common_verify.json` | `52bd30b6d7a46dea79867af74b73849ce5f223bd08f1790994ff567dd219b2b7` |
| `research/experiments/w37-a42-classify-round32-20261227/results/cpsat_enumeration.json` | `ae3db536bd85772affaec8459710f41f1839cec448ae3d1a5fca626e28931773` |

The pack metadata (`enumeration_complete`, `n_spreads_found=1176`, 1176 records) was
checked. Geometry was built independently from tracked `wplane.build(7)` and separately
loaded from the tracked verifier's `quotient.geometry(7)`: the two ordered lists of 400
isotropic lines are identical. Every point is on 8 lines; every line has 8 points.
All 1176 packed spreads were re-validated directly in clean-room geometry: each has 50
distinct lines whose 400 point incidences are pairwise disjoint and cover all 400 points
exactly once. All 1176 masks are distinct.

## 2. K3553 structural proof, line by line

Audited against `K3553-spread-exchange-classifies-restricted-trades-exactly-a42-a49.md`,
evidence (1) lines 73–89 and converse (2) lines 91–99.

| Step | Claim | Audit result |
|---|---|---|
| setup | `S0` is a 50-line spread, `R ⊂ S0`, `|R|=a>0`, `A` disjoint partial spread `|A|=a`, equal point-incidence vector | Definition per K3527/K3553 scope. `R` is automatically pairwise skew as a subset of `S0`. |
| R loads | R-load is `1` on `supp(R)` and `0` outside; `|supp(R)|=8a` | Valid. `R` lines are distinct and pairwise skew, each isotropic line has `q+1=8` points. |
| support equality | Equal incidence forces `inc_A = inc_R`; hence every A-line's points lie in `supp(R)`, `supp(A)=supp(R)`, A-load is 1 on those points and 0 outside | Valid. Both vectors are nonnegative integer incidence vectors. |
| bonus | The "A partial spread" hypothesis is actually redundant here | Valid: equal incidence to `inc_R∈{0,1}^400` already gives `inc_A≤1`, so no two A-lines meet and there are no duplicates. Thus even a putative "restricted non-partial A" cannot be a counterexample. |
| D | `D=S0\R`, `|D|=50−a`; D is pairwise skew; `supp(D)=points\supp(R)`, size `8(50−a)=400−8a` | Valid. `S0` is a spread and covers each point once; removing `R` removes exactly its `8a` support points. |
| cross skew | Any `L∈A`, `M∈D` have `points(L)⊂supp(R)` and `points(M)⊂complement`, so no shared point; projective lines with no shared point are skew; A and D are disjoint as line sets | Valid. Also `A∩D=∅` follows because an A-line cannot be a D-line: its points would then lie outside `supp(R)`. |
| V is a spread | Internally pairwise skew on both sides, cross-side skew, total `a+(50−a)=50` distinct isotropic lines, `50×8=400` distinct points, all among the 400 points | Valid. This is the decisive step; no missing case. |
| V vs S0 | `V=A∪D`, `V∩S0=D` exactly, `|V∩S0|=50−a`; `V≠S0` | Valid. `D⊂V∩S0`. `A∩S0=∅`: A is disjoint from `R=S0\D`, and an A-line has no D-point so cannot equal a line of D. Since `a>0`, A contains at least one line outside `S0`; hence `V≠S0`. |
| K3536 | Distinct tracked spreads intersect in exactly 1 or 8 lines | Trust base, explicitly conditional in K3553. From the pack I independently confirmed every pairwise intersection size is in `{1,8}`. Then `50−a∈{1,8}`, so `a∈{42,49}`. |
| boundaries | `a=0` trivial empty trade excluded by nonempty; `a=50` would give `D=∅`, `V=A` a spread disjoint from `S0` | Valid. `0∉{1,8}` already excludes it; independently the pack pair histogram has zero disjoint pairs. |
| converse | For tracked spreads `U,V`, `D=U∩V`, `R=U\D`, `A=V\D`, `a=50−|D|` | Valid. R,A are subfamilies of spreads so pairwise skew, disjoint (`U∩V` removed), sizes `a`, support equal to points outside D-lines; on D-points both non-D loads are 0 and outside D-points each is 1. Histograms `{0:8k,1:8a}`. For k=8: `{0:64,1:336}`; k=1: `{0:8,1:392}`. |
| counts | Oriented pairs and trades correspond bijectively; unordered trades are swaps; sides may be reused across different partners | Valid. I built explicit mask sets and got the cardinalities asserted in K3553 (Section 3). |

The proof does not use Desarguesian special properties of `S0` beyond its being one of the
1176 tracked spreads. It therefore applies to every tracked `S0`; for `S0` index 0 and
index 8 I confirmed the identical fixed-`S0` grouping patterns.

## 3. Independent census from the pack and clean-room geometry

`audit_census.py` read the pack and clean-room `wplane` geometry, revalidated all 1176
spreads, looped over all `1176×1176` ordered pairs, and for **every** ordered pair with
intersection size `k∈{1,8}` constructed `D,R,A` and checked directly in geometry:
`R∩A=∅`, both sides have no repeated point, both cover exactly the same points, and that
support is exactly `supp(S0)\supp(D)` with size `8(50−k)`. All 1,029,000 + 352,800
constructed oriented exchanges passed. Results (`census_results.json`) agree field by
field with tracked `root_exchange_census.json`:

| quantity | independent | K3553 / root |
|---|---:|---:|
| unordered pair intersection histogram | `{1:176400, 8:514500}` | same |
| total unordered distinct spread pairs | `690,900` | same |
| per-U partner histogram, k=8 | `{875:1176}` | same |
| ordered k=8 pairs / distinct oriented `(R,A)` | `1,029,000 / 1,029,000` | same |
| distinct unordered a=42 trades | `514,500` | same |
| distinct 42-line side masks | `411,600` | same |
| fixed-S0 distinct D classes, k=8 | `350` | same |
| fixed-S0 class size histogram, k=8 | `{2:175, 3:175}` (partners excluding S0; adding S0: `{3:175,4:175}`) | same |
| per-U partner histogram, k=1 | `{300:1176}` | same |
| ordered k=1 pairs / distinct oriented `(R,A)` | `352,800 / 352,800` | same |
| distinct unordered a=49 trades | `176,400` | same |
| distinct 49-line side masks | `58,800` | same |
| fixed-S0 distinct D classes, k=1 | `50` | same |
| fixed-S0 class size histogram, k=1 | `{6:50}` | same |
| explicit a=49 witness | `U=spread[0]`, `V=spread[25]`, shared line 0; R/A lists exactly root JSON | same |

Independent explicit `a=49` common-verifier rerun (tracked worker `common.py`, read-only,
with `quotient` preloaded), input `A=spread[25]\{0}`, `R=spread[0]\{0}`:

`a=49`, `sizes=[49,49]`, `distinct_each=true`, `disjoint=true`, `equal_incidence=true`,
`incidence_hist={0:8,1:392}`, `partial_spread=true`, `ok=true`, `n2=0`,
`bipartite_edges=392`, `component_sizes=[[49,49]]`, `indecomposable=true`.
Also `A∪D=spread[25]` and `R∪D=spread[0]` exactly.

## 4. CP-SAT all-solutions evidence and independent fixed-R enumeration

### 4.1 Tracked fixed-`y=T` CP-SAT artifact

Inspected `w37-a42-classify-round32-20261227/results/cpsat_enumeration.json` and all eight
seed files. The primary artifact records `status=OPTIMAL`,
`enumerate_all_solutions=true`, one worker, seed 1, 120 s limit, 100000 solution cap,
`timeout_or_cap_hit=false`, `stopped_by_solution_cap=false`, 3 solutions, 3 distinct sets,
0 extras, 1 conflict, 1852 branches, 0.080 s solver wall.

I independently reimplemented F49 arithmetic and revalidated each returned `x`:
42 distinct nonsingular cells, class counts `[7,7,7,7,7,7]`, and for all 8 directions
`{a+s·u : x[s,a]=1}=T` exactly; equivalently all 384 literal `(t,u)` equations and six
class rows hold. The three sets match the tracked analytic `c=5,2,0` alternatives.
Seeds 1–8 all have `OPTIMAL`, 3 solutions, same unordered set of three `x` sets,
1852 branches, conflicts in `{1,2}`.

**Fresh rerun:** running the tracked script directly at its tracked path fails with
`ModuleNotFoundError: No module named 'certificate'` because `ROOT=SCRATCH.parents[1]`
assumes original scratch depth. I copied the script **verbatim** to
`scratch/audit-exchange-round33/scripts/cpsat_enum.py` (same SHA-256
`76a6ebb3…defb08bb`), where that relative root resolves correctly, and ran seed 37 with
outputs redirected to this scratch dir. Result: `OPTIMAL`, complete, 3 solutions, same
three `x` sets, 0 extras, all valid, 1 conflict, 1852 branches, 0.064 s solver wall.

The tracked worker's `results/independent_enumeration.json` was inspected: 246 variables
→ 120 forced zero → 126 variables, 384 rows → 336 three-term exact-one rows, exhaustive
bitmask DFS 194 nodes / 3 dead ends / 3 solutions, same sets as CP-SAT. Its script has the
same tracked-depth packaging issue as the CP-SAT script; I did not run it. Instead I ran
the following stronger independent enumerations.

### 4.2 Model-free direct geometry enumeration for canonical fixed `R=T42`

`audit_direct_fixedR.py` uses neither OR-Tools nor the round31 F49 equations/histogram.
It takes `S0=spread[8]`, `D=[0,57,126,188,250,263,325,387]`, `R=S0\D` (confirmed equal
to tracked `witness_lines.json` R), and considers **all** 400 isotropic lines wholly
contained in the 336-point support of R and disjoint from R. There are exactly 126 such
candidate lines. A disjoint 42-line partial spread with equal incidence is precisely an
exact cover of those 336 points by candidate lines.

Solver-free bitmask DFS with minimum-available-column branching exhausted the search:
**150 nodes, 3 dead ends, 3 solutions**, no cap. Each solution was independently checked
by tracked `common.verify`: `a=42`, `ok`, `partial_spread`, `equal_incidence`,
`incidence_hist={0:64,1:336}`, `n2=0`, 336 edges, component `[42,42]`, indecomposable.
The three A-sets are exactly `V\S0` for tracked `V∈{[2],[4],[13]}`; adding D gives the
tracked spreads exactly. No fourth solution and no `k6`-histogram assumption.

### 4.3 Second engine directly on point-line incidence

`audit_cpsat_evidence.py` builds a different CP-SAT model directly on the 126 candidate
lines and 336 support-point equality rows, with no F49/histogram variables. OR-Tools
9.15.6755 `SearchForAllSolutions`, one worker, seed 20261227, 120 s limit:
`OPTIMAL`, 0.039 s, 1862 branches, 5 conflicts, **exactly the same 3 line sets**, equal
both to the model-free DFS solutions and to tracked analytic `A_line_indices`.

### 4.4 Extra fixed-R classes (adversarial boundary checks)

Both are direct-geometry, histogram-free all-solutions CP-SAT runs over candidate lines
covering the R-support exactly once:

- **a=42, class multiplicity 2:** `S0=spread[0]`; first D8 with only two partners, giving
  tracked `V∈{379,504}`. 84 candidates, 336 rows → `OPTIMAL`, 0.013 s, 5 branches,
  0 conflicts, **exactly 2 solutions**, equal to the two tracked `V\D`, extras 0.
- **a=49, explicit witness R:** `U0=spread[0]`, `D={line0}`, `R=U0\{0}` (49 lines);
  294 candidates, 392 rows, 45 s budget → `OPTIMAL` complete, 0.761 s, 62061 branches,
  6414 conflicts, **exactly 6 solutions**, equal to `V\D` for tracked
  `V∈{25,49,75,100,125,126}` (all with `V∩U0={0}`), extras 0. The first is the explicit
  K3553/common.verify a49 witness.

Together with the canonical class-size-3 enumeration, the three observed fixed-R
multiplicity types `m=2,3,6` all match the structural prediction with no extras.

## 5. Attempted counterexamples / scope boundaries

| attempt | outcome |
|---|---|
| Non-partial A inside restricted model | Impossible: equal incidence to `inc_R∈{0,1}` forces A partial; no counterexample exists to construct. |
| a=50 with D empty | Would require a spread disjoint from S0; pair histogram has 0 disjoint pairs; `50−a=0∉{1,8}`. No. |
| a<42 or other a in 1..50 besides 42/49 | Would require tracked spread intersection size `50−a` outside `{1,8}`; exhaustive pack pair scan has only 1 and 8. Structural proof rules all out. |
| a=49 thought excluded by K3527 axis theorem | K3527 explicitly assumes two axes outside R; a49 removes only one line. Explicit tracked witness passes common.verify, and direct geometry all-solutions gives the predicted six. No contradiction. |
| Extra A for canonical R=T42 beyond tracked V\S0 | Model-free direct geometry exact cover: exactly 3; independent direct CP-SAT: same 3; no fourth. |
| Extra A for other multiplicity classes | m=2 a42: exactly2 predicted; a49 class: exactly6 predicted. No extras. |
| Untracked W(3,7) spread V | Not searched independently here. This is the stated computational trust base K3536 (clean-room 1176 enumeration + transitivity in its own audit). Our check confirms the packed 1176 are all valid and their pair intersections are only1/8; the theorem remains conditional on K3536 exactly as K3553 states. |
| Non-isotropic projective line as A | Outside the W(3,7)/round31 restricted model, whose universe is the 400 tracked isotropic lines. Not a counterexample to K3553. |

## 6. Findings and wording recommendations

1. **Theorem status: VALID**, no counterexample. The `a∈{42,49}` exclusion is structural;
   existence is explicit for both (`a=42`: three canonical sides and all census exchanges;
   `a=49`: explicit common.verify witness plus 352,800 oriented census constructions).
2. **Caveat, non-blocking — CP-SAT scope wording.** The tracked round32 CP-SAT artifact's
   own `scope` says `k6 all-one histogram m_s=1, y fixed exactly to canonical T`; its
   model has no partial-spread rows and does not enumerate other histograms or other R.
   K3553 evidence (5) presents it more broadly as fixed-`R(D0)` all-solutions. Strictly,
   completeness for all restricted A at fixed R needs either the structural proof or my
   model-free direct enumeration (which confirms exactly3 without any histogram/model
   assumption). The general fixed-R multiplicity claim is indeed true by the structural
   proof and is empirically corroborated by the m=2,3,6 direct runs. Recommend keeping
   "`k6 all-one direct-model`" attached to the CP-SAT number in any future summary.
3. **Caveat, non-blocking — reproducibility packaging.** Tracked
   `w37-a42-classify-round32-20261227/scripts/cpsat_enum.py` (and, by the same
   `ROOT=SCRATCH.parents[1]` pattern, `independent_enum.py` and the copied worker
   `common.py`) cannot run in place at tracked depth. Root's `root_exchange_census.py`
   uses a correct repo-root relative path. Staging a verbatim copy of the solver one
   directory level deeper made the rerun work and reproduce all counts. This is an
   artifact packaging nit, not an error in the outputs.
4. **Auditor note.** `common.verify`'s aggregate `ok` flag does not itself include
   `partial_spread`; K3553 correctly reports `partial_spread=true` separately and root
   JSON contains it. My checks confirm it independently for a49, all a42 direct solutions,
   and every census exchange.

## 7. Reproduction

From repo root, with `$env:PYTHONDONTWRITEBYTECODE='1'`:

```powershell
python -B scratch/audit-exchange-round33/audit_census.py
python -B scratch/audit-exchange-round33/audit_direct_fixedR.py
# staged verbatim tracked solver script:
python -B scratch/audit-exchange-round33/scripts/cpsat_enum.py --seed 37 `
  --out scratch/audit-exchange-round33/cpsat_rerun_seed37.json `
  --extras-out scratch/audit-exchange-round33/cpsat_rerun_seed37_extras.json
python -B scratch/audit-exchange-round33/audit_cpsat_evidence.py
python -B scratch/audit-exchange-round33/audit_boundary_a42_m2.py
python -B scratch/audit-exchange-round33/audit_boundary_a49.py
```

Expected runtimes on this host: census ~106 s (deliberately revalidates every oriented
exchange in geometry), direct DFS ~12 s (mostly geometry build), evidence audit ~8 s,
m2 ~8 s, a49 ~9 s. All deterministic.

## 8. Files

Scripts: `audit_census.py`, `audit_direct_fixedR.py`, `audit_cpsat_evidence.py`,
`audit_boundary_a42_m2.py`, `audit_boundary_a49.py`, plus verbatim staged
`scripts/cpsat_enum.py`. Results: `census_results.json`, `direct_fixedR_results.json`,
`cpsat_evidence_results.json`, `cpsat_rerun_seed37.json`, `boundary_a42_m2_results.json`,
`boundary_a49_results.json` and corresponding `*_run.log` / `cpsat_rerun_seed37.log`.
