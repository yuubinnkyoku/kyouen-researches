# Round29 / task-136 — fixed-axis self-adjoint 48-clique census (scratch only)

## Bottom line

**In the fixed-axis slice there are exactly 21 maximum 48-cliques, and all 21 are already among the tracked 1176 spreads (pack indices `0..20`). There are ZERO new spreads in this slice, hence ZERO new exotic spreads and no new disjoint-spread pair material from this search.**

* 1 clique is the standard Desarguesian `S0` (`b=0` maps `a∈F49*`), tracked pack index **8**.
* 20 cliques are nonstandard, each with `b`-layer profile `[6,7,7,7,7,7,7]` (`b=0`: 6 lines; each `b=1..6`: 7 lines), tracked pack indices **0..7, 9..20**.
* Exhaustive enumeration: C++ bitset Algorithm X / DLX on an 8-direction affine-line exact-cover reformulation, **21 solutions, 25,957 search nodes, 1,627 dead ends, no cap/timeout**. An independent Python bitset implementation found the identical 21 solution sets at the same node/dead-end counts.
* Every one of the 21 mapped 50-line sets was validated directly on the tracked `wplane` geometry: 50 distinct isotropic lines, pairwise disjoint point sets, every one of the 400 points covered exactly once, and exact equality with a tracked spread.
* No tracked file was edited; this directory is the only output (about 0.85 MB). Tracked read-only inputs: `w37-extendable-moments-round28-20261227/certificate.json` (plus its `wplane` model) and `w37-spread-pack-round6-20261226/exactcover_all.json`.

## 1. Exact F49 model and nonsingular criterion (verified)

`F49 = F7[w]/(w^2-3)`, `w^2=3`, `3` nonsquare mod 7. Frobenius is conjugation
`x^7=(x0,-x1)`; `μ8={u∈F49*:u^8=1}` has 8 elements and equals the sixth powers
`{x^6:x∈F49*}`. Values used:

```
μ8 = [(0,3),(0,4),(1,0),(2,1),(2,6),(5,1),(5,6),(6,0)],   -1=(6,0) ∈ μ8.
```

The 343 F7-linear self-adjoint maps are `φ_{a,b}(x)=a x + b x^7`, `a∈F49`,
`b∈F7` (embedded scalars). Exact matrix determinants over F7 for the F7-basis
`(1,w)` give:

* **294 nonsingular** maps: `b=0, a≠0`: **48**; each `b∈F7*`: **41** (total `6·41=246`; histogram `{0:48, 1..6:41 each}`).
* **49 singular** maps: the zero map `(a,b)=(0,0)` (line `L0`), plus for each `b∈F7*` the 8 values `a∈b μ8` (48 nonzero singular maps).
* Exact criterion, checked for all 343 maps by both determinant and nonzero-kernel search:
  * `b=0`: singular ⇔ `a=0`.
  * `b≠0`: `a x + b x^7=0` has `x∈F49*` solution ⇔ `a/b = -x^6 ∈ μ8` ⇔ `a∈b μ8` (equivalently `a≠0` and `-a/b∈μ8`; `-1∈μ8`). Hence nonsingular ⇔ `a∉b μ8` (includes `a=0`).
* The 294 nonsingular graphs are exactly the 294 tracked `wplane` lines skew to both `L0` and `L∞`, with distinct line indices. `L0=57`, `L∞=0`, `S0` sorted line list (size 50) and the `t↦line` map agree exactly with the tracked round28 certificate. Geometry line hash `sha256=53a28a6d…e7cbb5` equals the certificate's.

### Graph and edge criterion

Vertices are the 294 nonsingular maps `(a,b)`; two distinct vertices are adjacent in `G` iff their graphs are skew as projective lines, iff `Δφ=φ_{Δa,Δb}` is nonsingular. Since graphs through 0 meet projectively iff `∃x≠0: φ(x)=ψ(x)`, i.e. iff the F7-linear difference map has nonzero kernel:

```
Δb=0:  edge ⇔ Δa≠0                 (automatic for distinct vertices with same b)
Δb≠0:  edge ⇔ Δa ∉ Δb·μ8
```

For **all C(294,2)=43,071 pairs**, three computations were required equal:
(1) the algebraic membership rule above, (2) direct F7 determinant of `φ_{Δa,Δb}` on basis `(1,w)`, (3) actual disjointness of the two tracked `wplane` line point sets. **Mismatches: 0.**

