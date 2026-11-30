# K1464 — Pentagon maps of the monomial hyperovals M_d (char 2): closed forms, diagonal-vanishing, mirror transport, and the conic trace of d = 2^(h−1)

Conventions as in K1452/K1453/K1454: PG(2,q), q = 2^h, char 2,
`P(t) = (t^d, t, 1)`, `INF = (1,0,0)`, `N = (0,1,0)`, lines are
coefficient triples (A,B,C) = Ax+By+Cz = 0. For a 4-arc Q the three
diagonal points are X = meet(AB,CD), Y = meet(AC,BD), Zp = meet(AD,BC)
and δ(Q) = XY; for a 5-subset S the **pentagon point** is the common
point of the five δ(Q_i), Q_i = S ∖ p_i (K1454 Theorem P: it is the
nucleus of the conic through S when S is a 5-arc).

## 0. What is new

K1454 系H gave the pentagon points of the 5-subset types of the regular
hyperoval H in closed form; its scope note left the LS/monomial
hyperoval case open ("LS/monomial hyperoval の pentagon は残務"). K1453
gave the 4-subset diagonal lines δ of M_d in closed form. This item
completes the monomial pentagon layer:

1. **Theorem PM**: closed forms for the pentagon points of all four
   5-subset types of M_d, as exact cross products of the K1453 Theorem A′
   δ-forms, with machine-certified concurrency (the constructed point
   lies on all five quadrant diagonal lines).
2. **Lemma DV**: every coordinate of every map is divisible, for every
   specialization d, by the parameter-discriminant Δ of its parameter set
   (Δ₄ for Wp/Wi, Δ₃ for Wn, Δ₅ for U).
