# Pencil normalization: Δ_c as an affine function of the t-difference (0540z session)

Session: 2026-12-24 0540z fastlane. All derivations below are universal
(pure algebra over GF(q), q any odd prime); the numerical verification
(verify_pn.py, B0–B8, q ∈ {5,...,41} ALL PASS) is an
independent cross-check and is NOT part of the proofs.

This closes residual 1 of the 0500z session (the χ(Δ_c) normalization)
and residual 5 (the deck → t closed form candidate), and sharpens the
2350z observation that the trace form's zero set is ℓ ∩ (class i).

## 0. Setup

Same model and notation as the 2215z/2350z/0500z kits: K = GF(q²),
g2 a generator of K*, σ = x ↦ x^q, τ_K = g2^{(q+1)/2}, m = ττ_K,
ζ = g2^{q−1} (order q+1), h = (q+1)/2. Classes c ∈ Z_{q+1} with rep
g_c = g2^c (class(x) ⟺ N_{E/K}(x) ∈ g2^c·GF(q)*). Lines
ℓ = 〈u₀, v₂〉 with the normalization m(u₀,v₂) = ττ_K, parametrized
x = r·u₀ + v₂ (r ∈ P¹(GF(q))), Q(r,s) = Nu·r² + n·rs + Nv·s² with

    Nu = N(u₀),  Nv = N(v₂),  n = u₀·v₂^{σ²} + u₀^{σ²}·v₂  ∈ K.

Pencil (K3171 (P1)): the class-c points of ℓ are the GF(q)-roots of

    P_c(r,s) = α_c r² + β_c rs + γ_c s²,
    α_c = det(Nu, g_c),  β_c = det(n, g_c),  γ_c = det(Nv, g_c),

and Δ_c = β_c² − 4α_cγ_c. Line and pair t-values (K3071/K3109
conventions, as in the 2350z kit):

    t(ℓ)  = Tr(n·n^σ − 4·Nu·Nv^σ)/2,
    t_P(c) = Tr(m²·ζ^c)/2        (pair-invariant: t_P(c) = t_P(d−c)).

Trace form (2350z kit): for a class rep ĉ,

    T_ĉ(r,s) = Tr(Q(r,s)/ĉ) = Tr(Nu/ĉ)r² + Tr(n/ĉ)rs + Tr(Nv/ĉ)s²,
    disc(ĉ)  = Tr(n/ĉ)² − 4·Tr(Nu/ĉ)·Tr(Nv/ĉ).

The (D) identity (2350z; equivalent to K3051 (2.3) / K3071 Lem 2.2
"φ_t(s_P) = 2(t − t_P)s_P" in the trace-form normalization), verified
there for all non-spread lines and all classes:

    (D)   disc(ĉ_c) · N(ĉ_c) = 2·( t(ℓ) − t_P(c) ),
          ĉ_c := g2^{c+h}  (raw exponent, see §3a).

## 1. Lemma TP (trace–pencil proportionality; universal, new)

Let D := g2 − g2^σ (trace-zero: D^σ = −D) and

    δ := D/τ_K  ∈ GF(q)*.

δ ∈ GF(q): δ^σ = D^σ/τ_K^σ = (−D)/(−τ_K) = δ; δ ≠ 0 since g2 ∉ GF(q).
Note τ_K^σ = −τ_K because τ_K^σ/τ_K = g2^{(q²−1)/2} = −1.

**Lemma TP.** For all z ∈ K and g ∈ K*:

    Tr(z/(g·τ_K)) = −(δ/N(g)) · det(z, g).

Proof. Tr(z/(gτ_K)) = z/(gτ_K) + z^σ/(gτ_K)^σ. Now (gτ_K)^σ =
g^σ·τ_K^σ = −g^στ_K, so

    Tr(z/(gτ_K)) = (1/τ_K)·(z/g − z^σ/g^σ)
                 = (zg^σ − z^σg)/(τ_K·N(g))
                 = −(z^σg − zg^σ)/(τ_K·N(g)).

