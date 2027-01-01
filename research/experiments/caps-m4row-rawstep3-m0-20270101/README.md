# caps-m4row-rawstep3-m0-20270101

Theorem RAW-STEP-3-M0, sharp uniform form (K8380, 0245z fast lane):
for every v >= 5 and every c in [0, v-5] (the M = 0 slice on the
framework domain a >= 6; a = v-c+1 in [6, v+1], r = v-c in [5, v]):
s3 > 4*s2, with s_u = NumL_a(a, 1+u, v) (t = 1+u). Moreover the
UNIFORM strengthening holds on the whole domain:

    s3/s2 > 4096/729  (= 5.618... > 5),   i.e.
    margin3 := s3/(4*s2) > 1024/729,

and the constant is SHARP: inf margin3 over the domain equals
1024/729, the limit of the edge margin margin3(v, v-5) as v -> inf
(the edge margin is grid-observed strictly decreasing on v in
[5,300]; the monotonicity itself is an OBSERVATION and is not needed
for the theorem). This is the M=0 slice of conjecture RAW-STEP-3
(s3 > (M+4)*s2 with s_u = NumL_a(a, M+1+u, v)) and establishes, via
the row-0 Newton chain, the THIRD beyond column D(p,3) all-row
positivity on M=0 boards (K8365 ROW-0-DOMINANCE (i) n=3).

New structural results:
- Closed form s3 = E3*A3/Z3 with E3 = (4v)!/(3v+c+1)!,
  Z3 = (3v+c+2)(3v+c+3) and
  A3 = 4(4v)(4v-1)(4v-2)(4v-3) + 24(4v)(4v-1)(4v-2)
       - 4(v+c+3)(4v+1)(4v+2)(4v+3)
       - 2(3v+c+1)(3v+c+2)(3v+c+3)(3v+c+6).
- Exact c-decrease identity
  A3(v,c) - A3(v,c+1) = 4(4v+1)(4v+2)(4v+3)
        + 2(3v+c+2)(3v+c+3)(12v+4c+22)  (> 0),
  so A3 is strictly decreasing in c; A3(v,v-5) has a 1D Newton
  certificate at v=5 (degree 3, all b >= 0, b = [83616, 63936,
  26496, 4608]).
- R-MONO: margin3 is strictly decreasing in c; the equivalence
  margin3(v,c+1) <= margin3(v,c) iff Delta3(v,c) >= 0 holds with
  Delta3 = A3(v,c)*A(v,c+1)*(3v+c+4) - A3(v,c+1)*A(v,c)*(2v+c+3)
  (A is the K8378 s2-numerator; A > 0 universal there), and Delta3
  >= 0 on the whole step domain c in [0, v-6] by ONE quadrant 2D
  Newton certificate in coordinates v = c+6+e (total degree 8, all
  b >= 0, b00 = 5922783936, reconstruction exact). No strips needed:
  the quadrant covers every step exactly.
- EDGE: at c = v-5 the factors (3v-5)(3v-4)(3v-3) of E3/E2 cancel
  against Y and (4v-3)(4v-2) against Z3, giving the exact identity
  margin3(v,v-5) = NUM(v)/(4*DEN(v)) with NUM = (4v-1)(4v)*A3(v,v-5),
  DEN = (3v-2)(3v-1)(3v)*(81v^2-63v+66). D_E := NUM - 4*DEN > 0
  (iff margin3 > 1) by a 1D Newton certificate at v=5 (degree 5,
  all b >= 0, b = [12380160, 18071808, 16671648, 9491616, 3051936,
  424800]).
- UNIFORM (new technique, "limit-sharp deficit certificate"): the
  leading coefficients NUM ~ 12288*v^5 and 4*DEN ~ 8748*v^5 satisfy
  729*12288 = 1024*8748 exactly, so margin3(v,v-5) -> 1024/729; the
  deficit F := 729*NUM - 4096*DEN (degree 4, the v^5 terms cancel)
  has a 1D Newton certificate at v=5 with ALL b >= 0 and b0 =
  3303930240. Hence margin3(v,v-5) > 1024/729 for every v >= 5,
  and with R-MONO, margin3 > 1024/729 on the WHOLE domain:
  s3 > (4096/729)*s2. Sharpness: margin3 - 1024/729 = F/(729*4*DEN)
  = O(1/v) along the edge, so no larger uniform constant is possible.

