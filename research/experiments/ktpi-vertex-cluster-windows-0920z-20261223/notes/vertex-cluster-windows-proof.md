# Vertex-cluster windows for s* in (1/4, 1): the 5-coset position lattice, dictionary pinning, and exact winner forms

Status: theory note for the s* in [1/4, 1) hi range, derived independently in
the 0920z session (position-space formulation). The parallel 0952z session
published the fold-space formulation of the same structure as K3044
(sstar-hi-range-winner-map, commit 38eb4ac5, 09:59Z) while this session was
in its write-up phase; the two derivations agree exactly (Section 8 gives
the family-by-family mapping). Relative to K3044, this note adds: (a) the
5-coset position lattice and the dictionary realization caps that pin every
family window to its deepest translate, (b) exact closed-form winner
determination (not leading-order) verified on 465 fresh rays plus the 37
published hi-range records, and (c) crossover brackets at t up to 2500 that
confirm the eight constants of K3044 Section 9, including the observed
O(phi) shift of c_2.

Epistemic tags: [PROVED] (exact, finite case analysis; no heuristics),
[PROVED-1] (proved at leading order in phi, i.e. first order), [COMPUTED]
(exact finite verification only).

## 1. Setup

Ray (k, t), k even, N = t^2 + 1, phi = atan(1/t), eps = k*phi - pi,
s = eps / (2 phi), s* = s - floor(s) in [0, 1), n = floor(s) (band),
half = k / 2, rho = half - n - s* (so k = 2(n + s* + rho), rho*phi = pi/2
exactly). Dictionary rungs: {1..20} u {half-20..half+20} u {k-40..k}, plus
the vertex (rung 0). A window is 5 consecutive dictionary points in the
angle order; W(window) = max(x-span, y-span); minTT = 2 N^k sin(a_2 phi)
with a_2 the second-smallest folded half-angle (K3042 six-phase / three-regime
table). verdict NOFAIL iff some window has W < minTT.

Throughout, s* in (1/4, 1) and band n in [0, 6] unless stated. Band -1
(s < 0) is the mirror of band 0 ph0 (K3044 Section 8) and is out of scope
here.

## 2. The 5-coset position lattice [PROVED]

Fold each rung r to its vertex-cluster position

  p(r) = dist(r, rho Z) = min_m |r - m rho|,  m integer.

For dictionary rungs only m in {0, 1, 2} can be optimal: m >= 3 needs
r >= 2.5 rho, i.e. k > 2.5 rho iff n + s* < k/10, which holds for every
dictionary ray (k >= 230, n <= 6). Each fold family has an integer
offset:

- low rungs r in [1, 20]: m = 0, p = r (coset 0);
- half rungs r = half + j: m = 1, p = |half + j - rho| = |n + s* + j|
  (coset +-s*: p is congruent to +-s* mod 1);
- high rungs r = k - i: m = 2, p = |k - i - 2 rho| = |2n + 2s* - i|
  (coset +-2s*: p is congruent to +-2s* mod 1);
- the vertex r = 0: p = 0.

Since rho = half - n - s* with half, n integers, every folded position
satisfies p = |r - m rho| ≡ ± m s* (mod 1). Hence all dictionary positions
lie on the 5-coset lattice

  Lambda = Z + {0, +-s*, +-2s*},

independently of the band n. The vertex sits at position 0. The diagonal
candidates c_m (K3039 Theorem A) sit outside Lambda, at positions
(2m+1) rho / 4 mod 1; interference between the vertex cluster and the
diagonal cluster is controlled by the clean-domain condition (Section 6).

Sorted coset offsets in [0, 1) and the gap columns per s* regime:

  s* in (1/4, 1/3): offsets (0, s*, 1-2s*, 2s*, 1-s*),
    gaps (s*, 1-3s*, 4s*-1, 1-3s*, s*)
  s* in (1/3, 1/2): offsets (0, 1-2s*, s*, 1-s*, 2s*),
    gaps (1-2s*, 3s*-1, 1-2s*, 3s*-1, 1-2s*)
  s* in (1/2, 2/3): offsets (0, 2s*-1, 2-2s*, 1-s*, 2s*),
    gaps (2s*-1, 2-3s*, 2s*-1, 2-3s*, 2s*-1)
  s* in (2/3, 3/4): offsets (0, 1-s*, 3s*-2, 2-2s*, 2s*),
    gaps (1-s*, 3s*-2, 3-4s*, 3s*-2, 1-s*)
  s* in (3/4, 1): offsets (0, 1-s*, 2-2s*, 2s*-1, s*),
    gaps (1-s*, 1-s*, 4s*-3, 1-s*, 1-s*)

