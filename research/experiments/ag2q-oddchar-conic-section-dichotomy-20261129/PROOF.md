# AG(2,q), q odd: size-q caps and conic sections — proof notes

Kit: ag2q-oddchar-conic-section-dichotomy-20261129 (K1422, fast lane).
Claims are tagged [PROOF] (self-contained elementary argument), [CITED]
(classical theorem used as black box, pointer given), or [MACHINE] (verified
exhaustively / by witness enumeration for the stated q only; no general claim).
All [MACHINE] claims were verified by two independent implementations
(Node `gfodd.js`; Python `verify_odd.py` with independent field arithmetic:
prime fields by int %, GF(p^e) by (a,b)-pair arithmetic; conics rebuilt by
solving the 5-point linear system, never reusing the JS representation).

## Setup and definitions

PG(2,q), ℓ_∞ the line at infinity, AG(2,q) = PG(2,q) \ ℓ_∞. A **cap** is a set
with no three collinear points. Directions are the points of ℓ_∞; for a cap
S ⊂ AG(2,q) a direction d is **decided** if some affine line of direction d is
a secant of S (meets S in ≥ 2 points). Following K1418:

    u(S) := #undecided directions,    D(S) := q + 1 − u(S).

A cap S is **complete** if no X ∈ AG \ S has S ∪ {X} a cap. A k-arc of PG(2,q)
is a k-set with no three collinear. A **conic** is a nondegenerate plane conic;
classically |C| = q+1 and every line meets C in 0, 1 (tangent), or 2 (secant)
points.

## Lemma 1 [PROOF] (no (q+2)-arc for q odd)

Suppose A ⊂ PG(2,q), |A| = q+2, no three collinear. For P ∈ A let τ_P =
#tangent lines to A through P (lines meeting A only in P), σ_P = #secants
through P. Lines through P partition A \ {P}: τ_P + 2σ_P = q+1, so τ_P is even.
Count incidences (P, ℓ), P ∈ A: (q+2)(q+1) = 2·#secants + #tangents =
2·C(q+2,2) + T = (q+2)(q+1) + T, hence T = 0: no line of PG(2,q) meets A in
exactly one point. So every line meets A in 0 or 2 points. Take Q ∉ A (exists:
q²+q+1 > q+2 for q ≥ 3): the q+1 lines through Q each meet A in 0 or 2 points
and partition A, so q+2 = |A| is even, i.e. q is even. □
(For q odd this also follows from Segre's oval theorem, but the argument above
is elementary and self-contained.)

## Lemma 2 (tangent count from a point off a conic) [PROOF]

Let C be a conic, X ∉ C. The q+1 lines through X partition C, each meeting it
in 0, 1 (tangent), or 2 points, so τ_X + 2σ_X = q+1. In particular τ_X is even
for q odd. Parametrizing lines through X by their direction v ∈ ℓ_∞, the
tangency condition is the vanishing of the discriminant of Q(X + λv) as a
quadratic in λ, which is a degree-2 condition on v; hence τ_X ≤ 2. So for q odd
every X ∉ C lies on exactly 0 or 2 tangents of C. (Machine-checked for all X
at q ∈ {3,5,7} in the census stage, and for all witness sections at
q ∈ {3,...,25}.) □

## Theorem 2 [PROOF] (u ≤ 1 for size-q caps, q odd)

Let S be a cap of AG(2,q), |S| = q, q odd. If u(S) ≥ 2, pick distinct undecided
directions d1, d2 and set A = S ∪ {∞d1, ∞d2}. |A| = q+2. Three distinct points
of A are never collinear: a triple inside S is excluded (S a cap); a triple
{∞di, s1, s2} forces s1, s2 on one affine line of direction di, contradicting
that di is undecided; the triple {∞d1, ∞d2, s} would lie on ℓ_∞, which
contains no affine point. So A is a (q+2)-arc, contradicting Lemma 1. □

## Theorem 3 [PROOF] (u = 1 ⟹ parabola-type conic section)

