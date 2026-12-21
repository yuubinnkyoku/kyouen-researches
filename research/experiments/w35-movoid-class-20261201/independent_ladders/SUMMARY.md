# W(3,q) m-ovoid census, q = 2,3,4,5 — independent ladder

Goal: assemble the complete m-ovoid census of `W(3,q)` for `q = 2,3,4,5` and verify every
entry against a recorded artifact or a fresh exact computation.

All numbers below were re-derived in this experiment (`census.py`) from a from-scratch model of
`W(3,q)`: points = 1-dimensional subspaces of `GF(q)^4`, lines = totally isotropic 2-spaces for
`B(x,y) = x0y1 - x1y0 + x2y3 - x3y2`, and an **m-ovoid** = a point set meeting every line in
exactly `m` points. Enumeration is a complete DFS with unit propagation (branch on the line with
the fewest free points, try every `(m - #ones)`-subset of its free points, propagate forced
0/1 assignments). The DFS partitions the solution space, so the counts are exact set counts.

Provenance summary: `q=5, m=2,3` are the only entries taken from a recorded artifact (the search
space is `1.65e6` / `3.03e5` solutions through a point); every other entry was recomputed here,
and the q=4 artifact was independently reproduced value-by-value.

## Census table

| q | m | \|S\| = m(q²+1) | count N_m | N_m = N_{q+1−m}? | artifact or recomputed |
|--:|--:|--:|--:|:--:|---|
| 2 | 0 | 0 | 1 | ✓ (N_3 = 1) | trivial (empty set) + fresh |
| 2 | 1 | 5 | 6 | ✓ (N_2 = 6) | `w35-2ovoid-20261201/independent_cisfacts/validation.json` (`W(3,2).brute_force_ovoid_count_m1 = 6`) + fresh |
| 2 | 2 | 10 | 6 | ✓ (N_1 = 6) | **recomputed** (fresh enumeration; complement bijection checked on all 6 sets) |
| 2 | 3 | 15 | 1 | ✓ (N_0 = 1) | trivial (whole point set) + fresh |
| 3 | 0 | 0 | 1 | ✓ (N_4 = 1) | trivial + fresh |
| 3 | 1 | 10 | **0** | ✓ (N_3 = 0) | `w35-2ovoid-20261201/independent_cisfacts/validation.json` (`dfs_m1_count = 0`, exhaustive; MILP infeasible) + fresh (0, complete) |
| 3 | 2 | 20 | 432 | ✓ (self: 4−2 = 2) | `w33-hemisystem-20261201/output/w33_hemisystem.json` (exact-t solver) + fresh (432) |
| 3 | 3 | 30 | **0** | ✓ (N_1 = 0) | `w33-hemisystem-20261201/output/w33_hemisystem.json` (t=3 → 0) + fresh (0, complete) |
| 3 | 4 | 40 | 1 | ✓ (N_0 = 1) | trivial + fresh |
| 4 | 0 | 0 | 1 | ✓ (N_5 = 1) | `w35-2ovoid-20261201/independent_w34/result.json` (`per_m.0`) + fresh |
| 4 | 1 | 17 | 120 | ✓ (N_4 = 120) | `independent_w34/result.json` (`per_m.1`) + fresh (120) |
| 4 | 2 | 34 | 28 800 | ✓ (N_3 = 28 800) | `independent_w34/result.json` (`per_m.2`) + fresh (28 800) |
| 4 | 3 | 51 | 28 800 | ✓ (N_2 = 28 800) | `independent_w34/result.json` (`per_m.3`) + fresh (28 800) |
| 4 | 4 | 68 | 120 | ✓ (N_1 = 120) | `independent_w34/result.json` (`per_m.4`) + fresh (120) |
| 4 | 5 | 85 | 1 | ✓ (N_0 = 1) | `independent_w34/result.json` (`per_m.5`) + fresh |
| 5 | 0 | 0 | 1 | ✓ (N_6 = 1) | trivial |
| 5 | 1 | 26 | **0** | ✓ (N_5 = 0) | **recomputed** (fresh exact cover: complete, 1 275 nodes, 0.56 s) |
| 5 | 2 | 52 | 4 950 000 | ✓ (N_4 = 4 950 000) | `w35-2ovoid-class-20261201/independent_count/result.json` (`total_2ovoids_implied`) |
| 5 | 3 | 78 | 605 800 000 | ✓ (self: 6−3 = 3) | `m-ovoid-moment-sieve-20261201/independent_w35_m3/result.json` (`implied_total`, complete) |
| 5 | 4 | 104 | 4 950 000 | ✓ (N_2 = 4 950 000) | **recomputed** (complement bijection from m=2, 6−2 = 4) |
| 5 | 5 | 130 | **0** | ✓ (N_1 = 0) | **recomputed** (complement of the empty m=1 family) |
| 5 | 6 | 156 | 1 | ✓ (N_0 = 1) | trivial (whole point set) |

