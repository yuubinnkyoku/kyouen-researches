# w49-PROOF.md — G0 = N = P0 = K ⋊ L for all prime powers q, and P1–P6 key transitivity

Kit: `research/experiments/w49-g0-structure-and-key-transitivity-20261201/`
Verifier: `w49.js` (all checks finite machine verifications; universal claims proved below by
the explicit formulas the verifier validates numerically, q ∈ {2,3,4,5,7,8,9,11,13,16,17,19}).
Setting follows K1505/K1507/K1511: V = F_q^4 with coordinates (v0,v1,v2,v3),
B(u,w) = u0w2 + u1w3 − u2w0 − u3w1, p0 = e3, H = p0^⊥ = {v : v1 = 0},
X = ⟨e0,e2⟩ (coords a0,a2), Y = ⟨e1,p0⟩ (coords a1,a3).
N = ⟨τ_u : u ∈ H⟩ with τ_u(v) = v + B(v,u)u; G0 = N;
P0 = {g ∈ Sp(4,q) : g p0 = p0} (vector stabilizer).

## 0. A correction to the w49 working claim (found and fixed this round)

The working hypothesis "L = ⟨τ_{e0}, τ_{e2}⟩ ≅ SL(2,q)" is FALSE when q = p^k, k ≥ 2:
τ_{e0} = lift(E12(−1)), τ_{e2} = lift(E21(1)), and every word in them has all matrix entries
in the prime field F_p, so ⟨τ_{e0},τ_{e2}⟩ is the lift of a subgroup of SL(2,p) only
(machine: BFS gives |L'| = 6 for q = 4, not 60). The theorem below therefore DEFINES
L as the full lift and proves L ≤ N by explicit words for every elementary matrix
(Lemma 4), which repairs the argument for all q at once. Any earlier proof step that
used the false generation claim (in particular a naive closure of K1511 case (b)) is
superseded by Lemma 4 + Lemma 5.

## 1. Basic facts (machine-verified per q; proofs are direct computation)

**Lemma 1** (invariant coordinate). For g ∈ G0 and any v: (gv)1 = v1.
*Proof.* B(p0, v) = −v1 and g preserves B and fixes p0. ∎

**Lemma 2** (transvections). For u ∈ H: τ_u is symplectic, fixes p0, and for u = (u0,0,u2,0) ∈ X:
τ_u acts on the X-plane by M(u0,u2) = [[1+u0u2, u2²],[−u0², 1−u0u2]] (det 1), fixing e1, p0 pointwise.
In particular τ_{(0,0,u,0)} = lift E21(u²) and τ_{(t,0,0,0)} = lift E12(−t²).
*Proof.* Direct computation; B(v,u) for v ∈ {e0,e2} involves only u0,u2 since u1 = u3 = 0,
and B(e1,u) = −u3 = 0, B(p0,u) = −u1 = 0. ∎ (verified: all u ∈ H)

**Lemma 3** (K). K = {κ(c0,c2,x3)} with
κ: e0 ↦ e0+c0p0, e2 ↦ e2+c2p0, e1 ↦ e1−c2e0+c0e2+x3p0, p0 ↦ p0
is a group of order q³ under
κ(p)κ(p') = κ(c0+c0', c2+c2', x3+x3'+c2c0'−c0c2'),  κ(c0,c2,x3)^{-1} = κ(−c0,−c2,−x3).
Every κ is symplectic, fixes p0, and acts trivially on X (hence on H/⟨p0⟩).
*Proof.* Matrix multiplication; the 4×4 matrices κ(p) are unitriangular, pairwise distinct
(q³ distinct matrices, machine-checked), so |K| = q³. ∎

**Lemma 4** (elementary words; K ≤ N). For ALL a ∈ F_q:
- E12-lift: if p = 2, lift E12(a) = τ_{(s,0,0,0)} with s² = a (Frobenius x↦x² is a bijection
  of F_q, so s exists uniquely); if p odd, lift E12(a) = τ_{(t1,0,0,0)} τ_{(t2,0,0,0)}^{-1}
  with t1 = (a−1)/2, t2 = (a+1)/2 (difference of squares t2²−t1² = a).
- E21-lift: if p = 2, lift E21(a) = τ_{(0,0,s,0)}, s² = a; if p odd,
  lift E21(a) = τ_{(0,0,u,0)} τ_{(0,0,v,0)}^{-1} with u = (a+1)/2, v = (a−1)/2.
Also: σ_w := τ_{w+p0}τ_w^{-1} = κ(w2, −w0, 1) for every w ∈ X (single τ-word), τ_{p0} = κ(0,0,1),
and every κ is a word in the σ's and τ_{p0}: R1 κ(c0,c2,0) = σ_{(−c2,c0)}τ_{p0}^{-1};
R2 κ(0,0,x3): p odd, [σ_{(0,1)}, σ_{(−t,0)}] with t = x3/z1 where z1 = (x3-value of
[σ_{(0,1)},σ_{(−1,0)}]) ≠ 0; p = 2, σ_{(0,1)}σ_{(t,0)}σ_{(t,1)} with t = x3+1; R3: κ = R1·R2.
Hence K ≤ N and every elementary lift lies in N.
*Proof.* Lemma 2 identifies the single τ's with elementary lifts; E12(x)E12(y)^{-1} = E12(x−y)
closes the odd-characteristic case; char 2 uses Frobenius bijectivity (E12(a) needs s with
−s² = a, i.e. s² = a). R1/R3 are group-law computations in K; R2 odd: the commutator
[σ_{(0,1)},σ_{(−t,0)}] has parameters (0,0,z(t)) with z(t) = t·z1 by bilinearity of the
commutator pairing on (c0,c2)-parameters (z1 ≠ 0 machine-checked; t = x3/z1 solves z(t) = x3);
R2 even: σ_{(0,1)}σ_{(t,0)}σ_{(t,1)} = κ(1,0,1)κ(0,−t,1)κ(1,−t,1) = κ(0,0,t+1) by the group law
in char 2 (see w49.js comments for the β-cocycle bookkeeping). ∎ (verified: all a ∈ F_q, all w ∈ X;
R1–R3 sampled 100 each per q)

**Lemma 5** (L). L := {lift(M) : M ∈ SL(2,q)} where lift(M) acts on X by M and fixes e1, p0
pointwise. Then L ≤ Sp(4,q), |L| = q(q²−1), K ∩ L = 1, and L ≤ N.
*Proof.* lift is an injective homomorphism SL(2,q) → Sp(4,q)_{p0,e1} (machine: all lifts
symplectic; |L| = |SL(2,q)| = q(q²−1) by enumeration). K ∩ L: an element of K fixing e1 and p0
pointwise and acting trivially on X is κ(0,0,x3) with e1 ↦ e1+x3p0 = e1 forcing x3 = 0.
L ≤ N: SL(2,q) = ⟨E12(a), E21(b) : a,b ∈ F_q⟩ is a classical generation fact (Dickson); each
generator's lift is in N by Lemma 4, and N is a group. ∎ (verified: |L|, K∩L = 1, elementary words)

**Lemma 6** (conjugation). For l = lift(M) ∈ L: l κ(c0,c2,x3) l^{-1} = κ(M^{-T}(c0,c2)^T, x3),
where (c0,c2) is read as an X-coordinate vector. In particular K ⊴ K⋊L.
*Proof.* Compute on the four basis vectors; note l acts on X by M and κ's (c0,c2)-data lives
in the e1-image's X-components and the p0-components of e0,e2 images. ∎ (verified: 100 random samples/q)

## 2. Structure theorem (all prime powers q, characteristic-free)

**Theorem 1.** P0 = K ⋊ L, |P0| = |N| = q⁴(q²−1), and N = P0. Explicitly:
1. KL is a group (K normal by Lemma 6), |KL| = |K||L|/1 = q⁴(q²−1), and KL ≤ N
   (Lemma 4, Lemma 5).
2. N ≤ P0: every generator τ_u (u ∈ H) is symplectic and fixes p0 (Lemma 2; machine: all u).
3. |P0| = q⁴(q²−1): |Sp(4,q)| = q⁴(q²−1)(q⁴−1) (classical) and Sp(4,q) acts transitively on
   nonzero vectors (classical; symplectic groups act transitively on nonzero vectors), so the
   vector stabilizer has index q⁴−1.
Hence N ⊇ KL has order q⁴(q²−1) ≥ |N|... precisely: N ≤ P0 and |N| ≥ |KL| = |P0| force
N = P0 = KL = K ⋊ L, with the semidirect structure from Lemma 6.
This closes K1511's open case (b) (even q, constructive) and removes the odd-characteristic
restriction: the proof is characteristic-free once Lemma 4's two cases are stated.
Moreover K = ker(P0 → Sp(H/⟨p0⟩)): the action of P0 = KL on H/⟨p0⟩ ≅ X-plane factors through
L's M, whose kernel is trivial, and K acts trivially on X (Lemma 3).
*Machine evidence.* q ≤ 5: full BFS of N from ALL q³ transvection generators gives exactly
q⁴(q²−1) elements, all fixing p0, containing K and L entirely. All q: KL closure samples,
|K|, |L|, K∩L = 1, conj formula. Note |N| = q⁴(q²−1) was previously BFS-verified only from
4 generators for q ≤ 13, which was insufficient for non-prime q (see §0); the full-generator
BFS and the word proof repair this. ∎

**Corollary (|G0|).** |G0| = q⁴(q²−1) for every prime power q (previously proved only for odd q).

## 3. Pair orbits / key transitivity (closes K1507 open item (a))

Canonical targets (projective; a-first ordering where the construction is ordered):
- P1 (a∈A, b∈B, γ=0) → {e2, e1}
- P2 (a,b∈A, γ≠0) → (a ↦ e2, b ↦ e0)
- P3 (a,b∈A, γ=0) → (a ↦ e2, b ↦ e2+p0)
- P4 (a∈A, b∈B, γ≠0) → {e2, e1+e0}
- P5 (a,b∈B, γ=0) → {e1, e1+e2}
- P6-coll (a,b∈B, γ≠0, b ∈ ⟨a,p0⟩) → (a ↦ e1, b ↦ e1 + t·p0), t = γ/(a1b1)
- P6-nc → (a ↦ e1, b ↦ e1+e2+t·p0), same t; unordered pairs identify t with −t.

**Lemma 7 (P1).** Let a ∈ A (a1 = 0), b ∈ B (s = b1 ≠ 0), γ = B(a,b) = 0. Set
c2 = b0/s, c0 = −b2/s, x3 = −(b3 + c0b0 + c2b2)/s. Then κ := κ(c0,c2,x3) sends
b ↦ s·e1 and a ↦ (a0,0,a2,0) (the p0-coordinate vanishes because
0 = γ = B(κa, κb) = s·B(κa, e1) = −s·(κa)3). Then l = lift(M), M(a0,a2)^T = (0,1)^T,
sends a ↦ e2 and fixes e1. g = lκ maps the pair to {e2, e1}. ∎

**Lemma 8 (P2).** a,b ∈ A, γ ≠ 0. l = lift(M), M(a0,a2)^T = (0,1)^T; g1 = κ(0,−a3,0)·l
sends a ↦ e2 exactly and b ↦ x = (x0,0,x2,t) with x0 = −γ ≠ 0 (B(e2,x) = −x0 = γ).
l_{λ,n} = lift [[λ^{-1},0],[n,λ]] with λ = x0, n = −x2 maps x ↦ (1,0,0,t) and e2 ↦ λe2;
κ(−t,0,0) clears the p0-coordinate: b ↦ e0, a ∝ e2. ∎

**Lemma 9 (P3).** a,b ∈ A, γ = 0 (so b's X-part is μ·a's X-part, μ ≠ 0 since b ≁ p0; and
ν := ν(b) ≠ 0 since g1(b) ∝ e2 would force b ∝ a). After g1 as in Lemma 8, g1(b) = (0,0,x2,t)
with x2,t ≠ 0. l_{λ,0}, λ = t/x2, maps b ↦ (0,0,t,t) ∝ e2+p0 and a ↦ λe2 ∝ e2. The λ-scaling
is forced: the exact-e2 stabilizer ⟨κ(c0,0,x3), l_{1,n}⟩ acts trivially on ⟨e2,p0⟩, so it
cannot change t; only the projective λ-rescaling (a ↦ λe2) can, and it is available in G0. ∎

**Lemma 10 (P4).** a ∈ A, b ∈ B, γ ≠ 0. After g1 (a ↦ e2), x = g1(b) = (x0,s,x2,t),
s = b1 ≠ 0, x0 = −γ ≠ 0. λ = x0/s, n = −λx2/x0, x3 = −t/s, c0 = 0:
l_{λ,n}(x) = (s,s,0,t) and κ(0,0,x3) gives (s,s,0,0) ∝ e1+e0, while a ∝ e2 throughout. ∎

**Lemma 11 (P5).** a,b ∈ B, γ = 0. κ from κSendAtoE1 (c2 = a0/s, c0 = −a2/s, x3 = −t/s,
s = a1) sends a ↦ s·e1; κ(b) = (x'0, s', x'2, 0) with X-part x' ≠ 0 (else b ∝ a) and
p0-coordinate 0 (from 0 = γ = s·(κb)3). l = lift(M), Mx' = (0,s'), gives
b ↦ s'(e1+e2), a ∝ e1. ∎

**Lemma 12 (P6).** a,b ∈ B, γ ≠ 0. Same κ: a ↦ s·e1, κ(b) = (x'0, s', x'2, γ') with
γ' = γ/s ≠ 0. If b ∈ ⟨a,p0⟩ (collinear iff (b0,b2) = (b1/a1)(a0,a2)) then x' = 0 and
κ(b) = s'(e1 + t·p0), t = γ' / s' = γ/(a1b1); g = κ alone. Otherwise l = lift(M),
Mx' = (0,s') gives b ↦ s'(e1+e2+tp0), t = γ/(a1b1). Swapping the pair sends γ ↦ −γ,
i.e. t ↦ −t, so the unordered-pair key is the {t,−t} class. ∎