q odd, S a size-q cap of AG(2,q) with u(S) = 1; let d be the unique undecided
direction. Then S̄ := S ∪ {∞d} is a (q+1)-arc (same triple check as in
Theorem 2, with a single added point). By Segre's theorem of the oval
([CITED S1]; [Hirschfeld, *Finite Projective Spaces of Three Dimensions* /
*Projective Geometries over Finite Fields*, Ch. 8]; machine-confirmed at q=5:
all 3,100 6-arcs of PG(2,5) are conics), S̄ is a conic C. ℓ_∞ meets C in
exactly ∞d, so ℓ_∞ is the tangent at ∞d. Then C ∩ ℓ_∞ = {∞d} (t=1),
|C ∩ AG| = q = |S|, and S ⊆ C ∩ AG gives S = C ∩ AG: S is the parabola-type
(tangent) conic section. □

## Theorem 4 [PROOF] (structure of all three conic section types)

C a conic, S = C ∩ AG(2,q), t = |C ∩ ℓ_∞| ∈ {0,1,2}, q ≥ 3 odd. Then:
(a) |S| = q+1−t, and u(S) = t;
(b) S is complete for: all q ≥ 3 if t = 0; all q ≥ 5 if t = 1; all q ≥ 7 if
    t = 2. At the boundaries: t = 1, q = 3 the section is incomplete [MACHINE],
    and t = 2, q = 5 the section is incomplete [MACHINE] (witness in
    sections_q5); at q = 3, t = 2 one has u = 3, not 2 [MACHINE].

Proof of (a). |S| = q+1−t since |C| = q+1.
Direction ∞P is undecided ⟺ every affine line of direction P meets S in ≤1
point. Call an affine line of direction P a *P-line*; its projective closure
meets ℓ_∞ exactly at ∞P.
- If P ∈ C ∩ ℓ_∞: each P-line meets C in ≤ 1 affine point (its closure passes
  through ∞P ∈ C and meets C in ≤ 2 points total). Hence the direction is
  undecided. This gives u(S) ≥ t.
- If P ∈ ℓ_∞ \ C: a P-line's closure meets ℓ_∞ only at ∞P ∉ C, so all its
  C-points are affine; a secant P-line contributes exactly 2 points of S, a
  tangent P-line exactly 1 (contact affine), a disjoint one 0. The tangents of
  C through ∞P number ≤ 2 by Lemma 2 (one of them may be ℓ_∞ itself when
  t = 1, contributing 0). If the direction were undecided there are no secant
  P-lines, so |S| ≤ 2, i.e. q+1−t ≤ 2. For q ≥ 5, |S| = q+1−t ≥ q−1 ≥ 4 > 2,
  contradiction: the direction is decided. At q = 3 the case |S| ≤ 2 is
  exactly t = 2 (|S| = 2), and there a direction with τ = 2, σ = 0 can occur —
  the machine-observed third undecided direction (u = 3) at q = 3. Hence for
  q ≥ 5: u(S) = t. □(a)

Proof of (b). Let X ∈ AG \ S; note X ∉ C. X is adjoinable (S ∪ {X} a cap) iff
no line through X meets S in ≥ 2 points (no "killers"). Every line through X
is an affine line meeting C in 0, 1, or 2 points; all its C-points are affine
except when it passes through a point of C ∩ ℓ_∞ (one such line per infinity
point of C). If X is adjoinable there are no killers, so every secant of C
through X has at least one endpoint at infinity, i.e. passes through a point
of C ∩ ℓ_∞; for each of the t infinity points of C there is exactly one line
through X and it, so there are ≤ t such secants, each contributing ≤ 1 point
of S. By Lemma 2 at most 2 tangents of C pass through X, each contributing
≤ 1 point of S. Summing |S| over the q+1 lines through X:

    q + 1 − t = |S| ≤ t + 2,   i.e.   q ≤ 2t + 1.

