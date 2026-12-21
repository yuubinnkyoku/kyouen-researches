# K1472 — Structure of the sporadic conic 6-subsets at q = 32: the C_{q−1} orbit lemma, the Vieta characterization, and the affine 3-flat theorem

Conventions as in K1452/K1453/K1454/K1464/K1468/K1469: PG(2,q), q = 2^h,
char 2, `P(t) = (t^d, t, 1)`, `INF = (1,0,0)`, `N = (0,1,0)`,
M_d = {P(t)} ∪ {INF, N}. A conic is given by its coefficient key
(a, e, g0, b, c, f) in
F = aX² + eY² + g0Z² + bXY + cXZ + fYZ,
normalized so the first nonzero coefficient is 1.
For a conic C the affine intersection is governed by
g_C(t) := F(t^d, t, 1) = a·t^{2d} + b·t^{d+1} + c·t^d + e·t² + f·t + g0,
and INF ∈ C ⟺ a = 0, N ∈ C ⟺ e = 0.

K1469 left open (its §5) the structure of the sporadic conic 6-subsets
of M_4, M_8, M_6 at q = 32. This kit closes the k = 8 family of M_4
completely and gives the orbit theory of all three.

## 0. What is new

1. **Lemma SY (multiplicative symmetry, proved)**: for every d and
   every λ ∈ GF(q)*, the collineation σ_λ(x,y,z) = (λ^d x, λ y, z)
   maps P(t) ↦ P(λt) and fixes INF and N, hence preserves M_d
   setwise and permutes the conics of any census bin of M_d.
   Also the Frobenius map (x,y,z) ↦ (x²,y²,z²) sends
   P(t) ↦ P(t²) and fixes INF, N, so it fixes M_d setwise for every d.
2. **Corollary DIV31 (orbit structure at q = 32, proved)**: with
   q − 1 = 31 prime, a σ_λ-invariant conic would meet M_d in a
   λ-invariant set, i.e. in a union of whole orbits; the orbits of
   ⟨σ_λ⟩ on M_d are {INF}, {N}, {P(0)} and the single 31-point orbit
   {P(t) : t ≠ 0}, so |C ∩ M_d| ∈ {0,1,2,3, 31,…,34} for invariant C.
   No bin with 4 ≤ k ≤ 30 contains one, so every recorded sporadic
   conic has orbit size exactly 31. Machine: all orbit sizes are 31
   and the orbit counts are 704/32/20 (k = 6/7/8) for d = 4 and
   d = 8, and 528/33/30 for d = 6. Under the combined group
   ⟨σ_λ, Frobenius⟩ the k = 8 family collapses to 4 orbits (d = 4/8)
   and 6 orbits (d = 6); the 20 λ-orbit representatives of the k = 8
   family of d = 4 are recorded in out/probe_k1472.json.
3. **Proposition V (Vieta characterization, general form proved;
   instantiation (32,4) machine-exhaustive in both directions)**:
   let d = 2^i with 2d < q, and let 1 ≤ j ≤ 2d. A conic C with
   a ≠ 0 and |C ∩ {P(t)}| = 2d corresponds to the 2d-subset
   T = {t : P(t) ∈ C} with monic g_C(t) = ∏_{t∈T}(x + t), whose
   coefficient support is contained in {0,1,2,d,d+1,2d}; i.e.
   e_j = 0 for every j with 2d − j ∉ {0,1,2,d,d+1,2d}, i.e.
   j ∉ {2d, 2d−1, 2d−2, d, d−1}. Conversely any 2d-subset with these
   vanishings yields such a conic, it is nondegenerate (a line pair
   meets a hyperoval in ≤ 4 < 2d points), and k = 2d exactly when
   additionally e_{2d−2} ≠ 0 (N ∉ C). For d = 4 at q = 32 the
   conditions are e1 = e2 = e5 = 0 (necessary direction: all 620 census
   k = 8 conics satisfy them, S3/V4) and the sufficiency direction is
   a full independent enumeration of all C(32,8) = 10,518,300
   8-subsets: exactly 620 satisfy e1 = e2 = e5 = 0, all have
   e6 ≠ 0, and their conic keys are exactly the 620 census keys
   (S4/V5).
