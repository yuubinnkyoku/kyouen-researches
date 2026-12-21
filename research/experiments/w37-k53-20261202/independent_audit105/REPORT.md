# Independent audit 105 — W(3,7): the last two rounds (K1521 scope warning, K1513 new sections, K1519 scope warning)

`research/experiments/w37-k53-20261202/independent_audit105/`, 2026-12-02.
Fresh code, written from scratch for this audit; **nothing outside this directory was read-modify-written,
no git command, no PDF/HTML**. Inputs consumed read-only: `independent_dfs/w37_board.txt`,
`independent_dfs/spread_w37.txt`, `independent_orbits_fix/gens.txt`, `independent_orbits_fix/reps_m3_stored.txt`,
`independent_orbits_fix/orbit_sizes.txt`, `independent_q7_machinery/points_w37.txt`.
The three K items were **not edited**.

Programs: `audit_geom.py` (geometry from F_7^4), `audit_group.c` (generators, BFS closure, triple orbits,
spread enumeration), `audit_theta.py` (spectrum + PSD certificates, exact), `audit_lp.py` (rational LP
certificates), `audit_reps.py` (p0 no-op), `audit_cover3.py` + `sa3cover.c` (3-cover search).

---

## 0. Verdict table (my own numbers)

| # | claim | verdict | my number |
|---|---|---|---|
| 1 | W(3,7): 400 points / 400 lines, srg(400,56,6,8), stored board reproduced index-for-index | **PASS** | 400/400, λ=6, μ=8, 11200 collinear pairs, board identical |
| 1 | `spread_w37.txt` is a genuine spread | **PASS** | 50 distinct lines, pairwise disjoint, union = 400 points |
| 1 | \|Sp(4,7)\| = 7⁴(7²−1)(7⁴−1) = 276,595,200; point stabiliser 691,488 = \|Sp\|/400 | **PASS** | 276,595,200; 256…/400 = 691,488 exact (remainder 0); 400 transvections act transitively (orbit 400/400) |
| 1+ | "1176 = number of spreads" (K1513 §群の位数) | **PASS (number) / FAIL (derivation)** | exhaustive DFS: **1176** spreads (177,494,445 nodes, no abort). But 276,595,200 is \|Sp\|, not \|PGSp\| = 138,297,600, and \|PGSp\|/\|K\| = **588** |
| 2a | each generator: bijection, maps 400 lines onto lines, preserves the spread | **PASS** | 10/10 bijections, 400/400 lines for each, spread invariant 10/10 |
| 2b | \|<gens>\| = 235,200 by BFS over permutations | **PASS** | **235,200**; 2,352,000 products all inside K; all 235,200 elements preserve the spread (×50 lines) |
| 2c | 86 orbits of unordered triples, sizes 400×3, 800×2, 19,600×6, 39,200×15, 58,800×2, 117,600×33, 235,200×25 | **PASS** | **86** orbits, exactly that histogram, Σ = **10,586,800** = C(400,3); per-rep sizes match `orbit_sizes.txt` 86/86; my canonical min-index reps are **identical** to the 86 stored reps |
| 3 | H: 343 points, 48-regular, spectrum 48¹ 6¹⁶⁸ (−1)⁴⁸ (−8)¹²⁶ | **PASS** | 343 vertices, 8232 edges, exact annihilator + exact traces ⇒ (1,168,48,126) |
| 3 | C = 49I−J+(49/8)A ⪰ 0 with 0¹²⁷, 42.875⁴⁸, 85.75¹⁶⁸ | **PASS** | 8C annihilated by x(x−343)(x−686), exact multiplicities (127,48,168) |
| 3 | θ(H̄) ≤ 2401/301 and θ(H) ≥ 343/(2401/301) = 43 | **PASS** | 301·M2 PSD (0⁴⁸, 2401¹⁶⁹, −2401¹²⁶), λ_max = 2401/301 = 7.9767; 343·301/2401 = **43** exactly |
| 4 | LP_cover = 50, LP_pack = 350, LP_pack = 400 − LP_cover | **PASS** | exact rational primal/dual pairs (1/8, 7/8); HiGHS 50 / 350; 350 = 400−50 |
| 5 | all 86 reps contain point 0; extras = the three points; x₀ = 1 implied | **PASS (fact) / FAIL (mechanism)** | 86/86 contain 0, all of the form (0,a,b); witness = T ∪ E (`w37k53.c:321`); but E is **not** given a unit clause — its class domain loses the bit (`w37k53.c:470`) |
| 5+ | W0 = \|covE\| ∈ {19,20,21} with 5/20/61 orbits | **PASS** | exactly {19:5, 20:20, 21:61} |
| 6 | a 3-cover of W(3,7) (150 lines, every point exactly 3×) EXISTS | **NOT CONSTRUCTED** (§6) | MILP 300 s no incumbent; SA 2.2×10⁹ moves best f=16; no 3 pairwise disjoint spreads; Stab(spread) has only 2 line orbits (50, 350) |

