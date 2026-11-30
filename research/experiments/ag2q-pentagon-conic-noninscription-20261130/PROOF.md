# K1457 — The pentagon image of a hexagon in the regular hyperoval is never co-conic (char 2)

Conventions as in K1452/K1454/K1456: PG(2,q), q = 2^h, char 2,
`P(t) = (t^2, t, 1)`, `INF = (1,0,0)`, `N = (0,1,0)`,
`C0 : XZ + Y^2 = 0`, `H = C0 ∪ {N}` (regular hyperoval).
A conic / quadratic form is `(a,b,c,d,e,f)` = aX² + bY² + cZ² + dXY + eXZ + fYZ.
Status legend: **proved** = universal theorem with proof below; **exhaustive** =
complete enumeration for the listed fields; **numeric** = finite samples only.

## 0. What is new

K1456 §6 observed (exhaustively, q ≤ 32) that the 6-arc W of pentagon points
of a non-degenerate hexagon in H never lies on a conic, and K1456 left the
mixed q=32 full check open. This item proves the observation universally for
every q = 2^h: the six pentagon points of a hexagon in H are co-conic **iff**
the parameter tuple collides, which a hexagon forbids. By K1455 TheoremD6c
this implies the δ-tower from a non-degenerate hexagon in H does not
degenerate at the first 6-arc iterate either. Two exact discriminant
identities are the engine: the par5 solvability condition is the quintic
discriminant Δ₅ and the mixed one is the quartic discriminant Δ₄, where
Δ_n(a_1..a_n) = Π_{i<j}(a_i + a_j).

## 1. Theorem T (par5+N hexagon) — proved

Let S = {P(a),P(b),P(c),P(d),P(e),N} with a..e pairwise distinct; e_1..e_5 are
its parabola elementary symmetric functions and p₅(T) = Π_{t∈{a..e}}(T+t) =
T⁵+e₁T⁴+e₂T³+e₃T²+e₄T+e₅. By K1454 系H the six pentagon points are
N, w(a),...,w(e) with w(T) = (T³+e₁T²+e₂T+e₃, T²+e₁T+e₂, T+e₁).

Claim: a quadratic form F vanishes at all six points only if F = 0.

Proof. F(N) = 0 forces the Y²-coefficient b = 0. Write X,Y,Z for w(T) and note
Y = T·Z + e₂, X = T·Y + e₃ (machine-checked). Then
G(T) := F(w(T)) = u₁X² + u₂Z² + u₃XY + u₄XZ + u₅YZ is a polynomial of T-degree
6 with T⁶-coefficient u₁ (char-2 squaring kills the odd cross powers).
Since a..e are distinct, F vanishes at w(a..e) iff p₅ | G, i.e.
G = p₅·(αT+β) for scalars α, β. Comparing the seven coefficients of T⁶..T⁰
gives a triangular linear system in (u₁,u₂,u₃,u₄,u₅,α,β) with unit pivots:

  u₁ = α
  u₃ = β + αe₁
  u₄ = α(e₂+e₁²) + βe₁
  u₅ = α(e₃+e₁³) + β(e₂+e₁²)
  u₂ = α(e₄+e₁e₃+e₁⁴) + β(e₁e₂+e₁³)

(Each right-hand side is an exact GF(2) polynomial identity, machine-checked
with exact multivariate arithmetic; probe checks S1–S3.) The remaining two
coefficient equations (T¹ and T⁰) become a 2×2 system in (α,β):

  α·P₁ + β·Q₁ = 0,  α·P₂ + β·Q₂ = 0
  P₁ = e₅+e₁²e₃+e₁⁵   Q₁ = e₄+e₁²e₂+e₁⁴
  P₂ = e₃²+e₁e₂e₃+e₁²e₄+e₁⁴e₂+e₁⁶   Q₂ = e₅+e₂e₃+e₁e₂²+e₁²e₃+e₁⁵

A nonzero (α,β) yields a nonzero F (α ≠ 0 gives u₁ = α ≠ 0; α = 0, β ≠ 0
gives u₃ = β ≠ 0), so a nonzero form vanishing on all six points exists iff

  D := P₁Q₂ + Q₁P₂ = 0.

The product expands (massive cancellation, probe S5) to six terms:

  D = e₅² + e₃²e₄ + e₂e₃e₅ + e₁e₂e₃e₄ + e₁e₂²e₅ + e₁²e₄².

**Key identity (probe S6, exact monomial-set equality, 120 terms each).**
Substituting the elementary symmetric functions of a,b,c,d,e,

  D = Δ₅(a,b,c,d,e) = Π_{1≤i<j≤5}(a_i+a_j).