3. **Mirror corollary**: τ(x,y,z) = (y,x,z) transports Wp^(d) to
   Wi^(d'), d' = 2^h/d, with parameter transport t ↦ t^d (K1453 Theorem B
   lifted from point sets to pentagon maps).
4. **Theorem CT (conic trace)**: for d = 2^(h−1) the q+1 points
   {P(t)} ∪ {N} lie on the conic X² + YZ = 0 with nucleus INF, hence
   every hexagon {P(t₁..t₅), N} is conic-inscribed and all six pentagon
   points coincide at INF (the mirror of the regular M₂ case, where
   {P(t)} ∪ {INF} lies on XZ + Y² = 0 with nucleus N).

The K1458 residual (a) — the closed form of the 6×6 Veronese determinant
det6 of the monomial hexagon pentagon set — remains open; Theorem PM now
supplies its input points in closed form (see §6).

## 1. Symbolic layer and Theorem PM

The symbolic engine works over GF(2) with variables a,b,c,u,v and
**formal exponents**: the exponent of each variable in a monomial is a
pair (c₁,c₀) meaning c₁·D + c₀ with the exponent parameter D. A
polynomial identity certified in this ring is a universal char-2
identity: for every integer d ≥ 1, specializing D := d gives an exact
identity in GF(2)[a,b,c,u,v] (merging of monomials at special d only
helps equality). All four δ closed forms of K1453 Theorem A′ are
re-derived from raw chord/N/INF line cross products in the engine and
checked (S1): par4 exact, par3+N / par3+INF / par2 proportional.

**Theorem PM.** In the above model, for all d (formally in D):

* **par4+N** {P(a),P(b),P(c),P(u),N}: pentagon point
  **Wp = δ4(a,b,c,u) × δ3N(a,b,c)**;
* **par4+INF** {P(a),P(b),P(c),P(u),INF}: **Wi = δ4(a,b,c,u) × δ3I(a,b,c)**;
* **par3+INF+N** {P(a),P(b),P(c),INF,N}: **Wn = δ2(a,b) × δ3N(a,b,c)**;
* **par5** {P(a),P(b),P(c),P(u),P(v)}: **U = δ4(a,b,c,u) × δ4(a,b,c,v)**;

where δ4/δ3N/δ3I/δ2 are the K1453 Theorem A′ forms and × is the cross
product (meet of two lines / join of two points). Each point lies on all
five quadrant diagonal lines of its 5-subset (S2–S5: the two lines used
in the construction by design, the remaining three by machine-certified
dot-product identities, e.g. Wp·δ3N(a,b,u) = Wp·δ3N(a,c,u) =
Wp·δ3N(b,c,u) = 0 as D-formal identities). Internal consistency: the
meet of two *other* quadrant lines is projectively the same point
(prop_eq checks, S2–S5), and no coordinate is the zero polynomial.

Fingerprints (per coordinate): Wp, Wi: 132 monomials each, bihomogeneous
with (D-part, const-part) (6,3)/(5,4)/(5,3) resp. (4,5)/(3,6)/(3,4);
Wn: 12 monomials each, (4,1)/(3,2)/(3,1); U: 588 monomials each,
(6,5)/(5,6)/(5,5) (S8).

The explicit 12-term expansions of Wn (read x^c1D+c0 as x^(c1·d+c0)):

    Wn[0] = b^3D c^1D+1 + b^3D+1 c^1D + a^1D b^2D c^1D+1 + a^1D b^3D+1
          + a^1D+1 b^2D c^1D + a^1D+1 b^3D + a^2D b^1D c^1D+1
          + a^2D b^1D+1 c^1D + a^3D c^1D+1 + a^3D b^1D+1 + a^3D+1 c^1D
          + a^3D+1 b^1D
    Wn[1] = b^2D+1 c^1D+1 + b^3D+1 c^1 + a^1 b^2D c^1D+1 + a^1 b^3D+1
          + a^1D+1 b^2D c^1 + a^1D+1 b^2D+1 + a^2D b^1 c^1D+1
          + a^2D b^1D+1 c^1 + a^2D+1 c^1D+1 + a^2D+1 b^1D+1
          + a^3D+1 c^1 + a^3D+1 b^1
    Wn[2] = b^2D+1 c^1D + b^3D c^1 + a^1 b^2D c^1D + a^1 b^3D
          + a^1D b^2D c^1 + a^1D b^2D+1 + a^2D b^1 c^1D + a^2D b^1D c^1
          + a^2D+1 c^1D + a^2D+1 b^1D + a^3D c^1 + a^3D b^1

Symmetry: Wp/Wi are a priori asymmetric presentations (δ3N(a,b,c)
singles out the triple {a,b,c}), but each lies on all five quadrant
lines, and a permutation of parameters permutes the five lines of the
same 5-subset, so the common point is fixed; the value is symmetric in
the 4 (resp. 5) parameters as a projective point. The alt-pair checks
(S2–S5) confirm this directly.

**D = 2 collapse (S6).** Substituting D = 2 and comparing projectively:
Wp ∝ (σ₃,σ₂,σ₁), Wi ∝ N, Wn ∝ (σ₂′,σ₁′,1), U ∝ N — exactly the K1454 系H
values, so Theorem PM is the monomial generalization of 系H.

## 2. Lemma DV (diagonal vanishing / divisibility)

For every d and every specialization, all three coordinates of
Wp and Wi are divisible by Δ₄(a,b,c,u) = ∏_{i<j}(x_i+x_j), the three
coordinates of Wn by Δ₃(a,b,c), and the three coordinates of U by
Δ₅(a,b,c,u,v).

*Proof.* The engine certifies the formal identities
subst(x_i := x_j) = 0 for each coordinate and each parameter pair (S7).
For a fixed d, the substitution x_i := x_j is a ring homomorphism onto
a polynomial ring, and its kernel is the ideal (x_i + x_j); hence
(x_i + x_j) divides each specialized coordinate. The factors are
pairwise coprime linear forms, so their product Δ divides too. ∎

Geometric reading: the pentagon maps are the unique polynomial
extensions that degenerate to (0,0,0) when parameters collide. Explicit
quotient polynomials were not computed (their D-formal exponents carry
negative constant parts; the naive quotient expansion is large), which
does not affect the divisibility claim.

## 3. Mirror corollary

τ(x,y,z) = (y,x,z) is a collineation. It maps M_d's point set to
M_{d'} with d' = 2^h/d (for d = 2^i): τP_d(t) = (t, t^d, 1) =
P_{d'}(t^d) since (t^d)^{d'} = t^{2^h} = t, and τ(N) = INF. Diagonal
points, δ-lines, and the pentagon point are collineation-covariant, so

    τ(Wp^(d)(t₁,t₂,t₃,t₄)) = Wi^(d')(t₁^d, t₂^d, t₃^d, t₄^d)

for all valid power-of-two d (N3, machine-checked over second-modulus
fields in V5). This lifts the K1453 Theorem B point-set mirror to the
pentagon-map level.

## 4. Theorem CT (conic trace of the i ≡ −1 case)

For every h and d = 2^(h−1): the q+1 points {P(t) : t ∈ GF(2^h)} ∪ {N}
lie on the conic **X² + YZ = 0**, whose nucleus is INF; consequently
every hexagon of M_d contained in this set is conic-inscribed, and by
K1455 Theorem D6c all six pentagon points of such a hexagon coincide —
at INF.

*Proof.* P(t) = (t^{2^{h−1}}, t, 1): X² = t^{2^h} = t = Y, so X²+YZ = 0;
N = (0,1,0) also satisfies it. The nucleus is where the polar gradient
(d·Y + e·Z, d·X + f·Z, e·X + f·Y) = (0, Z, Y) vanishes, i.e. Y = Z = 0,
the single point (1,0,0) = INF. The tangent at P(t) is (0, 1, t), and all
tangents pass through INF. The pentagon point of any 5-subset of a
conic is its nucleus (K1454 Theorem P), giving the coincidence. ∎

This is the exact mirror of the regular case: for d = 2, {P(t)} ∪ {INF}
lies on XZ + Y² = 0 with nucleus N. Machine evidence: V6 checks
membership and tangency exhaustively over the field for h = 3..7 and
the hexagon coincidence exhaustively at q = 8 (56/56) plus samples at
q = 16/32/64/128; probe N4 independently finds
conic_coincident_INF = checked for every d = 2^(h−1) row
(q8d4 56/56, q16d8 400/400, q32d16 200/200, q64d32 200/200,
q128d64 150/150) and 0 for all other d rows — this explains the
"pentagon_coincident" degenerate rows of the K1458 N5b sampling, which
excluded them from the 6-arc/det6 claims.

## 5. Verification

* probe_k1464.py **13/13 PASS** (S1–S8 symbolic, N1–N4 numeric:
  closed forms == RREF-nullspace polar-kernel nucleus machinery,
  exhaustive q=8 d=4,6 and q=16 d=8, samples q=32 d=2,4,6,8,16 /
  q=64 d=2,32 / q=128 d=2,4,6,8,16,32,64; mirror N3; hexagon N4).
  ~31 s. 2 runs byte-identical: out sha256 `0d4b97e0…`.
* verify_k1464.py **7/7 ALL_OK**, fully independent: second irreducible
  moduli found by runtime search + primitive-root search; lines built
  as cross products of point triples (not from the K1453 chord forms);
  concurrency via det[line_i;line_j;line_k] = 0, exhaustive over all of
  GF(8)^5 (32,768 + 4,096 + 512 tuples, degenerate tuples counted);
  nucleus via 5×5-minor (adjugate) conic + tangent intersection;
  D=2 collapse at q=16 (second modulus); mirror; Theorem CT; hexagon
  equality incl. exhaustive q=8 d=6. ~10 s. 2 runs byte-identical:
  out sha256 `a167e2e7…`.
* Both kits are deterministic (fixed LCG seeds).

### Development bugs disclosed

1. Exploration: the substitution test initially wrote the merged
   exponent into BOTH slots (i,j), which is not the substitution
   homomorphism; corrected to slot j only before any claim was recorded
   (the corrected test still gives Lemma DV).
2. probe N3: d' = 2^h/d was first computed through the field pw()
   (which reduces exponents mod q−1), producing a wrong assertion;
   fixed to the integer (1 << h) // d.
3. probe N4: closed-form list was ordered [U, five Wp] while the
   machinery list was ordered by the dropped point [five Wp, U]; the
   mismatch surfaced as "bad" counts and led to the discovery of
   Theorem CT. Pairing fixed; the coincident rows are now asserted
   explicitly.
4. verify: the polar line was first coded in the coefficient convention
   (aX²+bXY+cXZ+dY²+eYZ+fZ²) while the Veronese row order is
   (X²,Y²,Z²,XY,XZ,YZ); all nucleus comparisons failed until the polar
   was rewritten as (d·Y+e·Z, d·X+f·Z, e·X+f·Y).
5. Probe/verify JSON outputs initially included a wall-clock elapsed_s
   field, breaking 2-run byte-identity; removed from the outputs
   (printed to stdout only).

## 6. Limitations and residuals

* The closed forms are exact but presented as cross products of the
  K1453 δ-forms; σ-style simplified presentations of Wp/Wi/U are not
  derived.
* Explicit quotient polynomials in Lemma DV are not computed.
* **K1458 residual (a) stays open**: det6 of the Veronese matrix of the
  hexagon pentagon set {five Wp, U} in closed form. Theorem PM gives
  the six input points in closed form; Lemma DV gives their
  Δ-divisibility. det6 ≠ 0 for distinct parameters was observed
  (K1458 N5b, minus the d = 2^(h−1) conic rows now explained by
  Theorem CT, where all six points collapse to INF).
* Theorem CT concerns hexagons inside {P(t)} ∪ {N}; other 6-subset
  types of M_{2^(h−1)} ({6 finite}, {5 finite + INF}, {4 + INF + N})
  are not analyzed here.
* Numerical layers cover q ≤ 128; all symbolic claims are universal
  in d (formal exponent certificates).