**Theorem 2 (key transitivity, all q).** G0 acts transitively on each of the
q+4 (q odd) resp. 2q+3 (q even) keys of the K1507 pair classification, with key sizes
P1: q³(q+1), P2: q³(q+1)/2, P3: q(q²−1)/2, P4: q³(q²−1), P5: q³(q²−1)/2,
P6-coll: q³ (odd) / q³/2 (even), P6-nc: q³(q²−1) (odd) / q³(q²−1)/2 (even),
sizes summing to C(q³+q²+q, 2) (full census, q ≤ 13) and orbit counts confirmed by
construction for every pair (q ≤ 9) resp. 300 sampled pairs per key, both orders
(q ∈ {11,13,16,17,19}). The constructions above are words in κ and liftL only, hence
elements of G0 by Theorem 1. ∎

## 4. Disclosure of machine-check scope

- Field axioms (associativity, distributivity, neg, inverse) verified exhaustively for all
  triples, every q tested; extension fields GF(4), GF(8), GF(9), GF(16) via packed-digit
  arithmetic with irreducible polys x²+x+1, x³+x+1, x²+1, x⁴+x+1. (Two arithmetic bugs were
  found and fixed during development: polynomial reduction must NEGATE modPoly coefficients
  (invisible in char 2, wrong for GF(9)); additive inverse must be digit-wise.)
- N is BFS-enumerated only for q ≤ 5 (with the complete transvection generator set, all q³
  generators); for q ≥ 7 the equality N = P0 rests on the word proofs (Lemma 4/5) plus the
  classical |P0|, as in Theorem 1. The pre-w49 BFS with only 4 generators was insufficient
  for non-prime q (§0).
- |P0| = q⁴(q²−1) and Sp-transitivity on nonzero vectors are cited as classical, not
  machine-proved here.
- Census (classification into keys + key sizes vs closed forms): exhaustive for q ≤ 13;
  key-discovery sampling only for q ∈ {16,17,19}.
- Constructions: exhaustive over all unordered projective pairs (both orders on retry) for
  q ≤ 9; 300 sampled pairs per key, both orders, for q ∈ {11,13,16,17,19}.
- repo check.py / build.py were not run in this sandbox (repo not cloned here); w49.js is
  self-contained Node.js with no dependencies.
- Standard 11×11 empty board, 19 roots, two-stone roots {60,27}, third move {100,108}:
  all closure classes remain UNKNOWN; this kit does not consume verdicts and does not
  measure k-chains. WIN-line adjudication remains with the chain owner.
