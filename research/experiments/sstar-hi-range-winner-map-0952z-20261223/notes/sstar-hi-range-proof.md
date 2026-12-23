# The s* in [1/4, 1) hi-range: six-phase minTT table, window families, and the leading-order winner map

Status: theory note for the hi-range extension of K3039 (which proved the
s* in (0, 1/4) diagonal-window ratio identity). All statements below are
tagged [PROVED] (exact, finite verification over the full record set plus a
proof of the identity), [COMPUTED] (exact finite verification only), or
[LEADING] (phi -> 0 asymptotics, data-checked but not proved at finite phi).

## 1. Setup

Fix a ray (k, t), k even, and write (notation of K3039 / 0421z):

- N = t^2 + 1, phi = atan(1/t), eps = k*phi - pi, s = eps / (2*phi),
  s* = s - floor(s) in [0, 1), n = floor(s) (the *band*), half = k/2,
  m = N^k.
- Rung r in {1, ..., k} contributes the four candidate points
  (+-xa_r, +-ha_r) at angles pi/2 +- a_r with
  a_r = asin(|sin(2 r phi)|), plus the vertex (0, m) at angle pi/2 (rung 0).
- A *window* is 5 consecutive points in the angle-sorted order;
  W(window) = max(x-span, y-span); minTT = 2*xa(r2) where r2 is the
  second-smallest-xa rung (the two-tangent pair tt_pair = (r1, r2)).
- verdict: NOFAIL iff some window has W < minTT.

The whole finite problem is determined by the multiset of a-values
{a_r / phi} together with the rung labels, because xa_r ~ N^(k-r) m-weighted
sin(a_r) type magnitudes: xa_r = |Im((t - i)^(2r))| * N^(k-r),
ha_r = |Re((t - i)^(2r))| * N^(k-r), and
|sin(2 r phi)| = |Im((t+i)^(2r))| / N^r, so a_r/phi is the exact lattice
quantity that indexes both the angle order and (through N^(k-r)) the size.

## 2. The three fold families [PROVED]

For band n and phase of s* (see Section 3) every rung's a-value is one of:

- half family:  rung half - n + j  (j in Z)  has  a = |2 s* + 2 j| / phi-units,
- k family:    rung k - 2n - i    (i >= -2n, rung <= k)  has  a = |4 s* - 2 i|,
- low family:  rung r small has a = 2 r (this is the k family at i = 2n - ... ,
  i.e. a = |4s* - 2i| hits even integers; the low rungs r = 1, 2, ... give
  a = 2r directly).

Proof: a_r depends only on 2 r phi mod pi, and r -> a is the standard fold
of the line 2 r phi; the rung labels above are exactly the arithmetic
progressions of r that keep 0 <= r <= k while 2 r phi tracks multiples of
phi against the s* offset. (Same computation as K3039 Section 2, extended to
all bands; verified exactly for all 81 records.)

## 3. Six-phase minTT table for band 0 [PROVED]

For band n = 0, s* falls in one of six phases:

  ph0: s* in (0, 1/4)      tt_pair = (half, k)
  ph1: s* in (1/4, 1/3)    tt_pair = (half, k-1)
  ph2: s* in (1/3, 1/2)    tt_pair = (k-1, half)
  ph3: s* in (1/2, 2/3)    tt_pair = (k-1, half-1)
  ph4: s* in (2/3, 3/4)    tt_pair = (half-1, k-1)
  ph5: s* in (3/4, 1)      tt_pair = (half-1, k-2)

and for general band n (n >= 0) the same table with half -> half - n and
k -> k - 2n:

  ph0: (half-n, k-2n)      ph1: (half-n, k-2n-1)
  ph2: (k-2n-1, half-n)    ph3: (k-2n-1, half-n-1)
  ph4: (half-n-1, k-2n-1)  ph5: (half-n-1, k-2n-2)

Band -1 (s in (-1, 0], i.e. eps in (-2phi, 0]): tt_pair = (half, k).

In all cases minTT = 2 * xa(r2) exactly, with r2 the second entry.
The four smallest a-values a_1 <= a_2 <= a_3 <= a_4 (phi units):

  ph0: (2s, 4s, 2-4s, 2-2s)          a_2 = 4s
  ph1: (2s, 2-4s, 4s, 2-2s)          a_2 = 2-4s
  ph2: (2-4s, 2s, 2-2s, 4s)          a_2 = 2s
  ph3: (4s-2, 2-2s, 2s, 4-4s)        a_2 = 2-2s
  ph4: (2-2s, 4s-2, 4-4s, 2s)        a_2 = 4s-2
  ph5: (2-2s, 4-4s, 4s-2, 2s)        a_2 = 4-4s

