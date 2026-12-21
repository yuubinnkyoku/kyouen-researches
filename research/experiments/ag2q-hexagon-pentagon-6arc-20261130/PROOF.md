# K1456 — Hexagon pentagon points form a 6-arc (plus the C(S)∩H cap and LemmaPair)

Char 2, PG(2,q), q = 2^h. Conventions as in K1452/K1454:
`P(t) = (t^2, t, 1)`, `INF = (1,0,0)`, `N = (0,1,0)`,
`C0 : XZ + Y^2 = 0` (parabola + INF, the q+1 conic points),
`H = C0 ∪ {N}` (regular hyperoval). A conic is written
`(a,b,c,d,e,f)` = aX² + bY² + cZ² + dXY + eXZ + fYZ.

Status legend: **proved** = universal theorem with proof below;
**exhaustive** = confirmed by complete enumeration for the listed q only.

## 0. Relation to K1455 (published in parallel)

An hourly parallel run published K1455 (TheoremD6c: for a 6-arc,
on-a-conic ⟺ D6-degenerate ⟺ some two pentagon points coincide;
proved via pencil nucleus injectivity) while this session was in
flight. Section 3 below contains this session's independent,
H-specific proof of the same converse direction via LemmaPair; it is
kept for the record but is NOT a new claim. The new results of this
item are LemmaPair (§1), TheoremI (§2), TheoremW (§4, the main
result: it strengthens K1455 系2 from "pairwise distinct" to "6-arc,
no three collinear" and resolves K1455 残務, and TheoremI resolves
K1454 resume (a)), and the observation §6.

## 1. LemmaPair (proved)

For pairwise distinct a,b,c,d ∈ GF(q) it is impossible that
σ₁ = a+b+c+d = 0 and σ₃ = abc+abd+acd+bcd = 0 simultaneously.

Proof. Suppose σ₁ = 0. Then a+b = c+d =: s. Group
σ₃ = abc+abd+acd+bcd = ab(c+d) + cd(a+b) = s(ab+cd). If σ₃ = 0 then
s = 0 or ab = cd. If s = 0 then a+b = 0, so a = b, contradicting
distinctness. If ab = cd together with a+b = c+d, the unordered pairs
{a,b} and {c,d} are both the root pair of T² + sT + ab, hence equal,
again contradicting distinctness. ∎

(Verified exhaustively: q=16, 32, 64, all 4-subsets, 0 exceptions.)

## 2. TheoremI (proved)

Let S ⊆ H, |S| = 5.
(i) If N ∈ S, then C(S) ∩ H = S exactly.
(ii) If S ⊆ C0, then C(S) = C0.

Proof. S is a 5-arc (H is a hyperoval), so it determines a unique
conic C(S) (standard: 5 points, no 3 collinear).

(ii) C0 passes through S; uniqueness gives C(S) = C0.

(i) S ⊄ C0 because N is the nucleus of C0 and the nucleus is not on
the conic (tangent intersection; see verify V2, which recomputes N as
the intersection of the tangents at P(0) and P(1) and checks each
tangent touches C0 in exactly one point). Two distinct conics meet in
at most 4 points (standard: 5 common points force the same conic by
uniqueness). C(S) ≠ C0 since N ∈ S but N ∉ C0. Hence
|C(S) ∩ C0| ≤ 4. The 4 non-N points of S lie in C(S) ∩ C0, so
C(S) ∩ C0 is exactly those 4 points. Adding N ∈ S ⊆ C(S) gives
C(S) ∩ H = S. ∎

(Closed forms of K1454 system H realize C(S) explicitly:
4 parabola + N → C(S) = X²+σ₁XY+σ₂XZ+σ₃YZ+σ₄Z²;
3 parabola + INF + N → C(S) = XY+σ₁'XZ+σ₂'YZ+σ₃'Z².
Verified exhaustively: q=8,16 all 5-subsets; q=32 all 35,960 par4+N and
all 4,960 par3+INF+N via closed forms, under two field moduli.)

## 3. D6 converse within H — independent alternative proof (claim = K1455 TheoremD6c)

