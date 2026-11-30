# K1475 proof notes: complete census of quadrics vs the d=6 monomial curve

Claim status legend: [PROVEN] elementary proof below; [EXACT] finite
complete enumeration by machine (both kits agree); [CHECK] machine-checked
on examples only; [CONJECTURE] observed pattern, no proof.

## Setup

F_q = GF(2^h), q in {8,16,32,64,128}. On the projective plane PG(2,q),

  M_6 = {(t^6, t, 1) : t in F_q} union {INF = (1,0,0), N = (0,1,0)}.

Quadric F = aX^2 + bXY + cXZ + eY^2 + fYZ + g0Z^2, not all zero, up to
scalar. Substituting (t^6, t, 1) gives the polynomial

  g(x) = a x^12 + b x^7 + c x^6 + e x^2 + f x + g0

and [PROVEN, direct substitution]

  k(F, M_6) = #roots(g) + [a==0] (INF) + [e==0] (N).

Since deg g <= 12, k <= 14; in particular k is unbounded in q, unlike the
d=4 case where k <= 8 + 2.

## Case decomposition [PROVEN]

Every quadric has exactly one representative with first nonzero
coefficient equal to 1:

- A: a=1, b!=0 (b-slices b = omega^j, j < gcd(5,q-1))
- B: a=1, b=0, c!=0 (c-slices, j < gcd(6,q-1)) plus the c=0 slice
- C: a=0, b=1 (projective), c-slices {0} and {1} only (see lambda lemma)
- D: a=0, b=0, c=1
- E: a=b=c=0 (e=1 with (f,g0) free; f=1 with g0 free; g0=1)

Totals: (q-1)q^4 + q^4 + q^4 + q^3 + (q^2+q+1) = q^5+q^4+q^3+q^2+q+1,
asserted numerically in every run.

## Lambda lemma [PROVEN]

sigma_l: (X,Y,Z) -> (l^6 X, l Y, Z) is a collineation mapping M_6 to
itself (it fixes the parametrisation: sigma_l(t^6,t,1) = ((lt)^6, lt, 1),
and fixes INF and N). Hence k(F, M_6) = k(F∘sigma_l, M_6). In monic
coordinates F∘sigma_l = l^-12 F(sigma_l(X,Y,Z)) gives

  (b,c,e,f,g0) -> (b l^-5, c l^-6, e l^-10, f l^-11, g0 l^-12),

and in projective b=1 coordinates (dividing by l^7 instead)

  (c,e,f,g0) -> (c l^-1, e l^-5, f l^-6, g0 l^-7).

Consequences used by the census:
- case A: the census count N(b,e,f) is constant on cosets b·image(x^5);
  each coset has (q-1)/gcd(5,q-1) elements, giving multiplier
  s_b = (q-1)/gcd(5,q-1) and gcd(5,q-1) slice representatives.
- case B: same with image(x^6), s_c = (q-1)/gcd(6,q-1).
- case C: c -> c l^-1 is a bijection on F_q^*, so all c!=0 slices have
  equal count: the c=1 slice is censused once with multiplier (q-1).
- case D: (a,b,c)=(0,0,1) fixed projectively, coefficients (e,f,g0) ->
  (e l^-4, f l^-5, g0 l^-6) is a bijection, no multiplier needed.

## Frobenius reduction [PROVEN, with a scope restriction]

Coefficient squaring (a,b,c,e,f,g0) -> (a^2,b^2,c^2,e^2,f^2,g0^2) maps a
quadric to a quadric with the same k (the root set is squared pointwise).
It preserves the census count of any FIXED slice if and only if every
fixed slice coefficient lies in {0,1} (0^2=0, 1^2=1); otherwise the
Frobenius orbit leaves the slice and the count-per-slice is not
invariant. The kit therefore applies the Frobenius pair/triple
canonicalisation (weight = orbit size) only to slices whose fixed
coefficients are in {0,1}:

- case A slice b=1, case B slices c=0 and c=1, case C slices c=0 and c=1,
  case D, and all full-census branch prefixes (a,b,c,e each 0 or 1);