So X adjoinable ⟹ q ≤ 2t+1. Contrapositive: q ≥ 2t+2 ⟹ S complete, giving
(b) for t=0 (q ≥ 2), t=1 (q ≥ 4, so all q ≥ 5), t=2 (q ≥ 6, so all q ≥ 7).
At the boundaries the inequality does not forbid adjoinable points:
t=1, q=3 (q ≤ 3 ✓) — machine: incomplete; t=2, q=5 (q ≤ 5 ✓) — machine:
incomplete; t=2, q=3: |S| = 2, degenerate. □(b)

## Theorem 5 (main dichotomy) [PROOF]

q odd ≥ 5, S a size-q cap of AG(2,q). Then S is complete ⟺ u(S) = 1; moreover
then S = C ∩ AG for the conic C = S ∪ {∞d} of Theorem 3 (parabola-type), and
D(S) = q.
(⟸) u = 1: Theorem 3 gives S = C ∩ AG with t = 1, complete by Theorem 4(b).
(⟹) By Theorem 2, u(S) ≤ 1; suppose u(S) = 0 and S complete. By the classical
theorem that a q-arc of PG(2,q), q odd, lies in a conic ([CITED S2]; same
reference; machine-confirmed at q=5: all 18,600 5-arcs lie in ≥ 1 conic),
S ⊆ C for some conic C. Then |C ∩ AG| ≥ q, so t = |C ∩ ℓ_∞| ≤ 1.
- If t = 1: |C ∩ AG| = q = |S| ⊆ C ∩ AG forces S = C ∩ AG, but then u(S) = 1
  by Theorem 4(a), contradiction.
- If t = 0: C ∩ AG is a complete cap of size q+1 (Theorem 4(b)) strictly
  containing S (|S| = q), and S ∪ {X*} = C ∩ AG is a cap for the missing point
  X*, so S is incomplete — contradiction. □

Corollary [PROOF]. For q odd ≥ 5 the complete size-q caps of AG(2,q) are
exactly the parabola-type conic sections; each has u = 1, D = q, and is
projectively classified. This closes the odd-q analogue of K1421: there
(even q) u ∈ {0,2} and complete ⟺ u = 2 is proven only for q ≥ 16, open below;
here the dichotomy is closed for all odd q ≥ 5, with the small-q exceptional
behavior fully mapped (q = 3: all 72 size-3 caps have u = 1 and are
incomplete [MACHINE]; the 54 complete size-4 caps are the external sections,
all with u = 0 [MACHINE, consistent with perT[0] = 54]).

## Counting [PROOF + MACHINE cross-check]

All enumerations of conics below are elementary orbit/normal-form counts;
each is confirmed by exhaustive machine enumeration at q ∈ {3,5,7}
(conics_q*.json: nConics, perT, identities).

- #conics = q²(q−1)(q²+q+1) = |PGL(3,q)|/|PGL(2,q)|; machine: 234 / 3100 /
  16758 at q = 3/5/7. ✓
- Tangent type (t=1), i.e. conics with ℓ_∞ tangent: contact point ∈ ℓ_∞
  (q+1 choices); in coordinates with ℓ_∞: Z=0 and contact (0:1:0), the conic
  is X² + cXZ + dYZ + eZ² = 0 with d ≠ 0 (degenerate iff d = 0, by the
  determinant −d²/4), giving q²(q−1) per contact point:
  perT[1] = (q+1)q²(q−1) = q²(q²−1). Machine: 72 / 600 / 2352. ✓
- Secant type (t=2): secant pair {P1,P2} ⊂ ℓ_∞ (q(q+1)/2 choices); with
  P1=(1:0:0), P2=(0:1:0), conics through both are XY + dXZ + eYZ + fZ² = 0,
  degenerate iff f = ed (determinant (ed−f)/4), so q²(q−1) nondegenerate per
  pair: perT[2] = (q+1)q³(q−1)/2. Machine: 108 / 1500 / 8232. ✓