By the coordinate identity of K3171 §1 (z^σ·g − z·g^σ = D·det(z,g),
expanded in the basis {1, g2}), the numerator is −D·det(z,g) = −τ_K·δ·det(z,g).
Divide by τ_K·N(g). ∎

**Corollary TP' (root coincidence, sharpened).** For every class c the
trace form with rep g2^{c+h} = g2^c·τ_K satisfies

    (TP')   Tr(Q(r,s)/g2^{c+h}) = −(δ/η^c) · P_c(r,s),
            η := N(g2) = g2^{q+1}  (generator of GF(q)*, N(g2^c) = η^c).

In particular the trace form's projective zero set is exactly
ℓ ∩ (class c) — the 2350z observation — and the trace form is
proportional to the pencil form for EVERY class (secant, tangent and
exterior alike; the naive 1-dimensionality argument only covers
secant/tangent, the explicit identity closes the exterior gap).

## 2. Theorem PN (pencil normalization; universal, new)

**Theorem PN.** For every odd prime q, every non-spread line ℓ of the
model, and every class c ∈ Z_{q+1}:

    (PN)    Δ_c = γ_q · η^c · ( t(ℓ) − t_P(c) ),
            γ_q := −2/(η·δ²) ∈ GF(q)*   (q-only constant).

Proof. By (TP') the two binary forms are proportional with factor
−δη^{−c}, so their discriminants satisfy

    (i)  disc(g2^{c+h}) = (δ/η^c)² · Δ_c = δ²·η^{−2c}·Δ_c.

The (D) identity with ĉ_c = g2^{c+h} (raw exponent; N(g2^{c+h}) = η^{c+h})
gives disc(g2^{c+h})·η^{c+h} = 2(t(ℓ) − t_P(c)). Substituting (i):

    δ²·η^{−2c}·Δ_c·η^{c+h} = 2(t − t_P)
    ⟹ Δ_c = 2·η^{c−h}·(t − t_P)/δ².

Since χ(η) = −1 (η generates GF(q)*), η^h = η^{(q+1)/2} = η^{(q−1)/2}·η
= −η, so 2η^{c−h} = 2η^c·η^{−h} = −2η^{c−1} = γ_q·η^c with
γ_q = −2/(ηδ²). ∎

Remarks.
- (PN) holds for twin lines as well (the derivation never uses
  asymmetry); for twin ℓ, t(ℓ) ∉ {t_P} and Δ_c ≠ 0 for all c, and both
  sides are consistently nonzero.
- (PN) holds at the degenerate class c = class(Nu) (α_c = 0) and at
  the tangent classes (both sides vanish exactly there).
- The 0500z §8 lead anticipated Δ_c = μ_c²·disc_c with μ_c class-only;
  the sharp statement is stronger: μ_c = ±δη^{−c} is class-only AND
  line-independent, and after the (D) normalization the composite
  constant γ_q is q-only. There is no per-line normalization factor.

### 2a. Convention note (raw vs reduced class reps)

The 2350z kit computes the trace form at the reduced rep
g2^{(c+h) mod (q+1)}. Since g2^{c+h} = g2^{(c+h) mod (q+1)}·η^k with
k = ⌊(c+h)/(q+1)⌋ ∈ {0,1}, the reduced trace form is η^{−k} times the
raw one, its disc is η^{−2k} times, and (D) holds in both conventions
(the factors cancel: η^{k(q+1)−2k} = η^{k(q−1)} = 1). The verifier
uses the raw convention, matching (TP') verbatim.

## 3. Corollaries

### 3a. (PN-eps) profile formula in t-terms (re-derivation of 2100z Lemma R)

For non-tangent c, profile_ℓ(c) − 1 = χ(Δ_c) (K3171 (P4) selection bit
+ K3071 Thm 2.3), so by (PN):

    profile_ℓ(c) − 1 = χ(γ_q)·(−1)^c·χ(t(ℓ) − t_P(c)),
    χ(γ_q) = χ(−2)·χ(η)^{−1}·χ(δ²)^{−1} = −χ(−2).

This recovers 2100z Lemma R's ε_i = χ(2)(−1)^{i+h}: indeed
χ(γ_q)·(−1)^c = −χ(−1)χ(2)·(−1)^c and (−1)^h = (−1)^{(q+1)/2} =
−(−1)^{(q−1)/2} = −χ(−1), so χ(γ_q)·(−1)^c = χ(2)·(−1)^{c+h} for all
c. This is a KNOWN result obtained by a new route (mark: independent
re-derivation, no novelty claimed); the new content is that the
constant is now pinned as γ_q = −2/(ηδ²).

### 3b. (PN-TDF) tangent-determinant factorization of the t-difference

For asymmetric ℓ with tangent pair {i₁, i₂} = τ_ℓ and pencil constant
κ_j (K3171 (P4): Δ_c = κ_j·det(g_{i₁},g_c)·det(g_{i₂},g_c) for all c),
(PN) gives, for ALL classes c:

    (TDF)  κ_j·det(g_{i₁},g_c)·det(g_{i₂},g_c)
              = γ_q·η^c·( t(ℓ) − t_P(c) ).

The t-difference t(ℓ) − t_P(c) factorizes through the two
tangent-class linear forms det(g_{i₁},·), det(g_{i₂},·) with a
universal constant. This is the exact form of the 0500z §8 "selection
bit closes at the χ level of the t-value difference" lead.

### 3c. (PN-recon) t_P reconstruction from any single line

    (RECON)  t_P(c) = t(ℓ) − Δ_c/(γ_q·η^c)   for every non-spread ℓ.

Every line's pencil data reproduces the global pair t-value table
(the (D)-identity content, now in pencil form; verified per line, B8).

### 3d. (PN-deck) deck → t(ℓ) closed form (0500z residual 5)

For asymmetric ℓ, K3109 gives t(ℓ) = t_P(i) for the tangent classes
i ∈ τ_ℓ, and K3171 (P5) computes τ_ℓ from deck data alone. Composing:

    (DECK)  t(ℓ) = Tr(m²·ζ^{class(W−2s·Nu)})/2 = Tr(m²·ζ^{class(W+2s·Nu)})/2
            (C ≠ 0;  W = C·n + 2A·Nu,  s = √(A²+BC));
            C = 0:  t(ℓ) = t_P(class(Nu)) = t_P(class(λ²Nu−4Nv)).

This is a corollary of published proved results (K3109 + K3171 (P5));
recorded here with an independent numerical check (B7) because it makes
the deck → t-value map fully explicit (no line geometry needed).

## 4. What this gives the U1 route (leads, not claims)

- The E-matrix entries δ_{P,j} = χ(y_j(c_P(j))) involve
  e_c = √Δ_c = √(γ_q·η^c·(t_j − t_P(c))): the "√Δ_c obstruction" of
  0500z §8 is now identified as the square root of a t-difference
  (times the universal factor γ_q·η^c). Any future character-sum
  evaluation of G = E^T E (K3134/K3162 lane) can be organized over
  the t-difference algebra with only q-universal coefficients.
- (TDF) reduces the tangent-class data {i₁, i₂} and κ_j to a single
  scalar function of (t_j, t_P(c)); whether the ker B zero-sum
  3-partition structure (K3163) is visible in these terms is open.

## 5. Verification (independent cross-check, NOT part of the proofs)

scripts/verify_pn.py, checks B0–B8 per q, per non-spread line orbit,
per class (see the script docstring for the exact list). Results
(outputs/verify_pn.json):
ALL PASS for q ∈ {5,7,11,13,17,19,23,29,31,37,41} — B0 constants, B1
Lemma TP at form level (all three coefficients), B2 disc
proportionality, B3 (D) re-check, B4 (PN) main identity at ALL
classes, B5 profile formula in t-terms, B6 (TDF) incl. twin side,
B7 (DECK), B8 (RECON) per line. q = 41 extends the 2350z (D)
verification and the 0500z pencil verification simultaneously
(same-session run, one merged output file).

The 0500z residual 4 (q = 41 numerical cross-check of the class
pencil) is closed by running the 0500z kit's verify_struct.py at
q = 41 in the same session (outputs/verify_struct_q41.json);
the proofs being universal, this extends evidence only.