`G` has **294 vertices, 37,023 edges**, degree histogram `{251:168, 253:126}`.

## 2. Complement as 8-direction affine-line partitions

Write ambient points as `(a,b)∈F49×F7 ≅ F7^3`. The singular set is exactly the union
of the 8 central F7-lines through 0 in directions `D={(u,1):u∈μ8}`:
`{0} ∪ {(b u,b):b∈F7*,u∈μ8}` has `1+8·6=49` points. The 294 vertices are its
complement `A`.

For distinct vertices, `Δa∈Δb·μ8` (with `Δb≠0`) is equivalent to
`a'−a=(b'−b)u`, so the pair lies on one affine line parallel to `(u,1)`. Thus
the complement `H=overline G` has an edge exactly when the two vertices share one
of these 8-direction affine lines. Each direction has 49 parallel lines: one is
central (all singular, excluded), leaving **48 noncentral lines per direction**;
any `A`-point lies on one noncentral line in each of the 8 directions. Therefore:

* A clique in `G` is an independent set in `H`, i.e. a set of `A`-points with no two on a common noncentral `D`-line.
* Since each direction provides only 48 noncentral lines, `|clique|≤48`.
* A size-48 set must use **all 384 noncentral lines once in every direction**.

This gives the exact cover: **384 columns** (8 directions × 48 lines) and **294 rows**
(the maps/points, each covering its 8 incident lines). Every exact cover uses
`384/8=48` rows and is in bijection with a 48-clique. `build_lines.py` verified
on all 43,071 pairs that sharing a line equals non-adjacency in the stored `G`;
row degree is 8, column degree histogram is `{6:336, 7:48}` (sum of incidences
`294·8=2,352`). The complement `H` is 7-partite by `b` with layers `(48,41,41,41,41,41,41)`, 6,048 edges, degrees 40/42.

## 3. Exhaustive enumeration result

`exactcover.cpp`: bitset Algorithm X / DLX with active-row bitsets and minimum-candidate
(MRV) uncovered column; at each chosen row its 8 columns are covered and all rows
sharing any chosen column are removed; timed/node-capped only for safety.

```
C=384 N=294 nodes=25957 sols=21 stored=21 deadEnds=1627 capped=0 timedout=0 seconds=0.011
```

`verify.py` reran the exact cover in pure Python with integer bitsets:
solutions **21**, nodes **25,957**, dead ends **1,627**, 0.66 s, same set of 21 vertex
sets. Output `cliques_all.bin` is 21 records × 48 uint16 little-endian vertex indices.

Profiles of all 21 cliques (`b=0..6` counts in vertex set):

| tracked pack index | b-profile | lines shared with S0 (including axes) |
|---:|---|---:|
| 8 (S0) | `[48,0,0,0,0,0,0]` | 50 |
| 0..7, 9..20 (20 cliques) | `[6,7,7,7,7,7,7]` each | 8 each |

(`S0` lines in these 20 spreads: L0, L∞ plus six non-axis `b=0` lines.)

Finite structural note (observation only, not used in the count): four of the
nonstandard solutions (tracked indices 11,12,13,14) have the explicit product form
`{(a,b): a∈F7*·α, b∈F7} ∪ {(0,b): b∈F7*}`, where `α` spans an odd projective
F7-direction (`log_g α mod 8 ∈ {1,3,5,7}` for a primitive `g`); the other 16 have
seven `a`-values in every `b≠0` layer and no `a=0`.

## 4. Mapping to tracked spreads and full-spread validation

For each of the 21 cliques, `verify.py` took the 48 vertex line indices, added
the two fixed axes `L0=57` and `L∞=0`, sorted to a 50-line set, and checked on
the tracked geometry directly:

* 50 distinct tracked line indices; all pairwise intersections of point sets are empty;
* each line has 8 points; total incidences `50·8=400`;
* point-load histogram is exactly `{1:400}` (every point of `W(3,7)` covered once);
* the sorted 50-tuple equals a tracked spread in `exactcover_all.json`, one-to-one.

The resulting tracked pack indices are exactly **`[0,1,2,…,20]`**. Independently,
the tracked spreads containing both `L0=57` and `L∞=0` are exactly indices `0..20`
(21 spreads). Thus:

* intersection of exhaustive census with tracked1176 = **21 of 21**;
* tracked spreads in this slice not found by census = **0**;
* census cliques not tracked = **0 new**;
* new exotic spreads = **0**; `results.json["new_spreads"] = []`.

