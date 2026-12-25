# Jordan structure of the diagonal shift on A/T at gcd > 1: the unique essential factor, e(χ) in closed form, and the full block-size formula (0647z kit)

Verification kit for **K3242** (仮番号). Resolves the open questions (a) and (b)
recorded in **K3241** (0609z kit):

- (a) the closed form of the multiplicities e_π in the **even** case
  (K3241 proved `rad(g_T) = rad(g_char)` at all parities and left the
  multiplicity jump e_π as open, conjecturing only e_π ≤ 2^{v₂(D)});
- (b) the complete Jordan block structure of X on A/T.

The central discovery is that the "mixed monomial" scenario contemplated in
K3241's open question is **vacuous**: on every χ-component at most ONE factor
(the *essential* factor) contributes anything beyond the scalar λ(χ), and
which factor is essential is decided by a single inequality on the 2-adic
exponents. This collapses the multiplicity problem to a one-variable
computation in a truncated polynomial ring, yielding e(χ) and the full block
census in closed form.

Everything marked *proved* below is proved universally (any k ≥ 2, any n_r ≥ 2,
any parities, no coprimality) by elementary F₂-algebra arithmetic; the script is
a deterministic finite check (1533 code-level cases + 37 mechanism spot checks
+ 3 worked-example regressions, ALL PASS, byte-identical reruns except
`elapsed_seconds`, ~5 s, stdlib only, exit 0).

## Setup (inherits K3241)

- k ≥ 2, n_r = 2^{b_r}·n'_r with n'_r odd; B := Σ_r b_r; N = ∏ n_r; c_r = N/n_r.
- **t_r := v₂(c_r) = B − b_r** (exact: v₂(N) = B and v₂(n_r) = b_r).
- R = F₂[x]/(x^N+1); A = ⊗_r A_r, A_r = F₂[x]/(x^{n_r}+1); T = ⊗_r C_r with
  C_r = ideal(g_r), g_r | x^{n_r}+1; X = ⊗_r x_r^{c_r}; ψ: R → A, x ↦ X.
- g_T := minpoly of X̄ on A/T (K3241 T3: ψ⁻¹(T) = ideal(g_T), g_T | x^D+1,
  D = lcm_r(n_r/gcd(n_r,c_r)) = ord(X)).