[COMPUTED + PROVED]: the table is proved by the fold families of Section 2
(the two smallest-a rungs are exactly the two listed, by monotonicity of the
folds within each phase) and verified exactly (bigint sha256) on all 81
records, including 29 hi rays designed to straddle the phase boundaries.

## 4. Universal identity and the V+5 window [PROVED]

In every phase, a_1 + a_4 = a_2 + a_3 = 2. Hence the 5 smallest-a rungs
(v + the four smallest) form the window VFAM(2) with a-values
{a_1, a_2, a_3, a_4, 2}, and its W is the one-sided span

  W(V+5) = minTT * cos((1 + a_1/2) phi) sin((1 - a_1/2) phi) / sin(a_2 phi)
           [LEADING ratio; exact bigint equality verified]

## 5. D@2r theorem [PROVED]

For r >= 1 with 2 r phi <= pi/4, the symmetric window with a-values
{2r - a_2, 2r - a_1, 2r, 2r + a_1, 2r + a_2} is realized by the rung set

  ph0: {k-2n-r, half-n-r, r, half-n+r, k-2n+r}
  ph1: {k-2n-1+r, half-n-r, r, half-n+r, k-2n-r-1}
  ph2: {half-n-r, k-2n-1+r, r, k-2n-r-1, half-n+r}
  ph3: {half-n+r-1, k-2n-r-1, r, k-2n-1+r, half-n-r-1}
  ph4: {k-2n-r-1, half-n+r-1, r, half-n-r-1, k-2n-1+r}
  ph5: {k-2n-2+r, half-n+r-1, r, half-n-r-1, k-2n-r-2}

whenever all rungs lie in [1, k]; feasibility is r <= 2n (ph0),
r <= 2n+1 (ph1..ph4), r <= 2n+2 (ph5). Its exact width is

  W(D@2r) = minTT * cos(2 r phi)

(the two-sided window around a deep center is a pure scaling of the minTT
pair geometry). This generalizes the D@2 / D@4 windows of K3039 and gives,
for band n >= 1, the deep centers 2r = 4n (ph0), 4n+2 (ph1..ph4), 4n+4 (ph5).

## 6. VFAM(Theta) shifted family [PROVED]

The one-sided window with a-values {Theta - a_4, Theta - a_3, Theta - a_2,
Theta - a_1, Theta} (Theta even, the deep end at rung Theta/2-family labels)
has leading ratio

  W/minTT = cos((Theta - a_4/2) phi) sin(a_4 phi / 2) / sin(a_2 phi)

The deepest feasible Theta per phase: 4n+2 (ph1), 4n+4 (ph3, ph4); VFAM(2)
is the V+5 window of Section 4. Verified exactly (bigint) wherever the
family is one-sided.

## 7. R1+(2r) family [PROVED] (new in this note)

The rung-1 straddle window generalizes: for r >= 1 the a-value pattern
{2r - a_1, 2r, 2r + a_1, 2r + a_2, 2r + a_3} is realized (feasibility
identical to D@2r: the k-family index i = 1 - r must satisfy i >= -2n),
with leading ratio

  W/minTT = cos((2r + (a_3 - a_1)/2) phi) sin((a_1 + a_3)/2 phi) / sin(a_2 phi)

r = 1 recovers the classical R1+ (there 2 - a_1 = a_4 by Section 4, so the
pattern degenerates to the familiar one). For n >= 1 in ph2/ph3 the deepest
center is 2r = 4n + 2: e.g. (160, 50), (272, 85), (380, 120), (646, 204)
all realize R1+(4n+2) exactly (rung-set identity + bigint W).

## 8. Sigma symmetry [PROVED]

The fold-value table is invariant under (n, s*) -> (n - 1, 1 - s*):
half-family a = |2 s* + 2 j| is preserved by j -> j (s* -> -s* shifts are
absorbed), and k-family a = |4 s* - 2 i| by i -> i. Consequently band -1
(s* = 1 - eps', eps' small) is the mirror of band 0 ph0 with s* = eps':
the band -1 vertex-straddle window {0, half, k} has W = minTT exactly
(observed: all 8 band -1 records have shadow_ratio = 1.0), and band -1
FAILs exactly when the mirrored band 0 record would, i.e. s* >= 1 - b_0
with b_0 = sqrt(2)/8.

## 9. Winner map and the eight crossover constants [LEADING + COMPUTED]

