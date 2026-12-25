# Lansdown--Niemeyer `PSL(2,7)` hemisystems on `Q(4,7)` and invariant point `m`-ovoids

Date: 2026-12-26 (Asia/Tokyo)
Shared task: `task-11`
Status: complete finite computation; scripts deterministic, all checks pass.
Scope of writes: only this new directory. No tracked file was edited, no commit/push was made.

## Headline results

1. **Reproduced the Lansdown--Niemeyer construction** (`arXiv:1908.08886`, Section 3) for rank `d=2`, `q=7`, i.e. `Q(4,7)`:
   * `B = Omega(W) ~= PSL(2,7)` has order 168; `A = <B,tau>` has order 336.
   * `B` has **10 orbits on the 400 maximals (lines)**, of sizes `8^8, 168^2`.
     `A` has **5 orbits on the maximals**, of sizes `16^4, 336`; each `A`-orbit splits into two equal `B`-orbits, swapped by `tau`.
   * All `2^5 = 32` AB-lemma choices are hemisystems: 200 lines, every one of the 400 points on exactly 4 chosen lines.
   * Exhaustive check over all `2^10 = 1024` unions of `B`-line-orbits shows these **32 are all the `B`-invariant hemisystems**. They form 16 complementary pairs. There is **no `A`-invariant hemisystem**.

2. **Novel probe: invariant `m`-ovoids of the 400 POINTS of `Q(4,7)`** (equivalently, via `Q(4,7) ~= W(3,7)`, line-side `m`-covers of `W(3,7)`):
   * `B` and `A` have the **same 9 point orbits**, of sizes `8, 56^4, 42^4`.
   * Exact census of all `2^9 = 512` orbit unions, corroborated by `scipy.optimize.milp` (HiGHS):

     | `m` | invariant `m`-ovoids | MILP feasibility status |
     |---|---|---|
     | 0 | 1 (empty) | 0 (optimal/feasible) |
     | 1 | 4 | 0 |
     | 2 | **0** | **2 (infeasible)** |
     | 3 | **0** | **2 (infeasible)** |
     | 4 | **0** | **2 (infeasible)** |
     | 5 | **0** | **2 (infeasible)** |
     | 6 | **0** | **2 (infeasible)** |
     | 7 | 4 (complements of the 4 one-ovoids) | 0 |
     | 8 | 1 (full point set) | 0 |

   * **There is no `B`-invariant or `A`-invariant 4-ovoid (hence no invariant line-side 4-cover) and no invariant 2-ovoid (line-side 2-cover) of `Q(4,7)`.** The MILP single-solve status is `2` with message
     `The problem is infeasible. (HiGHS Status 8: model_status is Infeasible; primal_status is None)`
     for `m=2,3,4,5,6`.
   * The four `m=1` solutions are **classical elliptic hyperplane sections** `Q^-(3,7) = W (+) <u>` (an 8-point conic in `W` plus one 42-point orbit). They are not new exotic ovoids.
   * **Split test is vacuous:** there is no invariant `m=4` set to split, and no invariant `m=2` set exists. No positive splitting result.
   * Any larger subgroup of `O(V)` containing `B` also has no invariant `m=2..6` point ovoid, since invariance under it would imply `B`-invariance.

3. **Independent verification passed.** `verify_independent.py` rebuilds a second `Q(4,7)` model (scaled anisotropic plane, different projective normalisation), generates `B` independently from the symmetric-square representation of `SL(2,7)` (its 168 matrices are exactly the `Omega(W)` matrices found by derived-subgroup enumeration), and recovers all orbit sizes, the census `{0:1, 1:4, 7:4, 8:1}`, and the 32 hemisystems.

4. **Minor wording observation on the paper's count.** Theorem 1.1 states there are `2n` hemisystems where `n` is the number of `Omega_3(q)`-orbits on maximals. In our case the `B`-orbit count is `10`, the `A`-orbit count is `5`, and the AB-lemma gives `2^5 = 32`, which is exactly the total found. Thus the extracted statement's `2n` does not match the exact count for `(d,q)=(2,7)`; the likely intended formula is `2^m` where `m` is the number of `A`-orbits (each `A`-orbit splitting into two `B`-orbits), as in Lemma 2.5. We report the computed facts rather than altering the literature statement.

---

## 1. Explicit model and groups

Basis of `V = F_7^5`, in order:

```
(z, e0, f0, x, y)
```

Symmetric bilinear form `beta(v,w) = v G w^T` (columns) with Gram matrix