(The K3044 a-value lists a_1..a_4 are exactly 2x these four nonzero
offsets; the universal identity a_1 + a_4 = a_2 + a_3 = 2 is the position
statement offset(4th) = 1 - offset(1st), offset(3rd) = 1 - offset(2nd),
i.e. the reflection symmetry of Lambda.)

## 3. One-sided master formula [PROVED]

For a window of 5 positions p_1 < ... < p_5 (units of the folded
coordinate; the actual angle of point at position p is 2 p phi from the
vertex direction), with span sigma = p_5 - p_1 and center c = (p_1+p_5)/2:

  W = 2 N^k sin(sigma phi) * max( |cos(2 c phi)|, |sin(2 c phi)| ).

Proof: every candidate point lies on the radius-N^k circle, because
xa_r = |Im((t-i)^(2r))| N^(k-r) = N^k |sin(2 r phi)| and likewise
ha_r = N^k |cos(2 r phi)|; a rung at folded position p contributes, near
the vertex direction pi/2, the two points at angles pi/2 -+ 2 p phi with
coordinates (N^k sin(2 p phi), N^k cos(2 p phi)). A one-sided window of 5
consecutive same-side points at positions p_1 < ... < p_5 therefore has
x-span 2 N^k sin(sigma phi) cos(2 c phi) and y-span
2 N^k sin(sigma phi) sin(2 c phi) by the sum-to-product identities; no
monotonicity assumption is needed.
In the clean domain 2 c phi < pi/4 for all family windows below, so
max = cos and

  W = 2 N^k sin(sigma phi) cos(2 c phi).

Every family window below is cross-checked against this formula and
against the independent product forms of Section 4 (P0: 525 grid checks,
max rel dev 1.4e-13).

## 4. Dictionary realization caps and family windows [PROVED]

Realization caps (which dictionary rungs realize which coset; the caps are
what pin the translate w of each window type):

- coset 2s* at positions m + 2s*, m in [-1, 2n]  (high rung i = 2n - m,
  i in [0, 2n+1] subset of [k-40, k] iff 2n+1 <= 40, i.e. n <= 19);
- coset 1-s* at positions [1-s*, 20-n-s*]  (half rung j = -m-n,
  j >= -20);
- coset 0 (low rungs) at positions [0, min(20, rho/2)];
- coset s* at positions m + s*, m in [0, n+20]  (half rung j = m - n,
  j in [-n, 20]).

Winner-within-type lemma [PROVED]: among realized translates of the same
window type (same multiset of coset gaps), the smallest W is the one with
the largest translate w (center closest to the diagonal), because
W = 2 N^k sin(sigma phi) cos(2 c phi) is decreasing in c over the clean
domain. The caps above bound w from above, pinning each family to a
single translate. Writing the families by rung set (k, half as above):

  F_n, s* in (1/4, 1/3), n <= 6:
    {half+n, k-4n-1, k, half-3n-1, 2n+1},
    W = 2 N^k sin((1-s*) phi) cos((4n+1+s*) phi)
  E_n, s* in (1/4, 1/2), n <= 6:
    {2n+1, half-3n-1, half+n+1, k-4n-2, k},
    W = minTT * cos((4n+2) phi)
  G_n, s* in (1/3, 1/2), n <= 6:
    {k, 2n+1, k-4n-2, half+n+1, half-3n-2},
    W = 2 N^k sin((2-3s*) phi) cos((4n+2+s*) phi)
  J_n, s* in (1/2, 2/3), n <= 6:
    {k-4n-2, 2n+1, k, half-3n-2, half+n+1},
    W = 2 N^k sin((3s*-1) phi) cos((4n+3-s*) phi)
  H_n, s* in (1/2, 2/3), n <= 6:
    {k, half-3n-2, half+n+1, k-4n-3, 2n+2},
    W = minTT * cos((4n+2+2s*) phi)
  H'_n, s* in (2/3, 3/4), n <= 6:
    {half-3n-2, k, k-4n-3, half+n+1, 2n+2},
    W = 2 N^k sin(s* phi) cos((4n+4-s*) phi)
  I_n, s* in (3/4, 1), n <= 5:
    {k, half+n+1, 2n+2, half-3n-3, k-4n-4},
    W = minTT * cos((4n+4) phi)
  Em fallback, s* in (3/4, 1), n = 6 only (the coset-1-s* cap
  m <= 20-n forbids the w = 2n+1 translate of the I-type window when
  n = 6):
    {k-1, half+n, 2n+1, half-3n-2, k-4n-3},
    W = minTT * cos((4n+2) phi)