## Contents
- scripts/verify_rawstep3_m0.py: verification kit. 7 gates, 42,858
  exact checks, 0 failures, ALL GATES PASS (deterministic; rerun
  identical up to the elapsed-time field, ~0.9 s). Gates:
  G1-REG (engine + TAIL-5TERM decomposition s_u = P_u*Br_u - corr_u
  with corr_u = 2*t5+t6, u in {0,1,2,3}, on the M=0 domain v in
  [5,30] all c, plus M in {1,2,3,7} anchor points and two K8379
  published margin values (343/165 at (2,0), 3464/2035 at (4,4))
  tying to the K8368/K8373/K8374/K8377/K8378/K8379 engine),
  G2-CF (closed forms s2 = E2*A/Y (K8378) and s3 = E3*A3/Z3 (new),
  S0CF s0 = 3*(v!/c!)*(a-5) (K8378), exact on the full domain
  v in [5,50] all c + spots v in {60,80,100}),
  G3-A3POS (exact c-decrease identity for A3, polynomial equality
  plus grid; factor positivity; A3(v,v-5) 1D Newton certificate;
  A > 0 and A3 > 0 grids; K8378 boundary identity A(v,v-5) =
  81v^2-63v+66),
  G4-RMONO (equivalence margin3(v,c+1) <= margin3(v,c) iff
  Delta3 >= 0, checked against direct margins at every grid point;
  cross-factor positivity; quadrant 2D certificate for Delta3
  (degree 8, all b >= 0, b00 = 5922783936, recon exact on
  [0,16]^2); direct margin c-monotonicity grid v in [5,60]),
  G5-EDGE (exact edge identity margin3(v,v-5) = NUM/(4*DEN);
  D_E sign equivalence on v in [5,200] and its 1D certificate;
  F sign equivalence and its 1D certificate (degree 4, b0 =
  3303930240); leading-coefficient limit algebra
  729*12288 = 1024*8748; edge margins > 1024/729 on v in [5,300];
  edge strict decrease OBSERVATION on v in [5,200]),
  G6-FINAL (assembly chain margin3(v,c) >= margin3(v,v-5) >
  1024/729 on v in [5,80] all c; direct integer census
  s3 > 4*s2 and 729*s3 > 4096*s2 on v in [5,80] all c + spots
  v in {120,200}; grid argmin at the edge point (80,75),
  consistent with the decreasing-edge structure),
  G7-CONSEQ (d_k(0) identities d2(0) = s1-2*s0, d3(0) =
  s2-3*s1+3*s0, d4(0) = s3-4*s2+6*s1-4*s0 verified against
  INDEPENDENT divided differences of g(t) = NumL(t)/t on nodes
  {1,2,3,4}, plus positivity grids v in [5,50] all c + spots;
  a=5 boundary closed form s3(5,v) = -192*v*(2v-1)*(4v+1) < 0 for
  all v in [1,100] (SIGN failure); M=1: the three a=6 failures
  with exact margins 3645/5488 (2,0), 1161/1540 (3,2), 2689/3464
  (4,4), the a=5 sign-flip (s2 < 0 AND s3 < 0 at (2,1),(3,0)),
  and the census a >= 7, v in [2,80]: 0 violations, worst
  149990/133437 at (v,r,a) = (5,0,7) -> CONJECTURE RAW-STEP-3-M1;
  M=2: two genuine counterexamples (v,r,a) = (2,0,7) margin
  10234/15705 and (2,1,8) margin 16478/16525 (s2,s3 > 0 checked),
  (2,2,9) passes, census v in [3,40]: 0 violations, worst
  3129836/2506595 at (3,0,9) -> the naive all-v M=2 statement is
  FALSE, conjectured v >= 3; M=3 census v in [2,25] clean, worst
  149591/140085 at (2,0,10) (tightest observed slice); M=4 (v in
  [2,12]) and M=7 (v in [2,8]) spot censuses clean. All cross-M
  items are finite censuses / exact counterexample fractions,
  OBSERVATIONS, not theorems).
- output/rawstep3_m0_verification.json: run record.
- MANIFEST.sha256: checksums.

