---
title: "independent audit 109 of K1528 (relaxation closure LP + polynomial hierarchy)"
experiment: independent_audit109
date: 2026-12-03
target: research/knowledge/items/K1528-relaxation-closure-lp-and-polynomial-hierarchy.md
status: audit complete — 6/6 claim groups reproduce; 1 moderate wording discrepancy, 2 low-severity overstatements
---

# Independent audit of K1528

Fresh code, fresh geometry (`geom.py`: W(3,q) rebuilt from `B(x,y)=x0y1−x1y0+x2y3−x3y2`,
points = canonical reps of 1-dim subspaces, lines = spans of orthogonal pairs), fresh LP
solver (scipy 1.18 / HiGHS `linprog`), fresh MILP (`scipy.optimize.milp`) for the ovoids,
fresh sympy for the algebra. Nothing imported from `independent_cpsat_tau` or
`independent_polymethod`. The item was not edited.

Sanity of the geometry: q=3/5/7 give n = #lines = 40/156/400 = q³+q²+q+1 = (q+1)(q²+1),
every line has q+1 points, two points lie on exactly one line, every point is on q+1 lines.

## Verdict table

| # | Claim | Verdict | my numbers |
|---|---|---|---|
| 1 | strongest LP value = v/(q+1) = 10/26/50 | **PASS** | 10.000000 / 26.000000 / 50.000000 |
| 1b | spread + perp cuts add **zero** | **PASS** (stronger than claimed) | identical LP value in all 4 variants; both rows are nonneg. combinations of cover rows |
| 1c | feasible at q=7 for k=53,54,55, **every line load exactly 1.0** | **PASS with `Σx ≤ k`** / **FAIL with `Σx = k`** | ≤: nnz=218, loads [1.0,1.0] (reproduces item exactly). =: loads max 2.3485/2.2705/2.6080 |
| 2 | excess identity ≡ `Σx = k` | **PASS** | excess row = (q+1)·card row exactly; 8k−400 at q=7 (24 for k=53); LP obj 53 = 53 |
| 2b | "1 point per spread class + m extras" ≡ `Σx = k` | **PASS** | 50 classes; Σ class loads = Σx to 8.5e−14; class rows are literally cover rows |
| 2c | "new content is only `|C∩L| ≤ k−49`" | **overstated (LOW)** | that row is itself implied by cover (cone certificate); max load = 4.0 with *and* without the spread cut |
| 3 | Thm 1: H_{q+1} ⟺ 0/1 with 3 per line | **PASS** | e = [3,3,1,0,…]; f = t^{q−2}(t−1)³ for q=3,5,7; genuine q=5 3-ovoid: residuals 0.0 for j=1..6 |
| 4 | Thm 2: two-valued H_2 ghost | **PASS** | symbolic p₁=p₂=3 identically; residuals 8.9e−16 / 4.4e−16 (q=5 k=2,4; q=7 k=4) |
| 5 | Thm 3: two-valued H_3 ⟹ 0/1 | **PASS** | unique (σ₁,σ₂)=(1,0) for q=3,5,7 and generically; ghosts violate H_3 with 0.375 / 0.530 / 0.530 / 0.469 |
| 6a | Rédei partial classes at q=7 | **PASS** | 56 = q²+q directions, 7 disjoint affine lines each covering 49 = q² points; Σnᵢ = q(m−σ_d) exact |
| 6b | JBS only gives q+√q+1 ≈ 10.65 (lower bound) | **PASS** | 10.6458 < 126 (and < 150); see scope note |
| 6c | CNS/CW/Ax–Katz vacuous; rank_{F₂}A = 225, 2¹⁷⁵ solutions | **PASS** | Σdeg = 1200 > n = 400; Ax–Katz exponent −400; rank_{F₂} = 225, consistent, #sol = 2¹⁷⁵ exactly |

## 1. The LP (claim 1)

`linprog` (HiGHS), 400 variables, bounds [0,1], objective min Σx:

| q | cover | +spread | +perp | +spread+perp | +x0=1 | v/(q+1) |
|---|---|---|---|---|---|---|
| 3 | 10.000000 | 10.000000 | 10.000000 | 10.000000 | 10.000000 | 10 |
| 5 | 26.000000 | 26.000000 | 26.000000 | 26.000000 | 26.000000 | 26 |
| 7 | 50.000000 | 50.000000 | 50.000000 | 50.000000 | 50.000000 | 50 |