```
G = diag( [[1,0,0],[0,0,1],[0,1,0]], [[2,0],[0,2]] )
```

so

```
beta(v,w) = z*z' + e0*f0' + f0*e0' + 2 x*x' + 2 y*y'   (mod 7),
kappa(v)   = beta(v,v)/2 = 4 z^2 + e0*f0 + x^2 + y^2   (mod 7).
```

Here `W = <z,e0,f0>` is the 3-dimensional parabolic subspace (`beta(e0,f0)=1`, `beta(z,z)=1`) and `U = <x,y>` is an anisotropic (elliptic) plane because `x^2+y^2=0` has only the zero solution over `F_7` (`-1 = 6` is a nonsquare). `V = W perp U`.

The paper's involution is

```
tau = diag(-1,1,1,1,1),
```
which fixes `U` pointwise and acts on `W` as `diag(-1,1,1)`. It has determinant `-1`, order 2, and preserves `kappa`.

Groups (all acting on `V` as `g (+) I_U`, i.e. fixing every vector of `U`):

| group | order | element-order distribution |
|---|---|---|
| `O(W)` | 672 | `1:1, 2:99, 3:56, 4:84, 6:168, 7:48, 8:168, 14:48` |
| `SO(W)` | 336 | `1:1, 2:49, 3:56, 4:42, 6:56, 7:48, 8:84` |
| `B = Omega(W) = [SO(W),SO(W)]` | 168 | `1:1, 2:21, 3:56, 4:42, 7:48` (order distribution of `PSL(2,7)`) |
| `A = <B,tau>` | 336 | `1:1, 2:49, 3:56, 4:42, 6:56, 7:48, 8:84` |

`B` is normal in `SO(W)` and in `A`; `tau` is not in `B`; `A = B union tau B`.

### Independent description of `B` from `SL(2,7)`

`SL(2,7)` acts on symmetric `2 x 2` matrices `A=[[a,b],[b,c]]` by `A -> g A g^T`, preserving `det(A)=ac-b^2`. The two generators
`S=[[0,-1],[1,0]]`, `T=[[1,1],[0,1]]` give 3x3 matrices in coordinates `(a,b,c)`; conjugating by

```
R = [[0,1,0],[1,0,0],[0,0,3]]      (columns: images of (a,b,c)-basis in (z,e0,f0)-coordinates)
```

produces two isometries of `G_W`:

```
gS = [[6,0,0],[0,0,5],[0,3,0]]   (order 2),
gT = [[1,0,5],[2,1,5],[0,0,1]]   (order 7),
(gS*gT) has order 3.
```

The closure of `<gS,gT>` has exactly 168 elements, is generated by two matrices, and equals the 168 matrices of `Omega(W)` obtained independently by enumerating the 672 isometries of `G_W` and taking the derived subgroup. The full closure with `tau` equals `A`.

---

## 2. Geometry check: `Q(4,7)`

`geometry.py` constructs projective points as canonical vectors (first nonzero coordinate 1) and maximals as totally singular 2-spaces.

* `PG(4,7)` has `(7^5-1)/6 = 2801` points; exactly **400** are singular (`kappa=0`).
* There are **400** totally singular projective lines, each with **8** points; each point lies on **8** lines.
* For each singular point `p`, exactly **56** other singular points `q` satisfy `beta(p,q)=0`; the unordered orthogonal pairs number `400*56/2 = 11200`.
* Every orthogonal pair spans a unique line; line pairs exhaust the 11200 orthogonal pairs, so two distinct points lie on at most one line.
* Generalized-quadrangle axiom checked for all `400 x 400`: for every line `L` and every point `p not in L`, exactly one point of `L` is collinear with `p`.

Thus the incidence structure is `GQ(7,7) = Q(4,7)`, with `400` points and `400` lines.

---

## 3. Part A: reproducing the Lansdown--Niemeyer hemisystems

Source read: `scratch/lead-lit/1908.08886.txt` / `.pdf`, especially Section 2.4 (AB-Lemma, Lemma 2.5) and Section 3 (construction, Lemmas 3.2--3.10).

### 3.1 Orbits on points

Both `B` and `A` have 9 orbits, and the orbit partitions are identical (paper Corollary 3.6). Directly verified for all 400 points: `tau(p)` always lies in the `B`-orbit of `p`.