Explicit line lists for all 21 (including the one standard and 20 already-tracked
nonstandard) are in `cliques_lines.json`. There are no new-spread line lists to
report because none exist. S0 itself (tracked index 8) has lines

```
[0,57,67,77,80,90,93,103,106,116,126,129,139,142,152,155,165,175,178,188,191,
 201,204,214,224,227,237,240,250,253,263,273,276,286,289,299,302,312,322,325,
 335,338,348,351,361,371,374,384,387,397]
```

## 5. Global sanity check, tracked completeness, disjoint pairs

Tracked `w37-spread-pack-round6-20261226/exactcover_all.json` has
`enumeration_complete=true`, 1,176 distinct spreads, `disjoint_pair_count=0`,
intersection histogram `{1:176400, 8:514500}` over all `C(1176,2)=690900` pairs.

Our local count matches its global total exactly by double counting.
In `W(3,7)` there are 400 lines, each with 8 points, 8 lines through each point.
A fixed line meets `1+8·7=57` lines, so is skew to `400-57=343` lines; unordered
skew line pairs `=400·343/2=68,600`. The stabilizer action / symplectic equivalence
of ordered complementary isotropic-line pairs means every skew pair has the same
local count 21; each spread contains `C(50,2)=1225` skew pairs. Hence

```
total spreads = 68,600 · 21 / 1,225 = 1,176,
```

exactly the tracked complete-enumeration total (and `q^2(q^2-1)/2=49·48/2` for
elliptic ovoids of Q(4,7)). This is a strong independent consistency check that
the census missed nothing: 21 is not merely a lower bound.

Consequences for the new2cover task:

* This fixed-axis construction produces no spread outside the tracked 1176, so no new spread/exotic candidate and no disjoint partner can be extracted here. The conditional "if new spreads discovered, list them / pair them" branch is not triggered.
* Tracked round6 already reports a complete enumeration of all spreads with zero line-disjoint pairs. That global completeness is the tracked lane's result; this scratch work independently reproduces its total via the local census, and confirms the fixed-axis slice is entirely tracked. We did not separately re-run the global 400-point enumeration.
* Any hypothetical new2cover must come from non-spread-union constructions outside this self-adjoint fixed-axis clique slice; no disjoint-spread pair exists in the tracked exhaustive pack.

## 6. Files / reproduction (all under `scratch/spread-cliques-round29/`)

| file | role |
|---|---|
| `build_model.py` | rebuilds F49/wplane model, 343 determinants, 294 vertex lines, triple edge check, tracked slice; writes `model.json`, `graph_edges.txt`, `vertices.txt` |
| `build_lines.py` | builds 8-direction noncentral-line exact cover; validates it equals complement H; writes `lines_model.json` |
| `exactcover.cpp`, `exactcover.exe` | exhaustive bitset DLX enumeration; writes `cliques_all.bin` (21×48 uint16 LE) |
| `lines_matrix.txt` | 384 294 + 294 rows of 8 column ids |
| `verify.py` | independent full re-verification, Python exact-cover rerun, tracked mapping/coverage, double count; writes `results.json`, `cliques_lines.json` |
| `results.json` | machine-readable all counts, rules, hashes, 21 clique records with vertices/lines, empty `new_spreads` |
| `cliques_lines.json` | explicit 21 tracked-index → 50 line indices |
| `REPORT.md` | this report |

Reproduce:

```powershell
cd scratch\spread-cliques-round29
python build_model.py
python build_lines.py
g++ -O3 -std=c++17 exactcover.cpp -o exactcover.exe
.\exactcover.exe lines_matrix.txt cliques_all.bin 0 0
python verify.py
```

Scratch total about 0.85 MB (limit 200 MB). No commits, no tracked edits.
`git status` still only shows pre-existing tracked working-tree modifications made
by other lanes, none from this task.

## 7. Scope / confidence

* Exact finite-field arithmetic and exact tracked geometry; all 343 maps, all
  43,071 pairs, all 21 full spreads checked. High confidence in the finite statements.
* Census is exhaustive for the fixed ordered axes `L0={y=0}`, `L∞={x=0}` and the
  self-adjoint map family. By symplectic transitivity every skew line pair is
  equivalent, so 21 is also the count for any fixed skew pair; no claim is made
  here about other map families or other orbits beyond the tracked completeness
  already recorded in round6.
* "Exotic" here means any non-S0 clique in this slice: there are 20 such tracked
  cliques (all already in the tracked 1176), and 0 untracked ones.