(The classical quintic discriminant in char 2.) For pairwise distinct
parameters every factor a_i+a_j is nonzero, so D ≠ 0, the 2×2 system has only
(α,β) = (0,0), and back-substitution gives F = 0. ∎

## 2. Theorem T' (mixed hexagon) — proved

Let S = {P(a),P(b),P(c),P(d),INF,N} with a,b,c,d distinct; σ₁..σ₄ the
elementary symmetric functions of {a,b,c,d}, p₄(x) = x⁴+σ₁x³+σ₂x²+σ₃x+σ₄.
By K1454 系H the six pentagon points are N, v₄ = (σ₃,σ₂,σ₁), and
u_x = (σ₂′,σ₁′,1) for each x ∈ {a,b,c,d}, where σ′ are the symmetric
functions of the 3-set {a,b,c,d}∖{x}. Note σ₁′ = σ₁+x and
σ₂′ = σ₂+σ₁x+x², so u_x = (x²+σ₁x+σ₂, x+σ₁, 1): the four u-points are four
points of the conic C_u : XZ + Y² + σ₁YZ + σ₂Z² = 0.

Let F = u₁X²+u₂Z²+u₃XY+u₄XZ+u₅YZ (Y²-coefficient killed by F(N)=0).
H(x) := F(u_x) = u₁(x⁴+σ₁²x²+σ₂²) + u₂ + u₃(x³+(σ₂+σ₁²)x+σ₁σ₂)
        + u₄(x²+σ₁x+σ₂) + u₅(x+σ₁),
a polynomial of x-degree ≤ 4 with x⁴-coefficient u₁. Since a,b,c,d are
distinct, F vanishes at u_a..u_d iff p₄ | H iff H = u₁·p₄. Coefficient
comparison (x³..x⁰) is triangular with unit pivots:

  u₃ = u₁σ₁,  u₄ = u₁(σ₂+σ₁²),  u₅ = u₁σ₃,  u₂ = u₁(σ₄+σ₁σ₃)

(probe S7–S8), so the conics through N and the four u-points form the single
pencil member
F₀ = X² + σ₁XY + (σ₂+σ₁²)XZ + σ₃YZ + (σ₄+σ₁σ₃)Z².
The sixth condition is F(v₄) = 0 at v₄ = (σ₃,σ₂,σ₁):

  F(v₄) = u₁·R,  R = σ₃² + σ₁σ₂σ₃ + σ₁²σ₄   (probe S9).

**Key identity (probe S10, exact monomial-set equality, 24 terms each).**

  R = Δ₄(a,b,c,d) = Π_{1≤i<j≤4}(a_i+a_j)

(the quartic discriminant in char 2). Distinctness gives R ≠ 0, hence u₁ = 0
and F = 0. ∎

## 3. Main theorem — proved

**Theorem.** In PG(2,q), q = 2^h (h ≥ 2), let S be a 6-subset of the regular
hyperoval H that is not contained in C₀ (i.e. a non-degenerate hexagon; by
K1456 §3 it contains N). Then NO conic — equivalently, no nonzero quadratic
form — contains all six pentagon concurrence points of S. In fact the six
points admit no nonzero quadratic form vanishing on all of them.

Proof. By K1456 §3, S is par5+N or mixed with distinct parameters, and K1454
系H realizes the six points as in §1/§2. Theorems T and T' apply; the
respective discriminants Δ₅, Δ₄ are products of nonzero factors. ∎

(Strictly stronger than "not co-conic": the evaluation map from forms to
GF(q)^6 at the six points is injective, i.e. the 6×6 Veronese matrix has
nonzero determinant.)

**Iff sharpening.** Without the distinctness requirement the equivalences
become exact: the six points of §1 (resp. §2) admit a nonzero form iff
Δ₅ = 0 (resp. Δ₄ = 0) iff two parameters collide. Verified in both
directions (probe N7: 100+100 collision witnesses at q=32 admit forms;
the forward direction is the theorem). A pleasing bonus identity for the
mixed case, proved exhaustively over GF(16) multisets (degree 12 < 16, verify
V3, numeric N6):

  det Veronese(N, v₄, u_a, u_b, u_c, u_d) = Δ₄(a,b,c,d)².

For par5 the analogous 6×6 determinant equals Δ₅ times a nonconstant
symmetric factor (numeric observation only, no claim; verify V4 establishes
instead det(7×7 system) = Δ₅ numerically at q=16/32/64, 500+500+500).

## 4. Corollary: the δ-tower does not stop at the first 6-arc