| point orbit | size | `U`-direction of `(x,y)` | `kappa_U` of representative | square class | geometry |
|---|---|---|---|---|---|
| `O0` | 8 | -- (`u=0`) | -- | -- | the 8-point conic `Q(2,7) = Q cap PG(W)` |
| `O1` | 56 | `(1,5)` | 5 | nonsquare | `O0 union O1 = Q^+(3,7) = W (+) <(1,5)>`, 64 points |
| `O2` | 56 | `(1,2)` | 5 | nonsquare | `O0 union O2 = Q^+(3,7) = W (+) <(1,2)>`, 64 points |
| `O3` | 56 | `(1,3)` | 3 | nonsquare | `O0 union O3 = Q^+(3,7) = W (+) <(1,3)>`, 64 points |
| `O4` | 56 | `(1,4)` | 3 | nonsquare | `O0 union O4 = Q^+(3,7) = W (+) <(1,4)>`, 64 points |
| `O5` | 42 | `(0,1)` | 1 | square | `O0 union O5 = Q^-(3,7) = W (+) <(0,1)>`, 50 points |
| `O6` | 42 | `(1,0)` | 1 | square | `O0 union O6 = Q^-(3,7) = W (+) <(1,0)>`, 50 points |
| `O7` | 42 | `(1,1)` | 2 | square | `O0 union O7 = Q^-(3,7) = W (+) <(1,1)>`, 50 points |
| `O8` | 42 | `(1,6)` | 2 | square | `O0 union O8 = Q^-(3,7) = W (+) <(1,6)>`, 50 points |

Here `kappa_U(x,y)=x^2+y^2` and directions in `U` are normalized by first nonzero coordinate 1. For each of the eight hyperplanes `W (+) <u>`, the script verified that its set of singular points is exactly `O0 union O_i` (`50` for the four elliptic directions, `64` for the four hyperbolic directions). This explains all nine orbits geometrically, and gives the sizes combinatorially: in `W`, `kappa(w)=c` has 56 vectors for nonzero square `c` and 42 vectors for nonsquare `c`; the sign `c = -kappa_U(u)` flips the square class because `-1` is a nonsquare in `F_7`.

### 3.2 Orbits on maximals (lines)

Direct group action on the 400 lines gives:

| | orbit sizes | count |
|---|---|---|
| `B` on maximals | `8,8,8,8,8,8,8,8, 168,168` | `n = 10` |
| `A` on maximals | `16,16,16,16, 336` | `m = 5` |

The `A`-pairs of `B`-orbits (indices as in `output/orbits.json`, sorted by minimal line index) are

```
[0,7], [1,6], [2,5], [3,4], [8,9].
```

Each pair is swapped by `tau`; for all 400 lines, `tau(M)` is never in the `B`-orbit of `M` (paper Lemma 3.9 verified exhaustively).

Geometric reading, confirmed by line--point incidence and pairwise line intersections:

* Each of the four hyperbolic sections `Q^+(3,7)=W (+) <u>` is a `(q+1) x (q+1)=8 x 8` grid with 16 lines in two reguli of 8. The eight size-8 `B`-orbits are exactly these eight reguli: within one orbit all `C(8,2)=28` line pairs are skew (0 common points); across the two orbits of one `A`-pair all `8*8=64` cross pairs meet in exactly 1 point. Each size-16 `A`-orbit is the full set of 16 lines of one hyperbolic section.
* The remaining `400-64=336` lines are the "generic" lines not contained in any hyperbolic section. `B` splits them into two orbits of 168, which `tau` swaps; `A` is transitive on all 336.

### 3.3 All `B`-invariant hemisystems

A hemisystem here is a set `H` of maximals with every point on exactly 4 chosen maximals; it must contain `400*4/8=200` lines. All `2^10=1024` unions of `B`-orbits on maximals were tested exactly:

* **32** have size 200 and point-load histogram `{4: 400}`.
* All 32 are exactly the AB-lemma choices: choose one of the two `B`-orbits from each of the 5 `A`-orbits (`2^5 = 32`).
* All 32 are **all** the `B`-invariant hemisystems (no non-AB pattern occurs).
* They form 16 complementary pairs (`H` and its complement are both hemisystems).
* An `A`-invariant set is a union of the five `A`-orbits of sizes `16,16,16,16,336`; no such union has size 200 and load 4. Explicitly: subsets of `{16,16,16,16,336}` cannot sum to 200 without including 336, which already exceeds 200. So there are **0 `A`-invariant hemisystems**.

The 32 masks over the ten `B`-line-orbits, chosen orbit lists, and SHA-256 hashes of the sorted line sets are in `output/ls_hemisystems.json`.

