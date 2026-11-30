# K1468 — Conic-trace hexagon classification for M_d, d = 2^(h−1) (and the d = 2 mirror): complete collapse trichotomy, big-section lemma BS, and the q = 4 edge

Conventions as in K1452/K1453/K1454/K1464: PG(2,q), q = 2^h, char 2,
`P(t) = (t^d, t, 1)`, `INF = (1,0,0)`, `N = (0,1,0)`. For a 5-arc S the
**pentagon point** is the common point of the five quadrant diagonal lines
δ(Q_i), Q_i = S ∖ p_i; by K1454 Theorem P it is the nucleus of the conic
C(S) through S. A hexagon (6-subset of a hyperoval) is a 6-arc; its six
pentagon points are the pentagon points of its six 5-subsets.

## 0. What is new

K1464 Theorem CT showed that for d = 2^(h−1) every hexagon
{P(t₁..t₅), N} ⊆ {P(t)} ∪ {N} is conic-inscribed with all six pentagon
points equal to INF, and left the other 6-subset types of M_{2^(h−1)}
unanalyzed. This item completes the classification:

1. **Lemma BS (big sections)**: the only power-of-two d for which the
   affine part {P(t)} together with N (resp. INF) lies on a conic are
   d = 2^(h−1) (conic X²+YZ, nucleus INF) and d = 2 (conic XZ+Y², nucleus
   N); for every other valid d no conic contains {P(t)} ∪ {N} nor
   {P(t)} ∪ {INF}; and no conic ever contains all q+2 points of a
   hyperoval (a conic has only q+1 points).
2. **Theorem CT6 (collapse trichotomy)**, d = 2^(h−1): for every hexagon
   S ⊆ M_d:
   (0) the 5-subset S ∖ {INF} is contained in the conic C: X²+YZ = 0,
   hence **INF is always one of the six pentagon points of S**;
   (i) S is conic-inscribed ⟺ INF ∉ S, and then all six pentagon points
   equal INF;
   (ii) if INF ∈ S, then S lies on no conic (Bézout + irreducibility of
   C), its six pentagon points are pairwise distinct (K1455 D6c), exactly
   one of them is INF, and machine checks confirm det6 (the 6×6 Veronese
   determinant of the pentagon set) ≠ 0 and non-conicity of the pentagon
   set (exhaustive q = 8, 16; samples q ≤ 128);
   (iii) the collapsed (all-six-coincident) hexagons are exactly the
   INF-free ones, C(q+1, 6) of them; the INF-containing ones number
   C(q+1, 5).
3. **Mirror**: τ(x,y,z) = (y,x,z) transports the whole statement to d = 2
   with N and INF exchanged (collapse at N ⟺ N ∉ S).
4. **q = 4 edge**: M_2 has exactly q+2 = 6 points, so the unique hexagon
   is the whole hyperoval; its pentagon set is {INF, N, 4 × Wn-type}, all
   distinct (theory: a conic has only q+1 = 5 points, so the hexagon is
   not co-conic; D6c gives distinctness — universal).

## 1. Lemma BS (big sections)

Let F(X,Y,Z) = a₁X² + a₂Y² + a₃Z² + a₄XY + a₅XZ + a₆YZ. On P(t) = (t^d, t, 1):

    F(P(t)) = a₁ t^{2d} + a₄ t^{d+1} + a₅ t^d + a₂ t² + a₆ t + a₃ .

The functions t ↦ t^e, e = 0..q−2, are linearly independent on GF(q)
(a nonzero combination is a polynomial of degree ≤ q−2 with q roots).
Also t ↦ t^{2^h} = t (Frobenius).

* **d = 2^(h−1), h ≥ 3**: t^{2d} = t, and the exponents
  {1, d, d+1, 2, 0} are distinct (d = 2^(h−1) ≥ 4). So F(P(t)) ≡ 0
  forces a₄ = a₅ = a₂ = a₃ = 0 and a₁ = a₆, i.e. F ∝ X² + YZ. This conic
  contains N (a₂ plays no role: N = (0,1,0) gives YZ-coefficient... X²+YZ
  at N is 0) but not INF (X² = 1). So {P(t)} ∪ {N} lies on the unique
  conic X²+YZ; no conic contains {P(t)} ∪ {INF}.
