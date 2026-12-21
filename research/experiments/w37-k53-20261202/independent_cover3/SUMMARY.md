# 3-cover of W(3,7) — attempt report (independent_cover3)

**Status: NOT ACHIEVED.** No set of 150 lines of W(3,7) with every point on exactly 3 of
them was constructed here. What *is* delivered: a verified coordinate model of W(3,7), a
verified spread, a numerically verified explicit form of the W(3,7)/Q(4,7) duality, the
exact BLP recipe (from the published paper, which is more precise than the task
paraphrase), and several negative results that narrow the search space.

Label key used below: **[VERIFIED]** = machine-checked in this directory;
**[PROVED-BY-EXHAUSTION]** = complete finite search, no solution; **[NEGATIVE]** = search
failed within a stated budget (no mathematical conclusion); **[LITERATURE]** = quoted from
the published paper.

---

## 1. The space and its model [VERIFIED]

`w37lib.py`: points = 1-spaces of `F_7^4` (first non-zero coordinate normalised to 1, 400
of them); lines = totally isotropic 2-spaces for `<x,y> = x0*y2 - x2*y0 + x1*y3 - x3*y1`
(400 of them); a 2-space span(p,r) is totally isotropic iff `<p,r> = 0`.

Machine checks (`verify_cover.py`, all PASS):

- 400 points, 400 lines, every line has 8 points, every point is on 8 lines;
- every line is totally isotropic; two distinct lines meet in at most one point;
- incidence matrix `A` (400x400, points x lines): `A 1 = 8 1`, `1^T A = 8 1^T`;
- `rank_R(A) = 225`, so `dim ker A = 175`;
- `A A^T = 8 I + (0/1 collinearity matrix)`, collinearity graph 56-regular with spectrum
  `{64^1, 14^224, 0^175}` (i.e. SRG(400,56,6,8), verified numerically).

Consequence worth recording: `Ax = 3·1` has the affine solution space `(3/8)·1 + ker A` of
dimension 175 over R; the uniform vector (every line with weight 3/8) is the LP optimum,
and a 3-cover is a 0/1 point of that 175-dimensional affine space.

## 2. A verified spread (1-cover) [VERIFIED]

`find_spread.py` finds 50 pairwise disjoint lines partitioning all 400 points
(exact cover, MRV branching, 61 nodes). It is stored in `cover3_w37.json` under `"spread"`.

## 3. The duality W(3,7) <-> Q(4,7), stated precisely and checked numerically [VERIFIED]

Direction (this is the only direction relevant here):

- **point P of W(3,7)  <->  line `l_P` of Q(4,7)**, where `l_P` = the 8 lines of W through
  P, seen as points of Q via Plücker;
- **line U = span(u,v) of W(3,7)  <->  point `[u∧v]` of Q(4,7)**, where
  `Q(4,7) = Q^+(5,7) ∩ H`, `Q^+(5,7)` is the Klein quadric in `PG(∧^2 F_7^4) = PG(5,7)`
  and `H = {omega = 0}` is the hyperplane `<u,v> = 0`; explicitly with Plücker coordinates
  `x_ij = u_i v_j - u_j v_i`: Klein relation `x01 x23 - x02 x13 + x03 x12 = 0`, and
  `H: x02 + x13 = 0`;
- incidence is preserved: `P ∈ U  <=>  [u∧v] ∈ l_P`.

`verify_cover.py` checks this numerically: all 400 Plücker vectors lie on the Klein quadric
and in H; the 8 lines through each point span a projective line (rank 2); the incidence
equivalence holds on a grid of samples; and **the found spread maps to an ovoid of Q(4,7)**
(each of the 400 lines `l_P` meets the 50 Plücker points in exactly 1 point).

Therefore:

- a **3-cover of W(3,7)** (150 lines, every point on 3) **= a 3-ovoid of Q(4,7)**
  (150 points, every line meets it in 3) — this is the object BLP construct;
- a **3-ovoid of W(3,7)** (150 points, every line contains 3) **= a 3-cover of Q(4,7)** —
  a *different* object in a *different* space (the dual GQ). Its existence is not implied
  by, and does not imply, a 3-cover of W(3,7). **Answer to the question posed: no
  bearing.** (For context [LITERATURE]: for q odd, W(3,q) admits partitions into 2-ovoids,
  hence m-ovoids for every even m; that yields nothing for m = 3.)

## 4. BLP's actual recipe (source text) [LITERATURE]

J. Bamberg, M. Law, T. Penttila, *Tight sets and m-ovoids of generalised quadrangles*,
Combinatorica 29 (2009) 1–17, Example 5 (quoted from the authors' PDF, `blp2.txt` lines
465–470):

> "For q = 7, let Q− be a 3-dimensional elliptic quadric embedded in Q(4,7) as a hyperplane
> section. Then the stabiliser in PGO(5,7) of Q− has two conjugacy classes of subgroups of
> order 96 with orbits on the points of Q(4,7) of lengths {2, 6, 8, 24^4, 48^6}. These
> subgroups are isomorphic to C2^4 o (C2 × C2), and exactly one of them has orbits on lines
> of Q(4,7) of lengths {16, 48^2, 96^3}. The union of a particular choice of orbits on
> points of this subgroup of lengths 6, 24, 24, 48, 48 is a 3-ovoid of Q(4,7)."

