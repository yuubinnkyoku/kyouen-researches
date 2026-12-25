# Tensor side of the grid product at gcd > 1: the diagonal map ψ (0535z kit)

Verification kit for **K3240** (仮番号). Resolves the open candidate (d) recorded in
K3239/K3238: "gcd>1でのテンソル積側との対応" — what happens on the tensor-product
side of the grid product when the factor lengths are **not** pairwise coprime.

Everything here is proved universally (any k ≥ 2, any n_r ≥ 2, any parities,
**no coprimality**) by elementary group-algebra arithmetic over F_2; the script is
a deterministic finite check (45 length-tuples + 8 code-level cases, ALL PASS,
byte-identical reruns, 0.2 s).

## Setup

- k ≥ 2, n_1,…,n_k ≥ 2, N = ∏ n_r.
- R = F_2[x]/(x^N+1) = F_2[Z_N] (basis 1, x, …, x^{N−1}; x = generator).
- A := ⊗_r F_2[x]/(x^{n_r}+1], each factor = F_2[Z_{n_r}].
- **Group-algebra identification** (standard fact): A = F_2[Z_{n_1} ⊕ … ⊕ Z_{n_k}]
  with basis the monomials ⊗_r x_r^{i_r} (0 ≤ i_r < n_r) and componentwise
  multiplication (⊗x_r^{i_r})·(⊗x_r^{j_r}) = ⊗x_r^{i_r+j_r mod n_r}. Indeed the
  tensor product of group algebras ⊗_r F_2[Z_{n_r}] has precisely the group
  elements of Z_{n_1}⊕…⊕Z_{n_k} as its standard basis of group-like elements.
- **ψ: R → A**, the diagonal algebra homomorphism, x ↦ X := ⊗_r x^{N/n_r}
  (the group element g̃ with r-th coordinate N/n_r mod n_r).
- D := ord(g̃) = lcm_r ( n_r / gcd(n_r, N/n_r) ).

## Lemma 0 (ψ is well defined)

X^N = ⊗_r x^{N·(N/n_r)} = 1 because n_r | N·(N/n_r) for every r. An F_2-algebra
homomorphism out of F_2[x]/(x^N+1) is exactly an assignment x ↦ X with
X^N = 1 (universal property of the quotient of the free algebra F_2[x]).
So ψ exists and is the evaluation map p ↦ p(g̃). ∎

## Theorem 1 (image and kernel, no coprimality)

**(i) im ψ = F_2[⟨g̃⟩], the subgroup algebra of the cyclic subgroup generated
by g̃; in particular dim im ψ = D.**
**(ii) ker ψ = ideal(x^D+1) ⊆ R; in particular dim ker ψ = N − D.**

*Proof.* (i) ψ(p) = p(g̃), so im ψ = span{g̃^j : 0 ≤ j < N} = F_2[⟨g̃⟩].
A subgroup algebra embeds into the group algebra: the elements of ⟨g̃⟩ are
distinct group elements, i.e. distinct vectors of the standard basis of A =
F_2[⊕_r Z_{n_r}], hence linearly independent; their span is closed under
multiplication because ⟨g̃⟩ is a group. So dim im ψ = |⟨g̃⟩| = ord(g̃) = D.

(ii) First, D | N: ord(g̃) divides the exponent lcm(n_r) of ⊕_r Z_{n_r},
and lcm(n_r) | N. Hence x^D+1 | x^N+1 (over F_2, x^N+1 = (x^D+1)(1+x^D+…+x^{N−D})
when D | N), so the natural surjection ρ: R → F_2[x]/(x^D+1), x ↦ x, is
well defined, and ψ = θ∘ρ where θ: F_2[x]/(x^D+1) → A, x ↦ g̃ (well defined
since g̃^D = 1). Now θ is injective: F_2[x]/(x^D+1) = F_2[Z_D] has basis
{1, t, …, t^{D−1}}, and θ maps these to {g̃^j : j < D}, which are D distinct
basis vectors of A by (i). An injective-on-a-basis linear map is injective.
Hence ker ψ = ker ρ = ideal(x^D+1), and dim ker ψ = N − D by rank–nullity. ∎

**D formula.** ord(g̃) = lcm_r ord(N/n_r mod n_r) and
ord(N/n_r mod n_r) = n_r/gcd(n_r, N/n_r), since
gcd(n_r, N/n_r mod n_r) = gcd(n_r, N/n_r). ∎

## Theorem 2 (isomorphism boundary)

**ψ is an F_2-algebra isomorphism ⟺ D = N ⟺ the n_r are pairwise coprime.**

