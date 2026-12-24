# Deck→t closed form and the twin-line bridge — derivations (0630z session)

Session: 2026-12-24 0630z fastlane (continuation of the 0500z→0600z
pencil-trace line). All derivations below are universal (pure algebra
over GF(q), q any odd prime); the numerical verification
(verify_tdec_twin.py) is an independent cross-check and is NOT part of
the proofs.

This session closes two items left by the 0600z notes §6:
- lead (f): the deck→t_j closed form candidate (0500z §8, "(P5a) gives
  the tangent pair from deck data alone; since t_{τ_j} = t_j this
  yields a candidate closed form for the map deck → t-value; worth
  testing next") — proved here as a composition (Theorem TDEC).
  DISPOSITION: a parallel 0540z session published the SAME composition
  as K3174's corollary PN-deck during this session's run. The formulas
  coincide exactly (both cases), so the composition itself is NOT
  re-published; §2 below is kept as the independent derivation record
  (mutual confirmation). What this session files as the new item
  (K3175) is the DIRECT proof of the deck identity (§2b, valid for
  arbitrary triples with no line origin, unlike PN-deck), the
  CLASS-ELEM lemma (§1, removes the discrete log from PN-deck's
  zeta^class form), and the algebraic scope boundary (P2);
- lead (d): the twin-line extension of the K3173 bridge — proved
  verbatim (the K3173 proof is line-free once K3109 Lemma (D) is
  stated for all non-spread lines) and now verified numerically.
  A parallel 0630z execution published the same extension as an
  in-place K3173 scope update (see §3); not re-published.

## 0. Setup and notation

Same as the 0600z notes §0. Deck of a normalized line basis
(m(u0,v2) = τ·τ_K): (Nu, n, Nv) with n = u0^{q²}v2 + u0v2^{q²};
m² = n² − 4·Nu·Nv (K3111 Lemma DISC); split convention of the 0500z
kit: A = −det(Nu,Nv), B = det(Nv,n), C = det(Nu,n) ∈ GF(q);
s² = A² + BC; W = C·n + 2A·Nu ∈ K; t_j = Tr(nn^q − 4NuNv^q)/2 ∈ GF(q);
t_P(c) = Tr(m²ζ^c)/2 (K3099 closed form, pair-constant:
t_P(c) = t_P(d−c), d = class(m²)); h = (q+1)/2; classes g_c = g2^c;
ζ = g2^{q−1}.

## 1. Lemma (CLASS-ELEM): classes without a discrete log

**Lemma.** For every x ∈ K* with class c (x ∈ GF(q)*·g_c):
    ζ^{class(x)} = x^{q−1}.

*Proof.* x = λ·g_c with λ ∈ GF(q)*. Then x^{q−1} = λ^{q−1}·g_c^{q−1}
= 1·g2^{c(q−1)} = ζ^c. QED

So the character ζ^c of the tangent class of an explicitly constructed
K-element x is just x^{q−1}: no discrete log in K* is needed anywhere
in the closed form below.

## 2. Theorem (TDEC): the deck→t_j closed form

**Theorem (TDEC).** Let j be an asymmetric M-pair rep line with deck
(Nu, n, Nv), m² = n² − 4NuNv, A, B, C, s, W as in §0. Then:

(a) If C ≠ 0, the two K-elements W − 2s·Nu and W + 2s·Nu are nonzero,
    their classes are the tangent pair τ_j = {i₁, i₂} (K3171 (P5a)),
    and

      t_j = Tr(m²·(W − 2s·Nu)^{q−1})/2 = Tr(m²·(W + 2s·Nu)^{q−1})/2.

(b) If C = 0 (equivalently n = λ·Nu for some λ ∈ GF(q), equivalently
    class(n) = class(Nu) or n = 0; these are exactly the
    degenerate-tangent rows of K3173 (DEG)), then

      τ_j = { class(Nu), class(λ²·Nu − 4·Nv) }   (K3171 (P5b))

    and

      t_j = Tr(m²·Nu^{q−1})/2 = Tr(m²·(λ²·Nu − 4·Nv)^{q−1})/2.

In particular t_j is computable from the deck alone, with no line
geometry and no discrete logarithm: the only non-rational operation is
the GF(q) square root s = √(A² + BC).

*Proof.* (a) K3171 (P5a) (proved, 0500z kit §5): since j is asymmetric,
χ(A² + BC) = +1 (K3077 Thm SZ + K3111), so s ∈ GF(q)* exists; W ± 2sNu
≠ 0 and {class(W − 2sNu), class(W + 2sNu)} = τ_j. K3109 (proved):
t_P(τ_j) = t_j, i.e. t_P(i) = t_j for both i ∈ τ_j. K3099 (proved):
t_P(c) = Tr(m²ζ^c)/2. Lemma CLASS-ELEM: ζ^{class(W∓2sNu)} =
(W∓2sNu)^{q−1}. Chaining: t_j = Tr(m²·(W∓2sNu)^{q−1})/2. ∎

(b) K3171 (P5b): C = 0 means det(Nu, n) = 0, i.e. n = λ·Nu with
λ ∈ GF(q) (λ = 0 allowed, reading λ²Nu − 4Nv = −4Nv; λ²Nu − 4Nv ≠ 0
because Δ(·) ≢ 0 — otherwise every class would be tangent). Then
τ_j = {class(Nu), class(λ²Nu − 4Nv)}. The same chain (K3109 + K3099 +
CLASS-ELEM) gives t_j = Tr(m²·Nu^{q−1})/2 = Tr(m²·(λ²Nu−4Nv)^{q−1})/2. ∎

The equivalence "C = 0 ⟺ degenerate-tangent row": C = 0 ⟺ n ∈ GF(q)·Nu
⟺ det(n, g_{c₀}) = 0 at c₀ = class(Nu), which by K3173 (DEG) is
equivalent to c₀ being a tangent class (tangent at the ∞ point ⟨u0⟩).
So case (b) is precisely the 17 degenerate-tangent rows of the 0600z
run (per q ≤ 37: 1,1,1,3,2,1,2,2,2,2), and there t_j = t_P(class(Nu))
is itself a K3173 (DEG) statement — TDEC (b) adds the second tangent
class element λ²Nu − 4Nv as an alternative anchor.

**Corollary (deck identity).** For C ≠ 0 the theorem equates two
deck expressions for t_j:

    Tr(nn^q − 4NuNv^q) = Tr((n² − 4NuNv)·(W − 2sNu)^{q−1})   in GF(q),

an identity between the classical deck t-value and a
"pair-side" formula. A direct algebraic proof of this identity is
given in §2b below (DECK-FACTOR): it is a universal polynomial
identity, valid for EVERY deck triple (Nu, n, Nv) ∈ GF(q²)³ with no
line origin, so the composition chain of §2 is no longer needed for
the identity itself (it remains needed for the tangent-pair
interpretation of the classes of W ∓ 2sNu).

**Remark (what TDEC does and does not give the U1 route).** The
E-matrix summands δ_{P,j} = χ(y_j(c_P(j))) involve the secant y-values
(P3), whose square root e_c = √Δ_c remains the obstruction; TDEC pins
the LINE invariant t_j in deck terms but does not remove the √ in the
CLASS direction. It does, however, make the tangent pair τ_j — and hence
the whole per-line diagonal structure of E — deck-computable without
geometry or logs, which is what the (P5a)-based extraction route uses.

## 2b. Direct proof of the deck identity (DECK-FACTOR)

The 0600z lead "direct proof of the deck identity" closes here, and
the identity turns out to be stronger than claimed: it holds for
EVERY deck triple, with no line origin. This is the main published
content of the new item K3175 (the §2 composition coincides with
K3174 PN-deck and is filed as mutual confirmation only).

Work in the chart GF(q²) = GF(q)[ω]/(ω² − d) (d a fixed nonresidue;
split coordinates x = x₁ + x₂ω, conj(x) = x₁ − x₂ω,
det(x,y) = x₁y₂ − x₂y₁, N(x) = x·conj(x), Re(x) = (x+conj x)/2). The
identity is chart-independent: a basis change scales (A,B,C,s,W)
together and x ↦ x^{q−1} kills GF(q)* factors. Let

    P  := Re(n·conj n) − 4·Re(Nu·conj Nv)   (= t_j, the deck t-value),
    m² := n² − 4·Nu·Nv,
    E(x) := P·N(x) − Re(m²·conj(x)²)   (a binary quadratic form in x).

Since Tr(nn^q − 4NuNv^q) = 2P and Tr(m²x^{q−1}) = 2·Re(m²conj(x)²)/N(x)
for x ≠ 0, the deck identity at x is exactly E(x) = 0.

**Theorem (DECK-FACTOR).** As an identity of integer polynomials in
the chart coordinates (Nu = (a,b), n = (g,k), Nv = (m,n₂), d, s):

    E(W − 2s·Nu) = −8·d·C²·(s² − A² − BC),
    E(Nu)        = −2·d·C².

*Proof.* Exact multivariate polynomial arithmetic
(scripts/prove_deck_identity.py, checks (I)–(VIb): the difference of
the two sides of each identity expands to the zero polynomial over
ℤ[a,b,g,k,m,n₂,d,s], hence over every commutative ring). The
structural derivation: E(X − 2sNu) = E(X) − 4s·E₁ + 4s²·E(Nu) with
E₁ ≡ 0 (check (I)); E(X) = −4(A²+BC)·E(Nu) (check (II), with
X = W); and E(Nu) = −2dC² (check (VIa)). Combining gives the master
factorization (VIb). ∎

**Corollaries.**

1. (deck identity, direct) If s² = A² + BC with s ∈ GF(q) and
   W − 2sNu ≠ 0, then E(W−2sNu) = 0, i.e.
   Tr(nn^q − 4NuNv^q) = Tr(m²(W−2sNu)^{q−1}) — for EVERY deck triple
   (Nu,n,Nv) ∈ GF(q²)³ over any field of characteristic ≠ 2. No line
   geometry, no classes, no discrete logs, no K3109/K3099/K3171.
2. (sign independence) E(W−2sNu) depends on s only through s², so
   both anchors W ∓ 2sNu give the same t-value (previously check (I)
   of the verifier; now a corollary of the factorization).
3. (C = 0 case) The C² factor gives E(W−2sNu) = 0 for ALL s when
   C = 0; in particular E(Nu) = 0 and E(λ²Nu−4Nv) = 0 (checks (III),
   (IV)), recovering TDEC(b)'s two anchors directly. For C = 0 there
   is also a 3-line human proof: n = λNu gives m² = Nu·(λ²Nu−4Nv), so
   Tr(m²Nu^{q−1}) = Tr((λ²Nu−4Nv)·conj Nu) = λ²·2N(Nu) − 4·2Re(Nv·conj Nu)
   = 2P.
4. (scope boundary) The identity genuinely requires s ∈ GF(q): for
   s ∈ GF(q²)\GF(q) with s² = A²+BC it FAILS (probe
   probe_deck_identity2.py, P2: q ∈ {5,7,11,13}, ~400 random
   counterexamples each). So twin-type decks (χ(A²+BC) = −1) are out
   of scope for this closed form — exactly the asym-only scope of
   TDEC, now seen from the algebraic side.

**Independent cross-checks (not part of the proof).**
probe_deck_identity.py / probe_deck_identity2.py: the identity holds
on random deck triples at q ∈ {5,7,11,13,17} (P1: 0 fails), fails for
GF(q²)-valued s (P2), and both C = 0 anchors hold on random n = λNu
decks (P3/P3b). The master factorization with s unrelated to A²+BC
was confirmed numerically at q = 11 (3000/3000, both sides nonzero
in general).

**Significance.** The deck identity is now unconditional algebra,
independent of the whole pencil–trace chain; the closed form (K3174
PN-deck) keeps from that chain only the geometric statement that the
classes of W ∓ 2sNu are the tangent pair ((P5a)). The factorization
also explains WHY the square root s is the only non-rational
operation, and gives a potential handle for the secant side: E is a
binary quadratic form whose full factorization structure is now
explicit.



## 3. Theorem (TWIN-BRIDGE): the bridge for twin lines

**Theorem (TWIN-BRIDGE).** K3173's LIN, XLAM, BRIDGE and CHI hold for
every non-spread line orbit l of the norm model (twin lines included),
where t(l) = Tr(nn^q − 4NuNv^q)/2 is the deck t-value of the normalized
basis (m(u,v2) = ττ_K, achievable for any line by scaling v2), t_P is
the (model-global) pair t-value t_P(c) = Tr(m²ζ^c)/2, and
Δ_c = det(n,g_c)² − 4det(Nu,g_c)det(Nv,g_c) is the K3171 pencil
discinant (the K3171 (P1) class-c intersection equation is derived for
an arbitrary line, so Δ_c is defined for twins too).

*Proof.* LIN is a statement about K alone (no line enters; K3173 §1).
XLAM: applying LIN to a = N(x) = Nu r² + n rs + Nv s² gives
T_{c+h} = λ_c·P_c for any line, hence disc(T_{c+h}) = 4Δ_c/det(g_{c+h},g_c)².
K3109 Lemma (D) — disc(T_{c+h})·N(g_{c+h}) = 2(t(l) − t_P(c)) — is proved
for all non-spread lines with the normalized basis (2350z kit §3: a
5-line pure expansion using Tr(x)² = Tr(x²) + 2N(x),
Tr(y)Tr(z) = Tr(yz) + Tr(yz^q), c_i^{q−1} = −ζ^i and K3111 Lemma DISC
with the line's m² = τ²τ_K² forced by the normalization; nothing in the
expansion uses asymmetry). BRIDGE = XLAM + Lemma (D); CHI adds
χ_q(N(x)) = χ_K(x). QED

**Corollary (pencil dichotomy).** The binary quadratic form Δ(·) on
PG(1,q) (classes ↔ PG(1,q) by c ↦ [a_c : b_c], K3171 §1) is nonsingular
for every non-spread line, and:

- asym line: Δ(·) hyperbolic — exactly 2 zeros, the tangent pair τ_j
  (K3171 (P4));
- twin line: Δ(·) anisotropic — no zeros; every class is secant
  (profile 2) or empty (profile 0), t(l) − t_P(c) ≠ 0 for all c, and
  t(l) ∉ {t_P(c)} (K3109 T3 re-checked at equality level here).

So the twin/asym dichotomy (K3111 line-level: χ(A²+BC) = ∓1) is
reflected in the pencil as hyperbolic/anisotropic — the GF(q)-level
shadow of "twins have no tangent class".

**Note on novelty.** The 2350z kit already verified Lemma (D) and the
no-tangency structure over ALL non-spread line orbits (q ≤ 31), and
K3173's proofs are line-free as shown above; the new content of this
kit is (i) the observation that the K3173 scope note ("twin extension
should follow but is untested") closes by pure composition, (ii) the
equality-level BRIDGE/XLAM/DISC/CHI coverage for twin lines
(q ∈ {5,...,41}), and (iii) the pencil-dichotomy formulation.

**Disposition (parallel session).** While this session was running, a
parallel 0630z execution independently derived and published the same
extension as an in-place K3173 scope update (commit 6fe8d61b, kit
research/experiments/oddq-pencil-trace-bridge-all-0630z-20261224/:
BRIDGE-ALL + pencil-side tangency + twin corollaries T1–T4, verified
q ≤ 37 over all 2q non-spread orbits). Their T2 is our DEGT and their
tangency/T1 is our pencil dichotomy, so NO separate K item is filed
here for §3 (duplicate avoidance). What this kit adds on the twin
side is only the q = 41 coverage (40 twin orbits, TWINSEC/DEGT at
equality level, ALL PASS) extending their q ≤ 37 verification, and
the independent derivation route recorded above as cross-confirmation.

## 4. Verification (independent cross-check, NOT part of the proofs)

scripts/verify_tdec_twin.py checks, per q ∈ {5,7,11,13,17,19,23,29,31,
37,41}:

  DISC2   m²_deck = n² − 4NuNv equals the model m² = τ²τ_K² (K3111
          Lemma DISC re-check), per asym rep line
  SZ      χ(A² + BC) = +1 for asym rep lines, −1 for twin line orbits
  P5      (a) C ≠ 0: {class(W−2sNu), class(W+2sNu)} = τ_j (from nmat),
          both nonzero; C = 0 ⟺ det(n, g_{class(Nu)}) = 0;
          (b) C = 0: class(Nu) ∈ τ_j and class(λ²Nu−4Nv) ∈ τ_j,
          λ²Nu−4Nv ≠ 0, the two classes distinct
  TDEC    t_j = Tr(m²_deck·(W∓2sNu)^{q−1})/2 (C ≠ 0), respectively
          t_j = Tr(m²_deck·Nu^{q−1})/2 = Tr(m²_deck·(λ²Nu−4Nv)^{q−1})/2
          (C = 0), against the deck t-value Tr(nn^q−4NuNv^q)/2
  BRIDGET/XLAMT/DISCT/CHIT   the four bridge identities for every twin
          line orbit and every class c (equality level)
  TWINSEC Δ_c ≠ 0 for all c; profile ∈ {0,2}; t(l) ∉ {t_P(c)}
  DEGT    at c₀ = class(Nu): α_{c₀} = 0 and β_{c₀} ≠ 0 (the degenerate
          class is never tangent for twins)

Results (outputs/verify_tdec_twin.json): ALL PASS for all q; 0 fails;
the degenerate-tangent counts per q reproduce the 0600z run
(1,1,1,3,2,1,2,2,2,2 for q = 5..37).

## 5. Low-memory field (q = 47 E_q extraction enabler)

The 0400z kit's q = 47/53 E_q extraction was OOM-killed (memcg
~1.09 GB; the four list-based GF(q⁴) tables alone cost ~660 MB at
q = 47). scripts/gf4_lite.py provides GF4Lite, a subclass whose four
tables are array('i') (4 bytes/entry) with frobenius tables computed
by log-index arithmetic (a^q = alog[(log a)·q mod (n−1)], identical
values). scripts/check_gf4lite.py verifies: C1 element-wise table
equality with the original GF4, C2 arithmetic equality (mul/inv/_pow
vs _pow_slow), C3 full-pipeline equality of cprime_data.extract(q)
(JSON-identical apart from the timing field), at q ∈ {5,7,11,13}.
scripts/extract_lowmem.py then runs the UNCHANGED 0400z pipeline
(cprime_data.extract + cprime_core.analyze) with the lite field and an
RSS monitor, targeting q = 47 (h = 24, 3 | h) and q = 53 (h = 27, 3 | h).

**q = 47 RESULT (extract done in 414 s, peak RSS 536 MB — vs the
0400z OOM at ~1.03 GB; outputs/cprime_core_q47.json):**

- det E_47 = 22810311262208 = 2²³ · 2719201 ≠ 0 → **U1 finite
  certificate extended to q = 47** (det E_q ≠ 0 for all q ≤ 47).
- **det C_47 = 2719201 = 1649² = 17²·97²** — the odd part is a
  perfect square again (like 97², 571², 1059²; note 97 reappears
  from det C_29 = 97²). corank mod 17 and mod 97 both 2, consistent
  with the SNF pattern γ = δ = 1649 ([1²¹, 1649, 1649]).
- **dim ker B = 0, v2(det C) = 0**: the equality dim ker B = v2(det C)
  (K3162 CR3) extends to q = 47, and the Lemma SNF equality
  v2(det E) = (h−1) + dim ker B holds (23 = 23 + 0).
- **q = 47 is NOT a shadow exception** despite 3 | h (h = 24): the
  4th example that 3 | h is insufficient for ker B ≠ 0 (after
  q = 23, 29). The K3163 necessity reading (exception ⟹ 3 | h) is
  unaffected; shadow exceptions remain {11, 17, 41} for q ≤ 47.
- q = 53 (h = 27, 3 | h, q ≡ 1 mod 4) launched at session end:
  det F_53 (U2 extension) + 5th 3|h data point.

**q = 53 RESULT (extract 734 s, peak RSS 817 MB;
outputs/cprime_core_q53.json, cprime_data_q53.json, detF_q53.json):**

- det E_53 = −228378766106165248 = −2²⁶·3403108807 ≠ 0 → **U1 finite
  certificate extended to q = 53**.
- **det C_53 = 3403108807 = 7·17²·1297² = 7·22049²** — the odd part
  is NOT a perfect square (single factor 7; same shape as
  q = 29's 2²·5·127² and q = 41's 2²·5·127²). 17 reappears (also in
  det C_47 = 17²·97²). corank mod 7 = 1, mod 17 = 2, mod 1297 = 2 →
  SNF consistent with [1²⁵, 22049, 7·22049] (γ ≠ δ, non-pair like
  q = 29, 41).
- **dim ker B = 0, v2(det C) = 0**: CR3 equality extends to q = 53;
  Lemma SNF equality v2(det E) = (h−1) + dim ker B holds
  (26 = 26 + 0).
- **q = 53 is NOT a shadow exception despite 3 | h (h = 27)** — the
  5th insufficiency example (23, 29, 47, 53). Shadow exceptions
  remain {11, 17, 41} for q ≤ 53.
- **det F_53 = 5866165579982498 ≠ 0** (computed offline from the
  saved extract data via cprime_full.build_F + exact Fraction det,
  scripts/detF_from_data.py) → **U2 finite certificate extended to
  q = 53** (previous largest: q = 41).

## 6. Next leads (not claims)

- ~~Direct algebraic proof of the deck identity~~ — CLOSED this
  session (§2b, DECK-FACTOR master factorization). Follow-up: the
  secant side of the U1 route still has the √Δ_c obstruction, but E's
  explicit factorization structure (§2b) is a new handle: does the
  secant y-value admit a similar deck-only factorization identity?
- ~~q = 53 extraction~~ — DONE this session (§5: U1/U2 certificates to
  q = 53, dim ker B = 0, 5th 3|h insufficiency example). Next 3|h
  tests: q = 59 (h = 30), q = 71 (h = 36); GF4Lite makes them
  runnable (q = 53 peak RSS 817 MB, so q = 59/61 need care or a
  further-compressed table build).
- ker B zero-sum 3-partitions (K3163) in t-space: with PN-deck + CLASS-ELEM the tangent
  anchor of each row is deck-computable; the canonical 3-partitions
  (q = 11, 17, 41) might be visible in the (t_j, τ_j) data. Open.
