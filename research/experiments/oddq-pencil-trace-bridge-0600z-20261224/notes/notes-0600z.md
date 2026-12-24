# Pencil–trace bridge — derivations (0600z session)

Session: 2026-12-24 0500z→0600z fastlane (continuation). All derivations
below are universal (pure algebra over GF(q), q any odd prime); the
numerical verification (verify_bridge.py, q ∈ {5,7,11,13,17,19,23,29,31,37})
is an independent cross-check and is NOT part of the proofs.

This completes lead (a) of the 0500z class-pencil notes §8: the exact
normalization between the pencil discriminant Δ_c (K3171) and the t-value
gap t_j − t_P(c) (K3109 / K3071 φ_t framework).

## 0. Setup and notation

Same model as the 0500z kit (odd-q norm model, K3051/K3171 conventions):

- q odd prime, E = GF(q⁴), K = GF(q²) = {x : x^{q²} = x}, g2 a fixed
  generator of K*, classes c ∈ Z_{q+1} with g_c := g2^c (class of g2^k is
  k mod (q+1)), h := (q+1)/2, ζ := g2^{q−1} (order q+1, ζ^h = −1).
- Tr = Tr_{K/GF(q)} (x ↦ x + x^q), N = N_{K/GF(q)} (x ↦ x^{q+1}).
- det(a, b) := a₁b₂ − a₂b₁ for a = a₁ + a₂g2, b = b₁ + b₂g2
  (GF(q)-basis (1, g2)); this is the det of the 0500z kit (P1).
- Line j = ⟨u0, v2⟩ an asymmetric M-pair rep line, m = u0^{q²}v2 − u0v2^{q²}
  = τ·τ_K; deck A = Nu = N(u0), B = n = u0^{q²}v2 + u0v2^{q²},
  C = Nv = N(v2) ∈ K. N(ru0 + sv2) = A r² + B rs + C s².
- Pencil quadratic (K3171 (P1)): P_c(r,s) = det(N(x), g_c) =
  α_c r² + β_c rs + γ_c s², α_c = det(A, g_c), β_c = det(B, g_c),
  γ_c = det(C, g_c); its roots on P¹(GF(q)) are exactly the class-c
  points of the line. Pencil discriminant Δ_c = β_c² − 4α_cγ_c (K3171).
- Trace quadratic (2350z kit §3): T_i(r,s) = Tr(N(x)/c_i) with class rep
  c_i; its roots are the class-(class(c_i)+h) points, because
  Tr(N(x)/g_k) = 0 ⟺ N(x)^{q−1} = −g_k^{q−1} = ζ^{k+h} ⟺ class(N(x)) =
  k + h (mod q+1).
- t_j = Tr(B B^q − 4 A C^q)/2 ∈ GF(q) (deck t-value, K3077/K3111);
  t_P(c) = Tr(m² ζ^c)/2 ∈ GF(q) (pair t-value, K3099 closed form;
  pair-constant: t_P(c) = t_P(d−c), d = class(τ²), K3099 Lemma MU).
- K3109 Lemma (D) (2350z kit, proved): for every class index i with
  c_i of class i+h (c_i^{q−1} = −ζ^i),
      disc(T_i) · N(c_i) = 2 (t_j − t_P(i))   in GF(q),
  where disc(T_i) = Tr(B/c_i)² − 4 Tr(A/c_i) Tr(C/c_i).

## 1. Lemma (LIN): the trace functional IS the pencil functional

**Lemma (LIN).** For every odd q, every class c ∈ Z_{q+1} and every
a ∈ K:

    det(g_{c+h}, g_c) · Tr(a / g_{c+h}) = 2 · det(a, g_c).

Note det(g_{c+h}, g_c) ≠ 0 (classes c+h ≢ c mod (q+1) since h ≢ 0).

*Proof.* Both sides are GF(q)-linear in a. The elements g_c, g_{c+h} are
GF(q)-linearly independent (g2^{c−c−h} ∈ GF(q)* would force (q+1) | h),
so they span K and it suffices to check a ∈ {g_c, g_{c+h}}.