*Proof.* ψ bijective ⟺ dim ker ψ = 0 ⟺ D = N. Always
D ≤ lcm(n_r) ≤ N. If the n_r are pairwise coprime then gcd(n_r, N/n_r) = 1
for every r (n_r is coprime to ∏_{s≠r} n_s = N/n_r), so D = lcm(n_r) = N.
If not pairwise coprime then lcm(n_r) < N strictly, so D ≤ lcm(n_r) < N. ∎

## Theorem 3 (coprime case: explicit two-sided inverse)

Assume the n_r pairwise coprime. Define

  d_r := ((N/n_r)^2)^{-1} mod n_r   (exists: gcd(N/n_r, n_r) = 1),
  M_r := (N/n_r)·d_r,
  ω: A → R,  ⊗_r x_r^{i_r} ↦ x^{Σ_r i_r M_r mod N}.

Then ω is a well-defined F_2-algebra homomorphism and **ω = ψ^{-1}**
(both ψ∘ω = id_A and ω∘ψ = id_R).

*Proof.* **Well-defined algebra hom.** The map σ: ⊕_r Z_{n_r} → Z_N,
(i_r) ↦ Σ_r i_r M_r mod N is a group homomorphism; it descends to the
i_r mod n_r because n_r·M_r = N·d_r ≡ 0 mod N. A group homomorphism between
the underlying groups extends linearly to a group-algebra homomorphism
(multiplicativity is componentwise addition, checked on the group basis).

**Key identity: (N/n_r)·M_s ≡ δ_{rs} (mod n_r) for all r, s.**
- r = s: (N/n_r)·M_r = (N/n_r)^2·d_r ≡ 1 mod n_r by definition of d_r.
- r ≠ s: (N/n_r)·M_s = (N/n_r)(N/n_s)d_s. Since r ≠ s and the n_r are
  pairwise coprime, n_r | N/n_s (n_r is one of the factors of ∏_{t≠s} n_t),
  so the product is ≡ 0 mod n_r. ∎

**ψ∘ω = id_A.** ω(⊗x_r^{i_r}) = x^{Σ_s i_s M_s}, and
ψ(x^{Σ_s i_s M_s}) = ⊗_r x_r^{(N/n_r)·Σ_s i_s M_s mod n_r}
= ⊗_r x_r^{Σ_s i_s δ_{rs}} = ⊗_r x_r^{i_r} by the key identity. ∎

**ω∘ψ = id_R.** ψ(x^a) = g̃^a = ⊗_r x_r^{a(N/n_r) mod n_r}. Write
a(N/n_r) mod n_r = a(N/n_r) − n_r q_r. Then

  ω(ψ(x^a)) = x^{Σ_r (a(N/n_r) − n_r q_r) M_r}
            = x^{a·Σ_r (N/n_r)M_r − Σ_r q_r N d_r}
            = x^{a·S mod N},   S := Σ_r (N/n_r)M_r,

since n_r M_r = N d_r ≡ 0 mod N kills the wraparound terms. Now reduce S
mod n_t: for r ≠ t the term (N/n_r)M_r = (N/n_r)^2 d_r is ≡ 0 mod n_t
(because n_t | N/n_r at pairwise coprime), and the r = t term is
(N/n_t)^2 d_t ≡ 1 mod n_t. So S ≡ 1 mod n_t for all t, hence
S ≡ 1 mod lcm(n_r) = N, and ω(ψ(x^a)) = x^a. ∎