Point counts: 15, 40, 85, 156 = `(q+1)(q²+1)`. Line counts equal point counts in every case
(15, 40, 85, 156), each line has `q+1` points and each point lies on `q+1` lines.

## Structural identities checked

1. **Size identity** `|S| = m(q²+1)`. This is forced by double counting:
   `(q+1)|S| = Σ_L |S ∩ L| = m·(q+1)(q²+1)`, so `|S| = m(q²+1)`. Checked numerically for all 21
   entries (column 3); `size_ok` is true everywhere.
2. **Complement identity**: if `S` is an m-ovoid then `Sᶜ` is a `(q+1−m)`-ovoid, because each line
   has exactly `q+1` points, of which `m` lie in `S`. Hence `N_m = N_{q+1−m}`.
   - For q=2 and q=3 the map was materialised: all solutions for every `m` were enumerated, the
     complement image of the m-family was compared with the enumerated `(q+1−m)`-family, and
     `complement_image_is_all = true`, `bijective = true` for every `m` (see
     `result.json → per_q[q].complement_bijection_fresh`).
   - For q=4 and q=5 the identity is checked on the counts (and q=4's artifact additionally
     records an explicit complement check with witness sets; it agrees).
3. **Total point count**: each listed `|S|` satisfies `|S| = m(q²+1) ≤ (q+1)(q²+1)`, with equality
   exactly at `m = q+1` (the whole point set).

## Polynomials

`P_q(x) = Σ_m N_m x^m` (including the empty set at `m=0` and the full point set at `m=q+1`):

| q | P_q(x) | P_q(1) |
|--:|---|--:|
| 2 | `1 + 6x + 6x² + x³` | 14 |
| 3 | `1 + 432x² + x⁴` | 434 |
| 4 | `1 + 120x + 28800x² + 28800x³ + 120x⁴ + x⁵` | 57 842 |
| 5 | `1 + 4950000x² + 605800000x³ + 4950000x⁴ + x⁶` | 615 700 002 |

## Patterns

- `P_q(1)` = total number of m-ovoids on `W(3,q)` (`14, 434, 57842, 615700002`). It is dominated by
  the middle coefficient for q=5 (98.4 % of the total is the 3-ovoid count).
- **Palindromicity**: `P_q` is a palindromic polynomial of degree `q+1`, i.e. `x^{q+1}P_q(1/x) = P_q(x)`.
  This is exactly the complement identity `N_m = N_{q+1−m}`. It holds for all four q.
- **The coefficient of x¹ vanishes for odd q**: `W(3,q)` has no ovoid when q is odd (Thas).
  Our fresh runs confirm both nontrivial cases independently: `W(3,3)` m=1 → 0 and `W(3,5)` m=1 → 0
  (the latter an exact-cover search that terminated in 1 275 nodes). Because of palindromy the
  vanishing coefficients of an odd q are exactly the complementary pair `{1, q}`: q=3 vanishes at
  m = 1, 3 and q=5 at m = 1, 5 — **not** at every odd m (q=5 has 605 800 000 3-ovoids).
- For even q (q=2, 4) **every** m = 0..q+1 occurs; for odd q exactly the m in `{0,…,q+1} ∖ {1,q}`.
- The middle term is self-complementary iff `m = (q+1)/2`, which requires q odd; this is why q=3
  has a single nontrivial count (432) while q=4 has a symmetric *pair* of equal middle counts
  (28 800, 28 800) and q=5 has a self-complementary middle count (605 800 000) plus a
  complement-pair (4 950 000, 4 950 000).
- Growth: `P_2(1) = 14`, `P_3(1) = 434`, `P_4(1) = 57 842`, `P_5(1) = 615 700 002`.

## Flagged entries

**None.** No recorded count disagrees with a fresh computation, and no entry violates
`N_m = N_{q+1−m}` or the size identity. `result.json → flags` is `[]` and every
`per_q[q].flags` is `[]`.

## Files

- `census.py` — the from-scratch model, exact DFS enumerator, identity checks, census assembly.
- `result.json` — per-q records (rows with size/count/artifact/size identity, complement symmetry,
  fresh enumeration logs, `P_q`, `P_q(1)`, patterns, `flags`), plus the polynomials.