- a = g_c: LHS = det(g_{c+h},g_c)·Tr(g_c/g_{c+h}) = det(g_{c+h},g_c)·
  Tr(g2^{−h}) = 0, because (g2^{h})^q = g2^{hq} = g2^{h}·g2^{h(q−1)} =
  g2^h·g2^{(q²−1)/2} = −g2^h, so g2^{±h} are trace-zero.
  RHS = 2·det(g_c, g_c) = 0. ✓
- a = g_{c+h}: LHS = det(g_{c+h},g_c)·Tr(1) = 2·det(g_{c+h},g_c).
  RHS = 2·det(g_{c+h}, g_c). ✓

By linearity the identity holds on all of K. QED

**Corollary (LAM).** Tr(a/g_{c+h}) = λ_c · det(a, g_c) for all a ∈ K,
with the class-only constant λ_c = 2/det(g_{c+h}, g_c) ∈ GF(q)*.

The kernels agree (both functionals have kernel GF(q)*g_c: for the left
side a^{q−1} = −g_{c+h}^{1−q} = ζ^{c} forces class(a) = c), which is
why the two functionals must be proportional; (LIN) pins the constant.

## 2. Proportionality of the two quadratics

Applying (LAM) to a = N(x) = A r² + B rs + C s²:

    T_{c+h}(r,s) = Tr(N(x)/g_{c+h}) = λ_c · det(N(x), g_c) = λ_c · P_c(r,s).

So the trace quadratic of shift-class c+h IS the pencil quadratic of
class c, up to the explicit class-only scalar λ_c. (This also re-proves
that their root sets agree, in both directions, including the
irreducible/empty classes where a root-set argument alone would not
give proportionality.) Taking discriminants of binary quadratics:

    (X1)  disc(T_{c+h}) = λ_c² · Δ_c = 4 Δ_c / det(g_{c+h}, g_c)².

## 3. Theorem (BRIDGE): exact Δ_c ↔ t-value identity

**Theorem (BRIDGE).** For every odd q, every asymmetric M-pair rep line
j with deck (A, B, C) = (Nu, n, Nv), and every class c ∈ Z_{q+1}:

    2 · N(g_{c+h}) · Δ_c = (t_j − t_P(c)) · det(g_{c+h}, g_c)²   in GF(q).

*Proof.* K3109 Lemma (D) at class index i = c (so c_i has class c+h; by
rep-invariance of disc·N under c_i → y·c_i, y ∈ GF(q)*, take c_i =
g_{c+h}) gives disc(T_{c+h})·N(g_{c+h}) = 2(t_j − t_P(c)). Substitute
(X1) and multiply by det(g_{c+h}, g_c)²/2. QED

Both factors on the left are nonzero (N(g_{c+h}) ∈ GF(q)*, and
det(g_{c+h},g_c) ≠ 0 by §1), so:

**Corollary (tangency, pencil side).** Δ_c = 0 ⟺ t_j = t_P(c). This
recovers K3109's tangent characterization t_P(τ_j) = t_j on the pencil
side, and gives K3171's "Δ vanishes exactly at the two tangent classes"
an independent proof route (LIN + Lemma D instead of the 0500z deck
argument).

## 4. The explicit character formula

**Proposition (CHI).** χ_q(N(g_k)) = (−1)^k for all k (g2 is a
nonsquare of K*, being a generator).

*Proof.* χ_q(N(x)) = N(x)^{(q−1)/2} = x^{(q²−1)/2} =: χ_K(x), and
χ_K(g2^k) = (g2^{(q²−1)/2})^k = (−1)^k. QED

**Corollary (CHI-EXPLICIT).** By BRIDGE, det(g_{c+h},g_c)² is a square
and N(g_{c+h}) has character (−1)^{c+h}:

    χ(Δ_c) = χ(2) · (−1)^{c+h} · χ(t_j − t_P(c)).

The sign pattern of the pencil discriminant across the q+1 classes is
exactly the sign pattern of the t-gap t_j − t_P(c), twisted by the
alternating class factor (−1)^{c+h} and the constant χ(2). (The
trace-side analog of this formula is already in the 2350z notes §3 as a
re-derivation of K3071 Thm 2.3; the pencil side is new.)

