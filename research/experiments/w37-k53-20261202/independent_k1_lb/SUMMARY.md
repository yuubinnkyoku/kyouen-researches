# K(1)(W(3,7)): maximum independent set of H — search for 33 (negative result)

2026-12-02. Independent sub-experiment of `w37-k53-20261202`. Directory
`research/experiments/w37-k53-20261202/independent_k1_lb/`.

**Question.** `H` = the induced graph on the 343 points of `W(3,7)` that are not collinear with
board point 0. An independent set of `H` of size `k` together with point 0 is a partial ovoid
of `W(3,7)` of size `k+1`. Known: `alpha(H) >= 32` (a 32-set), i.e. `K(1)(W(3,7)) >= 33`;
upper bound 43 (Tallini); truth believed 33–35. **Goal: find an independent set of size 33 or
more.**

**Answer. Not found.** Best set = **32** (equal to the known bound), verified twice. No 33-set
appeared in ~6.4M tabu moves (five `k = 33` runs, two of them 3.1M moves each), ~12.5M
exact (0,1)/(1,2) augmentation tests at 32-sets, and 674 large-neighbourhood repairs. The
search is heuristic and **excludes nothing**; the structural statements in §3–§4 are proved.

Nothing outside this directory was written. No git operations. No PDFs/HTML. No `.exe`,
no `__pycache__` kept.

---

## 1. Board and graph (from the raw board file only)

`w37_board.txt` = `400 400`, then 400 lines of 8 point ids (the complete line set of `W(3,7)`).

| invariant | value |
|---|---|
| points collinear with point 0 (incl. 0) | 57 |
| `|V(H)|` | **343** = 7³ |
| degree | **48** (all vertices), edges **8232** |
| lines of the board meeting `H` in 7 points | 343 (each such line meets `perp(0)` in 1 point) |

`H` is vertex-transitive; its spectrum (computed from `adj.bin`) is
**48¹, 6¹⁶⁸, (−1)⁴⁸, (−8)¹²⁶** (exactly four distinct eigenvalues). Hence the Hoffman
(ratio) bound `alpha(H) <= 343·8/(48+8) = 49` (proved, and far too weak to help).

## 2. `H` is a Cayley graph of the Heisenberg group (verified for all 58 653 pairs)

Board point 0 is `<e3> = (0,0,0,1)` (ids are the lexicographic order of canonical
representatives, so the first id is `<e3>`), and `B(e3,p) = p₂`. Therefore

```
H = { p : p₂ != 0 } = { <(a,b,1,d)> : a,b,d in F_7 } ,          |H| = 343 = 7^3
```

and, for `w = (a,b)`, `t = d`, **`X ~ Y  <=>  t' - t = -det(w,w') = det(w',w)`**, i.e. `H` is the
Cayley graph of `H_3(F_7)` with connection set `S = {(0,u) : u != 0}` (48 elements) — the
parent's ansatz, confirmed in these coordinates (`analyze.py`, `structure.json`).

**Fibres.** For fixed `w` the 7 points `{(t,w) : t in F_7}` form a clique of size 7 meeting no
line: they are the cosets of the centre, 49 of them, and between two distinct fibres the edges
are a **perfect matching** `t' = t + det(w',w)`.

## 3. Consequences for the "union of cosets" ansatz (proved here)

Write `A_w = S ∩ F_w` for an independent set `S`. Pairwise disjointness of the matchings gives,
for all `w != w'`,

```
A_{w'} ∩ (A_w + det(w',w)) = empty      hence      |A_w| + |A_{w'}| <= 7 .        (*)
```

* a **full** fibre (`|A_w| = 7`) forces every other `A_{w'} = ∅`: `S` has size exactly 7.
  So the ansatz "independent set = union of full cosets" is **impossible for ≥ 2 cosets**
  (any two full fibres are joined by a perfect matching). The structured ansatz is dead.
* a 33-set uses **at least 10 fibres** (`7f/2 >= 33`), and **at most one** fibre may contain
  ≥ 4 points; the extremal profile is 11 fibres × 3 points (`3+3 = 6 <= 7`, allowed by (*)).
* the witness below uses 27 fibres: 22 of size 1 and 5 of size 2 (`structure.json`).

## 4. Method and move counts

All searches run on `adj.bin` (343 vertices, 48-regular, 8232 edges), 6 processes.

1. **`kset` — tabu search over `k`-subsets, minimising the number of internal edges**
   (best-improvement 1-out/1-in swaps, tabu tenure `7+rand(10+k/3)` with aspiration,
   random tie-breaking, perturbation restarts). This is the min-conflicts formulation:
   energy 0 ⟺ independent `k`-set.

   | `k` | runs | total moves | best energy reached | energy 0? |
   |---|---|---|---|---|
   | 32 | 3 | 60 + 92 + 92 | **0** | yes, in 60–92 moves |
   | **33** | 5 | **6 322 947** | **2** (never 1) | **no** |
   | 34 | 1 | 8 624 | 4 | no |
   | 35 | 1 | 8 045 | 5 | no |

   Every `k = 33` run reaches energy 2 within ~40 moves and then never leaves the energy-2
   plateau (2.1M–3.1M moves per run, `best=2` at the end).