#### Elementary load explanation for the 32 AB hemisystems

Take one of the two regulus `B`-orbits (8 lines) from each of the four hyperbolic grids, plus one of the two `B`-halves (168 generic lines):

* `p in O5..O8` (elliptic direction, 42 points): no hyperbolic section containing `p` has lines through it (`Q^-(3,7)` is line-free); all 8 lines through `p` are generic. Choosing one half of the generic lines puts `8/2=4` chosen lines through `p`.
* `p in O1..O4` (hyperbolic direction, 56 points): `p` lies on 2 lines in its own `Q^+(3,7)` section (one from each regulus), of which the chosen regulus contributes 1, and on 6 generic lines, of which the chosen half contributes 3; total `1+3=4`.
* `p in O0` (the conic in `W`, 8 points): `p` lies on exactly one line of each regulus of each hyperbolic section; choosing one regulus per section contributes `4`; generic lines avoid `O0`. Total 4.

Thus every point has load 4, and independent of the choices there are `2^4 * 2 = 32` hemisystems.

---

## 4. Part B: invariant `m`-ovoids of `Q(4,7)` points (novel probe)

### 4.1 Dictionary

An **`m`-ovoid of points** of `Q(4,7)` is a subset `S` of the 400 singular projective points with `|S cap L| = m` for every maximal line `L`. Necessarily `|S| = m(q^2+1) = 50m`, and the complement is an `(8-m)`-ovoid. Under the standard duality `Q(4,7) ~= W(3,7)` (points of `Q` <-> lines of `W`, lines of `Q` <-> points of `W`), a point `m`-ovoid of `Q(4,7)` corresponds to a **line-side `m`-cover** of `W(3,7)` (a set of `50m` lines with every point on `m` of them). This is the dual side; the Lansdown--Niemeyer hemisystems are subsets of `Q`-maximals, i.e. the other side.

### 4.2 Orbit equations

Since `A` and `B` have identical point orbits, a subset of the 400 points is `A`-invariant iff it is `B`-invariant, and both are unions of `O0,...,O8`. Let `x_i in {0,1}` indicate whether `O_i` is included. For each line `L`, the load is the sum of the orbit-intersection counts `a_{L,i}=|L cap O_i|`.

The 400 line equations collapse to exactly **five row types**:

| point-orbit counts `(O0,O1,O2,O3,O4,O5,O6,O7,O8)` | number of lines |
|---|---|
| `(0,1,1,1,1,1,1,1,1)` (generic lines) | 336 |
| `(1,7,0,0,0,0,0,0,0)` | 16 |
| `(1,0,7,0,0,0,0,0,0)` | 16 |
| `(1,0,0,7,0,0,0,0,0)` | 16 |
| `(1,0,0,0,7,0,0,0,0)` | 16 |

So the system is

```
(generic)   x1+x2+x3+x4+x5+x6+x7+x8 = m
(special k) x0 + 7*x_k = m           for k = 1,2,3,4
```

with all `x_i in {0,1}`.

**Complete elementary solution.** The four special equations force `x1=x2=x3=x4=:a`, and `m=x0+7a`.

* If `a=0`, then `m=x0 in {0,1}`. The generic equation is `x5+x6+x7+x8=m`:
  * `m=0`: all `x5..x8=0` -> 1 solution (empty set).
  * `m=1`: exactly one of the four 42-point orbits is chosen -> 4 solutions, each `O0 union O_{5+j}`, size `8+42=50`.
* If `a=1`, then `m=7+x0 in {7,8}`. The generic equation is `4+x5+x6+x7+x8=m`:
  * `m=7`, `x0=0`: choose exactly 3 of the four 42-point orbits -> 4 solutions (complements of the four `m=1` sets).
  * `m=8`, `x0=1`: all `x5..x8=1` -> 1 solution (all 400 points).
* No other values of `m` are possible. In particular **`m=2,3,4,5,6` have no solution**.

This hand proof is exactly corroborated by both exhaustive enumeration and MILP below.

### 4.3 Exact census and MILP statuses

`invariant_movoids.py` runs two independent solution methods on the same 400 x 9 orbit-incidence matrix for `B` and again for `A` (the matrices are equal):

1. exhaustive enumeration of all `2^9 = 512` subsets;
2. `scipy.optimize.milp` (HiGHS) with 9 binary variables and 400 equality constraints `A x = m*1`; feasible cases are then fully enumerated by no-good cuts until the MILP reports infeasible.