By K1456 TheoremW the pentagon image W of S is a 6-arc; by the main theorem W
is not inscribed in any conic; by K1455 TheoremD6c (6-arc on a conic ⟺
D6-degenerate) the pentagon map applied to W is again non-degenerate. Hence
the δ-tower started from any non-degenerate hexagon in H passes at least two
non-degenerate iterates. K1456 §6's observation and its "tower never stops"
conjecture are hereby promoted for the first iterate; from the second
iterate on the points leave H in general, which is outside the current
closed-form machinery (open).

## 5. Machine proofs and disclosure

* probe_k1457.py (21 checks): exact GF(2) multivariate arithmetic
  (frozensets of exponent tuples), symbolic construction of both systems,
  every elimination step asserted against closed forms (S1–S10), exact
  monomial-set equality of both discriminant identities, and the finite
  layer: full enumerations of both hexagon classes at q=4,8,16,32 (N1–N4),
  q=64 full mixed (635,376) + 20,000 par5 LCG samples (N5), the mixed
  Δ₄² Veronese identity sampled at q=32/64 (N6), the collision direction
  (N7), and combinatorial count cross-checks (N8).
* verify_k1457.py (8 checks): independent GF arithmetic (log/exp tables from
  a primitive-element search over SECOND irreducible moduli h=3: x³+x²+1,
  h=4: x⁴+x³+1, h=5: x⁵+x³+1, h=6: x⁶+x³+1, irreducibility asserted by an
  x^(2^h)=x + gcd test), RREF rank instead of determinant for the
  no-form enumerations, and independent re-derivations of the key
  identities: V1/V2 prove D=Δ₅ and R=Δ₄ by exhaustive multiset evaluation
  over GF(16) (and GF(32) for the quartic) — legitimate because both sides
  are symmetric of individual degree < 16, so vanishing on all of GF(16)^n
  implies the zero polynomial over GF(2); V3 proves the mixed Δ₄² Veronese
  identity the same way; V4/V5 re-derive the solvability conditions from
  scratch as det(7×7) = Δ₅ and det(5×5) = Δ₄ numerically at q=16/32/64;
  V6–V8 repeat the full no-form enumerations under the second moduli
  (q=8/16/32 full both classes, q=64 full mixed + 20,000 par5 samples).
* Determinism: both scripts produce byte-identical JSON on reruns
  (sha256 in MANIFEST.md); no timestamps, fixed LCG.
* Development bugs found and fixed before publication (honesty log):
  1. The mixed-case elimination was first derived by hand with the wrong
    x³ coefficient (d = ασ₁ was mis-set to 0), producing a spurious
    non-homogeneous "condition" with extra σ₁³σ₂, σ₁⁴σ₂ terms; the machine
    recomputation replaced it with R = σ₃²+σ₁σ₂σ₃+σ₁²σ₄ (homogeneous of
    degree 6).
  2. The par5 closed forms were initially compared at the wrong elimination
    stage (raw vs reduced equations), failing S2 until the checks were
    staged per elimination step (S2a–S2d).
  3. The symbolic engine's ONE constant was an empty monomial tuple, so
    powp(x,1)·ONE silently truncated exponent tuples (symmetric-polynomial
    constructions collapsed to 0); fixed by a var-count-aware unit().
  4. mixed_pts excluded u-points by value, crashing on collision tuples;
    positional exclusion (needed for N7) fixed it.
  5. verify V5 rows were first transcribed with two coefficient errors
    (an `s1^2` parsed as XOR of ints; an extra σ₁σ₃ in the U₁ column and a
    wrong U₃ column); caught because det(5×5) disagreed with Δ₄, fixed and
    re-verified.
  6. verify V8's LCG sampler did not advance the seed inside the set
    comprehension (par5 sample count 0/0); fixed.
* check.py/build.py were not run (no full repo checkout in the sandbox;
  PyYAML unavailable), consistent with prior sessions.

## 6. Scope, limits, and residuals

* Only the regular hyperoval H (parabola model). General 6-arcs outside H
  (K1455 general form) and LS/monomial hyperovals (K1453) are NOT covered;
  the pentagon image of a hexagon inside those is open.
* The tower statement is "does not stop at the FIRST 6-arc iterate"; the
  second iterate leaves H in general, so the full non-stopping conjecture
  remains open.
* par5 det(Veronese 6×6) = Δ₅·(nonconstant symmetric factor) is a numeric
  observation; identifying that factor is an open side question.
* 標準 11×11 空盤・19 roots・二石root・第三手・S2・全 closure class は
  全時点 UNKNOWN・verdict 不消費。
