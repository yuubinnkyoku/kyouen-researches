# caps-m4row-rawstep3-m1-20270101

Theorem RAW-STEP-3-M1 (K8381, 0245z fast lane): the M=1 slice of
conjecture RAW-STEP-3 is closed with a SHARP ATTAINED uniform
constant. For every M=1 board on the framework domain with
a >= 7 (v >= 3, c in [0, min(v, 2v-5)], a = 2v-c+2, r = v-c),
with s_u = NumL_a(a, 2+u, v):

    s3 > 5*s2,   and uniformly   margin := s3/(5*s2) >= 149990/133437,
    i.e. s3/s2 >= 749950/133437  (149990/133437 = 1.1241...),

with equality attained EXACTLY at (v,c) = (5,5) and nowhere else.
The M=1 boundary of RAW-STEP-3 is fully characterized: within the
M=1 framework domain a >= 6 the inequality fails at exactly the
three a=6 boards (v,c) = (2,0), (3,2), (4,4) (margins 3645/5488,
1161/1540, 2689/3464, all genuine with s2,s3 > 0), and the two a=5
boards (v,r) = (2,1),(3,0) are sign-flipped (s2 < 0 AND s3 < 0).
With K8380 (M=0), this resolves RAW-STEP-3 for M in {0,1}.

New structural results:
- Closed form s3 = E3*Psi3 with E3 = (5v)!/(3v+c+3)! and NO extra
  denominator:
    Psi3 = (5v+1)*Br3 - (3v+c)(3v+c+1)(3v+c+2)(3v+c+3)(6v+2c+18),
    Br3 = 4(5v)(5v-1)(5v-2)(5v-3) + 40(5v)(5v-1)(5v-2)
          - 5(5v+2)(5v+3)(5v+4)(c+3).
  (s2 = E2*Psi2/D2, s1, s0 closed forms are cited from K8379 and
  re-verified here.)
- Exact margin identity:
  margin(v,c) = (5v)!*(2v+c-2)!*Psi3(v,c)*D2(v,c)
                / (5*(4v)!*(3v+c+3)!*Psi2(v,c)).
- R-MONO: margin(v,c+1) <= margin(v,c) iff
  Delta = (3v+c+4)*Psi3(v,c)*Psi2(v,c+1)
        - (2v+c+3)*Psi3(v,c+1)*Psi2(v,c) >= 0
  (the F-ratio factor (2v+c-1) cancels against the D2 ratio).
  Delta > 0 on the whole step domain by:
  * ONE quadrant 2D Newton certificate in coordinates v = c+5+e
    (covers exactly the steps c <= v-5): total degree 10, ALL
    b >= 0, b00 = 91403096448960, reconstruction exact;
  * four strips c = v-k, k in {1,2,3,4}: 1D Newton at
    v0 = 5,3,3,4; degree 10; ALL b >= 0; b0 = 17317820053440,
    121724812800, 303538026240, 8289653137920;
  which together cover every step point of the domain (v >= 5 via
  quadrant + strips; v in {3,4} via strips k=2,3,4).
  Since every covered point satisfies Delta >= b00 (resp. b0) > 0,
  R-MONO is STRICT on the whole step domain.
- Psi3 > 0 by ONE quadrant 2D Newton certificate (v = c+5+e,
  degree 5, ALL b >= 0, b00 = 33850920) covering c <= v-5 plus
  five strips c = v-k, k in {0,...,4} (1D Newton at v0 = 5,4,3,3,4;
  degree 5; ALL b >= 0; b0 = 10799280, 4337280, 1331280, 2020800,
  10311840) covering c in {v-4,...,v} and the finite boards
  v in {3,4}; coverage is exhaustive on the a >= 7 domain.
- V-MONO: margin(v+1,v+1) >= margin(v,v) iff NUM_X >= DEN_X with
    NUM_X = (5v+1)(5v+2)(5v+3)(5v+4)(5v+5)(3v+3)(3v+4)(3v+5)
            * Psi3(v+1,v+1)*Psi2(v,v),
    DEN_X = (4v+1)(4v+2)(4v+3)(4v+4)^2(4v+5)(4v+6)(4v+7)
            * Psi3(v,v)*Psi2(v+1,v+1),
  and D_exact := NUM_X - DEN_X has a 1D Newton certificate at v=5
  (degree 17, ALL 18 coefficients >= 0, b0 = 162955223531377385472000),
  so V-MONO holds STRICTLY for all v >= 5.