Both `B`-invariant and `A`-invariant runs give:

| `m` | brute-force count | MILP single status | MILP-enumerated count after cuts | terminal status after enumeration |
|---|---|---|---|---|
| 0 | 1 | 0 | 1 | 2 (no more solutions) |
| 1 | 4 | 0 | 4 | 2 |
| 2 | 0 | **2** | 0 | 2 |
| 3 | 0 | **2** | 0 | 2 |
| 4 | 0 | **2** | 0 | 2 |
| 5 | 0 | **2** | 0 | 2 |
| 6 | 0 | **2** | 0 | 2 |
| 7 | 4 | 0 | 4 | 2 |
| 8 | 1 | 0 | 1 | 2 |

`brute_force == MILP enumeration` for every `m`; every witness has size `50m` and load histogram `{m:400}`. For `m=2..6` the exact HiGHS message is `The problem is infeasible. (HiGHS Status 8: model_status is Infeasible; primal_status is None)`.

Masks (`x8...x0` as 9-bit strings):

```
m=0: 000000000
m=1: 000100001, 001000001, 010000001, 100000001   (i.e. {O0,O5}, {O0,O6}, {O0,O7}, {O0,O8})
m=2..6: none
m=7: 011111110, 101111110, 110111110, 111011110   (complements of the m=1 masks)
m=8: 111111111
```

### 4.4 The four `m=1` witnesses are classical elliptic hyperplane sections

For each `m=1` mask, the script verifies all 400 line loads equal 1 and that the 50 points are exactly the singular points of `W (+) <u>` for a direction with `kappa_U(u)` a nonzero square. These are the classical elliptic quadrics `Q^-(3,7)` embedded as hyperplane sections of `Q(4,7)`; each is an ovoid. Explicit point coordinates for all four witnesses are in `output/invariant_movoids.json` under `m1_witnesses_elliptic_hyperplane_sections`.

### 4.5 Complements, intersections, unions

* Complement maps an `m`-ovoid to an `(8-m)`-ovoid; the `m=7` solutions are exactly the complements of the four `m=1` solutions, and `m=0 <-> m=8` are empty/full. No `m=4` solution exists to be self-complementary.
* Pairwise operations among the four `m=1` ovoids:
  * intersection of any two is the common conic `O0` (8 points), with line loads `{0:336, 1:64}`: not an ovoid;
  * union of any two has size 92, with line loads `{1:64, 2:336}`: not an ovoid.
* More generally, all `C(8,2)=28` pairs among the 8 nontrivial invariant solutions (the four `m=1` and their four `m=7` complements), under each of the 5 operations intersection, union, symmetric difference, and both set differences (`28*5=140` outcomes), were checked. The constant-load outcomes are only: empty set, full set, or one of the original eight `m=1`/`m=7` solutions. **No new nontrivial `m`-ovoid arises from any pairwise intersection, union, symmetric difference, or difference.** All `140` result histograms and sizes are recorded in `output/invariant_movoids.json` (`operation_patterns`).

### 4.6 Split test and interpretation

The task asks, for any invariant `m=4` solution `S` (200 points), to test whether `S` decomposes into two disjoint `m=2` point ovoids. Here:

* there is no `B`-invariant / `A`-invariant `m=4` solution (`MILP status 2` and exhaustive `512`-subset check);
* there is also no invariant `m=2` solution.

Hence the split test is **vacuous / not applicable**; no positive split exists. It is logically impossible for this `B` (or any overgroup of it) to produce a line-side 4-cover this way.

Interpretation in the repo's earlier language:

* `Q(4,7)` point `m`-ovoids are `W(3,7)` line-side `m`-covers. This PSL(2,7) family yields **no** invariant line-side 2-cover and **no** invariant line-side 4-cover. In particular no known line-side cover can be invariant under this embedded `B`/`A`; a `B`-invariant one at `m=2` or `m=4` would have appeared in the census.
* This is a negative result about the `PSL(2,7)` symmetry family, not about arbitrary covers: non-invariant line-side covers at `m=2` and `m=4` are already known elsewhere in the repo and are not excluded here.
* The positive by-product is four classical `B`-invariant elliptic hyperplane sections (ovoids) of `Q(4,7)`, equivalently four `B`-invariant classical spreads on the dual side; these are explicitly verified but not claimed to be new.

---

## 5. Independent verification

`verify_independent.py` intentionally does not use `geometry.py`'s geometry or group construction (it imports `geometry` only to compare the matrix set `B` computed in two ways):