- the exceptional slices (q=16 case A b-reps omega^1..omega^4; q=16 and
  q=64 case B c-reps beyond c=1) are censused with the full (e,f) loop and
  no Frobenius filter. This restriction was a bug fix during development:
  an earlier draft applied the filter unconditionally, which is invalid
  because squaring maps b to b^2, changing the slice.

Grid-vs-cell symmetry note: within a fixed (e,f) the per-cell counts are
NOT Frobenius-symmetric ((c,g0) -> (c^2,g0^2) also moves (e,f)); the kit
reads every cell of canonical (e,f) rows. An attempted canonical-cell-read
optimisation was discarded for exactly this reason.

## Census algorithms [EXACT]

- grid census (case A, and the full census): with (a,b,e,f) fixed the
  root condition is linear in (c,g0): g0 = R(x) ^ c·x^6 for each root
  candidate x != 0; each x marks q cells, one per c; the cell counter
  value is #roots of that cell's quadric. k = hits + [g0==0] + [e==0]
  (+ [a==0] in the full census).
- tally census (cases B, C, D, E): only g0 free; a q-counter tallies
  per-g0 root counts. k = hits + [g0==0] + [e==0] + [a==0].
- extraction thresholds: cells with hits >= thr are located with
  list.index scans; thr = 5 - kf (grid, kf = [a==0]+[e==0]) and
  thr = 4 - inf_flag (tally), which are exactly the thresholds below
  which k >= 6 is impossible. k >= 8 solution tuples are stored
  (capped, overflow flagged).

Completeness: the full census enumerates every projective quadric exactly
once (canonical triples (b,c,e) under Frobenius with orbit weights,
sums asserted equal to q^5+q^4+q^3+q^2+q+1). The family census enumerates
every projective quadric exactly once via case x slice x orbit weights;
its exact agreement with the full census at q = 8, 16, 32, 64 (per-k
histogram AND per-type k>=6 table) is asserted on every run. At q=128
only the family census was run (the full census would be ~4e12 quadrics).

## Quadric type [PROVEN, char-2 specifics]

The polar matrix [[0,b,c],[b,0,f],[c,f,0]] is alternating, so its rank is
0 or 2. Rank 0 iff b=c=f=0, and then F = l^2 for a linear form l
(Frobenius is surjective): double line. Otherwise the radical is the
point nu = (f,c,b) and Q(nu) = F(nu) = a f^2 + e c^2 + g0 b^2 + bcf.
- Q(nu) != 0: the nucleus is off the quadric; {F=0} is a conic with q+1
  points, no 3 collinear (type `conic`).
- Q(nu) = 0: degenerate; {F=0} is a line pair (2q+1 points) or, when the
  transverse binary form is anisotropic, the single point nu (type
  `line_pair` in the JSONs, following K1469/K1472/K1474). For k >= 2 the
  zero set has at least 2 points, so every k>=6 quadric of this type is a
  genuine line pair.

The verify kit classifies by counting projective zeros (q+1 -> conic,
2q+1 or 1 -> degenerate, polar rank 0 -> double line), an independent
route, and cross-checks the closed form on random samples plus every
worked example. Development bug found by this route: an early draft of
the point-counting checker evaluated the X^2 term as aX instead of aX^2.

## tau-mirror [PROVEN]