Within H, a 6-subset S ⊆ H is D6-degenerate (all six pentagon
concurrence points coincide) **iff** S ⊆ C0, and the degenerate
6-subsets number exactly C(q+1, 6). This is the H-specialization of
K1455 TheoremD6c; the proof below is an independent alternative
(K1455 uses the pencil nucleus map; we use LemmaPair + K1454 closed
forms). A fortiori it also re-proves the converse direction of
K1454 系D6 unconditionally.

Proof.
(⇐) S ⊆ C0, |S| = 6: every 5-subset of S lies on the conic C0, and by
K1454 (five points on a conic) each of its six pentagon points is the
nucleus N. Hence all six coincide: degenerate. Count: C(q+1,6).

(⇒) Suppose N ∈ S; write the other five points of S inside C0.
Consider the six 5-subsets of S. If the hexagon were degenerate, all
six pentagon points would be equal, in particular equal to the
pentagon point of the 5-subset S∖{x} for any parabola point x ∈ S.
Take a 5-subset of the form {N, P(a),P(b),P(c),P(d)} (no INF; if fewer
than 4 parabola points are available, see the INF case below). By the
K1454 system H closed form its pentagon point is (σ₃,σ₂,σ₁) of
{a,b,c,d}. For this to be N = (0,1,0) we need σ₃ = σ₁ = 0, impossible
by LemmaPair. If instead the 5-subset has the form
{N, INF, P(a),P(b),P(c)}, its pentagon point is (σ₂',σ₁',1), whose
third coordinate is 1, so it is never N. The 5-subset S∖{N} lies
inside C0 and has pentagon point N; at least one of the other five
5-subsets contains N together with ≥3 parabola points (since only one
INF exists), and by the two cases above its pentagon point differs
from N. Hence the six pentagon points are not all equal: S is
non-degenerate. ∎

(Verified: q=8 (210/210), q=16 (18,564/18,564) full direct machinery;
q=32 all 237,336 N-containing 6-subsets non-degenerate, 1,107,568 =
C(33,6) C0-only.)

## 4. TheoremW (proved) — pentagon-point hexagon is a 6-arc

For a non-degenerate 6-subset S ⊆ H the six pentagon concurrence
points form a 6-arc (no three collinear). This strengthens K1455 系2
("pairwise distinct") to full non-collinearity and resolves K1455
残務. Note the scope: S is a hexagon inside the regular hyperoval H;
the analogous statement for a general 6-arc outside H remains open
(K1454/K1455 keep it as an exhaustive q≤16 observation).

Proof. By §3 (K1455 TheoremD6c within H), N ∈ S, so S is par5+N (5 parabola points + N) or
mixed (4 parabola + INF + N). We use the K1454 closed forms and prove
exact GF(2) polynomial identities; an identity of polynomials over
GF(2) holds in every extension field GF(2^h).

**par5+N.** For the 5-set {P(a),...,P(e)} with e1,e2,e3 its
elementary symmetric functions, w(t) = (t³+e1t²+e2t+e3, t²+e1t+e2,
t+e1) is the pentagon point of the 5-subset excluding P(t), and the
six pentagon points are N, w(a),...,w(e). The following are GF(2)
polynomial identities (machine-verified by exact multivariate
arithmetic; see probe S1–S3):

  W1  det[w_a,w_b,w_c] = (a+b)(a+c)(b+c)(d+e)³
  W2  det[w_a,w_b,N]   = (a+b)(c+d)(c+e)(d+e)
  W3  cross(w_a,w_b)_Y = (a+b)(c+d)(c+e)(d+e)

W1 is nonzero for pairwise distinct a,b,c,d,e (each factor x+y is
nonzero in a field; x³ ≠ 0), so no three of w(a),...,w(e) are
collinear, and they are pairwise distinct. W2 ≠ 0 shows N is not on
any line w(a)w(b), so no triple containing N is collinear either, and
w(t) ≠ N for all t. Hence {N, w(a),...,w(e)} is a 6-arc.

