# Class-pencil structure of the odd-q norm model — derivations (0500z session)

Session: 2026-12-24 0500z fastlane. All derivations below are universal
(pure algebra over GF(q), q any odd prime); the numerical verification
(verify_struct.py, S0–S7, q ∈ {5,7,11,13,17,19,23,29,31,37}) is an
independent cross-check and is NOT part of the proofs.

## 0. Setup and notation

Norm model (same as the 2215z/2350z/0300z kits): E = GF(q⁴), K = GF(q²),
g2 = generator of K* (order q²−1), σ = frob1 = x ↦ x^q, frob2 = x ↦ x^{q²},
τ ∈ K− with the model's normalization, τ_K = g2^{(q+1)/2}, m = ττ_K,
m2 = τ²τ_K². Points live in PG(W(3,q)); the census is over K-classes.

Line j = 〈u₀, v₂〉 (rep line, normalized so that the antisymmetric
parameter m(l) equals ττ_K), u₀ ≠ 0, v₂ ∉ 〈u₀〉. Parametrize the q+1
points of the line by r ∈ P¹(GF(q)):

    x(r) = r·u₀ + v₂   (r ∈ GF(q);  r = ∞ means x ∝ u₀).

Norms along the line:

    Q(r) = N_{E/K}(x(r)) = Nu·r² + n·r + Nv,
    Nu = N(u₀),  Nv = N(v₂),  n = u₀·v₂^σ² + u₀^σ²·v₂ ∈ K.

Deck coefficients (split convention of cprime_chars.py; K3077/K3111):

    A = −det(Nu, Nv),  B = det(Nv, n),  C = det(Nu, n),

where for x = a_x + b_x·g2 ∈ K and y = a_y + b_y·g2:

    det(x, y) = a_x·b_y − b_x·a_y ∈ GF(q)      (GF(q)-bilinear, alternating).

Classes: c ∈ Z_{q+1}, representative g_c = g2^c. A point x has class c
iff N(x) = g2^c·λ with λ ∈ GF(q)*. Label/halfbit framework: K3136 (HB).

Two classical identities in K (2-dim over GF(q)), used repeatedly:

  (I3)  x·det(y,z) − y·det(x,z) + z·det(x,y) = 0        (3-vector dependence)
  (I4)  det(x,y)det(z,w) − det(x,z)det(y,w) + det(x,w)det(y,z) = 0   (Plücker)

## 1. (P1) The class-c intersection equation — a GF(q) pencil

x(r) has class c iff Q(r)/g_c ∈ GF(q)*, i.e. iff (Q(r)/g_c)^σ = Q(r)/g_c,
i.e. Q(r)^σ·g_c − Q(r)·g_c^σ = 0. For x ∈ K one has the coordinate identity

    x^σ·g − x·g^σ = (g2 − g2^σ)·det(x, g)          (expand in the basis {1, g2}).

Since r ∈ GF(q) is σ-fixed, Q(r)^σ = Nu^σ·r² + n^σ·r + Nv^σ, and

    Q(r)^σ·g_c − Q(r)·g_c^σ = D·( det(Nu,g_c)·r² + det(n,g_c)·r + det(Nv,g_c) ),
    D = g2 − g2^σ ≠ 0.

So, writing

    α_c = det(Nu, g_c),  β_c = det(n, g_c),  γ_c = det(Nv, g_c),

the finite class-c points of line j are exactly the GF(q)-roots of

    (P1)    α_c·r² + β_c·r + γ_c = 0.

The r = ∞ point x ∝ u₀ has class class(Nu) (its norm is Nu). α_c, β_c, γ_c
∈ GF(q); each is LINEAR in the PG(1,q)-coordinates [a_c : b_c] of g_c
(g_c = a_c + b_c·g2): det(x, a+b·g2) = a·det(x,1) + b·det(x,g2). The map
c ↦ [a_c : b_c] is a bijection Z_{q+1} → PG(1,q) (g2^i/g2^j ∈ GF(q)* iff
(q+1) | i−j). Hence {Q_c := the class-c quadratic} is a PENCIL of
GF(q)-quadratics: Q_c = a_c·P₁ + b_c·P₂ with P₁, P₂ fixed (line-dependent
only). This is the class pencil.

## 2. (P2) The degenerate class is class(Nu)