4. **Theorem F (the affine 3-flat classification of the k = 8 family
   of M_4 at q = 32; machine-exhaustive in both directions, flat →
   conic direction proved for all h)**: the strengthened necessary
   direction shows e3 = 0 for all 620 as well, i.e. every k = 8 conic
   of M_4 has g_C of support ⊆ {0,1,2,4,8} — a shifted linearized
   (additive) polynomial g_C(x) = L(x) + g0 with kernel an
   8-element GF(2)-subspace. Hence the affine intersection
   T = C ∩ {P(t)} is an affine 3-flat (coset of a 3-dimensional
   GF(2)-subspace) of GF(32). Conversely, for any h and any affine
   3-flat T = v + U ⊂ GF(2^h) (U a 3-dim subspace, P_U its subspace
   polynomial), the shifted subspace polynomial
   g(x) = P_U(x) + P_U(v) = ∏_{t∈T}(x + t) has support ⊆ {0,1,2,4,8}
   ⊆ {0,1,2,4,5,8}, so the 8 points {P(t) : t ∈ T} of M_4 lie on the
   conic with key (1, P_U[2], P_U(v), 0, P_U[4], P_U[1]); it has
   exactly 8 affine roots (degree 8 < q for h ≥ 5), excludes INF
   (a = 1), and meets M_4 in 8 + [P_U[2] = 0] points. At q = 32 the
   count closes: 155 subspaces × 4 cosets = 620 flats, and the 620
   flat-conic keys are exactly the 620 census k = 8 keys (S6/V6),
   with P_U[2] ≠ 0 for all 155 subspaces, so k = 9 never occurs and
   the sporadic k = 8 family of M_4 at q = 32 is COMPLETELY
   classified: it is the family of affine 3-flats of GF(32).
   The τ-mirror carries this to M_8 (τ maps flats to flats).
5. **Subspace survey and the a2 = 0 census (exhaustive h = 4..7)**:
   3-dim subspaces with vanishing x² coefficient in the subspace
   polynomial: 0 of 15 (h=4), 0 of 155 (h=5), 9 of 1395 (h=6),
   127 of 11811 (h=7). The guess "a2 = 0 only for the GF(8)
   subfield" is false: h = 7 admits no GF(8) subfield (3 ∤ 7) yet
   has 127 such subspaces (e.g. U = {0,1,24,25,98,99,122,123} with
   P_U = x^8 + 34x^4 + 35x, kernel exactly U, checked in GF(128)
   with modulus x^7 + x + 1).
6. **Prediction for q = 128 (unverified, PREDICTION only)**: at
   q = 128 (h = 7, d = 4 is a valid exponent since gcd(2,7) = 1) the
   proved flat → conic direction gives at least
   11811 × 16 = 188,976 conics meeting M_4 in ≥ 8 points, of which
   at least 127 × 16 = 2,032 meet it in exactly 9 (the a2 = 0
   subspaces), the rest in exactly 8. Whether the k ≥ 8 census of
   M_4 at q = 128 consists only of flats (as it does at q = 32) is
   open. The τ-mirror exponent d = 32 inherits the same bounds.
7. **Enrichment observation (finite, q = 32)**: the fraction of
   affine 5-subsets {P(t)} ⊂ M_d whose conic meets M_d in ≥ 6 points
   is 201376/201376 = 100% for d = 2 (the conic + nucleus case),
   126976/201376 = 63.05% for d = 4, 122171/201376 = 60.67% for
   d = 6, against the naive model 1 − (31/32)^27 = 57.57% (a random
   monic degree-8 polynomial with 5 prescribed roots has on average
   27/32 ≈ 0.84 further roots). The enrichment above the model is
   real but modest; the conic + nucleus case is degenerate (100%).

## 1. Lemma SY and Corollary DIV31

σ_λ(P(t)) = (λ^d t^d, λ t, 1) = P(λt); σ_λ(INF) = (λ^d, 0, 0) ~ INF;
σ_λ(N) = N. Frobenius: (t^d, t, 1)^(2) = (t^{2d}, t², 1) = P(t²), and
{P(t²)} = {P(t)}; INF, N fixed. Both maps are collineations of
PG(2,q) (σ_λ linear, Frobenius semilinear) and send conics to
conics, preserving k = |C ∩ M_d|. For DIV31 the orbit analysis of
⟨σ_λ⟩ ≅ GF(32)* on M_d is as in §0.2: since 31 is prime, a conic
orbit has size 1 or 31; size 1 forces |C ∩ M_d| ∈ {0..3, 31..34}
which no recorded bin (k ∈ {6,7,8}) contains; hence 31. The machine
asserts closure of every bin under all 31 σ_λ and all orbit sizes
(S2, V3), and the counts:
d = 4: k=6: 21824 = 704·31, k=7: 992 = 32·31, k=8: 620 = 20·31;
d = 6: k=6: 16368 = 528·31, k=7: 1023 = 33·31, k=8: 930 = 30·31;
d = 8 (τ-mirror of d=4): identical.