**mixed.** S = {P(a),P(b),P(c),P(d),INF,N}. The pentagon points are:
v4 = (σ₃,σ₂,σ₁) of {a,b,c,d} for the 5-subset excluding INF, and
u_x = (σ₂',σ₁',1) of the 3-set excluding x for the 5-subset
{N,INF}+3 parabola excluding P(x), plus N for the 5-subset excluding
N. The six pentagon points are
N, v4, u_a, u_b, u_c, u_d. GF(2) identities (probe S4–S9):

  M1  det[u_a,u_b,u_c] = (a+b)(a+c)(b+c)
  M2  det[u_a,u_b,v4]  = (a+b)(c+d)³
  M3  det[u_a,u_b,N]   = (a+b)(c+d)
  M4  det[u_a,v4,N]    = (b+c)(b+d)(c+d)
  M5  cross(u_a,u_b)_X = (a+b)
  M6  cross(u_a,v4)_Y  = (b+c)(b+d)(c+d)

All right-hand sides are nonzero for pairwise distinct a,b,c,d. The
triple types of {N, v4, u_*} are: (u,u,u) → M1; (u,u,v4) → M2;
(u,u,N) → M3; (u,v4,N) → M4 (by symmetry in the u-indices). Every
triple has nonzero determinant, so no three are collinear and all six
are pairwise distinct: a 6-arc. ∎

(Verified: q=8,16 full direct machinery (delta-line pentagon points,
no closed forms); q=32 full 201,376 par5+N and 35,960 mixed via closed
forms; identity spot-checks at q=32,64 under a second field modulus.)

## 5. Corollary: the δ-tower stops only at degenerate hexagons

By TheoremW the pentagon image of a non-degenerate hexagon in H is a
6-arc, and K1454 Theorem P applies again to it; by K1455 TheoremD6c
(equivalently §3) the degenerate hexagons (S ⊆ C0) are exactly those
mapping to a single point (the nucleus N), where the tower stops. So
within H, δ-iteration from a hexagon either continues through 6-arcs
or stops exactly at the nucleus. Whether the image 6-arc again lies
on a conic (which would force the NEXT step to degenerate by
K1455 D6c) is the subject of §6.

## 6. Observation (exhaustive, NOT proved)

The 6-arc W of TheoremW never lies on a conic: confirmed for all
non-degenerate hexagons at q=8,16 (full, both moduli) and q=32
(par5+N, 201,376, full). Mixed at q=32 was not exhaustively checked
(35,960 sets; full at q≤16 only). No universal claim is made.
Significance: by K1455 TheoremD6c, W on a conic would force the next
pentagon step to degenerate; the data supports the conjecture that
the δ-tower from a non-degenerate H-hexagon does not stop at the
first 6-arc either.

## 7. Machine proofs and disclosure

* probe_k1456.py (37 checks): symbolic identity engine over GF(2)
  (exact multivariate polynomial arithmetic in char 2) + direct
  delta-line pentagon machinery + full enumerations at q=8,16,32.
* verify_k1456.py (34 checks): independent arithmetic (log/exp tables
  built from a primitive-element search, second irreducible modulus
  per field size), nucleus recomputed as a tangent intersection,
  classification recomputed from closed forms only, q=64 LemmaPair.
* Determinism: both scripts produce byte-identical JSON on reruns
  (sha256 in MANIFEST.md).
* Development bugs found and fixed before publication (honesty log):
  1. The C0 conic tuple was initially written with the wrong
     coefficient order; this made the "S ⊆ C0 → C(S) = C0" check and
     the M-part of the identity check fail; fixed to (0,1,0,0,1,0).
  2. The identity M3 was first drafted as (a+b)²(c+d); numeric
     debugging (24 == 24 on a specific witness) showed the correct
     form is (a+b)(c+d), matching the symbolic proof.
  3. A misread coordinate name produced a wrong H-equation that
     briefly suggested thousands of false counterexamples at q=32/64;
     the equation was re-derived and the false witnesses vanished.
  4. The verifier's log/exp table refill loop omitted advancing x,
     filling the exp table with constant 1; caught because an
     internally-tautological sanity check was accompanied by the
     tangent-intersection check, which failed. Also two irreducible
     moduli were mistyped (bit-width/key shift); both fixed.
  5. Two sandbox environment resets destroyed the working tree
     mid-session; all files were rebuilt and rerun from scratch each
     time (outputs are deterministic, so the published JSON is the
     same either way).