tau: (X,Y,Z) -> (Y,X,Z) maps M_{d'} to M_6 where d' = 6^{-1} mod (q-1),
because tau(t^{d'}, t, 1) = (t, t^{d'}, 1) = (s^6, s, 1) with s = t^{d'}
(using 6 d' = 1 mod q-1, plus t=0). Hence

  k(F, M_6) = k(F∘tau, M_{d'}),

with INF and N exchanged. In coefficients F∘tau has
(a,b,c,e,f,g0) -> (e,b,f,a,c,g0). This requires gcd(6,q-1)=1, i.e. q in
{8,32,128} among our fields; q=16 and q=64 are excluded (gcd = 3), and no
mirror fields appear in their outputs. d' values: q=8: 6 (M_6 itself,
the curve is tau-symmetric there), q=32: 26, q=128: 106.
[CHECK] verified on all worked examples of q=8/32/128.

## Results [EXACT, both kits]

k(F, M_6) over ALL projective quadrics (full census; family at q=128):

- q=8 (37449 quadrics): k-hist {0:9899, 1:13825, 2:9584, 3:2880, 4:1134,
  5:126, 9:1}. The unique k=9 quadric is the conic XY+Z^2; M_6 has
  9 points and equals this conic's point set (t^6 = t^-1 at q=8).
- q=16 (1118481): k>=6 {6:809, 7:361, 8:93, 9:15, 11:3}; typed k=6:
  conic 210, line_pair 596, double_line 3; all k>=7 quadrics are line
  pairs; max k = 11.
- q=32 (34636833): k>=6 {6:16368, 7:1023, 8:930}, ALL conics (matches
  K1469 exactly); no degenerate quadric with k>=6; max k = 8.
- q=64 (1090785345): k>=6 {6:530922, 7:145992, 8:59787, 9:639, 10:945,
  11:1008, 12:1008}; typed k=6: conic 417186 / line_pair 113673 /
  double_line 63; k=9: 261 conics + 378 line pairs; k=10: 945 line pairs;
  k=11: 63 conics + 945 line pairs; k=12: 1008 line pairs; max k = 12.
- q=128 (family census, complete): k>=6 quadrics are ALL conics:
  {6:17513300, 7:2429637, 8:376047, 9:27940, 10:4445}; ZERO degenerate
  quadrics with k>=6; max k = 10.

Frobenius orbit stats of k>=8 solutions per Frobenius-closed slice are in
`out/probe_k1475.json`; orbit expansion equals the lambda-weighted count
exactly on every closed slice (asserted in both kits). At q=128 all
k>=8 orbits have full size 7.

## Observations and conjectures

- [EXACT, arc_test.py] the degenerate-quadric pattern is explained by
  secancy: for odd h (q=8/32/128) the affine part of M_6 has ZERO
  collinear triples (complete enumeration), and lines through INF or N
  meet M_6 in at most 2 points (INF-lines: one affine point
  t = -gamma/beta; N-lines X=cZ: gcd(6,q-1)=1 affine points for odd h).
  Hence M_6 is an arc for h in {3,5,7}, so every line is at most
  2-secant, a line pair meets M_6 in at most 4 points and a double line
  in at most 2: k>=6 degenerate quadrics are impossible, matching the
  census (zero degenerate k>=6 at q=8/32/128). For even h (q=16/64) the
  affine part has collinear triples (35 at q=16, e.g. t=1,6,7; 1281 at
  q=64, e.g. t=1,2,6), N-lines are 4-secant (N plus 3 affine points),
  and the census shows degenerate quadrics up to k=11/12.
  [CONJECTURE] M_6 is an arc for EVERY odd h (verified h=3,5,7; the
  collinearity condition is the alternating form
  D = t1^6(t2+t3) + t2^6(t3+t1) + t3^6(t1+t2) = 0; a proof via symmetric
  functions is the natural next task for the fast lane).
- [CHECK] XOR-closure of the shifted root set (the d=4 Theorem F
  phenomenon for the b=0 family) FAILS on all 54 d=6 examples; no naive
  generalisation. A typed structural analysis of the k=9/10/11/12
  sporadics at q=64/128 is open.
- [CONJECTURE] the sporadic high-k counts (q=64: 945 = 15*63 line pairs
  at k=10 and 1008 = 16*63 at k=12; 63 = 2^6-1 recurring) suggest an
  orbit structure under q=64-only symmetries; unexplained.

## Development bugs (disclosure)

1. Unconditional Frobenius filter on non-{0,1} slices (invalid, fixed:
  full loops for exceptional slices).
2. Canonical-cell-read optimisation (invalid: per-cell counts are not
  Frobenius-invariant at fixed (e,f); discarded).
3. Mirror key tuple order: (e,b,f,a,c,g0), not (e,b,g0,a,c,f); caught by
  the S5 mirror assertion at q=8 (k=9 quadric is tau-symmetric, and the
  wrong key gave k=4).
4. Orbit coordinate extraction used the flattened solution format on
  slice-local solutions (IndexError; fixed).
5. Verify point-counting checker evaluated aX^2 as aX (caught by random
  sample classification).
6. Case E sub-branch k value: x+g0 has exactly one root, so k=3 for all
  g0 (an early draft added a spurious [g0==0] term).