- FINAL ASSEMBLY: for v >= 5, c in [0,v]:
  margin(v,c) > margin(v,v) (c < v; strict R-MONO chain),
  margin(v,v) >= margin(5,5) = 149990/133437 > 1 (strict V-MONO
  induction), equality iff (v,c) = (5,5). v in {3,4}: six finite
  exact checks, all > 149990/133437 (worst 9538/8183 at (4,3)).
  Hence the uniform constant 149990/133437 is SHARP and (uniquely)
  ATTAINED. QED.

ERRATUM (development note): an earlier draft's V-MONO polynomial
(3v)(3v+1)*NUM_X - DEN_X (degree 19, all-b-nonneg Newton
certificate at v=5) is only a NECESSARY condition for the corner
comparison and was DISCARDED; this kit proves the exact degree-17
comparison. This is the same class of lesson as K8379's derivation
bugs: a grid "iff" check passes vacuously when both sides always
hold, so the kit checks the exact cross-multiplied identity
(corner ratio == NUM_X/DEN_X, step ratio == the Delta quotient) at
every grid point, not just sign agreement.

Consequences and observations (G7):
- a=6 boards: exactly three, all genuine failures with the exact
  margins above (this fully characterizes the M=1 boundary of
  RAW-STEP-3; the a >= 7 domain is the correct one).
- d5(0) = s3-5*s2+10*s1-10*s0 = (s3-5*s2) + 10*(s1-s0): the
  theorem gives s3-5*s2 > 0; finite censuses (v in [3,60] all c +
  spots v in {100,150}, NOT theorems) show d5(0) > 0 and s1 > s0
  everywhere on the domain. With s1 > s0 the theorem implies
  d5(0) > 0, tying to the K8365 ROW-0-DOMINANCE (i) n=3 M=1
  row-0 chain (conditional on the s1 > s0 slice, which remains
  census-only here).

## Contents
- scripts/verify_rawstep3_m1.py: verification kit. 7 gates,
  40,645 exact checks, 0 failures, ALL GATES PASS (deterministic;
  rerun identical up to the elapsed-time field, ~1.6 s). Gates:
  G1-REG (engine + TAIL-5TERM decomposition s_u = P_u*Br_u - corr_u,
  u in {0,1,2,3}, t = 2+u convention, on the M=1 a>=6 domain
  v in [2,25] all c, plus M in {1,2,3,7} anchor points and four
  published-value anchors from K8379/K8380),
  G2-CF (closed forms s0 (S0CF-M1), s1, s2 (K8379) and s3 (new)
  exact on the M=1 a>=6 domain v in [2,40] all c + spots
  v in {60,80,100}; positivity grid),
  G3-PSI3 (Psi3 quadrant 2D certificate with pinned b-table,
  five pinned strips, exhaustive coverage check, Psi3 grid
  positivity; Psi2 K8379 certificates re-derived and pinned
  (quadrant b00 = 190128, strips b0 = 41568/84168/122736/157872);
  Psi1 grid positivity),
  G4-RMONO (exact margin identity and exact step ratio identity
  at every grid point; equivalence iff; Delta > 0 grid; pinned
  quadrant + strips certificates; exhaustive step coverage;
  strict c-monotonicity grid v in [3,60]),
  G5-VMONO (exact corner ratio identity; equivalence iff; pinned
  D_exact certificate; strict corner monotonicity grid),
  G6-FINAL (anchor margin(5,5) = 149990/133437; finite boards
  v in {3,4} pinned; assembly chains on v in [5,80] all c;
  strict-uniform (equality only at (5,5)); uniform integer form
  133437*s3 >= 749950*s2 and direct s3 > 5*s2 on v in [3,60] all
  c + spots v in {100,150,200}; census worst = anchor at (5,5)),
  G7-CONSEQ (exact a=6 counterexample margins and genuineness;
  a=5 sign-flips; d5(0)/s1>s0 censuses clearly marked as
  OBSERVATIONS; d5 split identity).
- output/rawstep3_m1_verification.json: kit output (ALL GATES
  PASS, all certificate constants, boundary characterization,
  erratum note, deterministic flag).
- MANIFEST.sha256.

check.py/build.py could not be run (PC unreachable from this
scheduled lane). 11x11 empty board remains UNKNOWN; no verdicts
consumed; WIN/LOSS adjudication remains the chain owner's
prerogative.

RAW-STEP-3 status after this kit: M=0 PROVED (K8380, sharp uniform
4096/729), M=1 PROVED (this, sharp attained 749950/133437 for
s3/s2, boundary a >= 7 fully characterized), M=2 has two exact
counterexamples at v=2 (K8380) with the v >= 3 statement
conjectured, M >= 3 census-only. Next targets: M=2 v >= 3 proof
(closed-form general-M memo in K8380's log), or the s1 > s0 M=1
slice to complete the D(p,3) row-0 chain.
