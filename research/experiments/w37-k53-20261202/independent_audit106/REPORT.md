# Independent audit 106 — K1522 / K1523 (fresh code)

Session 2026-12-02. Directory `research/experiments/w37-k53-20261202/independent_audit106/`.
Fresh implementation of `W(3,q)` (`audit_core2.py`: all 2850 projective lines of `PG(3,7)` via RREF of
`2×4` bases; 400 totally isotropic, 2450 non-isotropic; 57 points per plane; ambient spectrum
`56¹ 6²²⁴ (−8)¹⁷⁵` recomputed). No prior experiment code imported. Items were **not** edited.

Objects: `W(3,7)` (400 points / 400 lines / 8 per line / 8 per point), `W(3,5)` arithmetic.
Witnesses for claims 3–5: the stored 2-ovoid `m2_run_csp` and the six 4-ovoids
(`independent_ladder37/witnesses.json`, `independent_m4_construct/four_ovoids.json`), **re-validated
from scratch** in my own model (each is verified to meet all 400 lines in exactly `m` points).
Model identity confirmed: `build_w37.py` uses the same canonical model (sorted `canon` of `GF(7)⁴`,
`B = x₀y₁−x₁y₀+x₂y₃−x₃y₂`), so point labels coincide.

---

## PASS / FAIL table