Corrections to the task's paraphrase: the subgroup has **order 96** (not 64), its point
orbits are `{2, 6, 8, 24, 24, 24, 24, 48, 48, 48, 48, 48, 48}` (2+6+8+4·24+6·48 = 400), and
the 3-ovoid is the union of the five orbits of sizes 6, 24, 24, 48, 48 (= 150).

## 5. What failed and why (all negative results)

1. **Union of three disjoint spreads — impossible [PROVED-BY-EXHAUSTION].**
   `find_spread.py` runs a complete exact-cover search for a spread inside the complement
   of the found spread: the search tree closes with **94,269 nodes and no solution**.
   Hence that spread admits no disjoint partner, and a union of 3 pairwise disjoint spreads
   (the naive 3-cover) does not exist for this spread. (Whether all spreads of W(3,7) are
   equivalent under PSp(4,7) was not verified, so the statement is proved for the stored
   spread, not for every spread.) Note this is consistent with the literature: 3 pairwise
   disjoint ovoids of Q(4,7) would be exactly such a union, and BLP's 3-ovoid is not of
   that form.
2. **MILP (HiGHS via `scipy.optimize.milp`) — [NEGATIVE].** 400 binary variables, 400
   equalities `Ax = 3`; `time_limit = 240 s`: "Time limit reached", `primal_status = None`
   — not even a feasible solution was found. The LP optimum is the uniform 3/8, so the
   relaxation gives no guidance.
3. **Tabu local search — [NEGATIVE].** Cost `Σ_p (cov_p - 3)^2` (0 = solution), best-improvement
   swaps `L -> M` with exact O(1) delta using
   `delta = Σ_{p∈L}(-2c_p+7) + Σ_{p∈M}(2c_p-5) - 2·[L meets M]`. Six parallel workers in
   `tabu2.py` (≈593k moves) plus an earlier run (≈140k moves, script not kept); best cost
   reached **24** (typical final best 24–34). Restarts and perturbation did not close the
   gap.
4. **Group-orbit search on the Levi factor of Q(4,7) — [PROVED-BY-EXHAUSTION for that
   group].** `orbit_search_q47.py` builds `Q(4,7)`: `Q(x) = x0^2 + 4x1^2 + x2 x3 + x4^2`,
  `E = Q ∩ {x4 = 0}` an elliptic quadric `Q^-(3,7)` (a hyperplane section), and the Levi
   factor of `Stab(E)` generated by four explicit geometric similarities (swap x2/x3,
   diagonal scaling, x1 -> -x1, a norm-1 torus on (x0,x1)). The generated group has order
   **192** and point orbits of sizes `{2, 6, 8, 24, 24, 48, 48, 48, 48, 48, 96}`. All
   unions of these orbits with 150 points were tested: **none** is a 3-ovoid.
   Consequence: the BLP group of order 96 is **not contained in a Levi factor** — it is a
   complement to the unipotent radical (order 343) of the parabolic
   `Stab(⟨p0⟩) = U ⋊ L`, `|P| = 691488 = 343 · 2016` projectively. Since every subgroup of
   order 96 meets U trivially (96 ∤ 343), its image in L has order 96, but the group itself
   is not the Levi part; the 3-ovoid is therefore not invariant under the Levi.

## 6. Concrete next step that should finish the job

Construct the order-96 subgroup `G <= P = Stab(⟨p0⟩)` **as a complement of U** (not inside
the Levi), e.g. by taking the two conjugacy classes of order-96 subgroups of P and testing
which one has line orbits `{16, 48, 48, 96, 96, 96}`; then enumerate `G`-orbits on the 400
lines of W(3,7) (= points of Q(4,7)) and select the union of the orbits of sizes
6, 24, 24, 48, 48 that satisfies `Ax = 3·1`. The search over orbit unions is tiny
(13 orbits), so once `G` is available the object is found instantly. An equivalent
formulation that avoids `G`: with a spread `S`, write `x = 3·x_S + y`; then
`y ∈ ker A` (dim 175), `y_L ∈ {-3,-2}` for `L ∈ S` and `y_L ∈ {0,1}` otherwise — a
0/1-lattice problem in a 175-dimensional space.

## 7. Files

| file | role |
|---|---|
| `w37lib.py` | W(3,7) model (points, lines, incidence) |
| `solver.py` | exact-cover solver (MRV), used for spreads |
| `find_spread.py` | finds the spread; exhaustive test of its complement |
| `make_assets.py` | writes `cover3_w37.json` |
| `verify_cover.py` | full verification (model, spread, Plücker duality, linear algebra) |
| `make_cover.py`, `tabu2.py`, `ilp_cover.py` | search attempts (records) |
| `orbit_search_q47.py` | Q(4,7) construction + Levi-orbit search |
| `cover3_w37.json` | model + all 400 lines + the 50-line spread (no 3-cover) |
| `spread_and_complement_test.json` | spread + exhaustive complement result |
| `blp2.txt`, `blp.txt` | text of the two BLP papers (source of the quote) |

No .exe files, no PDFs, no `__pycache__` are kept in this directory.