**Corollary (P4 pin-down; 0500z §8 lead (a) completed).** Combining with
K3171 (P4) Δ_c = κ_j·det(g_{i₁},g_c)·det(g_{i₂},g_c) ({i₁,i₂} = τ_j):

    χ(det(g_{i₁},g_c)·det(g_{i₂},g_c))
        = χ(κ_j) · χ(2) · (−1)^{c+h} · χ(t_j − t_P(c)).

The c-dependence of the E-matrix route's secant factor is now expressed
entirely in t-space; the remaining obstruction for a pure GF(q)
character formula for δ_{P,j} = χ(2)·χ(C_j e_c − det(W_j,g_c)) is the
square root e_c = √(κ_j·det(g_{i₁},g_c)·det(g_{i₂},g_c)) =
√(κ_j·(t_j−t_P(c−h))·(class-only factors)) — the same obstruction as
before, but now inside the t-framework where G[Q][P] = Σ_j E[j][Q]E[j][P]
lives.

## 5. The degenerate class: κ_j closed form and the tangent dichotomy

Let c₀ := class(Nu) (the degenerate class of K3171 (P2): α_{c₀} =
det(Nu, g_{c₀}) = 0, the pencil is linear there, Δ_{c₀} = β_{c₀}²).

**(a) κ_j closed form.** Evaluating (P4) at c = c₀ (allowed: P4 holds
for all classes) and using Δ_{c₀} = β_{c₀}²:

    (K0)  κ_j = det(n, g_{c₀})² / (det(g_{i₁}, g_{c₀}) · det(g_{i₂}, g_{c₀}))
          (whenever c₀ ∉ τ_j, so the denominator is nonzero).

In particular χ(κ_j) = χ(det(g_{i₁},g_{c₀})·det(g_{i₂},g_{c₀})): the
character of the line constant κ_j is itself a class-only-anchored
quantity. (Numerically confirmed as KAPPA in verify_bridge.py.)

**(b) Degenerate-tangent dichotomy.** By BRIDGE at c = c₀ (Δ_{c₀} =
β_{c₀}², det(g_{c₀+h},g_{c₀}) ≠ 0, N(g_{c₀+h}) ≠ 0):

    t_j = t_P(class(Nu))  ⟺  det(n, g_{class(Nu)}) = 0
                            ⟺  n ∈ GF(q)*·g_{c₀} (class(n) = c₀, n ≠ 0)
                            ⟺  the degenerate class is TANGENT
                                (P_{c₀} = γ s², double root at the
                                ∞ point ⟨u0⟩; c₀ ∈ τ_j).

So among the (q+1)/2 asymmetric rep lines, the ones whose deck middle
coefficient n lies in the class of Nu are exactly the ones whose
degenerate class is simultaneously a tangent class (tangent at the ∞
point). Numerically (verify_bridge.py, ndegtan): 17 such rows over
q ∈ {5,...,37} (1,1,1,3,2,1,2,2,2,2 per q respectively). The 0500z
kit's (P5b) C = 0 case is a sub-case of this phenomenon (there the
tangent class pair is {class(Nu), class(λ²Nu − 4Nv)}).

**(c) Class-only t-gap at the degenerate class.** When
det(n, g_{c₀}) ≠ 0, BRIDGE at c₀ gives the exact square identity

    t_j − t_P(c₀) = 2·N(g_{c₀+h})·det(n,g_{c₀})²/det(g_{c₀+h},g_{c₀})²,

so χ(t_j − t_P(c₀)) = χ(2)·(−1)^{c₀+h} — a value depending only on the
class c₀, not on the line j (numerically: the map c₀ → χ is a function,
DEG check). When det(n,g_{c₀}) = 0 the same formula reads 0 = 0 and
χ(t_j − t_P(c₀)) = 0.

## 6. What this gives the U1 route (leads, not claims)