| # | claim | verdict | my numbers |
|---|---|---|---|
| 1 | field reduction `W(2r−1,q^e)→W(2er−1,q)`, multiplier `(q^e−1)/(q−1)`; `W(3,7)`: only 8 | **PASS** (one imprecision) | `2er−1=3 ⟺ er=2`; solutions `(e,r)=(2,1)` mult `48/6=8` and `(1,2)` mult `6/6=1`; `8·50=400=|W(3,7)|` |
| 1b | `H(2r,q^{2e})→W(2e(r+1)−1,q)` gives 8 too | **PASS** | `e(r+1)=2 ⟹ (1,1)`, mult `(7²−1)/6=8` |
| 2a | `|L∩P^⊥|``=8` for `P∈L`, `=1` for `P∉L`; lines are exactly the 1-tight sets | **PASS** | in: `{8}` (8 pts), out: `{1}` (392 pts); two-sided def satisfied with `i=1`; 3000 random 8-sets: none 1-tight, none a line |
| 2b | A7 orbits 120/280 (15-/35-tight), A6 orbits 40/120/120/120 (5-/15-/15-/30-tight) | **PARTIAL** — parameters PASS, group action **NOT verified** | tight sets of index `i=1,5,15,30,35` exist and check out; sizes `8i = 8,40,120,240,280`; complement `i'=50−i` (120↔280) ✓; `A7,A6 ≤ PΓSp(4,7)` not constructed |
| 3 | BLP Thm 4.3: `|O∩T| = mi` | **PASS** | 2-ovoid: 2/10/30/60/70 for `i=1,5,15,30,35`; six 4-ovoids: 4/20/60/120/140 — all exact |
| 3b | 3-ovoid forced 15/45/90/105 | **PASS** (arithmetic) | `3·5=15, 3·15=45, 3·30=90, 3·35=105` |
| 4H | induced subgraph regular `(q+1)(m−1)`, `N(p)=(q+1)K_{m−1}`, triangles/K4 counts | **PASS** | m=2: 8-reg, `8K₁`, e=400, t=0, K4=0; m=4: 24-reg, `8K₃`, e=2400, t=1600`=400·C(4,3)`, K4`=400`; every edge in exactly `m−2` triangles |
| 4I | `A+(q+1)I=BBᵀ⪰0`; block graph `C`: degree `mq`, least eig `−m`, mult `400−rank B`; at (7,3) `−3` with mult 250 | **PASS** | identity exact on all 7 witnesses; C degree 14 (m=2), 28 (m=4) ⟹ 21 at m=3 ✓; least eig `−2`/`−4`; mult(−m) = 300 / 202,201,206 = `400−rank B` ✓; dual spectrum formula ✓ |
| 4J | `λ₁=d`, `−8 ≤ λ_i ≤ 6` (i≥2); interlacing | **PASS** | λ₁ = 8 / 24 exactly; all other eigenvalues in `[−8,6]`; m=4 attains `−8` (mult 1,2,6) — floor sharp |
| 4K | `Σλ=−16, Σλ²=2144, Σλ³=−1696, 36164 ≤ Σλ⁴ ≤ 244064` at (7,3) | **PASS** | identities `−d, 2e−d², 6t−d³` verified on m=2 (−8,736,−512) and m=4 (−24,4224,−4224); `C₄∈[6825,58800]` (brute-force min/max) ⟹ `trA⁴∈[101700,309600]` ⟹ window |
| 4L | planes 2-valued, `Σ_πC(t_π,4)=3013500`, `D=17246775+7K₄` | **PASS** | m=2: `{9:100,16:300}`, Σ=558600; m=4: `{25:200,32:200}`, Σ=9722000; (7,3): `150·2380+250·10626=3013500`, `C(150,4)=20260275` |
| 4M | `K₄=2625+6n₀+n₁`, `3092≤K₄≤4372`, `17268419≤D≤17277379` | **PASS** | NL=2450, P₂=9975, P₂−3NL=2625; 1279 distinct K₄; min 3092 at (0,467,757,2), max 4372 at (291,1,2,1862); width 8960 ✓ |
| 4N | `4D=(N−(q+1)m)GPT+q·n_in`, `n_in=77700+4K₄∈[90068,95188]` | **PASS** | m=2: GPT 159600, Col 2100, n_in 7852, D 3365341; m=4: D 55051752 / 55052004 / 55057800 (all three match PROOF8's table) |
| 5 | at m=4 the order-4 relation needs `+400` | **PASS** | `L₄=400·C(m,4)=400`; `D=C(N,4)+7(K₄+L₄)−Σ` exact for all six 4-ovoids; dropping the 400 misses by exactly `7·400=2800`; m=2 gap 0 |

Extra checks: `P1..P4` recovered from the six 4-ovoids are four disjoint 2-ovoids covering all 400
points (BLP Cor. 5.2 at q=7) ✓; every line meets every witness m-ovoid in exactly m points ✓.

---

## Discrepancies (severity)

1. **K1522 §3 table — MINOR.** The A7 row puts "15-tight / 35-tight" in the *size* column. 15 and 35
   are the tight indices `i`; the sizes are `i(q+1) = 120` and `280`. All downstream numbers
   (45, 105, 15, 90) are correct, and no sentence states "the orbit has 15 points", so this is a
   labelling defect, not a false claim. (Same conflation appears in the audit request's "orbits of
   sizes 15/35".)
2. **K1522 §1 — COSMETIC.** "`er = 2` から `(e,r) = (2,1)` のみ" omits `(e,r) = (1,2)`, which is the
   identity field reduction `W(3,7)→W(3,7)` with multiplier `(7−1)/6 = 1`. The conclusion ("only the
   8-ovoid, i.e. nothing") is unaffected.
3. **Formula in the audit request (not in the item) — WRONG.** `|P^⊥∩T| = i(q²−1)/(q−1)+q²` for
   rank 2 is wrong; the BKL 2007 §3 definition specialises to `i + q` (P ∈ T) and `i` (P ∉ T), with
   `|T| = i(q+1)`. Verified on lines: 8 = 1+7 and 1. K1522 itself only asserts the sizes
   `m(q²+1)` and `i(q+1)`, both of which are right.
4. **PROOF8 (artifact, not the item) — MINOR.** (a) block-graph degree is `mq` (21 / 14 / 28), not
   `(q+1)(m−1)` (16); (b) `mult(−4) = 250 + mult_A(−8)` at m=4 is wrong — the general form is
   `(400−N) + mult_A(−8) = 200 + mult_A(−8)` (measured 202, 201, 206, 206, 206, 202);
   (c) `trA⁴ = Nd²+2Σc+4Σ_{x<y}C(c_xy,2)` needs the adjacent-pair term `e·C(m−2,2)` for `m ≥ 4`
   (2400 extra); it vanishes at m=3 so the m=3 numbers used by K1523 stand. K1523's own claims
   (degree 21, mult 250 at (7,3), the m=3 moments) are correct.
5. **Claim 2(b) — UNVERIFIED (honest gap).** I could not build `A7`/`A6` inside `Sp(4,7)`
   (`|Sp(4,7)| = 2.77·10⁸`; no GAP available; random 2-generator search is infeasible). What *is*
   verified: every tight-set parameter needed (`i = 5,15,30,35`, sizes 40/120/240/280, complement
   `i' = 50−i`) and two structural consistency checks for a faithful `A7`-action — an order-7 element
   of `A7` must fix exactly 1 point of the 120-orbit and 0 of the 280-orbit, which matches a regular
   unipotent of `Sp(4,7)` (fixes exactly 1 point); order-5 elements must be fixed-point-free, and
   `5 ∤ 7²−1` forces order-5 elements of `Sp(4,7)` to act irreducibly (0 fixed points). So the
   literature data is consistent but not independently reproduced.
6. **Method note.** My fresh local search (SA + WalkSAT, several schedules) did **not** find a
   2-ovoid, so claims 3–5 were checked on the stored witnesses, re-validated from scratch
   (every witness is an m-ovoid in my own model, and the model convention is provably the same).
   This is verification of stored objects, not of stored claims.

---

## Files

| file | role |
|---|---|
| `audit_core2.py` | `W(3,q)` model (400 pts, 400 isotropic + 2450 non-isotropic lines, perp, tight-set tests) |
| `part_a.py` | claim 1 + claim 2(a) |
| `part_d.py` | exact arithmetic of the Thm K/L/M/N figures + full ghost enumeration (K₄ window) |
| `part_e.py` | Thm H,I,J,K,L,M,N + claim 5 on the 2-ovoid and six 4-ovoids |
| `part_f.py` | claim 3 (Thm 4.3) on the new tight sets; 2-ovoid partition |
| `*.json` | raw outputs |

No git commit, no PDF/HTML, nothing written outside this directory.