Note that ω is **not** the plain CRT relabel: ψ itself is the plain CRT
identification Z_N ≅ ⊕_r Z_{n_r} (a ↦ (a mod n_r)) twisted by the
multiplication-by-c automorphism of Z_N, where c is the CRT preimage of
g̃ = (N/n_r mod n_r)_r. The plain-CRT inverse would use
d'_r = (N/n_r)^{-1} mod n_r; the correct d_r = ((N/n_r)^2)^{-1} mod n_r
absorbs the twist. (This was the single subtle point: with d'_r one gets
ψ∘ω ≠ id; the verifier's T4 checks catch exactly this.)

## Interpretation (K3238 open candidate (d); K3230 Lemma B' regression)

- **Coprime case.** Let C_r = cyclic_{n_r}(g_r) ⊆ F_2[x]/(x^{n_r}+1) and
  T := ⊗_r C_r ⊆ A (the tensor code; dim T = ∏_r dim C_r — this never used
  coprimality). Since each C_r is an ideal, X·T ⊆ T componentwise
  (X·⊗c_r = ⊗(x^{N/n_r} c_r) ∈ ⊗C_r). As ψ is an isomorphism (Theorem 2),
  **ψ^{-1}(T) ⊆ R is x-stable, i.e. a cyclic code of length N**, with
  dim ψ^{-1}(T) = ∏_r dim C_r. This is the algebraic content of
  K3230 Lemma B': the CRT relabel transports the tensor product code to a
  cyclic code, and the transport is exactly ψ^{-1}.
- **gcd > 1.** The tensor code T ⊆ A still exists with the same dimension,
  but the transport to R is obstructed: ker ψ = ideal(x^D+1) has dimension
  N − D > 0 (Theorem 1), so ψ is not injective and ψ^{-1}(T) is a union of
  cosets of ker ψ rather than a copy of T. Equivalently (Theorem 2), no
  algebra isomorphism R → A exists at all. The diagonal image F_2[⟨g̃⟩]
  is a proper subgroup algebra of A whenever D < N: the "diagonal" Z_N
  does not see the full group ⊕_r Z_{n_r} unless the factors are coprime.
- Together with K3238/K3239 (the μ-side kernel at gcd > 1), this closes the
  algebraic picture of the grid product at gcd > 1: the μ-side kernel is
  non-coprime-controlled (K3238/K3239), and the tensor side has **no**
  in-R representative — the two sides of the coprime duality
  (axis-sum ↔ tensor product, K3230) genuinely split at gcd > 1.

## Verification (computed, finite)

`scripts/grid_gcd_tensor_side_verify.py` (stdlib only, deterministic,
byte-identical reruns; 45 tuples with N ≤ 240, k ≤ 4, coprime and
non-coprime mixed, + 8 code-level cases; ALL PASS, 0.2 s):

- **T1** D formula equals the order of g̃ by direct orbit walk (45/45).
- **T2** rank of the matrix of ψ (columns g̃^j, j < N) equals D via
  independent RREF; dim ker ψ = N − D (45/45).
- **T3** x^D+1 ∈ ker ψ through the matrix; with T2 this pins
  ker ψ = ideal(x^D+1) (the ideal has dim N−D and is contained in ker) (45/45).
- **T4** coprime (12 tuples): the explicit ω of Theorem 3 satisfies
  S = Σ(N/n_r)M_r ≡ 1 mod N, ω∘ψ = id_R on all basis monomials x^j, and
  ψ∘ω = id_A on spot monomials. Non-coprime with N ≤ 256 (33 tuples):
  exhaustive search over all monomial-form candidates
  ω(x_r) = x^{e_r} (well-definedness forces e_r ≡ 0 mod N/n_r) confirms
  **no** candidate satisfies ω∘ψ = id_R — a finite cross-check of
  Theorem 2 within the monomial family (the theorem itself needs no search).
- **T5** code level: dim ⊗_r C_r = ∏ dim C_r (8/8); at coprime (7 cases)
  the transport ψ^{-1}(T) computed by an independent nullspace path has
  dim = ∏ dim C_r, every basis vector verified to map into T, and
  ψ^{-1}(T) is x-stable (K3230 Lemma B' regression); at gcd > 1 (1 case)
  dim ker ψ > 0.
- **T6** coprime ⟺ D = N across the whole census (45/45).

Output: `outputs/grid_gcd_tensor_side_verify.json` (+ `.log`), byte-identical
across reruns (modulo the elapsed-seconds field).

## Not claimed (epistemic hygiene)

- No alternative formulation of a "tensor-side representative in R" at
  gcd > 1 is proposed; the claim is precisely that the coprime transport
  (ψ^{-1}) has no injective analogue, with the exact obstruction
  ker ψ = ideal(x^D+1).
- The T4 non-coprime search covers monomial-form inverses only; the
  non-existence of **arbitrary** inverses is proved (Theorem 2), not
  searched.
- The census is finite support (N ≤ 240 tuples, N ≤ 256 searches); the
  theorems are universal and proved in this README, the script is a check.
- 11×11 empty-board UNKNOWN is untouched; no verdicts consumed; repo
  checkout not performed in this session, so check.py/build.py were not
  run (慣例開示, as in K3238/K3239).

## Implementation lessons (recorded for future kits)

1. The plain-CRT inverse (d_r = (N/n_r)^{-1} mod n_r) is **not** the inverse
   of ψ; the correct coefficient is d_r = ((N/n_r)^2)^{-1} mod n_r. The
   failure mode of the wrong choice is silent: ψ∘ω comes out as
   multiplication by (N/n_r) on coordinate r. The T4 spot check catches it.
2. Wraparound terms in ω∘ψ vanish because n_r M_r = N d_r ≡ 0 mod N —
   reduce exponents mod N only after collecting, not per coordinate.
3. The RREF lesson from K3237/K3238 (reduce a pivot row against all existing
   pivot columns before insertion) is reused verbatim here.