* **d = 2, h ≥ 3**: exponents {4, 3, 2, 1, 0} distinct, so F(P(t)) ≡ 0
  forces a₁ = a₄ = a₆ = a₃ = 0 and a₂ = a₅, i.e. F ∝ XZ + Y². It contains
  INF (XZ at INF = 0) but not N (Y² = 1). So {P(t)} ∪ {INF} lies on
  XZ+Y²; no conic contains {P(t)} ∪ {N}.
* **other d = 2^i (1 ≤ i ≤ h−1, gcd(i,h) = 1, h ≥ 3)**: the exponents
  {2d, d+1, d, 2, 1, 0} are pairwise distinct (2d ≠ d+1 ⟺ d ≠ 1; 2d ≠ 2;
  d+1 ≠ 2 ⟺ d ≠ 1; d ∉ {1,2}; all ≤ 2d ≤ q−1... note 2d < q for
  d < 2^(h−1)), so F(P(t)) ≡ 0 already forces F = 0: not even the
  affine part {P(t)} lies on a nonzero conic.
* **h = 2 (q = 4)**: t⁴ = t, so the base system has the 2-dimensional
  kernel span{X²+YZ, XZ+Y²}; adding F(N) = 0 selects X²+YZ, adding
  F(INF) = 0 selects XZ+Y². Both "big sections" exist and are the two
  conics through the four points P(t) (their intersection is exactly
  {P(0), P(1), P(ω), P(ω²)} — four points, consistent with Bézout).
* Finally, a nondegenerate conic in PG(2,q) has exactly q+1 rational
  points, so no conic contains the q+2 points of a hyperoval; a line-pair
  conic meets a (q+2)-arc in ≤ 4 points. The linear system
  {F(P(t)) = 0} ∪ {F(INF) = 0} ∪ {F(N) = 0} therefore always has kernel 0
  (machine-checked on the full valid-d grid h = 3..7).

## 2. Theorem CT6 (collapse trichotomy for d = 2^(h−1))

Write C: X² + YZ = 0; by K1464 Theorem CT, C ∩ M_d = {P(t)} ∪ {N} (q+1
points; INF ∉ C), nucleus(C) = INF, and C is irreducible (a degenerate
char-2 conic contains its nucleus; INF ∉ C).

**(0) INF is always a pentagon point.** For any hexagon S ⊆ M_d, the
5-subset S ∖ {INF} is contained in {P(t)} ∪ {N} = C. Every 5-subset of a
conic is conic-inscribed, so its pentagon point is the nucleus of C
(K1454 Theorem P) = INF.

**(i) Collapse ⟺ INF ∉ S.** If INF ∉ S then S ⊆ C ∩ M_d, every 5-subset
is ⊆ C, and all six pentagon points equal nucleus(C) = INF. Conversely
suppose INF ∈ S and all six pentagon points coincide; since S is a 6-arc,
K1455 Theorem D6c forces S onto a conic D. Then D ∩ C ⊇ S ∖ {INF}, a set
of 5 points. If D ≠ C: D proper conic → Bézout over the algebraic
closure gives ≤ 4 common points of two irreducible degree-2 curves; D a
line pair → each line meets the irreducible C in ≤ 2 points → ≤ 4. Both
contradict |D ∩ C| ≥ 5. So D = C, but INF ∈ D = C is false. Contradiction.

**(ii) INF ∈ S.** The same Bézout/line-pair argument shows S lies on no
conic; K1455 D6c (6-arc, two pentagon points equal ⟺ conic-inscribed)
gives that the six pentagon points are pairwise distinct, and by (0)
exactly one of them is INF. det6 of the pentagon Veronese matrix and of
the hexagon itself are additionally machine-checked nonzero (a universal
proof of det6 ≠ 0 is not claimed here; it is tied to the still-open
K1458 residual (a), the closed form of det6).

**(iii) Counts.** INF-free hexagons = 6-subsets of the q+1 points
C ∩ M_d: C(q+1, 6) (q = 8: 84, q = 16: 12376 — exact match with the
exhaustive enumerations). INF-containing: C(q+1, 5) (q = 8: 126,
q = 16: 6188 — match). At q = 4 the hexagon count is 1 and C(5,6) = 0:
no collapse, consistent with the edge case (the unique hexagon contains
both INF and N).