- The secant/tangent/empty profile of a line is now readable from
  t-space alone: class c is secant ⟺ χ(Δ_c) = +1 ⟺
  χ(2)(−1)^{c+h}χ(t_j − t_P(c)) = +1, tangent ⟺ t_j = t_P(c), empty ⟺
  the character is −1. (Equivalent to K3071 Thm 2.3's profile formula
  via the LIN proportionality — the pencil route to it.)
- The E-matrix summands δ_{P,j} = χ(2)·χ(C_j e_c − det(W_j,g_c)) now
  have their c-dependence pinned in t-space (§4); the √ obstruction is
  √(κ_j(t_j − t_P(·))·class factors). A character-sum evaluation of
  G[Q][P] would need to handle √(t_j − t_P(c)) summed over j — the
  same obstruction as the 2015z/2215z negative results, now in
  t-coordinates.
- The κ_j closed form (K0) reduces the line data in the P4 factorization
  to det(n, g_{c₀}) and the tangent-class dets at c₀ only.
- Twin lines: K3109 Lemma (D) was verified by the 2350z kit over ALL
  non-spread line orbits (twins included), and LIN is line-free, so
  BRIDGE should extend to twin lines verbatim once the twin deck
  normalization is set up as there; not tested in this session's kit
  (scope: asymmetric rep lines, as in K3171).
- q = 41: same situation as the 0500z kit (geometry build exceeds the
  300 s tool window; needs a split run). The proofs are universal, so
  this is only a coverage note.

## 7. Verification (independent cross-check, NOT part of the proofs)

scripts/verify_bridge.py checks, per q ∈ {5,7,11,13,17,19,23,29,31,37}:

  LIN    det(g_{c+h},g_c)·Tr(a/g_{c+h}) = 2·det(a,g_c) for all classes c
         and all a ∈ {g_k : k} ∪ {1+g2} (a spanning set of K; the
         identity is linear in a)
  PAIRC  t_P(c) = t_P(d−c) for all c (pair constancy, this kit's own
         t_P implementation)
  TAN    tangent classes {i₁,i₂} (nmat halfbit sum 1) satisfy
         t_P(i) = t_j and Δ_i = 0 (K3109 (i) re-check)
  KAPPA  κ_j from (P4) is c-independent, and κ_j = det(n,g_{c₀})² /
         (det(g_{i₁},g_{c₀})det(g_{i₂},g_{c₀})) when c₀ ∉ τ_j
  XLAM   disc(T_{c+h})·det(g_{c+h},g_c)² = 4Δ_c (the (X1) relation)
  DISC   disc(T_{c+h})·N(g_{c+h}) = 2(t_j − t_P(c)) (K3109 Lemma (D)
         re-verified in this normalization, own t_j/t_P implementation)
  BRIDGE 2·N(g_{c+h})·Δ_c = (t_j − t_P(c))·det(g_{c+h},g_c)² (exact,
         all classes c, all asym rep lines)
  CHI    χ(Δ_c) = χ(2)·χ(N(g_{c+h}))·χ(t_j − t_P(c))
  DEG    α_{c₀} = 0, Δ_{c₀} = β²; the dichotomy of §5b (t_j = t_P(c₀)
         ⟺ β_{c₀} = 0 ⟺ c₀ ∈ τ_j) and the class-only χ of §5c,
         including that c₀ ↦ χ(t_j − t_P(c₀)) is a function.

Results (outputs/verify_bridge.json): ALL PASS for all 10 q;
5108 LIN checks, 2554 per-class row checks, 0 fails. Degenerate-tangent
rows (ndegtan): 17 total (q=5:1, 7:1, 11:1, 13:3, 17:2, 19:1, 23:2,
29:2, 31:2, 37:2).

Runtime: q ≤ 23 in one batch (~25 s), q = 29 (~85 s), q = 31 (~2 min),
q = 37 (~4.3 min, near the 300 s tool limit).

Environment note: the sandbox was reset mid-session (~05:15Z, also seen
by the n11 battery lanes); the dependency scripts were re-fetched from
the 2350z kit on main (sha256-verified byte-exact against the 0500z
README) and all q were re-run from scratch in the rebuilt environment;
the pre-reset and post-reset outputs agree.
