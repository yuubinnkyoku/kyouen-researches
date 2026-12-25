# Non-coprime grid-sum map: universal image and kernel structure (0445z kit)

Verification kit for **K3238** (仮番号). Resolves the open question recorded in
K3237: the kernel/image structure of the grid-sum map μ when the factor lengths
are **not** pairwise coprime (first target E_3×E_3, φ≠x+1 coupling, and the
non-coprime generalization of the image ideal chain).

Everything here is proved universally (any k ≥ 2, any n_r ≥ 2, any parities,
**no coprimality**) by elementary ideal arithmetic in F_2[x]; the script is a
deterministic finite check (13967 combos, ALL PASS, byte-identical reruns).

## Setup

- k ≥ 2, n_1,…,n_k ≥ 2, N = ∏ n_r, R = F_2[x]/(x^N+1).
- g_r | x^{n_r}+1 monic; C_r = ideal(g_r) ⊆ F_2[x]/(x^{n_r}+1)
  (cyclic code, dim C_r = n_r − deg g_r).
- h_r = (x^N+1)/(x^{n_r}+1).
- **μ: C_1 × … × C_k → R, (a_r) ↦ Σ_r a_r h_r mod x^N+1.**  G = im μ, K = ker μ.
- cof_r := (x^{n_r}+1)/g_r (the "check cofactor").
- τ := multiplication by x on every component (simultaneous cyclic shift);
  all spaces below are F_2[x]-modules with x acting as τ.
- Factorizations: x^{n_r}+1 = ∏_φ φ^{μ_{φ,r}}, x^N+1 = ∏_φ φ^{m_φ},
  e_{φ,r} = val_φ(g_r), **v_{φ,r} = val_φ(cof_r) = μ_{φ,r} − e_{φ,r} ≥ 0**.
  n_r | N ⟹ μ_{φ,r} ≤ m_φ for all r, φ.
- L := lcm(cof_1,…,cof_k), so val_φ(L) = max_r v_{φ,r}.

## Lemma 0 (component embedding)

For each r, ι_r: F_2[x]/(x^{n_r}+1) → R, a ↦ a·h_r mod x^N+1, is an injective
F_2[x]-module hom, and ι_r(C_r) = ideal(g_r h_r) ⊆ R.

*Proof.* If a h_r ≡ 0 mod x^N+1 then a h_r = q h_r (x^{n_r}+1) in F_2[x];
F_2[x] is a domain and h_r ≠ 0, so a = q(x^{n_r}+1), i.e. a ≡ 0. Image of
C_r = {g_r u h_r : u ∈ F_2[x]/(x^{n_r}+1)} ⊆ ideal(g_r h_r); conversely an
element g_r h_r c (c ∈ R) equals g_r h_r (c mod x^{n_r}+1) because
g_r h_r (x^{n_r}+1) = g_r (x^N+1) ≡ 0, and g_r (c mod x^{n_r}+1) ∈ C_r. ∎

## Theorem 1 (universal image; no coprimality)

**G = ideal(gcd(g_1h_1,…,g_kh_k, x^N+1)) = ideal((x^N+1)/L).**

*Proof.* G = Σ_r ι_r(C_r) = Σ_r ideal(g_r h_r) = ideal of the gcd with the
modulus (sum of ideals in the PIR R). val_φ(g_r h_r) = e_{φ,r} + m_φ − μ_{φ,r}
= m_φ − v_{φ,r}, so the gcd has val_φ = m_φ − max_r v_{φ,r} = val_φ(x^N+1) −
val_φ(L); hence gcd = (x^N+1)/L. ∎

In the coprime case this is exactly the K3229/K3230 generator formula (there
obtained via CRT relabeling; here it is an ideal identity that needs no
coprimality). Note carefully: at gcd > 1 there is **no** CRT relabeling of the
axis-sum grid code by im μ (see "Not claimed" below); Theorem 1 is a statement
about μ's image in the polynomial formalism.

## Lemma 1 (localization over φ)

CRT gives F_2[x]/(x^{n_r}+1) = ⊕_φ F_2[x]/(φ^{μ_{φ,r}}) and
C_r = ⊕_φ C_r^φ with C_r^φ = ideal(φ^{e_{φ,r}}) ⊆ F_2[x]/(φ^{μ_{φ,r}});
likewise R = ⊕_φ R^φ with R^φ = F_2[x]/(φ^{m_φ}). μ decomposes as
⊕_φ ν^φ, ν^φ: Π_r C_r^φ → R^φ, (c_r) ↦ Σ_r c_r h_r mod φ^{m_φ}. Hence
**K = ⊕_φ K^φ** (K^φ := ker ν^φ) and dim K = Σ_φ dim K^φ. ∎

