# collapse-general — Theorem CG: universal classification of k-ladder collapse points

Session: s11 fast lane 1005z, 2026-12-19. Kit: `collapse-general-1005z-20261219`.
Generalizes the per-k collapse theorems COLLAPSE6 (K2655/K2657),
COLLAPSE7 (K2658) and COLLAPSE8 (K2660) into ONE theorem valid for ALL k.
All exact computation is Python int / Fraction; float arithmetic is
discovery-only and is labeled as such.

## 0. Model and ground truth

Same model as K2655/K2658 (Corollary Tka, K2649): for integer k >= 1 and
real t > 1, put phi = arctan(1/t) in (0, pi/4), R = (t^2+1)^k, and

    z_r = (t-i)^(k+r) (t+i)^(k-r) = R * exp(-2 i r phi),   r = 0..k.

Points (4k+2 in total, on the circle of radius R):
- rung 0 (z_0 = R real): 2 points (0, +-R);
- rung r >= 1: 4 points (+-x_r, +-H_r), H_r = Re z_r, x_r = Im z_r
  (angles +-2r phi and pi +- 2r phi; 4 distinct positions unless z_r is
  real or imaginary).

    W = min over 5-subsets of max(xspan, yspan);
    D = min over 5-subsets of max(uspan, vspan), u = x-y, v = x+y.

Winner size is the game-fixed 5 (see Remark 1 for general q).
"Collapse" means W(t) = D(t) = 0.

## 1. Theorem CG (hand proof, universal over real t > 1 and all k >= 1)

**W(t) = D(t) = 0  iff  t = cot(pi*a/b) with gcd(a,b) = 1,
1 <= a < b/4 and 2D <= k, where D = b/gcd(b,2)**
(i.e. b even and b <= k, or b odd and b <= k/2).

### Lemma 1 (when do rungs share positions)

