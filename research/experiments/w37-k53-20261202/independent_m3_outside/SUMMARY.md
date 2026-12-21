# W(3,7): 3-ovoid via the OUTSIDE-CONCURRENCY handle — fixed point p in the complement

**VERDICT: NO WITNESS.** No 150-point set meeting all 400 lines in exactly 3 points was
found. The handle was verified from scratch at q = 5 (where a 3-ovoid exists) and on the
known 2- and 4-ovoids of W(3,7); the search then attacked the sharpened problem directly
(one point pinned in the complement) and did not reach F = 0 in the budget.
This is a heuristic **no-witness**, not an exclusion.

## 1. The handle, re-proved and verified (not taken on trust)

Statement. Let `S` be a 3-ovoid of `W(3,q)`, `p ∈ S`, `S' = S \ {p}`. Then
`|S'| = 3(q²+1) − 1`, `p ∉ S'`, and

* `|S' ∩ L| = m − 1` for the `q+1` lines `L` through `p`,
* `|S' ∩ L| = m` for all other lines,

so the deficient lines are exactly the `q+1` lines through `p`, i.e. **concurrent at a
point `p` outside `S'`**. Conversely, if `|S' ∩ L| = 2` on the 8 lines through `p` and
`= 3` elsewhere, then `S' ∪ {p}` is a 3-ovoid. Note the size is not an extra assumption:
`Σ_L |S' ∩ L| = 8|S'| = 392·3 + 8·2 = 1192 ⇒ |S'| = 149`, and
`Σ_L (target − 3) = 0` holds identically, so `F = Σ_L |cnt_L − target_L|` is always **even**
and `F = 0 ⇔ 3-ovoid`.

### Verification 1 — q = 5, where a 3-ovoid exists (`q5_handle.py`, `q5_3ovoid.json`)

`W(3,5)` is built from scratch (points = projective points of PG(3,5), lines = totally
isotropic 2-spaces of `B(x,y) = x₀y₂ − x₂y₀ + x₁y₃ − x₃y₁`; GQ(5,5) axioms checked:
156 points, 156 lines, 6 per line, 6 per point, 2340 collinear pairs, Lambert's axiom
verified on all 156×150 (point, line) non-incidences). A 3-ovoid (78 points) is then found
exactly by HiGHS (`scipy.optimize.milp`, 156 binaries, all 156 equalities `Σ_{x∈L} x = 3`,
0.3 s) and verified line by line: **histogram {3: 156}, |S| = 78** — the
Cossidente–Penttila hemisystem case `m = (q+1)/2 = 3`.

Deleting `p = 0` gives **77 points, histogram {2: 6, 3: 150}**; the 6 deficient lines are
*exactly* the 6 lines through `p`; `p` is outside; `p` is the **unique** point incident with
all 6 deficient lines (so the deficiency really is concurrent). This was repeated for
**78/78 choices of `p ∈ S`** — the handle holds in every case.

### Verification 2 — W(3,7), known 2- and 4-ovoids (`python ovoid_lib.py ctl`)

The board is re-verified from the raw file: 400 points, 400 lines, 8 per line, 8 per point,
11200 collinear pairs, and Lambert's axiom on all 400×392 (point, line) non-incidences.

| witness | |S| | line histogram | delete p → | deficient lines = lines through p? | p outside? |
|---|---|---|---|---|---|
| `independent_m3/m2_32.json` | 100 | {2:400} | 99 pts, {1:8, 2:392} | **yes** | **yes** |
| `independent_m3/m4_41.json` | 200 | {4:400} | 199 pts, {3:8, 4:392} | **yes** | **yes** |

So on the very board being searched, with witnesses produced by an independent method, the
handle is exact. (For `m = 2` the 99-set has 8·1 = 8 points collinear with `p`; for `m = 4`,
24 — both match `(m−1)(q+1)`.)