## Lemma 2 (per-component image ideal)

In R^φ = F_2[x]/(φ^{m_φ}), the image of the r-th summand of ν^φ is
**ideal(φ^{m_φ − v_{φ,r}})** (and is 0 iff v_{φ,r} = 0).

*Proof.* Write h_r = φ^{m_φ−μ_{φ,r}} h'_r with gcd(h'_r, φ) = 1. For
c = φ^{e}u ∈ C_r^φ (u ∈ F_2[x]/(φ^{μ−e})): c h_r = φ^{e+m−μ} (u h'_r) =
φ^{m−v} (u h'_r). As u ranges over F_2[x]/(φ^{v}) (v = μ−e = v_{φ,r}),
u h'_r ranges over F_2[x]/(φ^{v}) since h'_r is a unit; so the image is
φ^{m−v}·F_2[x]/(φ^{v}) = ideal(φ^{m−v}). ∎

## Theorem 2 (universal dimension)

**dim G = Σ_φ deg(φ)·max_r v_{φ,r} = deg L**,
**dim K = Σ_r dim C_r − deg L = deg(∏_r cof_r) − deg L
       = Σ_φ deg(φ)·(Σ_r v_{φ,r} − max_r v_{φ,r}).**

*Proof.* Ideals of F_2[x]/(φ^{m}) form the chain (φ^0) ⊃ (φ^1) ⊃ … ⊃ (φ^m) = 0,
so im ν^φ = Σ_r ideal(φ^{m−v_{φ,r}}) = ideal(φ^{m − max_r v_{φ,r}}), of
F_2-dimension deg(φ)·max_r v_{φ,r}. Sum over φ (Lemma 1) and use
val_φ(L) = max_r v_{φ,r} for the first claim. Rank-nullity on μ gives the
second; deg(∏ cof_r) = Σ_φ deg(φ) Σ_r v_{φ,r} for the third form. ∎

This is the non-coprime generalization of the "image ideal chain": for each φ
the component images form one chain, the sum is the largest term, and the
kernel loses "the max" per φ, weighted by deg(φ). Coprimality is exactly the
statement that only the x+1-chain ever has two or more contributors.

## Theorem 3 (k = 2: kernel is a cyclic module)

For k = 2 let **A\* := gcd(cof_1, cof_2)**. Then, as F_2[x]-modules (τ = x),

**K ≅ F_2[x]/(A\*)** (cyclic with annihilator (A\*)), and:

(a) dim K = deg A\*;
(b) τ|_K = id ⟺ A\* | (x+1);
(c) ord(τ|_K) = min{s ≥ 1 : A\* | x^s+1}, and it **divides gcd(n_1, n_2)**;
(d) K = 0 ⟺ A\* = 1.

*Proof.* By Lemma 1, K = ⊕_φ K^φ, and K^φ = 0 unless φ divides both cofactors
(if v_{φ,1} = 0 then the first summand's image is 0 and the second summand is
injective: c_2 h_2 ≡ 0 mod φ^m ⟺ val(c_2) ≥ μ_{φ,2} ⟺ c_2 = 0). So only
φ | A\* contribute. Fix such φ, write μ_r = μ_{φ,r}, e_r = e_{φ,r},
v_r = v_{φ,r} = μ_r − e_r, and assume μ_1 ≤ μ_2, δ = μ_2 − μ_1 ≥ 0. Factor
φ^{m−μ_2} out of ν^φ (m ≥ μ_2):

  ν^φ(c_1,c_2) ≡ 0 mod φ^m ⟺ c_1 φ^δ h'_1 + c_2 h'_2 ≡ 0 mod φ^{μ_2}.

So K^φ is the graph {(c_1, c_1 φ^δ h'_1 h'_2^{-1} mod φ^{μ_2})} over the set of
valid c_1, where valid means c_1 ∈ ideal(φ^{e_1}) ⊆ F_2[x]/(φ^{μ_1}) and
val(c_2) ≥ e_2, i.e. val(c_1) + δ ≥ e_2 (units do not change valuations;
c_2 = 0 is allowed and corresponds to val(c_1) = μ_1). Hence valid c_1 form
the ideal (φ^{e\*}) with e\* = max(e_1, e_2 − δ), and

  K^φ ≅ ideal(φ^{e\*}) ⊆ F_2[x]/(φ^{μ_1}) ≅ F_2[x]/(φ^{μ_1 − e\*}),
  μ_1 − e\* = μ_1 − max(e_1, e_2−δ) = min(v_1, v_2) = val_φ(A\*).

All maps are x-equivariant (multiplication by φ^δ·unit commutes with x), so
K ≅ ⊕_{φ|A\*} F_2[x]/(φ^{val_φ(A\*)}) ≅ F_2[x]/(A\*) by CRT. (a) is dim;
(b): τ = id ⟺ x ≡ 1 mod A\* ⟺ A\* | x+1. (c): the order of x mod A\*;
A\* | cof_r | x^{n_r}+1 gives x^{n_r} ≡ 1 mod A\* for r = 1,2, so the order
lies in the subgroup generated by n_1, n_2, i.e. divides gcd(n_1,n_2).
(d): F_2[x]/(A\*) = 0 ⟺ A\* = 1. ∎

## Proposition 4 (identical factors, k ≥ 3)

If (n_r, g_r) = (n, g) for all r, then **K ≅ (F_2[x]/(cof))^{k−1}** with
cof = (x^n+1)/g; in particular ann(K) = (cof), dim K = (k−1)·deg cof, and
ord(τ|_K) = ord(x mod cof).

*Proof.* All h_r = h coincide, so μ(a) = h·Σ_r a_r and (Lemma 0's domain
argument) μ(a) = 0 ⟺ Σ_r a_r ≡ 0 mod x^n+1. The map F_2[x]/(cof) → C,
u ↦ g·u, is an F_2[x]-module isomorphism (g u ≡ 0 mod x^n+1 ⟺ cof | u).
Substituting a_r = g u_r: Σ a_r ≡ 0 ⟺ cof | Σ_r u_r. So
K ≅ ker(Σ: (F_2[x]/(cof))^k → F_2[x]/(cof)), and the sum map splits
(u ↦ (u,0,…,0)), giving kernel ≅ (F_2[x]/(cof))^{k−1}. ∎

## Proposition 5 (coprime recovery; sharpened collapse boundary)

If the n_r are pairwise coprime then for φ ≠ x+1, φ divides at most one
x^{n_r}+1 (φ | x^{n_r}+1 ⟹ ord_φ(x) | n_r; two factors would force
ord_φ(x) | gcd = 1, i.e. φ = x+1). Hence in Theorem 2 only φ = x+1
contributes, with v_{x+1,r} = ρ_r (K3232's ρ), recovering
dim K = Σρ − maxρ (K3232/K3237) and, for k = 2, A\* = (x+1)^{min(ρ_1,ρ_2)}
with min ≤ 1 (coprimality ⟹ at most one even factor), hence τ = id on K and
K = even-parity all-ones selection (K3237).

**Sharpening.** For k = 2 the collapse τ = id on K holds iff A\* | x+1.
Coprimality is sufficient but not necessary: e.g.
(n_1,n_2) = (3,6), g_1 = x²+x+1, g_2 = (x⁶+1)/(x+1) gives cof_1 = cof_2 = x+1,
A\* = x+1, K = {0, (1_3, 1_6)} with τ = id although gcd(3,6) = 3.
Census: 496 combos over 25 gcd>1 pairs realize the collapse with K ≠ 0.

**min ρ ≥ 2 pair kernels do exist at gcd > 1** (K3237 asked whether they can
appear): (4,4), g = 1: A\* = (x+1)^4, K ≅ F_2[x]/((x+1)^4), a single Jordan
block of size 4, τ of order 4. (6,6), g = 1: A\* = (x+1)²(x²+x+1)², both
φ-parts with min v = 2. The coprime "collapse to repetition codes" is thus
exactly the coprime phenomenon, not a general one.

## E_3 × E_3 (the named first target of the K3237 open question)

C_1 = C_2 = E_3 = cyclic_3(x+1). N = 9, h = x⁶+x³+1, cof_1 = cof_2 = x²+x+1,
A\* = x²+x+1. Theorem 3: dim K = 2, K ≅ F_2[x]/(x²+x+1), ord(τ|_K) = 3.
Explicitly K = {((x+1)b, (x+1)b) : b ∈ F_2[x]/(x²+x+1)} =
{(0,0), (1+x,1+x), (x+x²,x+x²), (1+x²,1+x²)} and τ cyclically permutes the
three nonzero elements (a 3-orbit). The kernel is **not** pointwise fixed by
τ: the K3237 collapse fails at gcd > 1, and the correct invariant is the
module structure F_2[x]/(A\*), of which "all-ones selection" is the special
case A\* | x+1.

## Verification (computed, finite)

`scripts/grid_gcd_kernel_verify.py` (stdlib only, deterministic; JSON output
byte-identical across reruns). 13967 combos ALL PASS in 57 s:

- k=2: 60 pairs (44 with gcd>1, 15 coprime controls + (15,16)) × all divisor
  pairs (g_1,g_2) of (x^{n_1}+1, x^{n_2}+1), N ≤ 256: 8281 combos.
- k≥3: 26 tuples (shared factors, mixed, coprime controls, k=4), 5686 combos.
- Checks: X1 dim G = deg lcm(cof); X2 dim G = N − deg gcd(g_r h_r);
  X2b generator identity (x^N+1)/gcd = lcm; X3/X3b/X3c dim K by the three
  forms of Theorem 2 (rank-nullity, ∏−lcm, per-φ valuations);
  X4 kernel basis re-verified by polynomial arithmetic (independent of the
  linear algebra); X5 image membership sample; X6–X9 (k=2) dim K = deg A\*,
  existence of a generator with annihilator exactly A\* (cyclicity),
  τ-order = min{s : A\* | x^s+1} = generator orbit size, all basis orbits
  divide it, and τ = id ⟺ A\* | x+1 (both directions, census-wide);
  R1–R3 coprime regression (dim K = max(0,#κ−1) = Σρ−maxρ and full equality
  with the even-parity all-ones selection set, K3231/K3232/K3237);
  T5a–T5c identical-factor module claims (ann(K) = cof,
  dim K = (k−1)·deg cof, τ-order = ord(x mod cof)).
- Notable census facts: 3360 k=2 combos with gcd>1 have τ = id on K
  (collapse beyond coprimality); 44 pairs reach A\* with deg ≥ 2
  (Jordan-type pair kernels with min v ≥ 2, impossible in the coprime world).

## Not claimed (epistemic hygiene)

1. At gcd > 1 there is no CRT relabeling of the axis-sum grid code
   C_1⊗F^{…}+… by im μ (dimensions already differ, e.g. E_3×E_3 axis-sum
   dim 8 vs im μ dim 2). Theorem 1 describes μ's image in the polynomial
   formalism only; cyclicity/automorphism questions for the axis-sum grid
   code (K3234/K3235) are untouched by this kit.
2. k ≥ 3 module structure beyond identical factors: per φ, K^φ is the kernel
   of a unit-weighted sum ⊕_r F_2[x]/(φ^{v_{φ,r}}) → F_2[x]/(φ^{max_r v});
   its dimension is universal (Theorem 2) but its module isomorphism type
   depends on the units h'_r. The census records ann(K) and empirical
   τ-orders; the general invariant-factor classification is open.
   **[RESOLVED in the 0515z addendum below: the isomorphism type is in fact
   unit-independent — Theorem 6. This item is kept for the record.]**
3. The theorems are universal; the census is finite support
   (N ≤ 256, k ≤ 4, 13967 combos).
4. 11×11 empty board remains UNKNOWN; verdicts not consumed; check.py /
   build.py not run (no repo checkout, per fastlane convention).

## Implementation lessons (recorded for future kits)

- GF(2) RREF: a pivot row must be reduced against **all** existing pivot
  columns before insertion (same lesson as the 0320z kit, hit again here:
  inserting the top-bit row without clearing lower pivot bits produced wrong
  nullspaces; the independent polynomial-arithmetic check X4 caught it).
- The kernel of the domain map is the **orthogonal complement of the column
  space** in F_2^{dim domain}, not the nullspace in F_2^N.
- `plcm` must use polynomial division (pdivmod), never integer `//`
  (integer division silently produces wrong lcms exactly in the
  gcd>1 cases this kit targets).
- Divisibility directions are easy to invert under time pressure:
  "A\* | x^s+1" is pmod(x^s+1, A\*) == 0; "A\* | x+1" is pmod(x+1, A\*) == 0.
  Two of the four bugs found during development were direction inversions.

## Addendum (same session, 0515z): module classification for ALL k ≥ 2

This resolves "Not claimed" item 2 above. The k ≥ 3 module isomorphism
type is **not** unit-dependent after all: the invariant factors of K^φ are
the valuations v_{φ,r} with ONE maximum removed, for arbitrary unit weights.
Theorem 2's "sum minus max" dimension formula is the dimension shadow of a
module-level statement.

### Reduction to a unit-weighted kernel problem

Fix φ, write v_r = v_{φ,r}, W = max_r v_r, m = m_φ, and (as in Lemma 2)
h_r = φ^{m−μ_r} h'_r with h'_r a unit. For c_r = φ^{e_r} u_r ∈ C_r^φ
(u_r ∈ F_2[x]/(φ^{v_r})) the kernel condition Σ_r c_r h_r ≡ 0 (mod φ^m)
reads Σ_r φ^{m−v_r} h'_r u_r ≡ 0 (mod φ^m). Every term is divisible by
φ^{m−W}; dividing the congruence by φ^{m−W} (a bijection on solution sets,
x-equivariant on both sides):

  K^φ ≅ K(w, h') := {(u_r) ∈ ⊕_r F_2[x]/(φ^{v_r}) :
                     Σ_r φ^{W−v_r} h'_r u_r ≡ 0 (mod φ^W)},

a kernel problem with exponent vector w = (v_1,…,v_k) and **arbitrary
units** h'_r (invertible mod φ^W since gcd(h'_r, φ) = 1).

### Lemma A (unique-max recursion)

If w_1 = W > w_r for all r ≥ 2, then every (u_r) ∈ K(w, h') has
val(u_1) ≥ 1, and

  (u_1, u_2, …, u_k) ↦ (u_1/φ, u_2, …, u_k)

is an F_2[x]-module isomorphism K(w, h') ≅ K(w', h') with
w' = (W−1, w_2, …, w_k) and the SAME units.

*Proof.* The r = 1 term of the condition has valuation val(u_1) + 0; every
other term has valuation ≥ W − w_r ≥ 1. If val(u_1) = 0 the sum has
valuation 0, its degree-0 part being h'_1·(unit part of u_1) ≢ 0 mod φ
(h'_1 is a unit) — contradiction. So u_1 = φb with b ∈ F_2[x]/(φ^{W−1})
(well defined: φ·F_2[x]/(φ^W) ≅ F_2[x]/(φ^{W−1}) as modules). Substituting
and dividing the congruence by φ gives exactly the K(w', h') condition
(component 1 now carries weight φ^{W'−w'_1} = φ^0, the others
φ^{W−1−w_r}). The map is x-equivariant and bijective (inverse
(b, u_2, …) ↦ (φb, u_2, …)). ∎

### Lemma B (tied-max base case)

If w_1 = … = w_s = W (s ≥ 2 tied maxima, after reordering) then

  K(w, h') ≅ (F_2[x]/(φ^W))^{s−1} ⊕ ⊕_{r>s} F_2[x]/(φ^{w_r}).

*Proof.* Let A = F_2[x]/(φ^W). The variable change
(u_1,…,u_s) ↦ (v, u_2, …, u_s), v = Σ_{i≤s} h'_i u_i, is an A-module
automorphism of A^s (inverse u_1 = h'_1^{-1}(v + Σ_{i≥2} h'_i u_i); h'_1 is
a unit mod φ^W). In the new variables the condition becomes
v = T_small(u_{s+1},…,u_k) with T_small = Σ_{r>s} φ^{W−w_r} h'_r u_r a
module map into A. For every (u_2,…,u_s, u_{s+1},…,u_k) there is exactly
one v, and the correspondence is x-equivariant. Hence K ≅ A^{s−1} ⊕
⊕_{r>s} F_2[x]/(φ^{w_r}): the small components contribute their FULL cyclic
modules, unrestricted. ∎

### Theorem 6 (module classification, any k ≥ 2, any units)

**K^φ ≅ ⊕_{r ≠ r*} F_2[x]/(φ^{v_r})**, where r* is ANY index achieving
the maximum W (equivalently: the multiset of invariant factors of K^φ is
{v_1,…,v_k} with one maximum entry removed). Globally

  **K ≅ ⊕_φ ⊕_{r ≠ r*(φ)} F_2[x]/(φ^{v_{φ,r}}).**

Only unit-ness of the weights is used; the isomorphism type is independent
of the units h'_r.

*Proof.* Induction on W. If W = 0 all v_r = 0 and K^φ = 0 (empty sum).
If the maximum is tied (s ≥ 2), Lemma B gives exactly the claimed multiset
({W}^{s−1} ∪ {w_r : r > s}). If the maximum is unique, Lemma A reduces to
w' with max W−1, and the multiset "w' minus one max" equals "w minus one
max" (removing one copy of W−1 from {W−1, w_2,…,w_k} leaves
{w_2,…,w_k} plus, if some w_r = W−1, one surviving copy — in both cases
exactly {v_1,…,v_k} minus the unique maximum W). ∎

### Corollaries (all k ≥ 2, no coprimality)

Let u_φ := the second-largest value of the multiset {v_{φ,r}}_r
(= max over r ≠ r*; u_φ = 0 if fewer than two factors have v > 0).

1. **dim** K = Σ_φ deg(φ)(Σ_r v_{φ,r} − max_r v_{φ,r}) — Theorem 2 is now
   a corollary of the module classification.
2. **ann(K) = ∏_φ φ^{u_φ}** (per φ, the largest surviving invariant factor).
3. **ord(τ|_K) = lcm_φ ord(x mod φ^{u_φ})**.
4. **K is a cyclic F_2[x]-module ⟺ for every φ, at most two factors r
   have v_{φ,r} > 0.** (Cyclic ⟺ dim K = deg ann(K) by the structure
   theorem; the summands for a fixed φ share the prime φ.) For k = 2 this
   is automatic and u_φ = min(v_{φ,1}, v_{φ,2}), so ann(K) = gcd(cof_1,
   cof_2) = A\* and Theorem 3 is recovered as a corollary. For k ≥ 3
   identical factors it fails (k ≥ 3 nonzero v's), consistent with
   Proposition 4.
5. **τ = id on K ⟺ ann(K) | (x+1) ⟺ u_{x+1} ≤ 1 and u_φ = 0 for
   φ ≠ x+1** — the k ≥ 3 collapse boundary (log candidate (b)).

### Addendum verification (computed, finite)

`scripts/grid_gcd_kernel_module_verify.py` (stdlib only, deterministic,
byte-identical reruns; reuses the sibling verifier's arithmetic). Census
expanded to 33405 combos, ALL PASS in 67 s:

- k=2: 17 pairs (incl. (16,16) with m = 16, (12,12) with m = 4, coprime
  controls) × all divisor pairs; k≥3: 53 tuples incl. (16,8,4), (8,8,8),
  (12,12,3), (6,6,12), (4,4,16) (unique-max chains and tied maxima with
  small components), k=4 (9 tuples), k=5 (3 tuples), k=6 (2 tuples).
- M0: kernel basis in ker μ AND dim K = Σ dim C_r − deg L (completeness by
  rank-nullity + Theorem 2).
- M1: per-φ invariant factors from the empirical order spectrum
  dim{c ∈ K : φ^j c = 0} = deg(φ)·Σ_i min(j, c_i) (recovered by second
  differences: #{c_i ≥ j} = (d_j − d_{j−1})/deg(φ)) equal the predicted
  multiset {v_r} minus one max, for every φ of every combo.
- M2: ann(K) = ∏_φ φ^{u_φ} (annihilators computed exactly from the basis).
- M3: ord(τ|_K) = lcm_φ ord(x mod φ^{u_φ}), both sides exact.
- M4: cyclic ⟺ dim K = deg ann(K), matching the prediction "per φ at most
  two nonzero v"; all 11459 cyclic combos and all 19374 non-cyclic combos
  classified correctly; k=2 never non-cyclic (Theorem 3 regression).

Not claimed (addendum): the census is finite support (N ≤ 540, k ≤ 6,
m_φ ≤ 16); the theorems are universal with complete proofs above. The
variable change in Lemma B is not canonical (it depends on h'_1), so the
classification is an isomorphism type, not a canonical splitting; no
statement is made about τ-invariant complements or the orbit structure
inside K beyond ord(τ|_K). 11×11 empty board remains UNKNOWN; verdicts
not consumed; check.py / build.py not run (no repo checkout, fastlane
convention).