- External type (t=0): perT[0] = #conics − perT[1] − perT[2] =
  q³(q−1)²/2. Machine: 54 / 1000 / 6174. ✓
- #complete size-q caps = perT[1] (each is its unique parabola section,
  Theorem 5) = q²(q²−1). Machine (exhaustive DFS at q=7): 2352. ✓
- #size-q caps with u = 0 = (q+1)·perT[0]: an incomplete size-q cap has u = 0
  (Theorem 2 + Theorem 5 ⟸), lies in a conic C with t = 0 (t = 1 would give
  u = 1), so it is an external section minus one point; conversely every
  external section minus a point is a size-q cap with u ≤ u(section) = 0. The
  conic is unique (a size-q cap with q ≥ 5 determines C: 5 points in general
  position determine a conic), so the map (external conic, removed point) is
  injective. Total:
  #size-q caps = perT[1] + (q+1)·perT[0] = (q+1)q²(q−1)(q²−q+2)/2.
  Machine (exhaustive DFS at q=7): 51,744 = 2,352 + 8·6,174 ✓; at q = 5
  (exhaustive over all C(25,5) subsets): 6,600 = 600 + 6·1,000 ✓.
  At q = 3 the formula gives 288 ≠ 72 [MACHINE]: the exception is expected,
  since injectivity needs ≥ 5 points and S2 is vacuous there; machine shows
  all 72 size-3 caps are tangent-type sections with u = 1.
- Double-counting identities checked in conics_q*.json: Σ over conics of
  t = (q+1)·#conics·(q+1)/N (uniform distribution of conic points over the N
  points of PG(2,q)); perT[2] = C(q+1,2)·#conics·C(q+1,2)/C(N,2) (uniform
  distribution of conic point-pairs); uniform through-point and through-pair
  counts for affine/infinity points. All hold at q ∈ {3,5,7}. [MACHINE]

## Witness sections [MACHINE]

For each q ∈ {3,5,7,9,11,13,25} (GF(9) via t²+1, GF(25) via t²+2) one witness
per type verifies (a)/(b) directly:
tangent: size q, u=1, D=q, complete iff q ≥ 5;
external: size q+1, u=0, D=q+1, complete (all tested q);
secant: size q−1, u=2 (u=3 at q=3), D=q−1, complete iff q ≥ 7.
Heuristic MCMC walks at q = 11, 13 found no cap with u ≥ 2 and never left the
(u, complete) class of their initialization (parabola init stayed u=1
complete; external-minus-point init stayed u=0 incomplete) — consistent with
the Segre rigidity above but carries no proof value.

## Relationship to prior kits (non-duplication)

- K1421 (even q dichotomy): complementary parity case; there u ∈ {0,2} and the
  completeness characterization is open for q < 16. Here closed for all
  odd q ≥ 5.
- K1418 (all-direction caps, AG(2,7)): the minimal complete cap size 6 equals
  the secant section size q−1 = 6; consistent.
- K1419 (k_all): the corollary gives, for every odd q ≥ 5, complete caps of
  size q (parabola sections) and q+1 (external sections, all directions
  decided, D = q+1), so the odd-q all-direction upper bound aligns at ≤ q+1.

## Bug disclosure

Four bugs were found and fixed during development, before publication:
early-break in uOf; GF(p^e) reduction sign (t^e ≡ −m vs +m); isSquare
mis-implementation; MCMC re-adding a removed element. All current outputs
pass the 33-check independent verification (`verify_odd.py`).

## Literature disclosure

[S1] (Segre's theorem of the oval: q odd ⟹ every (q+1)-arc is a conic) and
[S2] (q odd ⟹ every q-arc lies in a conic) are classical; pointers are to
Hirschfeld's monograph chapters and were NOT re-verified against the original
papers in this session. The machine checks give exhaustive confirmation of
S1 and S2 at q = 5 (3,100/3,100 and 18,600/18,600). The theorems above that
do not cite S1/S2 (Lemmas 1–2, Theorems 2, 4, and the counting) are
self-contained.