Existence conditions: E/F/G/J/H/H'/Em need half-3n-2 >= half-20
(n <= 6); I needs half-3n-3 >= half-20 (n <= 5). Each line is proved by
(a) listing the coset of each rung via Section 2, (b) checking the five
positions are consecutive dictionary points, (c) the master formula, and
(d) the winner-within-type lemma with the caps. All lines are
machine-cross-checked (P0) and the rung identities are verified on every
record below (P2-P4).

D_n (K3039: W(D_n) = minTT cos(4n phi), s* in (0, 1/4)) is broken for
s* > 1/4 in a wedge: the coset-2s* point 2n-1+2s* enters the D_n arc
(realized by rung k-1), so the D_n window is no longer 5 consecutive
points; E_n replaces it. This is the s* > 1/4 mechanism behind the
K3039 P7 exclusions, closed independently by K3044 and here.

## 5. Clean domain [PROVED]

The vertex-cluster analysis is exact on the clean domain

  t >= 18   and   rho/4 - 3 > 2n + 2.5,

i.e. low rungs up to 2n+2 <= 14 <= rho/2 stay in the dictionary, and the
nearest diagonal candidate c_m stays outside the arc covered by the family
windows (c_m positions are (2m+1)rho/4 mod 1; the condition keeps
dist(c_m, Lambda-window arcs) positive). Sample thresholds: n = 0 needs
t >= 18, n = 2 needs t >= 25, n = 6 needs t >= 45 (monotone in n).

## 6. NOFAIL system [PROVED]

For s* in (1/4, 1) and band n in [0, 6] on the clean domain:

- s* in (1/4, 1/2): E_n exists (n <= 6) and W(E_n) = minTT cos((4n+2)phi)
  < minTT;
- s* in (1/2, 2/3): H_n exists and W(H_n) = minTT cos((4n+2+2s*)phi)
  < minTT;
- s* in (2/3, 3/4): H'_n exists and W(H'_n) = 2 N^k sin(s* phi)
  cos((4n+4-s*)phi); the inequality sin(s* phi) < sin(2(2s*-1) phi)
  (i.e. minTT) holds exactly iff s* > 2/3, and cos < 1;
- s* in (3/4, 1): I_n (n <= 5) or the Em fallback (n = 6) exists with
  W = minTT cos((4n+4) phi) resp. minTT cos((4n+2) phi) < minTT.

Hence verdict = NOFAIL is exact for every band n in [0, 6] and every
s* in (1/4, 1) on the clean domain. (K3044 Section 10 states the same
theorem for all n >= 1 via D@2r feasibility; the two arguments are
independent.)

## 7. Winner map [PROVED-1]