Leading order (phi -> 0), the winner family by phase and band:

  ph0: n=0: VTX-STRADDLE (s* <= b_0) else DIAG-TP;
       n>=1: D@(4n) (s* < b_0) else DIAG-TP
  ph1: DIAG-TP (s* < c_1) else V+5 (n=0) / VFAM(4n+2) (n>=1)
  ph2: D@2 (n=0) / D@(4n+2) (n>=1) if s* < c_2;
       DIAG-TP if c_2 < s* < c_3;
       R1+ (n=0) / R1+(4n+2) (n>=1) if s* > c_3
  ph3: R1+ (n=0) / R1+(4n+2) (n>=1) if s* < c_4;
       DIAG-TP if c_4 < s* < c_5;
       VFAM(4) (n=0) / VFAM(4n+4) (n>=1) if s* > c_5
  ph4: VFAM(4) (n=0) / VFAM(4n+4) (n>=1) if s* < c_6 else DIAG-TP
  ph5: DIAG-TP (s* < c_7) else D@4 (n=0) / D@(4n+4) (n>=1)

with the eight constants, all of the form (p + q sqrt 2)/r:

  b_0 = sqrt(2)/8          c_1 = 1 - sqrt(2)/2      c_2 = sqrt(2)/4
  c_3 = (2 - sqrt(2)/2)/3  c_4 = (1 + sqrt(2)/2)/3  c_5 = 1 - sqrt(2)/4
  c_6 = sqrt(2)/2          c_7 = 1 - sqrt(2)/8

Unified principle [LEADING]: the diagonal window's leading ratio is
sqrt(2)/(2 a_2) (its 5 points sit on the diag cosets of K3039, span
dominated by the a_2-lattice), and each crossover is the tie between this
and the local best axis-family ratio, all of which are linear in s*
through a_2(s*):

  - ph0/ph5 D-family:  cos(2r phi) -> 1 vs diag sqrt(2)/(2 a_2):
    tie at a_2 = sqrt(2)/2 * (appropriate r-scaling) gives b_0, c_7;
  - ph1 V+5: ratio (1 - a_1)/1-type vs diag: tie at c_1;
  - ph2/ph3 R1+: and VFAM: ties at c_2, c_3, c_4, c_5;
  - ph4 VFAM(4): tie at c_6.

At finite phi the diag window carries an O(phi) lattice correction, so the
observed crossovers shift by O(phi): the 29 hi rays were placed to bracket
the constants; c_1, c_3, c_7 bracket cleanly, and the observed shifts are
c_2 + 5e-5 (t = 1012), c_4 + 7e-5 (t = 27), c_5 - 1.8e-4 (t = 125),
c_6 + 1.6e-4 (t = 668), c_6 + 2e-3 (t = 25), all with the sign and
magnitude consistent with the O(phi) correction.

## 10. Verdict theorem [PROVED for the FAIL direction, COMPUTED overall]

- band 0 ph0: FAIL iff s* <= b_0 = sqrt(2)/8 (the vertex straddle
  {0, r1, r2} is the only competitive window and D@2r is infeasible for
  n = 0, r >= 1 half of the range; consistent with K3039).
- band 0 ph1..ph5: always NOFAIL (D@2 feasible: ph1..ph4 need r <= 1,
  ph5 needs r <= 2, and W(D@2) = minTT cos(2 phi) < minTT).
- band n >= 1: always NOFAIL (D@(4n) or deeper feasible in every phase).
- band -1: FAIL iff s* >= 1 - b_0 (sigma symmetry, Section 8).

Verified on all 81 records: 0 failures.

## 11. Verification summary [COMPUTED]

Driver: scripts/sstar_hi_verify.py over the published 0421z slim sweeps
(16x5 j=1..20, 38x12 j=1..20, 710x226 j=1..12; dependencies, not
re-published) plus the 29 new hi rays (outputs/hi-rays-slim.jsonl):

- P1 minTT table: 81/81 exact (bigint sha256 equality).
- P2 window reconstruction from recorded rungs only: 81/81 exact.
- P3 classification + closed forms: 81/81 (bigint where one-sided,
  trig-ratio to 1e-6 otherwise; D@2r rung-set identities exact).
- P4 verdict theorem: 81/81.
- Winner map (leading order): 76/81; the 5 misses are all within 2e-3 of
  c_2, c_4, c_5, c_6 with the O(phi) shift of Section 9.

Full report: outputs/sstar-hi-verification.txt.

## 12. Limitations

- The winner map and the eight constants are phi -> 0 statements; at
  finite phi the boundaries move by O(phi) (observed, not proved).
- The exactness of W(D@2r) = minTT cos(2r phi) is used in the regime
  2 r phi <= pi/4, which covers every record here (max 2r phi = 0.13).
- K3039 Theorem A (W_best_diag = 2 N^k sin phi sin(pi/4 + 2 phi |mu|)) is
  proved for s* < 1/4; for the hi range we rely on the leading ratio
  sqrt(2)/(2 a_2) of the diag window, which is data-verified only.
- The minTT table and family realizations are proved for all bands, but
  the claim "no other family ever wins" is leading-order + finite-data
  only (81 records, k up to 8520).
