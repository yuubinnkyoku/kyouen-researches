# K1458 — Veronese determinants of pentagon images equal the squared parameter discriminant (char 2)

Conventions as in K1452/K1454/K1456/K1457: PG(2,q), q = 2^h, char 2,
`P(t) = (t^2, t, 1)`, `INF = (1,0,0)`, `N = (0,1,0)`,
`C0 : XZ + Y^2 = 0`, `H = C0 ∪ {N}`. Veronese row of a point (X,Y,Z) is
`(X^2, Y^2, Z^2, XY, XZ, YZ)`. Status legend: **proved** = universal
polynomial identity, machine-certified by exact GF(2) multivariate
arithmetic in two independent engines; **exhaustive** = complete
enumeration for the listed fields; **observed** = finite samples.

## 0. What is new

K1457 proved that the six pentagon points of a non-degenerate hexagon in H
carry no nonzero quadratic form, with solvability conditions Δ₅ (par5) and
Δ₄ (mixed), and left open the factor identification of the par5 6×6
Veronese determinant (Δ₅ × a nonconstant symmetric factor). This item
closes that residual and upgrades the two K1457 numeric observations
(V3: mixed Veronese det = Δ₄², GF(16) exhaustive; V4: par5 7×7 system
det = Δ₅) to universal exact identities.

## 1. Theorem A (par5) — proved

Let a,b,c,d,e be indeterminates, e₁..e₅ the elementary symmetric functions
of the 5-set {a,b,c,d,e}, and w(T) = (T³+e₁T²+e₂T+e₃, T²+e₁T+e₂, T+e₁)
the par5 pentagon map (K1454 系H). Let V be the 6×6 matrix whose first
row is the Veronese row of N and whose remaining rows are the Veronese
rows of w(a),...,w(e). Then, as an identity in GF(2)[a,b,c,d,e],

  det V = Δ₅^2,   Δ₅ = Π_{1≤i<j≤5}(a_i + a_j).

The identity is certified exactly: both sides expand to the same 120
monomials, homogeneous of degree 20 with per-variable exponent ≤ 8, and
exact multivariate division of det V by Δ₅ returns quotient Δ₅ with
remainder 0 (probe S2/S3; independent verify V1 with a dict engine,
graded-lex order, and Leibniz + last-row expansions).

Equivalently, in e-coordinates, det V = D(σ)^2 where D is the K1457
six-term collapse e₅²+e₃²e₄+e₂e₃e₅+e₁e₂e₃e₄+e₁e₂²e₅+e₁²e₄² (probe S4,
verify V1 re-derives D = Δ₅ independently). This closes the K1457
residual (c): the nonconstant symmetric factor IS Δ₅ itself. Since a
quadratic form vanishing on the six points exists iff det V = 0 iff
Δ₅ = 0 iff parameters collide, Theorem A also re-derives the K1457
Theorem T solvability condition as a determinant identity.

## 2. Theorem B (mixed) — proved

With S = {P(a),P(b),P(c),P(d),INF,N}, σ₁..σ₄ the symmetric functions of
{a,b,c,d}, the pentagon points are N, v₄ = (σ₃,σ₂,σ₁) and
u_x = (x²+σ₁x+σ₂, x+σ₁, 1) (K1454 系H). Then, in GF(2)[a,b,c,d],

  det Veronese(N, v₄, u_a, u_b, u_c, u_d) = Δ₄^2 = R(σ)^2,

  Δ₄ = Π_{1≤i<j≤4}(a_i+a_j),  R = σ₃²+σ₁σ₂σ₃+σ₁²σ₄,

both sides the same 24 monomials of degree 12 (probe S6; verify V2).
This upgrades the K1457 V3 GF(16) exhaustive check to a universal
identity. Bonus identity (probe S7): the 4×4 system of the four u-points
in the columns (X², Z², XY, XZ) has determinant Δ₄·σ₃ exactly (24
monomials, degree 9); note σ₃ = X(v₄) vanishes iff the 4 u-points
degenerate toward a common point with INF, isolating the second
degeneracy direction beyond the collision direction Δ₄. (The check
labels in both scripts call this the u-system 5×5; both engines in
fact evaluate the same 4×4 column submatrix, deterministically.)