**Dual certificate structure.** The dual of the strongest LP (cover + spread + perp + x0 +
cardinality) is feasible with

```
y_L = 1/(q+1)  for every one of the (q+1)(q²+1) cover rows,
s_L = 0 (spread rows),  t_p = 0 (perp rows),  w = 0 (x0=1 row),  and 0 on the cardinality row.
```

Check: for every point p, Σ_{L∋p} y_L = (q+1)·1/(q+1) = 1 = c_p, so dual feasibility holds
(max over p = 1.000000000000); dual objective = #lines/(q+1) = q²+1 = 10/26/50 = primal
value. Hence the value is exactly q²+1 **for every variant in the family**, including the
strongest — not merely numerically. This is the clean proof that the cuts contribute zero.

**Structural reason (stronger than "zero contribution").**
* perp row for p is *exactly* the sum of the q+1 cover rows of the lines through p:
  verified in exact integer arithmetic for q=3,5,7 (`perp_coef == C·A`, True).
  Reason: perp(p)\{p} is partitioned by those q+1 lines, so
  `Σ_{r∈perp(p),r≠p} x_r + (q+1)x_p = Σ_{L∋p} (Σ_{p'∈L} x_{p'})`.
* spread row for L is a nonnegative combination of cover rows: I solved
  `Aᵀλ = 1_{P\L}, λ ≥ 0` for **every** line (400/400 at q=7, 156/156 at q=5, 40/40 at q=3);
  every λ exists and Σλ = q² = 49/25/9 exactly. So `Σ_{p∉L} x_p = Σ λ_{L'} (Σ_{p∈L'} x_p) ≥ q²`.
⇒ neither cut can raise any LP that already contains cover. `x0=1` and the cardinality row
are equalities whose duals are 0 in the certificate, so they cannot raise it either.

**k = 53/54/55 (the one real discrepancy).** The article's code (`lp_bound.py`) imposes
`Σx ≤ k`, not `Σx = k`. Reproduced exactly in that reading: OPTIMAL, objective 50,
**218 non-zero points**, loads [1.0, 1.0]. With the *exact* cardinality `Σx = k` (the
reading used in the audit brief) the LP is still feasible, but:

| k | reading | objective | nnz | load range | forced average 8k/400 |
|---|---|---|---|---|---|
| 53 | Σx ≤ 53 | 50.0 | 218 | [1.0000, 1.0000] | — |
| 53 | Σx = 53 | 53.0 | 221 | [1.0000, 2.3485] | 1.06 |
| 54 | Σx = 54 | 54.0 | 213 | [1.0000, 2.2705] | 1.08 |
| 55 | Σx = 55 | 55.0 | 218 | [1.0000, 2.6080] | 1.10 |

"Every line load exactly 1.0" is **impossible** with `Σx = k > 50`: loads sum to
(q+1)k = 8k > 400 = #lines. So the sentence is true only in the ≤ reading, where it is also
vacuous: cover alone already forces Σx ≥ q²+1, so "feasible at k" ⇔ "50 ≤ k".

## 2. Redundant constraints (claim 2)

* `Σ_L(|C∩L|−1) = Σ_L|C∩L| − #lines = (q+1)|C| − (q+1)(q²+1)`. Verified exactly: the row
  `Σ_L` is `(q+1)·1` as a vector (scalars 4, 6, 8 for q=3,5,7), RHS at q=7, k=53 is
  `8·53 − 400 = 24 = (q+1)k − (q+1)(q²+1)`. So the "identity" is exactly `Σx = k`
  multiplied by q+1 — same functional, zero new information.
* A spread has q²+1 = 50 classes partitioning all 400 points, so
  `Σ_classes |C∩class| = |C|` **identically** (max deviation over 20 random x: 8.5e−14).
  Therefore "1 point in every class + m_i extras with Σm_i = k−50" is just `Σx = k`.
  The class rows are literally rows already present in the cover block (spread found by
  MILP: 50 classes, each a line, covering all 400 points).
* LP invariance: adding the excess row (=) and the 50 class rows (≥1) on top of
  cover+spread+perp+x0+card=k changes the optimum by 0.0 (q=7 k=53: 53.0→53.0;
  q=7 k=54: 54.0→54.0; q=5 k=28: 28.0→28.0; q=3 k=10: 10.0→10.0).