2. **`walk` — plateau walk over 32-sets** with the exact augmentation tests at every visited
   32-set: (0,1) "a vertex outside with no selected neighbour" and (1,2) "remove `s ∈ S`, add
   two outside vertices whose only selected neighbour is `s`, non-adjacent to each other".
   (1,2) is the complete local test: a 33-set `T` has 32-subsets `T\{v}` on which the (0,1)
   test fires, so a walk that visits one finds a witness. Equal-size moves: swap `s` out for a
   vertex whose unique selected neighbour is `s`. 6 processes, ~**12.5M** augmentation passes
   (≈2.06M each), no success.
3. **`lns` — large-neighbourhood repair**: from a best `k`-set delete a vertex cover of its
   conflict edges, recompute the freed set `F = {x : N(x) ∩ S' = ∅}` and solve max independent
   set on `H[F]` exactly (bounded DFS). 674 repairs, no success — `F` is empty or too small,
   because the 32/33-sets reached are maximal.

### Plateau structure (the reason it is hard)

At the verified 32-witness **every** outside vertex has **at least 2** selected neighbours:

```
#(v outside S : |N(v) ∩ S| = j) , j = 0,1,2,3,4 :   0, 0, 16, 51, 65   (rest: j >= 5)
```

so `|F1| = 0`: **there is no equal-size plateau move at all** out of this set (and no (1,2)
pair either). The plateau graph on 32-sets is therefore extremely sparse — the walk keeps
restarting (a fresh 32-set every ~50–100 tabu moves), which is why previous searches and this
one all stall at 32. The companion energy landscape, `min energy(k)`: `0, 2, 4, 5` for
`k = 32, 33, 34, 35`, shows the same wall from the other side.

## 5. Verification of the best set (twice, independent sources)

`verify.py` rebuilds `W(3,7)` from `F_7^4` with `B(x,y) = x0y1 - x1y0 + x2y3 - x3y2`
(points = 1-dim subspaces, lines = totally isotropic 2-spaces) and checks that its line list
**equals the board file exactly** (400 lines), then

| check | result |
|---|---|
| (a) coordinates: all 496 pairs have `B != 0` (no two collinear) | **pass** |
| (b) raw board: every one of the 400 lines contains **at most 1** witness point | **pass** (max = 1) |
| every witness point is non-collinear with point 0 | **pass** |

So the witness plus point 0 is a partial ovoid of size **33**: it re-derives `K(1)(W(3,7)) >= 33`
from scratch (control that the machinery is right). It does **not** improve the bound.

Board ids of the witness (32): `19 30 36 40 46 54 85 96 105 114 119 127 166 175 180 184 203
224 225 228 251 264 278 286 291 293 309 319 349 362 387 391` (H-indices in `seed32.txt`).

## 6. Status

* **VERIFIED BY COMPUTATION:** the board, `|V(H)| = 343`, 48-regularity, 8232 edges, the Cayley
  representation, the fibre/perfect-matching decomposition, the spectrum, and the two
  verifications of the 32-witness.
* **PROVED (small, §3):** condition (*) `|A_w| + |A_{w'}| <= 7`; a full fibre forces `|S| = 7`;
  "union of ≥ 2 full cosets" is never independent; a 33-set needs ≥ 10 fibres and ≤ 1 fibre
  with ≥ 4 points. Hoffman: `alpha(H) <= 49`.
* **HEURISTIC / NOT PROVED:** no independent set of size 33 was found by ~6.4M tabu moves,
  ~12.5M exact augmentation tests and 674 repairs. `alpha(H) in [32, 49]` and
  `K(1)(W(3,7)) in [33, 44]` are unchanged by this experiment. The pattern
  `min energy(33) = 2` and `|F1| = 0` suggests — but does not prove — that `alpha(H) = 32`.

## 7. Files

| file | content |
|---|---|
| `build_graph.py` | builds `H` from the raw board → `adj.bin`, `h_ids.txt` |
| `adj.bin` (16 464 B) | 343 × 6 uint64 adjacency rows |
| `h_ids.txt` | H-index → board point id |
| `search.c` | tabu `k`-set engine (`kset`) + earlier walk |
| `walk.c` | plateau walk with exact (0,1)/(1,2) augmentation tests |
| `lns.c` | tabu + large-neighbourhood repair |
| `verify.py` | two independent verifications (coordinates, raw board) → `verify_out.txt` |
| `analyze.py` | Cayley/fibre structure + plateau statistics → `structure.json` |
| `seed32.txt` | the best independent set (32 H-indices) |
| `witness.json` | the set, both verifications, `partial_ovoid_size_with_point_0 = 33` |
| `verify_out.txt`, `structure.json` | outputs |
| `log_*.txt` | run logs (move counts quoted in §4) |

Reproduce (in this directory):

```sh
python build_graph.py
gcc -O3 -march=native -o search.exe search.c && ./search.exe kset 33 101 300000   # best energy 2
gcc -O3 -march=native -o walk.exe   walk.c   && ./walk.exe seed32.txt 11 300000    # no witness
python verify.py seed32.txt        # both verifications pass
python analyze.py  seed32.txt      # structure + plateau statistics
```