α_c = 0 ⟺ g_c ∝ Nu ⟺ c = class(Nu). At c₀ = class(Nu) the equation is
linear (β_{c₀} ≠ 0: α = β = 0 would mean the class has no finite point
and no ∞ point, but the ∞ point IS in class c₀ — contradiction). So
class(Nu) is always a secant or tangent class: the ∞ point plus at most
one finite root of βr + γ = 0. This explains the degenerate cases
counted in the verification (exactly one per row: ndeg = #rows).

## 3. (P3) Vieta closed forms for the two y-values

Let c be a secant class with α := α_c ≠ 0, roots r₁ ≠ r₂ of (P1),
e_c² = Δ_c := β² − 4αγ (a square in GF(q)* for secant c), and

    y_k = Q(r_k)/g_c = N(x(r_k))/g_c ∈ GF(q)*      (k = 1, 2).

Define the K-element

    W := C·n + 2A·Nu ∈ K,    so that  det(W, g_c) = C·β_c + 2A·α_c.

Derivation (universal). From (I3) with (x,y,z) = (Nu, n, g_c):

    n·α − Nu·β = g_c·C  … (i)
From (I3) with (Nv, Nu, g_c):
    Nv·α − Nu·γ = −g_c·A  … (ii)

Expand Q(r₁) at r₁ = (−β + e)/(2α):

    Q(r₁) = [2Nuβ² − 4Nuαγ − 2αβn + 4α²Nv]/(4α²)  +  e·(αn − Nuβ)/(2α²).

First bracket: Nuβ² − αβn + α²Nv + α(αNv − 2Nuγ) = (β(Nuβ − αn) + α²Nv)
+ α(−g_c·A − Nuγ) = −g_c·Cβ + α²Nv − g_c·Aα − α(Nvα + g_c·A)
= −g_c·(Cβ + 2Aα)   (using (i), (ii) twice).
Second: e·g_c·C/(2α²) by (i). Hence

    (P3)   y₁ = [C·e_c − det(W, g_c)] / (2α²),   y₂ = [−C·e_c − det(W, g_c)] / (2α²),

both in GF(q) (as they must be, being N(x)/g_c for class-c points).
Sum and product:

    y₁ + y₂ = −det(W, g_c)/α² = −(C·β_c + 2A·α_c)/α_c²,
    y₁·y₂ = (det(W,g_c)² − C²Δ_c)/(4α⁴).

For the product we use the binary-form identity (proof in §3b):

    (F)   det(W, ·)² − C²·Δ(·) = 4(A² + BC)·det(Nu, ·)²

where Δ(·) = det(n,·)² − 4·det(Nu,·)·det(Nv,·) is the discriminant form of
the pencil (a binary quadratic form on the PG(1) variable). Evaluating (F)
at g_c and dividing by 4α⁴:

    y₁·y₂ = (A² + BC)/α_c².

In particular χ(y₁) = χ(y₂) ⟺ χ(A² + BC) = +1 — the "same label" fact for
secant pairs is equivalent to the asym condition χ(A²+BC) = +1
(K3077 Thm SZ + K3111), giving a new proof of that halfbit coincidence.

### 3b. Proof of the form identity (F)

Coordinates: Nu = a₁+a₂g2, n = n₁+n₂g2, Nv = v₁+v₂g2, variable g = x+y·g2.
Then det(Nu,g) = a₁y−a₂x, det(n,g) = n₁y−n₂x, det(Nv,g) = v₁y−v₂x,
W = (Cn₁+2Aa₁) + (Cn₂+2Aa₂)g2 =: P + Q·g2, det(W,g) = Py − Qx, and
Δ(g) = (n₁y−n₂x)² − 4(a₁y−a₂x)(v₁y−v₂x). The two coefficient identities
needed are

  (†)  A·n₁ + C·v₁ = B·a₁    and    A·n₂ + C·v₂ = B·a₂,

both verified by direct substitution of
A = a₂v₁−a₁v₂, B = n₂v₁−n₁v₂, C = a₁n₂−a₂n₁ (e.g.
A·n₁ + C·v₁ = a₂v₁n₁ − a₁v₂n₁ + a₁n₂v₁ − a₂n₁v₁ = a₁(n₂v₁ − n₁v₂) = B·a₁).

Now expand D(g) := det(W,g)² − C²·Δ(g) − 4(A²+BC)·det(Nu,g)²:

  y² coeff: (Cn₁+2Aa₁)² − C²n₁² + 4C²a₁v₁ − 4(A²+BC)a₁²
          = 4a₁(A²a₁ + ACn₁ + C²v₁ − BCa₁) = 4a₁·C·(An₁ + Cv₁ − Ba₁) = 0  by (†).

  x² coeff: (Cn₂+2Aa₂)² − C²n₂² + 4C²a₂v₂ − 4(A²+BC)a₂²
          = 4a₂·C·(An₂ + Cv₂ − Ba₂) = 0  by (†).

  xy coeff: −2PQ + 2C²n₁n₂ − 4C²(a₁v₂+a₂v₁) + 8(A²+BC)a₁a₂
   (Δ's xy coefficient is −2n₁n₂ + 4(a₁v₂+a₂v₁), and
    −4(A²+BC)det(Nu,g)² contributes +8(A²+BC)a₁a₂).
   With PQ = C²n₁n₂ + 2AC(a₁n₂+a₂n₁) + 4A²a₁a₂:
      = −4AC(a₁n₂+a₂n₁) − 8A²a₁a₂ − 4C²(a₁v₂+a₂v₁) + 8(A²+BC)a₁a₂
      = −4C·[a₁(An₂+Cv₂) + a₂(An₁+Cv₁)] − 8A²a₁a₂ + 8A²a₁a₂ + 8BCa₁a₂
      = −4C·[a₁·Ba₂ + a₂·Ba₁] + 8BCa₁a₂ = 0.

All three coefficients vanish identically (polynomial identities in
(a, n, v)), so (F) holds for every line, including C = 0. ∎

## 4. (P4) Discriminant factorization through the tangent classes

Δ(·) is a binary quadratic form on the PG(1) variable. For a class c:

    Δ_c = 0  ⟺  (P1) has a double root or is (0,0,γ)  ⟺  class c meets
    the line in exactly one point  ⟺  c is a tangent class of j.

(α = β = 0 forces γ ≠ 0 and gives no finite point; but α = 0 means
c = class(Nu), which contains the ∞ point, so this case is impossible.
The ∞-only tangent case at c = class(Nu) has α = β = 0, γ ≠ 0, Δ = 0 ✓.)
Every asymmetric line has exactly two tangent classes i₁ ≠ i₂ (K3052
Thm B, K3071; the class involution i ↦ d−i is fixed-point-free since the
q+1 classes split into h pairs), and at least one secant class
(h−1 = (q−1)/2 ≥ 1), so Δ(·) ≢ 0. The product form
L(·) := det(g_{i₁}, ·)·det(g_{i₂}, ·) also vanishes exactly on {i₁, i₂}
(det(g_i, g_c) = 0 ⟺ i = c). The space of binary quadratic forms
vanishing at two distinct points of PG(1) is 1-dimensional (3-dim space,
2 independent conditions), so

    (P4)   Δ_c = κ_j · det(g_{i₁}, g_c) · det(g_{i₂}, g_c)   for ALL c,
    κ_j ∈ GF(q)*.

Consequences: the selection bit [class c is secant for line j]
= [χ(Δ_c) = +1] = [χ(κ_j)·χ(det(g_{i₁},g_c))·χ(det(g_{i₂},g_c)) = +1].

## 5. (P5) Tangent classes from the deck

Since line j is asymmetric, χ(A²+BC) = +1 (K3077 Thm SZ: twin ⟺
χ(A²+BC) = −1; K3111), so s := √(A²+BC) exists in GF(q)*. By (F),

    det(W − 2s·Nu, ·)·det(W + 2s·Nu, ·) = C²·κ_j·det(g_{i₁},·)·det(g_{i₂},·).

Case C ≠ 0: W ± 2s·Nu ≠ 0 (W ± 2sNu = 0 would give n ∝ Nu, i.e. C = 0).
The left side is a product of two nonzero linear forms with kernels
class(W ∓ 2sNu); the right side is a non-square-free product of two
non-proportional linear forms (i₁ ≠ i₂). Comparing zero sets:

    (P5a)  { class(W − 2s·Nu), class(W + 2s·Nu) } = { i₁, i₂ }.

(The two classes on the left are distinct: if they coincided the form
would be a perfect square, but det(g_{i₁},·)det(g_{i₂},·) with i₁ ≠ i₂
is not.)

Case C = 0: then n = λ·Nu for some λ ∈ GF(q)* (det(Nu,n) = 0, n ≠ 0
since B = det(Nv,n) and A²+BC = A² ≠ 0 with the deck nondegenerate;
if n = 0 then λ = 0 and read λ²Nu − 4Nv = −4Nv). The pencil degenerates:
β = λα, so Δ(·) = det(Nu,·)·det(λ²Nu − 4Nv, ·), and

    (P5b)  { class(Nu), class(λ²·Nu − 4·Nv) } = { i₁, i₂ }.

In particular class(Nu) is a tangent class whenever C = 0 (consistent
with §2: the ∞ point is then a tangent point).

## 6. (P6) Tangent halfbits as the degeneration of the secant formula

At a tangent class i, Δ_i = 0, e_i = 0, and the unique class-i point is
the double root r_t = −β_i/(2α_i) (or the ∞ point when α_i = 0, the
(P5b) situation). For α_i ≠ 0, (P3) degenerates continuously:

    y(i) = −det(W, g_i)/(2α_i²) = −(C·β_i + 2A·α_i)/(2α_i²)  ∈ GF(q)*,

and y(i) = N(x_t)/g_i is exactly the halfbit argument of the tangent
point (K3136 HB). Hence

    (P6)  halfbit of the tangent point in class i = χ(y(i)),
          u_P = χ(y(i₁)·y(i₂)).

This is a second, independent route to u_P (the first is K3136 Lemma VI
via the fixed-point quadratic Cr² − 2Ar − B); the two agree by
construction and in the verification (S7).

## 7. (P0) The t-value set T — independent re-proof (known result)

For a pair P with torus element z_P (N_{K/GF(q)}(z_P) = c = N(m²),
non-square), t_P = −Tr(z_P)/2. z_P ∉ GF(q) (its GF(q)-norm c is a
non-square), so its minimal polynomial z² − Tr(z_P)z + N(z_P) over GF(q)
is irreducible, so its discriminant Tr(z_P)² − 4N(z_P) = 4(t_P² − c) is
a non-square:

    { t_P } = { t ∈ GF(q) : χ(t² − N(m²)) = −1 },  |T| = (q+1)/2 = h.

This is already a corollary of K3109 (via K3077 Thm SZ + K3111); the
z-irreducibility argument is a shorter independent proof. Recorded here
for completeness; no novelty claimed.

## 8. What this gives the U1 route (leads, not claims)

- The E-matrix entries are now explicit:
  δ_{P,j} = χ(y_j(c_P(j))) = χ(2)·χ(C_j·e_c − det(W_j, g_c)) with
  e_c = √(κ_j·det(g_{i₁},g_c)·det(g_{i₂},g_c)) by (P4).
  The square root e_c is the obstruction that makes a pure GF(q)
  character formula for δ impossible (consistent with the 2015z/2215z
  negative results), but the summands of G[Q][P] = Σ_j E[j][Q]E[j][P]
  are now completely explicit algebraic objects.
- Bridge to the t-framework: the trace-form quadratic
  Tr((Nu r² + n rs + Nv s²)/g_c) is proportional to (P1) (same roots),
  so Δ_c = μ_c²·disc_c with μ_c ∈ GF(q)*, and K3109's identity
  disc_c·N(g_c-related normalizer) = 2(t_j − t_P) gives
  χ(Δ_c) = χ(2(t_j − t_P))·(class-only factor). Together with (P4):
  χ(det(g_{i₁},g_c)·det(g_{i₂},g_c)) = χ(t_j − t_P)·(class-only factor).
  Exact normalization to be pinned down next session; this is the
  expected link to the K3071 φ_t framework.
- (P5a) gives the tangent pair {i₁, i₂} = τ_j from deck data alone
  (A, B, C, Nu, n) — no line geometry needed. Since t_{τ_j} = t_j
  (K3109), this yields a candidate closed form for the map
  deck → t-value; worth testing next.
- The 3-equal zero-sum blocks of ker B (K3163, q = 11,17,41) live in
  t-space; the pencil may geometrize them: the blocks should correspond
  to structures visible in the (P4) factorization. Open.

## 9. Verification (independent cross-check, NOT part of the proofs)

scripts/verify_struct.py checks S0–S7 per q, per asymmetric rep line:

  S0  {t_P} = {t : χ(t²−c) = −1}
  S1  class-c points = roots of (P1); direct root checks for all secant
      points (finite r) and both tangent points; degenerate linear case
      at c = class(Nu) (finite root + ∞ point)
  S2  y₁y₂ = (A²+BC)/α², y₁+y₂ = −(Cβ+2Aα)/α² (exact GF(q) equality
      against the actual point norms N(x)/g_c)
  S3  {y₁, y₂} = the two (P3) values (exact set equality)
  S4  Δ_c = κ_j·det(g_{i₁},g_c)·det(g_{i₂},g_c) for ALL classes c
      (κ_j from the first non-tangent class, then all classes)
  S5  (P5a) for C ≠ 0; (P5b) for C = 0
  S6  tangent halfbits = χ(y(i)) (against the model's nmat halfbits)
  S7  u_P = χ(y(i₁)y(i₂))

Results (outputs/verify_struct.json): ALL PASS for
q ∈ {5,7,11,13,17,19,23,29,31,37}; 1176 secant-class checks; 0 fails.
Degenerate cases: exactly one per row (ndeg = #asym rep lines), always
at c = class(Nu), as predicted by §2.

Runtime: q ≤ 13 in one batch (~4 min), q = 17..19 (~5 min), q = 23..37
individually (~2–5 min each; q = 37 near the 300 s tool limit).