## 3. Theorem C (par5 7×7 system) — proved

Recall the K1457 Theorem T proof engine: G = F(w(T)) must equal
p₅·(αT+β), and coefficient comparison over T-degrees 6..0 gives a 7×7
linear system in the unknowns (u₁,u₂,u₃,u₄,u₅,α,β) (the form
coefficients with the Y² column already killed by F(N)=0). The
determinant of this coefficient matrix equals Δ₅ exactly (degree 10,
120 monomials) and det6 = det7² symbolically (probe S5 in a 13-variable
ambient space; verify V3 by last-row expansion). Hence the K1457
triangular solve is regular iff the parameters are distinct, giving a
single-determinant certificate of the whole solvability analysis, and
the square relation det6 = det7² links the two engines of K1457/K1458
(the conic-search 6×6 Veronese system and the coefficient-comparison
7×7 system).

## 4. Monomial hyperoval extension — exhaustive / observed

For the monomial hyperovals M_d = {(t, t^d, 1) : t ∈ GF(q)} ∪ {N}
(here in the coordinates where the conic part is y = x^d), the probe
builds the machine validity table (duplicate points and collinear
triples per (q,d)): q=16 valid only for d=2 (i.e. the regular
hyperoval), q=64 only for d=32, q=128 for d ∈ {4,6,8,16,32,64} all
valid, while q=16 d=4,6 and q=64 d=4,8,16 have collinear triples
(N5a, complete enumeration). For every valid (q,d) sampled, each
6-subset whose six pentagon points are distinct is a 6-arc with
nonzero Veronese determinant: full q=8 (d=4,6), samples q=32
(d=2,4,6,16: up to 10,000 each), q=64 (d=32), q=128 (d=6: 5,000)
(N5b; verify V5 with tangent-intersection nucleus machinery and
RREF rank). This is an observation, not a universal claim: a monomial
analogue of Theorem A remains open (K1459 candidate), since the w-map
closed form is specific to the regular H parabola model.

## 5. Pentagon machinery calibration — exhaustive

The general pentagon machinery (conic through 5 points via nullspace
of the 5×6 Veronese system + nucleus as polar kernel / tangent
intersection) reproduces all K1454/K1457 closed forms at q=8,16 full:
par4+N → (σ₃,σ₂,σ₁), par3+INF+N → (σ₂′,σ₁′,1), par5 → N,
par4+INF → N, and the par5+N and mixed hexagon discriminant behaviors
(probe N4: 15,134 cases; verify V5 calibration: 308 q=8 cases with an
independently implemented tangent-intersection nucleus and a full
B(n,P)=0 audit over all five points).

## 6. Verification summary

- probe_k1458.py: 14/14 PASS (S1-S7 symbolic, N1-N6 finite, first
  field moduli h=3..7 with primitive roots; numeric layers over full
  q=8,16,32 enumerations and up to 10,000 fixed-LCG samples for
  q=32,64,128). Deterministic, 2 runs byte-identical
  (out sha256 5becf9a1…).
- verify_k1458.py: 6/6 ALL_OK, fully independent: dict-based engine
  with graded-lex leading order, Leibniz and last-row determinant
  expansions, SECOND irreducible moduli (x³+x²+1, x⁴+x³+1, x⁵+x³+1,
  x⁶+x³+1, x⁷+x³+1) with full q×q multiplication tables and
  irreducibility asserts, RREF rank-based no-form re-checks,
  tangent-intersection nucleus. Deterministic, 2 runs byte-identical
  (out sha256 b6db0768…).

## 7. Limits / open

- All universal identities are for the regular hyperoval H parabola
  model; LS/monomial hyperovals (K1453) are covered only by the
  §4 observation layer.
- The δ-tower beyond the first 6-arc iterate remains open (K1457 系
  scope unchanged; Theorem A gives no new iterate control past W).
- Development bug disclosure: the verify engine initially computed
  the number of variables in esym2 as len(poly-dict) = term count,
  silently truncating exponent tuples via zip and producing a wrong
  det6 = Δ₅·(abcde)²; caught by numeric cross-evaluation against the
  field-layer determinant (the symbolic identity must agree with the
  14,424-case numeric det), fixed to len of an exponent tuple.