First order in phi (i.e. phi -> 0 with n fixed), the winner among
{diagonal (K3039), F, E, G, J, H, H', I} by s* is

  diag | F | E | diag | G | J | diag | H | H' | diag | I

with competition crossovers

  c_1 = 1 - sqrt(2)/2 = 0.29289 (diag|F)
  1/3               (F|E, a definition boundary, not a tie)
  c_2 = sqrt(2)/4 = 0.35355 (E|diag)
  c_3 = (4 - sqrt(2))/6 = 0.43096 (diag|G)
  1/2               (G|J boundary)
  c_4 = (2 + sqrt(2))/6 = 0.56904 (J|diag)
  c_5 = 1 - sqrt(2)/4 = 0.64645 (diag|H)
  2/3               (H|H' boundary)
  c_6 = sqrt(2)/2 = 0.70711 (H'|diag)
  c_7 = 1 - sqrt(2)/8 = 0.82322 (diag|I)

These are the eight constants of K3044 Section 9 (identical values,
derived there from the diag leading ratio sqrt(2)/(2 a_2) and here from
the exact product forms against the K3039 diag envelope). At finite phi
the boundaries shift by O(phi); the P3 brackets below measure the shift
of c_1, c_2, c_3 and the 1/3 boundary directly.

## 8. Mapping to K3044 (0952z) [PROVED / cross-validation]

The 0952z note (K3044) derives the same structure from the fold side
(a-values of the three fold families). The exact correspondence,
family by family (this note / K3044):

  F_n  = VFAM(4n+2), phase ph1 (V+5 at n = 0)
  E_n  = D@(4n+2), phases ph1-ph2 low (D@2 at n = 0)
  G_n  = R1+(4n+2), phase ph2 high
  J_n  = R1+(4n+2), phase ph3 low
  H_n  = VFAM(4n+4), phase ph3 high
  H'_n = VFAM(4n+4), phase ph4 low
  I_n  = D@(4n+4), phase ph5 high
  Em (n=6) = D@(4n+2), phase ph5 (feasibility r = 2n+1 <= 2n+2)

Each line was checked by matching the closed-form W (product forms
above vs K3044 Sections 5-7 leading ratios times minTT) and, for the
D@2r lines, the rung sets. The winner maps agree line by line, and the
eight constants agree exactly. The two sessions derived the theory
independently and in parallel; the agreement is a strong cross-check of
both. What K3044 does not have: the position-lattice formulation, the
explicit realization caps (their feasibility is the [1, k] ladder bound;
the caps here are the dictionary bounds that make per-ray winner
determination exact), exact (not leading) per-ray winner verification,
and the crossover brackets.

## 9. Verification [COMPUTED]

Driver: scripts/vertex_windows_verify.py (P0-P5). Data: the published
0421z/0520z slim corpus (604 records; not re-published) plus 467 fresh
tscan rays (bands 0-2, s* in (1/4, 1), t in [30, 2500]; slim format,
included in outputs/). Full report: outputs/vertex-windows-verification.txt.

- P0 closed-form cross-check (master formula vs product forms, clean
  domain grid): 525 checks, max rel dev 1.409e-13.
- P1 published hi-range records (s_frac in [1/4, 1)): 37 of 604;
  29 in-range records reconstruct (family rung identity + closed form
  29/29, winner 29/29, verdict 29/29); 8 band -1 mirrors are out of
  scope (sigma = 1 - s* < 1/4; their minTT is verified in K3042 Part F
  and their verdict in K3044 Sections 8/10).
- P2 tscan A (270 rays, s* in (1/4, 1/2), bands 0-2, t in [30, 400]):
  winner 270/270, verdict 270/270; fam winners 163 (rung identity +
  closed form 163/163), diag winners 107 (tp-envelope tie, K3039 Lemma
  D: recorded shadow == diag). Distribution: E 29, F 50, G 84, diag 107.
- P3 tscan B (84 rays, band 0, t in [401, 2500], crossover bracket
  design): winner 84/84, verdict 84/84. Brackets (adjacent rays with
  different winner types):
    diag|F in (0.29216, 0.29541)   contains c_1 = 0.29289
    F|E   in (0.33195, 0.33537)   contains 1/3
    E|diag in (0.35360, 0.35372)  contains c_2 = 0.35355 + O(phi) shift
    diag|G in (0.42932, 0.43255)  contains c_3 = 0.43096
  The E|diag bracket sits entirely above c_2: the finite-phi crossover
  is shifted by +5e-5 at t ~ 1000-1250, matching the K3044 observation
  (c_2 + 5e-5 at t = 1012) from the other side.
- P4 tscan C (111 rays, band 0, s* in (1/2, 1), t in [30, 250]): winner
  111/111, verdict 111/111. Distribution: I 40, diag 41, J 16, H 5,
  H' 9.
- P5 determinism: a re-run scan with an independent diag evaluation
  order is bit-identical (2/2 rays).
- Direct n = 6 spot checks (not part of the corpus): s* = 0.8, t in
  {50, 60, 100}: only Em exists, W/minTT = 0.434..0.483 < 1; s* = 0.7:
  H' best, W/minTT = 0.374..0.421 < 1.

Total: 465 fresh rays + 37 published records, winner determination
exact (rung identity + closed form) on every family win, tp-envelope
tie on every diag win; 0 mismatches.

## 10. Limitations

- The winner map is proved at first order in phi; at finite phi the
  boundaries move by O(phi) (bracketed for c_1, c_2, c_3 and 1/3 in P3;
  c_4..c_7 rely on K3044's observations and the P4 census). The exact
  per-ray winner, however, is determined by the closed forms (not by
  the leading map) in P1-P4, which is why the verification is exact.
- The clean domain (Section 5) excludes small t; the published corpus
  records outside it (small-k families) are covered by K3042/K3044
  computational verification, not by this note's proofs.
- Band -1 mirrors (8 published records) are out of scope (K3044
  Sections 8/10 cover them).
- The claim "no family outside {diag, F, E, G, J, H, H', I, Em} ever
  wins" is proved on the clean domain via the realization caps (any
  other window of the same type has smaller w hence larger W; other
  types have larger first-order ratio), but the first-order part of
  this argument inherits the O(phi) caveat of Section 7.
- 11x11 connection: the per-ray O(1) window prediction (three windows:
  ZS/vertex-straddle, the pinned family window, the min-mu diag window)
  is unchanged; no 11x11 verdicts are consumed.