No claim failed on its substance. Two bookkeeping/documentation discrepancies (§7) and one
number whose derivation does not hold (§7 D1).

---

## 1. Geometry (claim 1)

Built from scratch: points = 1-dim subspaces of F_7⁴ (canonical rep: first nonzero entry 1, ids
ascending lexicographic), lines = totally isotropic 2-spaces for `B(x,y) = x₀y₁−x₁y₀+x₂y₃−x₃y₂`.

| check | result |
|---|---|
| points | 400; identical to `points_w37.txt` (same order) |
| lines | 400; every line 8 points, every point on 8 lines |
| pair on more than one line | 0 (11200 collinear pairs = 400·56/2) |
| point graph | 56-regular, λ = 6 (collinear pairs), μ = 8 (non-collinear pairs) → srg(400,56,6,8) |
| rebuilt line list vs `independent_dfs/w37_board.txt` | **identical, index for index** (same as `independent_q7_machinery/board_w37.txt`) |
| `spread_w37.txt` | 50 distinct line indices, pairwise disjoint point sets, union = all 400 points → genuine spread |

The index-for-index line match matters: it means the line indices in `spread_w37.txt` and the point
indices in `gens.txt` / `reps_m3.txt` mean the same thing in my independently rebuilt geometry, so
every later check is about the stored objects, not about a relabelled copy.

Order arithmetic (all exact integers): 7⁴(7²−1)(7⁴−1) = 276,595,200; 276,595,200/400 = 691,488 with
remainder 0; |PSp(4,7)| = 138,297,600. Transitivity: the 400 transvections `x ↦ x + B(x,v)v` are
bijections of the 400 points and their group has a single orbit of size 400, so the point stabiliser
has order |Sp|/400 = 691,488 (consistent with the formula; the transvection orbit computation is the
constructive half of the statement).

## 2. Orbit completeness (claim 2)

* **(a)** For each of the 10 stored generators: bijection ✓; the image of every one of the 400 lines
  is again one of the 400 lines (400/400 for each generator) ✓; the spread maps onto itself ✓.
  So all 10 lie in the collineation group of W(3,7) and in the setwise spread stabiliser.
* **(b)** BFS closure over all 400-point permutations (uint16 arrays, hash table): **|K| = 235,200**.
  Closure certificate: all 235,200 × 10 = 2,352,000 products were formed and every one is already in
  K. I additionally checked **all** 235,200 elements against **all** 50 spread lines: every image is
  again a spread line ⇒ K ≤ Stab(spread) (no element leaves the spread).
* **(c)** Orbits of unordered triples by BFS with the 10 generators over a 400³-bit visited array:
  **86 orbits**, size histogram **3×400, 2×800, 6×19,600, 15×39,200, 2×58,800, 33×117,600, 25×235,200**,
  Σ = **10,586,800** = C(400,3) = 10,586,800. ✓ exactly the claim.
  My canonical representatives (minimum triple index in each orbit) are **byte-for-byte the same
  86 triples** as `reps_m3_stored.txt`, and the per-representative orbit sizes agree with
  `orbit_sizes.txt` in all **86/86** rows. So the "86 reps are exactly one per orbit" statement is
  independently reproduced, and the k = 53 orbit reduction's combinatorial premise is complete.

Extra, because K1513 asserts the spread count: an exhaustive canonical DFS over spreads (branch on the
lowest uncovered point) found **exactly 1176 spreads** of W(3,7) in 177,494,445 nodes (no cap hit) —
so the *number* 1176 is right (see D1 for the derivation).

## 3. Theta (claim 3)

H = induced graph on the 343 points not orthogonal to p₀ (p₀ plus its 56 collinear points removed).