**(iv) Mirror (d = 2).** τ(x,y,z) = (y,x,z) is a collineation with
τ(M_2) = M_{2^(h−1)}, τ(INF) = N, τ(N) = INF, τ(XZ+Y²) = YZ+X² = C
(K1453 Theorem B, K1464 mirror corollary). Pentagon points are
collineation-covariant, so the entire trichotomy transports: for M_2 in
PG(2,2^h), every hexagon has N among its six pentagon points, all six
coincide (at N) ⟺ N ∉ S, and the count of collapsed hexagons is again
C(q+1, 6). (At h = 2, d = 2 = 2^(h−1): both statements hold
simultaneously for the same hyperoval; they are not in conflict — the
q+1-point sections are {P}∪{N} on X²+YZ and {P}∪{INF} on XZ+Y².)

Structural detail of the non-collapsed pentagon sets (machine-observed):
for S = {5 finite + INF} the set is {U, five Wi} (par5 and par4+INF
types of K1464 Theorem PM); for S = {4 finite + INF + N} it is
{INF, Wi, four Wn}. In both, no pentagon point besides the forced one
equals INF, and none equals N in the observed enumerations (q = 8 full
type census: all 126 INF-containing hexagons have type multiset
{INF, W, W, W, W, W}).

## 3. Verification

* probe_k1468.py **8/8 PASS** (S1 conic sections + tangents + nuclei,
  h = 3..7 for both d = 2^(h−1) and d = 2; S2 Lemma BS linear systems on
  the full valid-d grid h = 3..7; N0 q = 4 edge; N1 exhaustive q = 8
  d = 4, all 210 hexagons with full type census; N2 exhaustive q = 16
  d = 8, all 18,564 hexagons; N3 mirror exhaustive q = 8 and q = 16 d = 2;
  N4 stratified samples q = 32/64/128 for d = 2^(h−1) and d = 2;
  N5 all 5-subsets of the conic section collapse at the nucleus,
  q = 4/8/16 exhaustive for both d). ~7 s. 2 runs byte-identical:
  out sha256 `7cb2c612…`.
* verify_k1468.py **4/4 ALL_OK**, fully independent: carryless shift-XOR
  field arithmetic (no log/exp tables), Fermat inverses, second
  primitive irreducible moduli found by runtime search (GF(4) has only
  x²+x+1, disclosed), pentagon computed purely by the conic-nucleus
  route (Veronese RREF fit + polar kernel; no diagonal lines anywhere),
  determinants by bottom-up-pivot elimination. V1 conics + BS kernels
  over second moduli h = 3..5; V2 exhaustive q = 4/8/16 for both d = 8
  (= 2^(h−1)) and d = 2; V3 section collapse; V4 q = 32 samples. ~21 s.
  2 runs byte-identical: out sha256 `7c160e29…`.

### Development bugs disclosed

1. probe: `cross`/`dot` were first written with integer arithmetic
   instead of field multiplication; the q = 4 edge check (N0) caught it
   immediately (diagonal collinearity failed). Fixed to field ops before
   any recorded claim.
2. probe N0: the field global used by the projective helpers was not set
   (local shadowing), mixing a q = 128 field with q = 4 points;
   surfaced as an index error, fixed with a `global` declaration.
3. probe N4: the stratified sampler could append the "other" special
   point twice (duplicate hexagon point), producing a non-arc and a
   degenerate quadrilateral; fixed by excluding it from the sampling
   pool in the 4-finite branch. No claim was recorded before the fix.

## 4. Limitations and residuals

* det6 ≠ 0 for INF-containing hexagons is machine-verified (exhaustive
  q = 8, 16; samples q ≤ 128) but not proven universally here; it is
  exactly the kind of statement the open K1458 residual (a) (closed
  form of the monomial hexagon det6) would settle. Distinctness of the
  six pentagon points IS universal (D6c + non-inscription).
* Lemma BS covers conics through the *affine part plus one nucleus
  point*; sporadic conic 6-subsets of M_d for d ∉ {2, 2^(h−1)} are not
  classified here (K1458 sampling observed none).
* The pentagon points of INF-containing hexagons are identified by
  K1464 Theorem PM types {U, Wi, Wn} but no closed-form simplification
  of Wi/Wn at d = 2^(h−1) is derived.
* Numerical layers cover q ≤ 128 (exhaustive hexagon classification only
  at q = 8 and q = 16); all classification claims for other q are
  proved, not sampled.
