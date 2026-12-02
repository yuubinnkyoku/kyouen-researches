# Independent audit 108 — K1525 / K1526 / K1527

Fresh code (`audit_k1526.py`, `audit_k1525.py`, `audit_k1527.py`), no imports from
the audited directories. Board/witness files are used as *data*; the W(3,7) board
was re-derived from the symplectic form and agrees line-by-line with
`independent_ladder37/w37_board.txt` (set equality, 400 lines). W(5,2) was built
from scratch in F₂⁶. No item was edited.

All commands run in this directory with 6 worker processes where noted.
Machine-readable outputs: `k1526_{thm,wit,milp,lp}.json`, `k1525_{core,p7,p8}.json`,
`k1527_{model,census,enum}.json`.

## PASS/FAIL table

| # | Claim | Verdict | Own numbers |
|---|---|---|---|
| 1a | K1526 Thm 1: tr A⁵ = 10C₅+30T+10Σ_△(d_a+d_b+d_c−6); d-regular ⇒ 10C₅+30T(d−1) | **PASS** | 72 graphs (12 named + 60 random, n≤10, p∈0.1..0.9), 0 failures; both sides exact. K₃ 30, K₄ 240, C₅ 10, K₃,₃ 0, Petersen 120 (12 five-cycles), K₆ 3120, paths/cycles 0. All regular cases also satisfy the d-regular form. |
| 1b | Witness calibration (q7 m=2, m=4; q5 m=3) | **PASS** | 11 witnesses, formula C₅ = direct enumeration C₅ exactly: 1724, 1755 (×4), 649728, 649296, 639360 (each twice), 16392; tr A⁵ = 17240/17550/7601280/7596960/7497600/215400. All line histograms exactly {m:400} (q7) / {3:156} (q5). |
| 1c | Corollary at (7,3): tr A⁵ = 10C₅ + 180000 | **PASS (conditional)** | Arithmetic exact: 30·400·15 = 180000; 16⁵ = 1048576; 1048576−180000 = 868576; K1524 certificate ⇒ C₅ = (−85816+868576)/10 = 78276. **No explicit 3-ovoid of W(3,7) exists to instantiate it** (that is Q9.1); the general formula was instantiated instead on an explicit 4-ovoid (d=24, T=1600, det. term 1,104,000) and 2-ovoid (d=8, T=0, det. term 0), both exact. |
| 2 | Ghost test: (m₁..m₄)=(−16,2144,−1696,70544) ⇒ Σλ⁵∈[−266296,−47776], C₅∈[60228,82080] | **PASS** | Own integer MILP (scipy/HiGHS, λ∈{−8..6}, Σn=149): min/max p₅ = −266296 / −47776 exactly; C₅ = 60228 / 82080. Kernel of the 5×15 power matrix has dim 10 (rank 5), as claimed. |
| 2b | Windows: crude [26064,132452], LP [57135,87101], integer [58620,86472] | **PASS** | Crude: −8·75992 = −607936, 6·75992 = 455952 ⇒ [26064,132452] exact. LP (1401-point 0.01 grid, real spectra, 45272≤p₄≤75992): p₅ ∈ [−297230.73, 2438.46] ⇒ C₅ ∈ [57134.53, 87101.45], i.e. integer endpoints [57135, 87101]. Integer MILP (p₅ min/max, p₄≤75992): p₅ = −282376 / −3856 ⇒ **C₅ = [58620, 86472]** exactly (same with or without p₄≥45272; extremal p₄ = 74072 / 56144). |
| 3a | K1525 P0: mult(−3) = b − rank B = 400 − |S| = 250 automatic | **PASS** | General identity verified on the real q5 m=3 2-section: A+3I = BBᵀ entrywise, rank B = 78, mult(−3) = 78 = 156−78; tr(A+3I) = 468, tr(·)² = 3744, tr(·)³ = 34632. For the hypothetical (400,150,8,3) geometric C the arithmetic gives 3·400 = 1200, 400·21+9·400 = 12000, 6·8400+9·8400+27·400 = 136800. |
| 3b | P1: 150 maximal K₈ partition E(C), ω(C)=8 | **PASS** | 150·C(8,2) = 4200 = 400·21/2. Mechanism verified on real m-ovoids: q7 m=2 (100 pencils, K₈ cover, ω=8), m=4 (200 pencils, ω=8), q5 m=3 (78 K₆, 78·15 = 1170 = E, ω=6). No clique larger than a pencil (no-scalene argument); exact max-clique by networkx. |
| 3c | P2: no scalene triangles ⇒ T = 150·C(8,3) = 8400 | **PASS** | Direct triangle counts on real C's: q7 m=2 T=5600 = 100·56, m=4 T=11200 = 200·56, q5 m=3 T=1560 = 78·20 — exactly the all-concurrent count (no scalene). For m=3: 8400. |
| 3d | P3: tr(A³)/6 = T = 8400 from the spectrum | **PASS** | On real C's: tr A³/6 = 5600 (m=2), 11200 (m=4), 1560 (q5), equal to direct T. Hypothetical m=3: 6·8400 = 50400. |
| 3e | P6: C determines S | **PASS** | Every clique of size ≥3 is a pencil (no scalene triangles), so the maximum cliques are exactly the pencils = points of S; exact ω = 8 (q7) / 6 (q5), and the 8-cliques partition E(C), giving unique reconstruction. Verified computationally on the real m=2/m=4/q5 C's. |
| 3f | P7: non-geometric (400,150,8,3) design, rank 147, T=9600, ω=22 | **PARTIAL / FAIL on ω** | Own construction: points Z₅₀×Z₈, B_{t,c} = {(c+tj mod 50, j): j=0..7}, t=0,1,2, c∈Z₅₀. Verified: 150 blocks of 8, each point in 3, pairwise ≤1 point, C is 21-regular with 4200 edges, A+3I=BBᵀ, λ_min=−3, **rank B=147 ⇒ mult(−3)=253**, **T=9600** (scalene triangles exist), 150 K₈ blocks cover E(C). **But ω(C)=8, not 22**, and **K₄=10500 = 150·C(8,4), not 15986** (three independent K₄ counts agree). The claimed 22 is `max degree+1`; the claimed 15986 is a buggy 4-clique count. The conclusion (design parameters are vacuous; rank 147, no-scalene/T, 4th moment bind) survives and is strengthened: C₀ satisfies the clique/K₄ checks. |
| 3g | P8: c_adj=6, Σ_non-adj c = 58800 over 75600, c≤9 ⇒ Σλ⁴ ≥ 48267 | **PASS** | 400·C(21,2)=84000; 4200·6=25200; 84000−25200=58800 over 75600 pairs. CS: 58800²/75600 = 45733.33; tr A_C⁴ = 478800+2Σc² ≥ 570266.67; tr A_C⁴ = Σλ⁴+522000 (decomposition Σ(λ+5)⁴+250·81 = 637830+20250 = 658080, constant 522000) ⇒ Σλ⁴ ≥ 48266.67 ⇒ **48267**. With Σλ⁴ ≡ 8 (mod 24): 48272 ⇒ K₄ ≥ 3217, D ≥ 17,269,294. Calibration q5: c_adj=4=q−1 (consistent with q7 c=6), all identities exact. |
| 4a | K1527 model: 63 points, 315 lines of 3, 135 planes of 7, srg(63,30,13,15) | **PASS** | Fresh F₂⁶ model: 63/315/135; all lines width 3, planes 7 (each a Fano plane, 7 lines); 15 lines and 15 planes per point, 3 planes per line; collinearity graph 30-regular with λ=13, μ=15; spectrum 30¹, 3³⁵, (−5)²⁷. |
| 4b | Double counting |S| = 21m (lines) / 9m (planes) | **PASS** | 15|S| = 315m ⇒ 21m; 15|S| = 135m ⇒ 9m; m ranges {0,1,2,3} and {0..7}. |
| 4c | No line-2-ovoid (42 points) | **PASS** | Complete proof, not just search: a line-2-ovoid's complement is a 21-point set meeting every line in exactly 1, hence a cap (independent set) of size 21. Hoffman bound α ≤ 63·5/(30+5) = 9 (verified: λ_min=−5); exact ILP max independent set = 7. So 21 is impossible. (The bare counting 42·15 = 630 = 315·2 is indeed consistent and does not exclude it — as the task anticipated.) The same argument excludes line-1-ovoids (21-cap). |
| 4d | Count 13,384 plane-3-ovoids, 3 orbits 28/1260/12096 | **PASS** | **Independent complete enumeration** (6 processes, own DFS/CSP, 2,634,726 nodes, 588 s): 13,384 distinct 27-point sets, every one meets all 135 planes in exactly 3. The stored `sols_defb_m3.txt` also re-verified set-by-set (13,384 distinct, 0 bad). Line-intersection profiles give exactly 3 classes: {0:40,1:150,2:120,3:5} size 12096, {0:32,1:174,2:96,3:13} size 1260, {1:270,3:45} size 28. Acting with the 63 symplectic transvections T_a(x)=x+B(x,a)a (all verified form-preserving) the BFS orbit of one representative in each profile class has size 12096 / 1260 / 28, i.e. each class is a single orbit; stabilizers 120 / 1152 / 51840 (all divide 1,451,520). Profiles differ ⇒ pairwise non-isomorphic. Each class's induced collinearity graph is 27 points, 10-regular, 135 edges. |