| check | result |
|---|---|
| vertices / edges / degree | 343 / 8232 / 48-regular |
| spectrum | `(A−48I)(A−6I)(A+I)(A+8I) = 0` **exactly** (int64 product); multiplicities from exact traces t₀..t₃ = (343, 0, 16464, 82320) are **(1, 168, 48, 126)**; numpy eigh agrees |
| C = 49I−J+(49/8)A | `8C = 392I−8J+49A` is annihilated by `x(x−343)(x−686)`; exact multiplicities **(127, 48, 168)** ⇒ C ⪰ 0 with spectrum **0¹²⁷, 42.875⁴⁸, 85.75¹⁶⁸** |
| what C certifies | `C ⪰ 0 ⟺ M₁ := J−(49/8)A ⪯ 49I`, and M₁ has 1 on the diagonal and on every non-edge of H, so θ(H) ≤ λ_max(M₁) = 49 (Lovász's λ_max formulation). Note M₁ itself is **not** PSD (eigenvalue 49−36.75… actually 49, 6.125, −36.75), so the certificate is a "λ_max" one, not a PSD-factorisation one; the inequality θ(H) ≤ 49 is valid either way |
| complement bound | `301·M₂ = 343(I+A) − 42J` is annihilated by `x(x−2401)(x+2401)`, exact multiplicities (48, 169, 126) for (0, 2401, −2401) ⇒ M₂ ⪰ 0, λ_max = **2401/301 = 7.976744**, entries 1 on the diagonal and on every H-edge (= every non-edge of H̄) ⇒ **θ(H̄) ≤ 2401/301** |
| product inequality | θ(H)·θ(H̄) ≥ 343 ⇒ θ(H) ≥ 343/(2401/301) = 343·301/2401 = 301/7 = **43** exactly |
| Hoffman | α(H) ≤ 343·8/(48+8) = **49**, which equals the θ upper bound — so the SDP closes nothing beyond Hoffman here, and 43 does not come from θ (it is Tallini's q²−q+1 = 43). The item's phrasing "θ は Hoffman で飽和" is numerically apt (49 = 49) but should not be read as θ ≤ 43 |

## 4. The two LPs (claim 4)

Exact rational certificates (Fraction arithmetic), plus HiGHS as an independent numerical check.

* cover LP `min Σ z_L, Σ_{L∋p} z_L ≥ 1, z ≥ 0`: primal `z = 1/8` feasible (value **50**), dual
  `y = 1/8` feasible (`Σ_{p∈L} y_p = 1`), value **50** ⇒ **LP_cover = 50**.
* packing LP `max Σ x_L, Σ_{L∋p} x_L ≤ 7, 0 ≤ x ≤ 1` (the `x = 1−z` image): primal `x = 7/8`
  feasible (350), dual `w = 1/8` feasible ⇒ **LP_pack = 350**.
* identity: 350 = 400 − 50 ✓; the 3-unit gap to τ ≥ 53 is integrality.
* HiGHS: 49.99999999999967 and 349.9999999999997 (consistent).

## 5. The p0 no-op (claim 5)

* 86/86 representatives contain point 0; all are of the form `(0, a, b)` with `0 < a < b`
  (the second entry is not always 1: a ∈ {1×40, 8×5, 10×5, 11×2, 12×2, 57×13, 64×13, 71×5, 92×1},
  so K1513's "`0 1 x` 等" is illustrative only).
* Extras: the encoding's extra set is exactly the stored triple — the witness is built as `T ∪ E`
  (`w37k53.c:321`: `for (t…) wit[n++] = s->eg[t];`) and the spread-class domain of each `e ∈ E`
  has `e`'s bit deleted (`w37k53.c:470`), so the transversal can never pick an extra point.
* Consequently `x₀ = 1` holds in **all 86 instances** — but the reason is *not* a unit clause
  (K1513's "符号化は extra 点に unit clause を出す"): no unit clause on E is produced anywhere in
  `w37k53.c` or `q7_sweep.c`; the guarantee comes from the witness construction. The no-op
  conclusion stands; the mechanism sentence is wrong (D2). The "0% speed" measurement was not
  re-run (neither program has a switch to add the redundant constraint).
* Extra check in passing: `|covE| ∈ {19,20,21}` with multiplicities **5/20/61**, and the five
  19-cases are exactly the reps whose three points are collinear on a non-spread line; there is one
  further rep whose three points are collinear on a *spread* line (that one has |covE| = 21). This
  matches K1513/DFS `W₀` table exactly.

## 6. Claim 6 — is there a 3-cover of W(3,7)? (= 3-ovoid of Q(4,7))

What I checked:

* **No 3 pairwise disjoint spreads exist** (complete: all C(1176,3) triples of the 1176 enumerated
  spreads; every pair of spreads intersects). So a 3-cover cannot be the union of 3 disjoint spreads.
* **K-orbits on the 400 lines are only {50, 350}** (the spread itself, and everything else), so a
  3-cover cannot be a union of K-orbit blocks either — in particular the BLP pattern 6+24+24+48+48
  cannot be realised by the full spread stabiliser (it must be a proper subgroup with finer orbits).
* **Direct 0/1 ILP** `A x = 3, x ∈ {0,1}³⁰⁰` (400 variables, 400 equalities, 8 nonzeros per column)
  with HiGHS (`scipy.optimize.milp`, time_limit 300 s): **no incumbent — "Time limit reached",
  primal_status None**. 400 binaries with 400 equalities is too hard for HiGHS here.
* **Simulated annealing** on `f(x) = Σ_p (c_p−3)²`: single-flip version, 4 seeds × 60 s
  (1.04 × 10⁹ moves, 5 200 restarts): best f = **16** (i.e. 16 points off by ±1), never 0.
  Swap version (fixed 150 lines, exactly the right incidence sum), 5 seeds × 50 s
  (1.13 × 10⁹ swaps): best f = **136**.
* Dual-side sanity for the duality itself: the dual incidence structure (points ↔ lines of W(3,7))
  is a GQ(7,7) — 400 points, 400 lines, 8 per line, 8 per point, any two dual lines meet in 0 or 1
  point — i.e. Q(4,7), and a 3-ovoid (150 = 3·50 points) is exactly a 3-cover (150 lines). The
  size arithmetic and the duality are therefore consistent; what failed is only my *search*.

**Verdict on claim 6: NOT CONSTRUCTED (search inconclusive, not a refutation).** Within this audit's
budget I did not find a 3-cover, so I cannot computationally confirm K1519/K1521's scope warning. The
warning rests on (i) the quoted BLP 2009 Example 5 (3-ovoid of Q(4,7) from orbits 6+24+24+48+48 =
150 ✓ correct size) and (ii) the standard W(3,q)↔Q(4,q) duality, both of which are consistent with
everything I measured. Two structural facts *narrow* where such a cover can live: it is not a union
of 3 disjoint spreads, and it is not a union of Stab(spread)-orbits on lines (those are only 50 + 350),
so BLP's group must be a proper subgroup of the spread stabiliser with orbits 6, 24, 24, 48, 48.
A follow-up should either (a) run the exact cover search with propagation, or (b) reconstruct BLP's
subgroup and its orbits — (b) is much cheaper if the paper's subgroup is identified.

## 7. Discrepancies

| id | where | severity | what |
|---|---|---|---|
| D1 | K1513 line 123 ("群の位数") | **low** | "`\|K\| = 235,200` は `\|PGSp(4,7)\| = 276,595,200` を割って商 1,176（= spread の個数）" — 276,595,200 is **\|Sp(4,7)\|**; \|PGSp(4,7)\| = 138,297,600. The faithful action on the 400 points is PGSp, so \|PGSp\|/\|K\| = **588**, not 1176. The *number* 1176 is nevertheless correct (exhaustive enumeration gives 1176 spreads), but the stated quotient cannot be the spread count: since K (order 235,200) fixes the spread, the PGSp-orbit of a spread has size ≤ 588, so **PGSp is not transitive on the 1176 spreads** (they split, at least 2 orbits). No effect on the 86-orbit claim |
| D2 | K1513 line 82–83 ("p0 ∈ C") | **low** | "符号化は extra 点に unit clause を出す" — false for both `w37k53.c` and `q7_sweep.c`; extras enter through the witness (`wit = T ∪ E`) and through deleting their bit from the spread-class domain. The conclusion (x₀ = 1 in all 86 instances) is correct |
| D3 | K1513 line 71 ("θ は Hoffman で飽和") | info | Hoffman's bound is α(H) ≤ 343·8/56 = 49, equal to θ(H) ≤ 49; fine as a number, but the 43 in "33 ≤ K(1) ≤ 43" is Tallini's bound, not a θ/Hoffman result. Also `49I−J+(49/8)A ⪰ 0` certifies θ ≤ 49 through `M₁ = J−(49/8)A ⪯ 49I`; M₁ is not PSD, so calling C a "dual PSD certificate" is loose but harmless |
| D4 | K1513 line 82 | info | the reps are `(0,a,b)`, not `(0,1,x)` in general (a takes 9 values); "等" covers it |
| D5 | K1513 line 120 | info | the orbit-size multiset is exactly right, but note the "×" reading: sizes 400,800,19600,39200,58800,117600,235200 with multiplicities 3,2,6,15,2,33,25 (Σ 86 orbits, Σ sizes 10,586,800) |

**Nothing in K1521's scope warning or K1519's scope warning was contradicted**: the wave-3 statement
is "Q(4,7) has 3-ovoids, hence W(3,7) has 3-covers" (dual), and the point-set claim about
W(3,7) 3-ovoids is a different statement — my §6 work is the computational half of that warning.