## 2. Proposition V

Let a ≠ 0 (automatic when |C ∩ M_4| = 8: a = 0 forces deg g ≤ 5,
hence ≤ 5 + 2 < 8 points). Then g_C is monic up to scale with
deg ≤ 2d = 8; 8 affine intersection points T force
g_C(t) = ∏_{t∈T}(t + x) exactly, so every coefficient outside
{t^{2d}, t^{d+1}, t^d, t², t, 1} vanishes; for d = 4 these are the
coefficients of t^7, t^6, t^3, i.e. e1 = e2 = e5 = 0 (note
t^5 ↔ b = e3, t^4 ↔ c = e4, t² ↔ e = e6, t ↔ f = e7, 1 ↔ g0 = e8).
Conversely a 2d-subset T with the vanishings gives, via the same
coefficient identification, a quadric through the 2d points P(t);
it is a genuine conic because a line pair meets the hyperoval M_4 in
at most 4 points (two per line) while 2d = 8 points lie on it; INF is
not on it (a = 1) and k = 2d + [e6 = 0]. Machine: S3 (all 620 census
k = 8 conics satisfy e1 = e2 = e5 = 0, e6 ≠ 0, and the coefficient
identities), S4/V5 (independent full enumeration of the
10,518,300 8-subsets: 620 sets, keys exactly the census keys).
The general-d statement is the same argument with
j ∉ {2d, 2d−1, 2d−2, d, d−1}; it requires d = 2^i ≥ 4 (exponent
collisions for d ≤ 2) and 2d < q.

## 3. Theorem F

Necessary direction: S3 additionally asserts b = e3 = 0 for all 620
(stronger than Proposition V). Then
g_C(x) = x^8 + c x^4 + e x² + f x + g0 = L(x) + g0 with
L(x) = x^8 + c x^4 + e x² + f x linearized. A linearized polynomial
over GF(2^h) is GF(2)-linear, so its root set ker L is a GF(2)-subspace;
|ker L| = 8 forces dimension 3, and
T = {x : L(x) = g0} is ker L (g0 = 0) or a coset of it (g0 ≠ 0):
an affine 3-flat.
Conversely (valid for every h ≥ 5, purely algebraic): let
U be a 3-dim GF(2)-subspace of GF(2^h) with subspace polynomial
P_U(x) = ∏_{u∈U}(x + u). P_U is linearized of degree 8
(P_U(x + u) = P_U(x) for u ∈ U, and translation-invariance under the
8-element group forces exponents in {1,2,4,8}), so
∏_{t ∈ v+U}(x + t) = P_U(x + v) = P_U(x) + P_U(v) has support
⊆ {0,1,2,4,8} ⊆ {0,1,2,4,5,8} = the allowed exponents of g for
d = 4. The conic with
(a,b,c,e,f,g0) = (1, 0, P_U[4], P_U[2], P_U[1], P_U(v))
therefore contains the 8 points {P(t) : t ∈ v+U} of M_4, has exactly
8 affine roots (deg 8 < q), excludes INF, and contains N iff
P_U[2] = 0. Distinct flats give distinct conics (the affine root set
is the flat). Counting at q = 32: 155 subspaces × 4 cosets = 620
flats, 620 conics in the k ≥ 8 range; the census (K1469, reproduced
in S1) records exactly 620 conics with k = 8 and none with k = 9, so
the two 620-sets coincide (S6 asserts the key equality directly, and
that every census k = 8 T-set passes the closure test, i.e. is a
flat). This is a complete classification of the k = 8 sporadic
family of M_4 at q = 32. The τ-mirror d ↦ 2^h/d = 8 maps it to the
k = 8 family of M_8 (τ is a collineation M_4 → M_8 by K1469
Proposition M; τ ∘ Frobenius-power maps flats to flats since
t ↦ t^{2^j} is GF(2)-linear).
The a2 = 0 subspaces (those with P_U[2] = 0, giving k = 9 conics)
are surveyed exhaustively for h = 4..7 (S7/V7): 0, 0, 9, 127 of
15, 155, 1395, 11811 subspaces. At q = 32 there are none, which is
why k = 9 never appears in the census.