## Discrepancies, with severity

| id | where | claimed | audit | severity |
|---|---|---|---|---|
| D1 | K1525 P7 (text + table) | ω(C₀) = 22 | **ω(C₀) = 8** (exact max clique; the 150 blocks are K₈ and every clique is a pencil). 22 = max degree (21)+1. | **LOW–MEDIUM**: wrong number and wrong reason ("ω ✗"); the P7 conclusion is unaffected (rank 147 and T 9600 still fail the geometric requirements), and the relaxation is in fact *stronger* than stated. |
| D2 | K1525 P7 | K₄ = 15986 (≠ 10500) | **K₄ = 10500 = 150·C(8,4)** (edge-neighbourhood, per-vertex, and bitset enumeration agree). 15986 comes from a 4-clique counter that does not require the fourth vertex to be adjacent to the root. | **LOW**: the "≠10500" failure is spurious; conclusion unaffected. |
| D3 | K1526 Corollary at (7,3) | tr A⁵ = 10C₅+180000 | Arithmetic verified exactly, but no explicit 3-ovoid of W(3,7) exists, so the identity cannot be numerically instantiated. It is a correct conditional specialization (d=16, T=400); verified instead on explicit 4- and 2-ovoids with their own d,T. | **INFO** (not an error; the item itself labels it a corollary of the hypothetical object). |
| D4 | K1526 window table | LP endpoints [57135, 87101] as integers | Raw LP: C₅ ∈ [57134.527, 87101.446]. Integer endpoints follow by ceil/floor; consistent. | **INFO** (rounding convention only). |
| D5 | K1527 §5 / line-2-ovoid | counting |S|=42 is consistent | Correct; the exclusion needs the cap/Hoffman argument (α≤9, exact α=7), not the double count. The item's own text already gives the cap proof (max cap 7, Hoffman 9), so no change needed. | **INFO** |

## Notes on method / reproducibility

* W(3,7): independent symplectic model reproduces the stored board exactly
  (400 points, 400 lines of 8, GQ(7,7) axioms checked).
* W(5,2): independent F₂⁶ model; 3-ovoid census enumerated from scratch, not
  merely recounted from the stored file.
* Integer windows: scipy.optimize.milp (HiGHS) with integrality; LP:
  scipy.optimize.linprog on the 0.01 grid.
* Runtime: K1526 ≈ 1 min; K1525 ≈ 2 min; K1527 enumeration 588 s / 6 procs.