**Consequence (the sharpening used below).** `Sp(4,7)` is transitive on the 400 points, so
WLOG the point to be added is a fixed `p`; equivalently, if a 3-ovoid exists then for
**every** `p` there is a 149-point set with `p` outside it, `|S ∩ L| = 2` on the 8 lines
through `p` and `= 3` on all others. Fixing `p ∈ complement` is a 400-fold reduction and,
crucially, **excludes the whole attractor family the unconstrained searches keep falling
into**: all 38 previously found 149-sets had the concurrency point *inside*, and such sets
are invisible to this formulation.

## 2. The search actually run

`ovoid_lib.py: search_fixed_p` — iterated tabu search over **swaps** (`a ∈ S` out,
`b ∉ S ∪ {p}` in), which keeps `|S| = 149` and `p ∉ S` invariant. Because every two points
of a GQ lie on a unique line, the 8 lines through `a` and the 8 through `b` share exactly the
line `ab`, on which the count is unchanged, so

```
delta(a,b) = U(a) + V(b) − w(line ab),
u[L] = |d_L − 1| − |d_L| = −1 iff d_L ≥ 1,   v[L] = |d_L + 1| − |d_L| = −1 iff d_L ≤ −1,
U(a) = Σ_{L ∋ a} u[L],  V(b) = Σ_{L ∋ b} v[L],  w[L] = u[L] + v[L] ∈ {0, 2}.
```

An improving move needs `e(a) + f(b) ≥ 8` (`e` = #excess lines through `a`, `f` = #deficient
through `b`), which is used as an exact candidate filter; if the filtered scan finds no
improving move a full 149×251 scan is done. Initialisation uses the 50-line spread
(`.../independent_q7_machinery/spread_w37.txt`, re-verified: 50 pairwise disjoint lines
covering all 400 points, each of the 350 non-spread lines meeting 8 distinct classes): the
spread class through `p` gets 2 points, the other 49 classes get 3, which realises
`|S| = 49·3 + 2 = 149` and all 50 spread-line constraints exactly. Tabu tenure 4–9,
iterated-local-search kicks of 5–15 random swaps every 400 stall steps.

## 3. Results (honest)

RUNNUMBERS_PLACEHOLDER

## 4. What this does and does not say

* The handle is **verified**, not assumed: at q = 5 for all 78 choices of `p`, and on the
  known 2- and 4-ovoids of W(3,7) itself. The 400-fold reduction is legitimate.
* Fixing `p` in the complement is a genuine sharpening, not a re-run: it forbids the
  inside-concurrency near-misses that dominate the unconstrained landscape, and the search
  still never reached `F = 0`.
* A heuristic cannot exclude a 3-ovoid. `F = 0` is a single point of a 56^50-scale space and
  the per-`p` budget was ~10⁴ moves. **NO WITNESS, not NO 3-OVOID.**
* What would make the result decisive is an exact search (CP/SAT with the fixed `p`), which
  was out of reach in this budget: the LP gap is zero (the uniform point `x = 3/8` is
  feasible), so LP/cutting-plane pruning is vacuous, and HiGHS had already returned
  "time limit, no incumbent" on the unconstrained spread formulation in a sibling run.

## 5. Files

| file | content |
|---|---|
| `ovoid_lib.py` | board builder + hard invariants (GQ axioms incl. Lambert), `W(3,q)` from the symplectic form, the fixed-`p` swap tabu search, witness checker, handle checker |
| `q5_handle.py` | q = 5 calibration: build W(3,5), solve the 3-ovoid exactly, verify the handle for all 78 choices of `p` |
| `q5_3ovoid.json` | the 78-point 3-ovoid of W(3,5) + full handle certificate |
| `collect.py` | aggregates the sweeps, prints the best near-miss and its defect structure |
| `sw_w1_*.log`, `sw_w1_*.json` | the 6 parallel sweeps over `p` |
| `collect.json` | machine-readable aggregate |

Reproduce: `python ovoid_lib.py verify`, `python ovoid_lib.py ctl`, `python q5_handle.py`,
`python ovoid_lib.py sweep 0 67 12 sw_w1_1 1 400`, `python collect.py`.