1. **Alternative group construction.** `B` is generated by `gS,gT` from `SL(2,7)` on symmetric squares, as described in Section 1. Closure gives 168 matrices with order signature `1:1,2:21,3:56,4:42,7:48`; their set equals the 168 derived-subgroup matrices from `geometry.py`. Adding `tau` gives 336 matrices equal to `A`.
2. **Alternative model.** `F_7^5` with `kappa'(v)=4z^2+e0 f0+3x^2+3y^2` (anisotropic plane scaled by 3) and projective normalization by last nonzero coordinate = 1. It also has 400 singular points and 400 totally singular lines with 8 points / 8 lines per point; `kappa'` polar identity verified on the basis. This is a genuinely different coordinate presentation and deterministic ordering.
3. **Orbits.** Recomputing permutations yields point orbit sizes `[8,56,56,56,56,42,42,42,42]`, line `B` orbit sizes `8^8,168^2`, line `A` orbit sizes `16^4,336`; `A`-pairs of `B` orbits split into equal halves and are swapped by `tau`; `tau` stays in the same `B` point orbit for all 400 points and leaves the `B` line orbit for all 400 lines.
4. **Point `m`-ovoid census.** Brute force over all 512 orbit subsets on the new model gives exactly `{m:count} = {0:1, 1:4, 7:4, 8:1}` with sizes `0,50,350,400`, and the 400 line rows again have 5 types with multiplicities `336,16,16,16,16`. This matches `output/invariant_movoids.json`.
5. **Hemisystems.** Exhaustive enumeration over the `2^10` line-orbit unions gives exactly 32 `B`-invariant hemisystems, all size 200 with point load 4, exactly all `2^5` AB choices, 16 complementary pairs, zero `A`-invariant hemisystems. This matches `output/ls_hemisystems.json`.

All assertions pass; SHA-256 hashes of the primary output files are stored in `output/verification.json`.

---

## 6. Files and reproduction

Directory `research/experiments/w37-ls-psl27-hemisystems-20261226/`:

| file | purpose |
|---|---|
| `README.md` | this report |
| `geometry.py` | explicit `Q(4,7)` model, `O(W)`/`B`/`A` construction, actions, orbits |
| `ls_hemisystems.py` | Part A: geometry/group checks, orbit outputs, exhaustive hemisystem classification |
| `invariant_movoids.py` | Part B: orbit incidence, brute-force + MILP census, witnesses, set-op checks |
| `verify_independent.py` | clean-room second model / `SL(2,7)` group / independent counts and output comparison |
| `output/groups.json` | group orders, exponent/order distributions, model metadata |
| `output/orbits.json` | explicit orbit membership, `A`-pairs, incidence counts, regulus/grid checks |
| `output/ls_hemisystems.json` | all 32 hemisystems with masks, sizes, load histograms and hashes |
| `output/invariant_movoids.json` | orbit geometry, row types, all census results, MILP statuses, `m=1` witnesses, set-op patterns, split-test record |
| `output/verification.json` | independent checks and output SHA-256 hashes |

Run from this directory (Python 3.12; `numpy 2.5.1`, `scipy 1.18.0` available as `python`):

```powershell
python ls_hemisystems.py        # ~47 s
python invariant_movoids.py     # exact census; HiGHS MILP calls
python verify_independent.py    # independent model and checks
```

All scripts are deterministic; output JSON sizes total under 100 KB. No temporary files or caches are kept in this directory.

## 7. Limits

* Only rank `d=2`, `q=7`, `Q(4,7)`, and only the specific embedded `B=Omega(W)`, `A=<B,tau>` are computed. No general-`q` or higher-rank claim is made.
* The `m=2..6` zeros are exact for `B`- and `A`-invariant point sets (and any overgroup of `B`). They say nothing about arbitrary (non-invariant) `Q`-point `m`-ovoids / `W` line-side `m`-covers; non-invariant examples at `m=2` and `m=4` in particular are already recorded in the repo and are not excluded here.
* No explicit coordinate duality `Q(4,7) -> W(3,7)` is constructed or needed: the conclusion is stated on the `Q` point side and via the standard dictionary on the `W` line side. No comparison with a specific `Y0` or Singer cover was required because there is no invariant `m=2` or `m=4` witness to compare.
* The abelian/normal-subgroup structure of `B` is identified by order signature and independent `SL(2,7)` generation; the paper citations are used for the theoretical `PSL(2,7)` identification.