* The per-line row `|C∩L| ≤ k−q²` ("= k−49" at q=7) is *also* implied by cover alone
  (it is the spread row + cardinality). Numerically: max load of a single line at q=7,
  k=53 is 4.000000 **with and without** the spread cut, and the cap is k−q² = 4. So even
  this "new content" carries no LP content; it is only a propagation aid (which the item's
  own §1 note about 30× worse propagation already suggests).

## 3. Theorem 1 (claim 3)

sympy, q+1 symbolic variables, p_j = Σx_i^j:

| q | e₁,e₂,e₃ | e_k (k≥4) | ∏(t−x_i) |
|---|---|---|---|
| 3 | 3, 3, 1 | all 0 | t(t−1)³ |
| 5 | 3, 3, 1 | all 0 | t³(t−1)³ |
| 7 | 3, 3, 1 | all 0 | t⁵(t−1)³ |

Newton's recursion was also checked against the elementary symmetric polynomials literally
(`e_k == Σ_{|S|=k} ∏_{i∈S} x_i` as expanded polynomials, k=1..4: True for all three q) and
re-checked at random rationals. So over char 0 the multiset is forced to {1,1,1,0^{q−2}}.
(Remark: the recursion divides by k, so over F_p the argument needs p > q+1 or a separate
treatment; the item's H_d is over R, so this is not an error, just a scope note.)

Numeric: a genuine 3-ovoid of W(3,5) was constructed from scratch by MILP (78 points,
every line exactly 3). `A x^{∘j} = 3·1` with **max residual 0.0 for j = 1,…,6**.

## 4. Theorem 2 (claim 4)

Symbolic: with μ=3/(q+1), a=μ+s, b=μ−ks/(q+1−k), s²=3(q−2)(q+1−k)/((q+1)²k), sympy
simplifies `k·a+(q+1−k)·b` to `3` and `k·a²+(q+1−k)·b²` to `3` identically, and the
solved s² is exactly the stated formula.

Ghosts built from exact k-ovoids (MILP, every line exactly k, verified in integers), then
residuals of `A x^{∘j} − 3·1`:

| q | k | \|Y\| | a | b | j=1 | j=2 | j=3 |
|---|---|---|---|---|---|---|---|
| 3 | 2 | 20 | 1.183012702 | 0.316987298 | 0.0 | 8.9e−16 | 0.375000 |
| 5 | 2 | 52 | 1.207106781 | 0.146446609 | 8.9e−16 | 8.9e−16 | 0.530330 |
| 5 | 4 | 104 | 0.853553391 | −0.207106781 | 4.4e−16 | 4.4e−16 | 0.530330 |
| 7 | 4 | 200 | 0.859122918 | −0.109122918 | 4.4e−16 | 8.9e−16 | 0.468750 |

q=7 k=4 gives exactly (3±√15)/8 as the item says; the p₁,p₂ identities were also verified
in exact rational arithmetic (`exact_p1_is_3`, `exact_p2_is_3` = True).
**q=7 k=2 could not be built** (MILP hit a 300 s limit, existence unresolved in budget);
this is the "if you can build them" case, and the symbolic identity covers all k anyway.

## 5. Theorem 3 (claim 5)

sympy solves {3σ₁−(q+1)σ₂=3, 3(σ₁²−σ₂)−(q+1)σ₁σ₂=3} to the **unique** solution
σ₁=1, σ₂=0 for q=3,5,7 and generically in q. Since a,b are the roots of t²−t, {a,b}={0,1}.
Consistency: σ₁=a+b and σ₂=ab for my ghosts are 1.2071/0.1464 (q=5 k=2) etc., i.e. not
(1,0) — hence the H₃ violations above (0.375/0.530/0.530/0.469), exactly the mechanism the
theorem predicts. The item's quoted "0.375/0.530" for q=3/5 is reproduced to the digit.

## 6. Classical closures (claim 6)

**(a) Rédei / partial parallel classes at q=7** (pole p₀, H=p₀^⊥): |H| = 57,
affine points = 343 = q³, directions = 56 = q²+q. For every direction: exactly one line
through it lies inside H, the other q=7 lines are affine, pairwise **disjoint**, each with
q affine points, jointly covering 49 = q² affine points. Total 56·49 = 2744 = 343·8, i.e.
every affine point is counted q+1 times. The Rédei exponent law
`Σ_i n_i = q(m−σ_d)` holds for **every** direction (m=3 object at q=5 and m=4 object at
q=7, σ_d = [d ∈ S]). So the only linear invariant is that sum. Caveat: for the two ovoids I
could build, the exponent profile (n₁,…,n_q) took only 2 distinct values, so my data
supports "sum law holds" but does not itself demonstrate "the profile is free on the
simplex" (that would need several distinct ovoids).

**(b) Jamison / Brouwer–Schrijver**: 7+√7+1 = 10.6458. It is a lower bound, so it cannot
exclude 126 (or 150) affine points. Scope note: JBS is a theorem about blocking sets in
AG(2,q); the relevant set here lives in AG(3,q) (343 affine points), so even the comparison
is generous — the item uses it only as "the bound cannot help", which is correct.

**(c) CNS / Chevalley–Warning / Ax–Katz**: over F₇, n = 400 variables, 400 quadratics
(x²=x) + 400 linear (Ax=3·1), Σdeg = 400·2+400·1 = 1200 > n = 400, so CW does not apply;
Ax–Katz exponent ⌈(400−1200)/2⌉ = −400 < 0 (vacuous). Over F₂: rank A = 225 (also 225 mod
3,5,7,11,13 and over Q), the system A x = 1 is consistent (rank augmented = 225), so the
solution set has exactly 2^{400−225} = 2¹⁷⁵ elements. All verified exactly.

## Discrepancies

| # | Severity | Where | What |
|---|---|---|---|
| D1 | **MODERATE** | evidence (1) / §1: "k=53,54,55 のいずれでも実行可能（各直線の荷重がちょうど 1.0、非零 218 点）" | Only true with `Σx ≤ k` (as in `lp_bound.py`). With exact cardinality `Σx = k` the loads cannot all be 1 (they sum to 8k > 400): my LP gives load max 2.3485/2.2705/2.6080 and nnz 221/213/218. Also, in the ≤ reading "feasible at k" is automatic from cover (Σx ≥ 50), so the sentence carries no information beyond the optimum 50. |
| D2 | LOW | evidence (2) / §1: "新しい内容は per-line の `|C∩L| ≤ k−49` だけ" | That row is implied by cover alone (cone certificate, and max-load LP = 4.0 with and without the spread cut). Literally nothing in the list is new LP content; only propagation strength changes. |
| D3 | LOW | §2 "Σn_i だけが固定される" | The sum law is verified exactly, but "the exponent vector can move anywhere on the simplex" is not demonstrated (both ovoids I could build show only 2 distinct profiles). Statement about what the linear conditions fail to force, not about actual ovoids. |
| D4 | INFO | claim 4 q=7, k=2 | 2-ovoid of W(3,7) not constructed (MILP 300 s limit). Theorem 2 is proved for all k, so no hole in the claim; only my numerical instance is missing. |
| D5 | INFO | Theorem 1 | Newton's recursion uses division by k; the argument is over R (char 0), fine, but should not be silently transplanted to F_p with p ≤ q+1. |
| D6 | INFO | §1 "spread カットと perp カットの寄与はゼロ" | Confirmed, and it is provable structurally (both rows are nonnegative combinations of cover rows), which is stronger than "verified numerically". Worth upgrading in the item. |

No contradiction was found in any of the six claim groups; the mathematical content of
K1528 (LP value = q²+1 = 50, cuts blind, Theorems 1–3, classical tools blind) reproduces.

## Files

| file | role |
|---|---|
| `geom.py` | fresh W(3,q): points, isotropic lines, incidence, stats |
| `make_ovoids.py` | MILP construction of m-ovoids (writes `ovoid_q*_m*.json`) |
| `search_ovoid.py` | annealing search (kept for the record; superseded by MILP) |
| `lp_audit.py` → `lp_audit.json` | LP variants, duals, cone certificates, row identities |
| `claim2_check.py` → `claim2_audit.json` | excess identity / spread-class equivalence |
| `thm_audit.py` → `thm_audit.json` | Theorems 1–3 symbolic + ghost residuals |
| `classical_audit.py` → `classical_audit.json` | Rédei partial classes, JBS, ranks, Ax–Katz |

Reproduce: `python make_ovoids.py && python lp_audit.py && python claim2_check.py &&
python thm_audit.py && python classical_audit.py` (Python 3.12, numpy 2.5.1, scipy 1.18.0,
sympy 1.14.0). No PDFs/HTML, no git commits.