- v_r(π) := multiplicity of the irreducible π in g_r (0 if π ∤ g_r);
  v_r(π) ≤ 2^{b_r} since g_r | x^{n_r}+1 and x^{n_r}+1 = (x^{n'_r}+1)^{2^{b_r}}
  with x^{n'_r}+1 squarefree.
- M_odd := lcm_r n'_r; L := ord_{M_odd}(2); F_q := F_{2^L} ⊇ all roots of
  x^{M_odd}+1.

## L1 (proved): the unique essential factor

Call factor r **essential** iff t_r < b_r, i.e. iff **2b_r > B**.

- At most one essential factor exists: if r ≠ s were both essential then
  b_r + b_s > B, but b_r + b_s ≤ Σ b = B. ∎
- If no factor is essential (max_r b_r ≤ B/2) then t_r ≥ b_r for **all** r.

The essential factor, when it exists, is r* = argmax_r b_r (the maximum is
unique: two factors with b = max would give 2·max ≤ B, contradicting
2b_{r*} > B).

## L2 (proved): inessential factors are scalars on every χ-component

Over F_q, per factor (CRT on x^{n_r}+1 = (x^{n'_r}+1)^{2^{b_r}},
x^{n'_r}+1 = ∏_{ζ∈μ_{n'_r}}(x+ζ), the (x+ζ) pairwise coprime):

  A_r ⊗ F_q ≅ ⊕_{ζ_r ∈ μ_{n'_r}} F_q[y_r]/(y_r^{2^{b_r}}),  x_r ↦ ζ_r(1+y_r),

hence A ⊗ F_q ≅ ⊕_χ M_χ with χ = (ζ_r)_r ∈ ∏_r μ_{n'_r} and
M_χ = ⊗_r F_q[y_r]/(y_r^{2^{b_r}}). On M_χ the shift acts as

  X = ∏_r ζ_r^{c_r}(1+y_r)^{c_r}.

If t_s ≥ b_s then in F_q[y_s]/(y_s^{2^{b_s}}):

  (1+y_s)^{c_s} = (1+y_s)^{2^{t_s}·(c_s/2^{t_s})}
              = (1 + y_s^{2^{t_s}})^{odd}   (Frobenius, char 2)
              = 1                           (y_s^{2^{t_s}} = 0 as 2^{t_s} ≥ 2^{b_s}).

So every inessential factor contributes **only the scalar** ζ_s^{c_s}, and on
M_χ:

  - no essential factor: **X = λ(χ) := ∏_r ζ_r^{c_r}** exactly;
  - essential r*: **X = λ(χ)·(1+y_{r*})^{c_{r*}}**, a polynomial in y_{r*}
    alone.

This is the collapse: the "mixed monomial" term z₁+z₂+… contemplated in
K3241's open (a) never occurs. ∎

## The χ-component of the code (inherits K3241 T9/T10)

Write π_r := minpoly(ζ_r). Since π(ζ(1+y)) = y·unit for π = minpoly(ζ)
(because π(ζ) = 0 and π'(ζ) ≠ 0: irreducibles over F₂ are separable) and
π(ζ(1+y)) = unit for π ≠ minpoly(ζ) (π(ζ) ≠ 0):

  g_r(ζ_r(1+y_r)) = unit · y_r^{v_r(π_r)},

so the χ-component of T is the principal ideal

  S_χ = ideal(z_χ),  z_χ = y_{r*}^{v*} · ∏_{s≠r*} y_s^{v_s},
  v* := v_{r*}(π_{r*}),  v_s := v_s(π_s).

dim S_χ = ∏_r (2^{b_r} − v_r) (kernel of m ↦ z_χm is spanned by the monomials
with some e_r + v_r ≥ 2^{b_r}), so **dim M_χ/S_χ = 2^B − ∏_r(2^{b_r}−v_r)**,
which is 0 exactly for *good* χ (all v_r = 0). K3241's badness criterion
χ bad ⟺ ∃r g_r(ζ_r) = 0 ⟺ some v_r > 0 is recovered verbatim, and

  **(A/T) ⊗ F_q ≅ ⊕_{χ bad} M_χ/S_χ**  as F_q[X]-modules.

## TC (proved): the full Jordan structure, essential case

Let r* be essential, t* = t_{r*}, and on M_χ/S_χ put N := X − λ(χ). By L2,

  N = λ·[(1+y)^{c*} − 1] = λ·y^{2^{t*}}·h(y),  h(0) = λ·u ≠ 0,

where c* = 2^{t*}·u with u odd (t* < b* by essentiality): h is a **unit** of
F_q[y]/(y^{2^{b*}}). Units u satisfy u·S_χ = S_χ, so for a_j := min(j·2^{t*}, 2^{b*}):

  K_j(χ) := dim ker(N^j | M_χ/S_χ) = dim{m ∈ M_χ : y_{r*}^{a_j} m ∈ S_χ} − dim S_χ.

Count monomials μ = ∏ y_r^{e_r} (e_r ∈ [0, 2^{b_r})). The monomial
y_{r*}^{a}·μ = ∏_{s≠r*} y_s^{e_s} · y_{r*}^{e*+a} is:

- **0** (hence in S_χ) iff e* + a ≥ 2^{b*}: a_j choices of e*;
- a nonzero monomial of S_χ = span{∏y^{f_r} : f_r ≥ v_r, f_r < 2^{b_r}}
  iff e* + a ≥ v* and e_s ≥ v_s (s ≠ r*): note the OTHER exponents do not
  move, so there is no per-factor escape; this gives
  (2^{b*} − max(a_j, v*))·Q choices with Q := ∏_{s≠r*}(2^{b_s} − v_s).

Distinct μ give distinct monomials y^aμ, so membership in S_χ is decided
monomial-by-monomial (no cancellation). With P := ∏_{s≠r*} 2^{b_s}:

  dim{m : N^j m ∈ S_χ} = a_j·P + (2^{b*} − max(a_j,v*))·Q,
  dim S_χ = (2^{b*} − v*)·Q,

  **K_j(χ) = a_j·P − max(0, a_j − v*)·Q.** ∎

Sanity: K_∞ = 2^{b*}P − (2^{b*}−v*)Q = 2^B − ∏(2^{b_r}−v_r) = dim M_χ/S_χ ✓.
The number of Jordan blocks of size ≥ j is K_j − K_{j−1}.

## TB (proved): e(χ) in closed form

e(χ) := largest Jordan block of X at λ(χ) on M_χ/S_χ = min{j : K_j = K_∞}.
From TC, K_j − K_{j−1} = 2^{t*}P − [max(0,a_j−v*) − max(0,a_{j−1}−v*)]·Q
(for j ≤ j₀ := 2^{b*−t*}) and K is constant for j ≥ j₀:

- If **some v_s > 0 (s ≠ r*)** then P > Q and the jump at j₀ is
  2^{t*}P − (2^{b*} − v*)·Q·[indicator terms] > 0 (case v* ≤ 2^{b*}−2^{t*}:
  jump = 2^{t*}(P−Q) > 0; case v* > 2^{b*}−2^{t*}: jump = 2^{t*}P − (2^{b*}−v*)Q
  > 0 since 2^{b*}−v* < 2^{t*} and Q ≤ P). Hence
  **e(χ) = 2^{b*−t*} = 2^{v₂(D)}**.
- If **v_s = 0 for all s ≠ r*** then P = Q and the jump at j is
  (v* − a_{j−1})·Q⁺ > 0 iff a_{j−1} < v* (χ bad forces v* > 0 here), so
  **e(χ) = ⌈v*/2^{t*}⌉**.

In both cases e(χ) ≤ 2^{b*−t*} = 2^{v₂(D)} (v₂(D) = b* − t*: for s ≠ r*,
t_s ≥ b_s gives b_s − min(b_s,t_s) = 0). Since g_T = lcm over bad χ of
minpoly(λ(χ))^{e(χ)} (minpoly of λ+N on a π_λ-primary module is π_λ raised to
the nilpotency index of N):

  **e_π = max{e(χ) : χ bad, minpoly(λ(χ)) = π} ≤ 2^{v₂(D)}**,  resolving (a). ∎

## TA' (proved): semisimplicity criterion (corrected)

X is semisimple on A/T ⟺ every bad χ has e(χ) = 1. By TB and L2:

- **no essential factor** ⟹ N = 0 on every M_χ/S_χ ⟹ e(χ) = 1 ⟹ semisimple
  (g_T = g_char squarefree);
- **essential r*** ⟹ semisimple ⟺ no bad χ has [some v_s > 0 (s ≠ r*)] and
  every bad χ has ⌈v*/2^{t*}⌉ = 1 ⟺ **g_s = 1 for all s ≠ r* and every
  irreducible factor of g_{r*} has multiplicity ≤ 2^{t*}**.

An essential factor alone does **not** imply a multiplicity jump. Smallest
counterexample to the naive reading "essential ⟹ g_T ≠ g_char":
**(3,4),(1,x+1)**: b = (0,2), B = 2, r* = 1 essential (2·2 > 2), t* = 0,
g_0 = 1, v* = 1 ≤ 2^0: semisimple, and indeed g_T = x³+1 = g_char (verified
directly: A/T ≅ F₂[x₀]/(x₀³+1) with X̄ = x₀). 77 nondegenerate
essential-but-semisimple cases appear in the census below. ∎

## TD (proved): jump criterion

deg g_T > deg rad(g_T) ⟺ some e_π ≥ 2 ⟺ **an essential factor exists AND some
bad χ has e(χ) ≥ 2** (i.e. some v_s > 0 with s ≠ r*, or v* > 2^{t*} on a bad
χ with all other v_s = 0). ∎

## Jordan census over F₂ (proved)

For π | rad(g_T) and any j ≥ 1:

  **dim ker(π(X)^j | A/T) = Σ_{χ bad, minpoly(λ(χ)) = π} K_j(χ)**

with NO deg π factor: ker(π(X)^j) ⊗ F_q = ⊕_χ ker(π(X)^j | M_χ/S_χ);
components with minpoly(λ(χ)) ≠ π contribute 0 (π(λ) ≠ 0 makes π(λ+N) =
π(λ)·unit invertible); components with minpoly(λ(χ)) = π contribute
ker(N^j) = K_j(χ) (π(λ+N) = N·w with w ≡ π'(λ) ≠ 0 a unit); and scalar
extension preserves dimensions, so each root of π contributes through its own
χ-tuples and the F₂-dimension is the plain sum. ∎

## Worked examples (hand-checked, and regressions vs K3241)

1. **(2,4),(x+1,1)**: b = (1,2), B = 3, r* = 1, t* = 1, v_0 = 1, v* = 0:
   some v_s > 0 ⟹ e = 2^{2−1} = 2, g_T = (x+1)² = x²+1 (K3241 census ✓).
   K_j = a_j·2 − a_j·1 = min(2j,4): blocks {2,2}.
2. **(2,16),(1,(x+1)^13)**: r* = 1, b* = 4, t* = 1, v* = 13, v_0 = 0:
   e = ⌈13/2⌉ = 7, g_T = (x+1)⁷ (K3241 census ✓).
   K_j = 2min(2j,16) − 2max(0,min(2j,16)−13): jumps 4,4,4,4,4,4,2 then 0:
   blocks **{7,7,6,6}**, dim M/S = (16−13)·2 = 26 ✓.
3. **(2,24),(x+1,1)**: r* = 1, b* = 3, t* = 1, v_0 = 1, v* = 0: e = 4
   (K3241 census ✓).
4. **(3,4),(1,x+1)**: essential yet semisimple, g_T = x³+1 (see TA').
5. **(2,2,8),(1,1,x+1)**: r* = 2, b* = 3, B = 5, t* = 2, v* = 1 ≤ 4:
   essential yet semisimple (census ✓).

## Census (finite, from the 1533 cases; not a claim beyond the data)

- 1533 cases: 912 essential, 429 even-no-essential, 192 all-odd; 128 with
  A/T = 0 (all g_r = 1); **77 nondegenerate essential-but-semisimple**.
- 759 jump cases (deg g_T > deg rad(g_T)), all with an essential factor and
  some v_s > 0 or v* > 2^{t*} ✓ TD.
- e_π histogram over 2559 (π, case) checks with e ≥ 2:
  {2:598, 3:35, 4:359, 5:11, 6:37, 7:3, 8:148, 9:27, 11:5, 13:26, 14:1,
  16:58, 18:2, 22:2, 27:2, 32:7}; 1056 at the tight bound e = 2^{v₂(D)},
  265 strictly below (all ⌈v*/2^{t*}⌉-type). e = 2^{v₂(D)} is attained
  whenever some v_s > 0 (s ≠ r*), e < 2^{v₂(D)} exactly on the
  ⌈v*/2^{t*}⌉ branch; both branches occur abundantly.

## Verification (script `scripts/grid_jordan_verify.py`)

Deterministic, stdlib only, ~5 s, exit 0. Per case (length tuples: 103
distinct, k = 2..5, N ≤ 256, L = ord_{M_odd}(2) ≤ 16, all parities: coprime,
all-odd, even-mixed; code combos: g = 1, g = x^n+1, and up to 10 spread
divisor tuples per length tuple):

- **direct side** (no characters, no χ-decomposition): g_T from the nullspace
  of R → A/T with x-stability re-verified row-by-row, g_T the min-degree
  element, span equality, g_T | x^D+1, dim ker = N − deg g_T (empty kernel
  ⟹ g_T = x^N+1, i.e. T = 0); e_π by factoring g_T over F₂ (roots enumerated
  in μ_{D'} ⊆ F_q, trial division, completeness asserted); Jordan by kernel
  dimensions of π(X)^j on A/T with π(X) built from explicit quotient matrices
  (N ≤ 128).
- **closed-form side**: L1 essentiality, λ(χ) over all χ ∈ ∏μ_{n'_r},
  v_r(π_r) from per-factor factorization, TB/TC predictions, TA' and TD.
- **cross-checks** (all PASS): supp(g_T) = {minpoly(λ(χ)) : bad χ} (1533),
  e_π direct = e_π predicted (2559), K_j sequences direct = TC (2256
  π-checks over all j = 1..e+1), semisimple ⟺ TA' (1533), jump ⟺ TD (1533),
  e_π ≤ 2^{v₂(D)} (2559).
- **mechanism spot checks** (37 χ-components over 24 curated (n, g) spots):
  (i) (1+y_s)^{c_s} = 1 for every inessential s; (ii) essential factor:
  Z := (1+y)^{c*} − 1 has support exactly in degrees ≥ 2^{t*} with lowest
  term 2^{t*} (unit normal form); (iii) for 2^B ≤ 64 the rank of
  multiplication-by-Z on the full tensor component M_χ equals
  dim ideal(y_{r*}^{2^{t*}}) = (2^{b*}−2^{t*})·∏_{s≠r*}2^{b_s} (belt-and-braces
  for the unit argument).
- **worked-example regressions**: the three K3241 census values above.

Reproducibility: two runs produce byte-identical JSON except
`elapsed_seconds`. `outputs/grid_jordan_verify.json` is the clean-run output.

## Not claimed

- No claim about q-point boards, fixed-width stabilization lengths, r-player
  or d-dimensional generalizations, or Grundy/extremal structure: those lanes
  are untouched here.
- The census section is finite data.
- The μ-side dual (dim im μ = deg lcm(cof_r)) remains open (K3241 open
  direction), as does any quantitative duality between D and the cofactors.
- The 11×11 root-search lane is untouched. Connection only: TA'/TB/TC give
  closed-form multiplicity structure of X on any quotient A/T of the grid
  tensor algebra, so if that lane ever needs eigenvalue multiplicities of a
  cyclic quotient of a product algebra, the Jordan data is now available
  without further experiments.

## Relation to prior items

- **K3241**: resolves open (a) (closed form of e_π, all parities) and open
  (b) (complete Jordan block structure). Confirms the conjectured bound
  e_π ≤ 2^{v₂(D)} and sharpens the semisimple criterion: at gcd > 1 with an
  essential factor, semisimplicity survives exactly when all other g_s = 1
  and g_{r*} is 2^{t*}-th-power-free.
- **K3240**: the transport framework ψ⁻¹(T) = ideal(g_T) is used verbatim.
- **K3238**: the μ-side asymmetry noted there is now quantitative on the
  tensor side; the duality itself stays open.