## Proof structure (see script docstring for the full statement)
- Closed forms: E2 = (3v)!/(2v+c-1)!, Y = (2v+c)(2v+c+1)(2v+c+2),
  A = 65v^3-237v^2-80v-24-51v^2c-75vc-28c-12vc^2-12c^2-2c^3 (K8378),
  E3 = (4v)!/(3v+c+1)!, Z3 = (3v+c+2)(3v+c+3), A3 as above;
  s2 = E2*A/Y, s3 = E3*A3/Z3.
- A3 > 0: c-decrease identity (all factors positive on the domain)
  gives A3(v,c) >= A3(v,v-5); the latter is positive by the 1D
  Newton certificate at v=5. A > 0 by K8378 (grid-checked here,
  with the boundary identity A(v,v-5) = 81v^2-63v+66).
- R-MONO: exact ratio step in c (E3(c+1)/E3(c) = 1/(3v+c+2),
  E2(c+1)/E2(c) = 1/(2v+c), Y(c+1)/Y(c) = (2v+c+3)/(2v+c),
  Z3(c+1)/Z3(c) = (3v+c+4)/(3v+c+2)) collapses the monotonicity to
  Delta3 >= 0, equivalent iff with direct margins (gate-checked).
  One quadrant certificate in (c,e), v = c+6+e, covers every step
  c in [0, v-6] exactly (no strips needed for this slice). Hence
  margin3(v,c) >= margin3(v,v-5).
- EDGE: exact cancellation identity reduces the edge margin to
  NUM/(4*DEN); D_E > 0 certifies margin3 > 1 at the edge.
- UNIFORM: F := 729*NUM - 4096*DEN >= 0 (1D certificate) certifies
  margin3 > 1024/729 at the edge; the limit algebra
  729*12288 = 1024*8748 shows the constant cannot be improved.
- FINAL: margin3(v,c) >= margin3(v,v-5) > 1024/729 everywhere, so
  s3 > (4096/729)*s2 > 4*s2 (and > 5*s2). QED.
- Consequences: d4(0) = s3-4*s2+6*s1-4*s0 =
  (s3-4*s2) + (6*s1-4*s0) > 0 by the theorem and G-STEP M=0
  (s1 > 2*s0, K8367/K8368). With d1(0) = s0 > 0 (K8378 S0CF),
  d2(0) = s1-2*s0 > 0 (G-STEP), d3(0) = s2-3*s1+3*s0 > 0 (K8378),
  row-0 Newton positivity holds through order 3, so by K8365
  ROW-0-DOMINANCE (i) n=3 the third beyond column D(p,3) is
  all-row positive on M=0 boards. All d_k(0) identities are
  re-derived in G7 from independent divided differences of
  g(t) = NumL(t)/t (not from the closed forms).
- Boundary: a=5 (M=0) fails by SIGN: s3(5,v) = -192*v*(2v-1)*(4v+1)
  < 0 for all v >= 1 (closed form, kit-verified). The M=0 slice is
  exactly the a >= 6 domain, consistent with RAW-STEP-2's sharp
  a >= 6 boundary (K8378 SHARP-A5, K8379 a=5 M=1 failures).

Engine identical to the K8368/K8373/K8374/K8377/K8378/K8379 kits
(NumL_a row values, geom Br_u). All arithmetic exact
(fractions.Fraction). stdlib only. Deterministic.

CONVENTION NOTE (recorded after a mid-session correction): for
slice M the row values are s_u = NumL_a(a, M+1+u, v), i.e. the t
arguments SHIFT with M (M=0: t = 3,4; M=1: t = 4,5; M=2: t = 5,6;
M=3: t = 6,7; ...). An earlier unpublished census of the M=2 slice
had used the M=0 t-values and wrongly suggested the M=2 slice was
clean; recomputed with the correct t = 5,6 it produced the two
genuine counterexamples recorded in G7. The kit hard-codes the
correct t per M and marks every cross-M item as a finite census.

check.py/build.py NOT run (PC unreachable from this sandbox). 11x11
empty board remains UNKNOWN; verdicts not consumed; all rows
adoption-pending scratch; WIN/LOSS adjudication is the chain
owner's prerogative.