## 4. Machine verification

* probe_k1472.py **7/7 PASS** (~46 s): S1 census reproduction
  (published K1469 histograms), S2 orbit structure with orbit counts
  and Frobenius-combined counts and the 20 k = 8 λ-representatives,
  S3 Vieta necessary with the strengthened b = 0 assertion, S4 full
  independent 8-subset enumeration (620 sets, keys = census keys),
  S5 enrichment statistic, S6 flats theorem both directions,
  S7 subspace survey h = 4..7. 2 runs byte-identical: out sha256
  `e266084f…`.
* verify_k1472.py **7/7 ALL_OK** (~28 s), fully independent: second
  primitive modulus 41 = x^5+x^3+1 found by runtime order search
  (probe: 37 = x^5+x^2+1), carryless shift-XOR multiplication with a
  Fermat inverse, conic fitting by the sparse-g linear system
  [t^{2d}, t^{d+1}, t^d, t², t, 1] with a last-column-first
  elimination, subspaces enumerated from echelon bases, T-sets and
  Vieta coefficients recomputed in the carryless field, the τ-mirror
  checked by evaluating the image keys on M_8 directly.
  2 runs byte-identical: out sha256 `a9e4645c…`.

### Development bugs disclosed

1. probe: `veronese_key` returned a tuple, which the copied
   elimination could not row-reduce in place (crash on the first
   census; fixed to lists before any check ran).
2. probe: the first draft of S4 had a leftover placeholder block with
   wrong coefficient indices; it was replaced by the clean ascending-
   coefficient version before any result was recorded (the S3 index
   bug it duplicated — reading e_j from the ascending product with
   descending indices — was caught by review, never executed).
3. probe: the first two runs wrote wall-clock fields
   (`enum_seconds`, `elapsed_s`) into the JSON, breaking the 2-run
   byte-identity policy; the fields were moved to stdout only.
4. verify: the primitive-modulus search initialized the order test at
   y = 2 (computing x^{n+1}, not x^n), so no modulus was ever
   accepted (crash, not a wrong result); fixed to y = 1.
5. verify: the τ-mirror check dotted the image key (in
   (a,e,g0,b,c,f) order) against the sparse rows (in
   (a,b,c,e,f,g0) order), producing a wrong histogram {6:56, 7:1};
   fixed by converting the key to sparse order before evaluation.
   The failure was a plain FAIL of V3, never a recorded claim.

## 5. Limitations and residuals

* The k = 6 and k = 7 sporadic families (704 + 32 λ-orbits at
  d = 4/8, 528 + 33 at d = 6) are recorded and orbit-counted but not
  classified; the k = 7 T-sets are 7 of the 8 roots of a degree-8
  sparse polynomial whose 8th root lies outside GF(32) (or 6 + INF/N
  variants), so no flat-type structure is expected.
* The Segre family (d = 6, 930 k = 8 conics, 30 λ-orbits, 6 combined)
  is NOT classified: the allowed exponents {0,1,2,6,7,12} do not
  contain {4,8}, so the flat construction does not apply; its
  representatives (recorded in out/probe_k1472.json) include conics
  through INF (a = 0) with exactly 7 affine roots. Open.
* Theorem F's converse (every k ≥ 8 conic comes from a flat) is
  proved at q = 32 only. At q = 128 the flat family gives
  ≥ 188,976 conics with k ∈ {8,9}; whether further non-flat conics
  with k ≥ 8 exist there is open, as is the full q = 128 census
  (K1469's main open row).
* Whether P_U[2] = 0 has a closed-form characterization (the h = 7
  count 127 = 2^7 − 1 is suggestive) is open; the survey numbers
  0/0/9/127 are exhaustive for h ≤ 7 only.
* The enrichment statistic is a finite observation at q = 32, not a
  theorem.

## 6. The 11×11 board

This kit proves nothing about the 11×11 empty board. The standard
11×11 empty board, its 19 roots, the two-stone roots {60, 27}, the
third move {100, 108}, S2 and all closure classes remain UNKNOWN at
all times; no verdict is consumed.