For rungs r, r' >= 0 the position sets of rung r and rung r' intersect
iff (r +- r') phi = 0 (mod pi/2). Moreover:

- rungs r, r' >= 1 with r = r' (mod D) have z_r = z_{r'} (identical
  4-point sets); r = -r' (mod D) gives the same 4 positions as a set;
- rung r >= 1 hits rung 0's positions (0, +-R) iff D | r;
- rung r >= 1 is degenerate (z_r real, points (0,+-R) x2 each) iff D | r;
  (z_r imaginary, points (+-R,0) x2 each) iff 4|b and r = D/2 (mod D).

*Proof.* Positions of rung r >= 1 are the angles
{2r phi, -2r phi, pi+2r phi, pi-2r phi} (mod 2pi); rung 0 has {0, pi}.
Intersection means 2(r +- r') phi = 0 or pi (mod 2pi), i.e.
(r +- r') phi = 0 (mod pi/2). With phi = pi*a/b, gcd(a,b) = 1:
(r +- r') phi = 0 (mod pi/2) iff b | 2(r +- r') iff D | (r +- r').
z_r = z_{r'} needs 2(r-r') phi = 0 (mod 2pi), i.e. b | (r-r'), which is
implied by D | (r-r'). z_r real iff 2r phi = 0 (mod pi) iff D | r.
z_r imaginary iff 2r phi = pi (mod 2pi) iff 4ra = b (mod 2b); the left
side is 0 (mod 4), so b = 0 (mod 4) is necessary, and then ca = D/2
(mod D) for c = r mod D, which with a odd means c = D/2 (mod D). QED.

### Lemma 2 (collapse forces a lattice phi with small b)

If W = D = 0 then phi/pi = a/b (lowest terms) with b <= 4k.

*Proof.* W = 0 iff some 5-subset has x-span = y-span = 0, i.e. iff some
position carries multiplicity >= 5 (5 coincident points); D = 0 is the
same statement in the 45-degree frame, so W = D = 0 iff max position
multiplicity >= 5. (Both W, D >= 0 always; a 5-fold point makes both 0.)
Multiplicity >= 5 needs two distinct occurrences to coincide, which by
Lemma 1 forces (r +- r') phi = m pi/2 with 1 <= r +- r' <= 2k, so
phi/pi = m/(2(r+-r')) and the reduced denominator b divides 2(r+-r'),
hence b <= 2(r+-r') <= 4k. QED.

### Lemma 3 (class decomposition and the multiplicity formula)

Fix phi = pi*a/b, gcd(a,b) = 1, 0 < a/b < 1/4, D = b/gcd(b,2).
Partition rungs 1..k by the pair {c, D-c}, c = r mod D. Then:

- class 0 (D | r): every member rung adds 2 to EACH of (0,+R), (0,-R);
  together with rung 0 (which adds 1 to each):
      mult(0, +-R) = 1 + 2*floor(k/D);
- class D/2 (exists iff 4|b): every member rung adds 2 to EACH of
  (+R, 0), (-R, 0):
      mult(+-R, 0) = 2 * N_{D/2},  N_{D/2} = #{r in [1,k] : r = D/2 mod D};
- generic class {c, D-c} (1 <= c < D, 2c != D): all member rungs share
  the SAME 4 distinct positions, each member adding 1 to each:
      mult(each of the 4 positions) = N_c = #{r in [1,k] : r = +-c mod D};
- positions of different classes are disjoint.

*Proof.* Lemma 1: r = +-r' (mod D) iff the position sets coincide (as
sets), and r = r' (mod D) makes them identical multisets rung-by-rung.
Degenerate rungs land exactly on the axis positions as stated (real on
(0,+-R), imaginary on (+-R,0)); within one degenerate rung the 4 sign
combinations pair up, giving weight 2 per position. Generic rungs have
4 distinct positions (z_r neither real nor imaginary by Lemma 1), and
two generic rungs of the same class have identical position sets: for
r = r' (mod D) the angles are equal mod 2pi; for r = -r' (mod D) the
angle sets {+-2r phi, pi+-2r phi} and {+-2r' phi, pi+-2r' phi} coincide
because 2(r+r') phi = 0 (mod pi). Cross-class coincidence would again
force (r+-r') phi = 0 (mod pi/2) with r, r' in different classes, i.e.
D | (r+-r'), contradiction. QED.

### Proof of Theorem CG

(<=) Let t = cot(pi*a/b), gcd(a,b)=1, 1 <= a < b/4, 2D <= k. Then
floor(k/D) >= 2, so by Lemma 3 mult(0,+-R) = 1+2*floor(k/D) >= 5: some
position carries 5 coincident points, so W = D = 0 (Lemma 2 direction
"5-fold point => W = D = 0"; a 5-subset of coincident points has zero
span in every frame).

(=>) Let W = D = 0. By Lemma 2, phi/pi = a/b with b <= 4k; t > 1 gives
0 < a/b < 1/4, i.e. 1 <= a < b/4. By Lemma 3 the maximum multiplicity is

    M(k) = max( 1 + 2*floor(k/D),  [4|b] * 2*N_{D/2},  max_c N_c ).

If k < 2D then floor(k/D) <= 1 (class 0 gives <= 3); the class-D/2
members in [1,k] with k <= 2D-1 are at most D/2 and 3D/2, so 2N_{D/2}
<= 4; and a generic class {c, D-c} has at most the 4 members
c, D-c, D+c, 2D-c in [1, 2D-1] (the next candidate 2D+c exceeds
2D-1), all distinct since 1 <= c < D, so N_c <= 4. Hence M <= 4 < 5:
no position is 5-fold, contradicting W = D = 0. Therefore k >= 2D. QED.

### Corollary A (explicit multiplicity formula)

At t = cot(pi*a/b) the full position multiset of the 4k+2 points is
given in closed form by Lemma 3 (class 0: two axis positions of
multiplicity 1+2*floor(k/D); if 4|b two axis positions of 2*N_{D/2};
one generic class per pair {c, D-c} with members, contributing 4
positions each of multiplicity N_c). Machine-checked as a MULTISET
identity against the exact census for all 11,546 candidate (k, a, b)
with k = 1..30, b <= 4k (mode crosscheck, `multiset_equal`).

### Corollary B (monotonicity)

The collapse set C_k = {t > 1 : W = D = 0} is increasing in k:
C_k subset C_{k+1}, because the condition 2D <= k is monotone in k.
Every position multiplicity is nondecreasing in k.

### Corollary C (first appearance)

For fixed (a,b) the first collapse happens at k* = 2D = b (b even) or
2b (b odd). At k = 2D the maximum is attained ONLY at (0, +-R) with
multiplicity EXACTLY 5, contributed by rungs {0, D, 2D} (rung 0: +1,
rungs D and 2D: +2 each). Machine-checked for all 275 first-appearance
rows (mode firstk: k*(b) = 2D, mult exactly 5, position (0,+-R)).

### Corollary D (rational t never collapses)

If t is rational (t > 1) then W(t) > 0 and D(t) > 0 for EVERY k: by
Olmsted's theorem (1945) the only rational values of tan at rational
multiples of pi are 0 and +-1; tan phi = 1/t is rational in (0,1), so
phi/pi is irrational; then no two rung positions coincide at all
(Lemma 1 has no solution with r +- r' >= 1), all 4k+2 points are
distinct and every multiplicity is 1. In particular the collapse
points are a model-only phenomenon: the integer game positions
(t rational, K2649/Tka) never collapse. This is the universal version
of the k=6/k=7 remark (K2655/K2658).

### Corollary E (t = 1 boundary)

At t = 1 (phi = pi/4, the excluded boundary) the rungs split by
parity: r odd gives z_r imaginary (positions (+-R,0), weight 2 each),
r even gives z_r real (positions (0,+-R), weight 2 each), so
mult(+-R,0) = 2*ceil(k/2), mult(0,+-R) = 1 + 2*floor(k/2), and the
maximum is k+1 (attained at (+-R,0) for k odd, at (0,+-R) for k even).
Note a/b = 1/4, b = 4, D = 2: the boundary value 2D = 4 <= k matches
the collapse schedule "collapse iff k >= 4" continuously from outside
the open domain. Machine-checked k = 1..30 (mode published,
`t1_boundary`).

### Corollary F (TIE-factor roots are scheduled collapse points)

Every root t > 1 of an elementary TIE factor, i.e. of Re((t+i)^n),
Im((t+i)^n) or t*Im((t+i)^n), is a collapse point of the ladder at
k = 2D(b) <= 4n, where b is the cot denominator of t.

*Proof.* With t = cot(phi), Re((t+i)^n) = cos(n phi)/sin^n(phi) and
Im((t+i)^n) = sin(n phi)/sin^n(phi) (cot lemma, K2656/K2657). Roots
with t > 1 (phi < pi/4): cos(n phi) = 0 gives phi = (2j+1)pi/(2n),
sin(n phi) = 0 gives phi = j*pi/n; in both cases t = cot(pi*a/b) with
a/b < 1/4 in lowest terms and b <= 2n. By Theorem CG, t is a collapse
point exactly from k = 2D(b), and 2D(b) <= 2b <= 4n. QED.

Consequences (all previously published exchange/boundary
identifications are instances):
- k=6: sigma_6 = cot(pi/11) (K2657) collapses from k = 22;
- k=7: cot(5pi/24), cot(3pi/22), cot(pi/13) (K2658) collapse from
  k = 24, 22, 26;
- k=9: cot(7pi/32), cot(3pi/28), cot(pi/17) (K2663) collapse from
  k = 32, 28, 34;
- k=4/5 map boundaries sqrt3 = cot(pi/6), 1+sqrt2 = cot(pi/8),
  2+sqrt3 = cot(pi/12), sigma_1 = cot(3pi/16), tau = cot(pi/16)
  collapse from k = 6, 8, 12, 16, 16.

What REMAINS an observation (Remark 2) is the converse direction: that
the failure-map boundaries and exchange points encountered so far are
all TIE-factor roots (elementary). Corollary F only needs the root
property, which is exact in every published case.

## 2. Remark 1 (winner-size-q generalization; machine-supported)

For winner size q (W_q = min over q-subsets of max(xspan, yspan),
D_q analogous), collapse_q means "some position has multiplicity >= q".
Lemma 3 gives the exact threshold

    k*_q = ceil((q-1)*D/2)   for every q >= 2:

- q odd: reached by the class-0 positions (0,+-R),
  1 + 2*floor(k/D) >= q iff k >= ((q-1)/2) * D;
- q even, 4|b: reached by the class-D/2 positions (+-R,0),
  2*N_{D/2} >= q iff k >= (q/2 - 1)*D + D/2 = (q-1)*D/2;
- q even, D odd: reached by the central generic class c = (D-1)/2
  (pairs ((2j+1)D-1)/2, ((2j+1)D+1)/2), the q/2-th pair ending at
  ((q-1)D+1)/2 = ceil((q-1)*D/2).

Machine support (mode qgeneral, exact census): the closed-form maximum
M(k) matches the census for 1,660 (a,b,k) instances (b in
{5,...,30}, all valid a, k <= 6D+1), and k*_q = ceil((q-1)D/2) holds
for all 308 (a,b,q) with q = 2..12. q = 5 recovers Theorem CG.

## 3. Remark 2 (the collapse pool contains the published special values)

Theorem CG schedules every cot(pi*a/b) into the ladder at k = 2D(b).
Cross-identifications with published maps (all exact):

- sqrt(3) = cot(pi/6): k=4/k=5 failure-map boundary (K2652) AND the
  first collapse point (k = 6, COLLAPSE6) AND the k=7 isolated point
  (COLLAPSE7).
- 1+sqrt(2) = cot(pi/8): k=4/k=5 map boundary, collapse from k = 8
  (COLLAPSE8).
- 2+sqrt(3) = cot(pi/12): k=3/k=4/k=5 map boundary, collapse from
  k = 12.
- **NEW (this kit, exact machine identification)**: the k=4/k=5
  failure-map "twin boundaries" of the O8 factor (K2651/K2652) are
    sigma_1 = (sqrt2-1) + sqrt(4-2 sqrt2) = cot(3 pi/16),
    tau     = (1+sqrt2)   + sqrt(4+2 sqrt2) = cot(pi/16),
  both collapse points from k = 16. Identification protocol: exact
  tower arithmetic in Q(sqrt2, sqrt(4-+2 sqrt2), i) verifies
  (P) Im((t+i)^16) = 0, (O) (t+i)/(t-i) has exact order 16 (so
  gcd(j,16) = 1), (M) q_+(sigma_1) = 0 / q_-(tau) = 0 with
  q_+ = t^4+4t^3-6t^2-4t+1, q_- = t^4-4t^3-6t^2+4t+1 (the O8 factors of
  K2651), plus the float pin |t - cot(3 pi/16)| < 1e-12 (candidates
  cot(j pi/16), j odd, are separated by >> 1e-6). The tower is a field
  (4-+2 sqrt2 is not a square in Q(sqrt2)), so all exact checks
  transfer to the embedded real numbers.
- The three k=7 exchange points (K2658) are future collapse points:
  cot(5 pi/24) from k = 24, cot(3 pi/22) from k = 22, cot(pi/13)
  from k = 26; and the three k=9 exchange points (K2663, parallel
  run) likewise: cot(7 pi/32) from k = 32, cot(3 pi/28) from k = 28,
  cot(pi/17) from k = 34.

The forward direction of the pool statement is now a theorem:
Corollary F shows every TIE-factor root t > 1 is a scheduled collapse
point (k = 2D(b) <= 4n). What remains an observation is that the
failure-map boundaries and exchange points encountered so far are all
TIE-factor roots (elementary), i.e. that the maps draw their special
values from the same countable pool {cot(pi a/b)}; a structural
theorem for that converse direction is a long-lane question.

## 4. Remark 3 (collapse set sizes; counting formula)

|C_k| = sum over b with 2D(b) <= k of #{a : 1 <= a < b/4, gcd(a,b)=1}
(b even: b <= k; b odd: b <= k/2). Sizes k = 1..24:
0,0,0,0,0, 1,1,2,2,4, 4,5,5,8,8, 10,10,13,13,15, 15,20,20,22
(each value doubled because k = 2D and k = 2D+1 share the schedule;
machine-checked against the census, mode predictions).

## 5. Machine verification protocol (mode `all`, deterministic)

`scripts/collapse_general.py` (stdlib only, int/Fraction arithmetic):

1. `selftest`: tower arithmetic vs float spot checks; published k=7
   structure reproduction (class {0,3,6} mult 5 at sqrt3, generic
   {1,2,4,5,7}, total 30, t=1 boundary 8 = k+1).
2. `crosscheck` (main check, BOTH directions): for k = 1..30 and ALL
   candidates b <= 4k (11,546 (k,a,b) instances): exact integer
   multiplicity census (exponents m mod 4b, rung r >= 1 contributing
   m = b-+4ra, +2b; rung 0 contributing m = b, 3b) vs the closed-form
   class decomposition: full MULTISET equality of position
   multiplicities, max equality, total = 4k+2, collapse agreement
   (census max >= 5) == (formula 2D <= k). all_ok = true.
3. `published`: k=6 collapse set = {sqrt3}, k=7 = {sqrt3}, k=8 =
   {sqrt3, 1+sqrt2} reproduce COLLAPSE6/7/8 exactly; k=7 class
   structure matches K2658 (mult 5 on {0,3,6}, 4 generic classes,
   total 30; t=1 boundary 8). Exact radical identifications
   (tower arithmetic + order check + float pin): sqrt3 = cot(pi/6),
   1+sqrt2 = cot(pi/8), cot(pi/10) = sqrt(5+2sqrt5),
   cot(pi/5) = sqrt(25+10sqrt5)/5, cot(pi/12) = 2+sqrt3, and the NEW
   sigma_1 = cot(3pi/16), tau = cot(pi/16) (with q_+/q_- minpoly
   checks tying them to K2651/K2652). radical_all_ok = true.
4. `firstk`: all 275 first-appearance rows: k*(b) = 2D, multiplicity
   exactly 5, position (0,+-R). all_ok = true.
5. `numeric` (independent third path): representative-point
   clustering in float for 790 (k,t) instances agrees with the
   classification. all_ok = true.
6. `qgeneral`: Remark 1 support (1,660 mult checks + 308 k*_q
   checks). all_ok = true.
7. `predictions`: collapse sets and sizes for k = 1..24 with radical
   annotations; k=9 = {sqrt3, 1+sqrt2} (the k9prelim 1130z
   prediction), k=10 adds cot(pi/10), cot(pi/5), k=12 adds 2+sqrt3,
   k=16 adds sigma_1, tau, k=22/24/26 add the k=7 exchange points.
   INDEPENDENT CONFIRMATION: the parallel k9prelim run (K2663, closed
   1130z) derived COLLAPSE9 = {sqrt3, 1+sqrt2} from a different code
   path, and its observed structure at sqrt3 (multiplicity 7 on the
   axis, rungs {0,3,6,9}) matches the class formula 1+2*floor(9/3) = 7
   of Lemma 3 exactly.
8. Determinism: all 7 output JSONs byte-identical across fresh
   reruns (verified twice in this session).

## 6. Own bug disclosure

- The first version of the radical minpoly check evaluated q_+ at the
  FORMAL square-root generator g2 of the tower (g2^2 = t2). That
  checks "BOTH signs of sqrt(t2) are roots of q_+", which is too
  strong: -sigma_1 is not a root of q_+ (q_+(g2) != 0 while
  q_+(sigma_1) = 0 numerically), so the check failed. Fix: evaluate
  at the EXPLICIT element t = -1+g0+g1 (sigma_1) / 1+g0+g1 (tau)
  over the generator tower; all checks then pass. The P/O checks
  (P_b root, z-order) are sign-insensitive (P_b(-X) = +-P_b(X),
  1/z has the same order as z), so they were valid in both versions.
- check.py / build.py / unittest not run (no repo checkout in this
  environment; disclosed per AGENTS.md convention, as in K2658).

## 7. Limitations

- Theorem CG is about the t-normalized MODEL (Tka, K2649), not about
  integer game positions; by Corollary D integer positions (rational
  t) never collapse, so CG sharpens the model-side picture only.
- The failure-map structure (C6/C7/C8 intervals, exchange points) is
  NOT classified here; CG only locates the W = D = 0 points. The
  observation in Remark 2 (TIE roots = future collapse points) is
  finite-supported, not a theorem.
- k7full/k8full (universal C7/C8 machine proofs) and 11x11 remain
  with the long lane; Lemma 1/3 (mod-D class structure) is available
  to them as a structural lemma.
- Lean formalization not done.
