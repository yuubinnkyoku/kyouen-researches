# caps-m4row-rawstep3-m2-20270101

Theorem RAW-STEP-3-M2 (K8382, 0245z fast lane): the M=2 slice of
conjecture RAW-STEP-3 is closed with a SHARP ATTAINED uniform
constant. For every M=2 board with v >= 3 (c in [0, v],
a = 3v-c+3 in [2v+3, 3v+3], r = v-c), with s_u = NumL_a(a, 3+u, v):

    s3 > 6*s2,   and uniformly   margin := s3/(6*s2) >= 3129836/2506595,
    i.e. s3/s2 >= 18779016/2506595  (3129836/2506595 = 1.2486...),

with equality attained EXACTLY at (v,c) = (3,3) and nowhere else.
The M=2 boundary of RAW-STEP-3 is fully characterized: the slice
contains no boards with a < 7 (min a = 2v+3 >= 7 for v >= 2); the
inequality fails at exactly the two v=2 boards (v,c,a) = (2,2,7)
and (2,1,8) (margins 10234/15705 and 16478/16525, both genuine
with s2,s3 > 0), while (2,0,9) passes with margin 19679/13248,
which is itself > 3129836/2506595.  Equivalently: every M=2 board
with a >= 9 satisfies s3 > 6*s2 and the uniform bound, and the
threshold a >= 9 is sharp.  With K8380 (M=0) and K8381 (M=1),
this resolves RAW-STEP-3 for M in {0,1,2}.

New structural results:
- Closed forms for BOTH numerator rows of the M=2 slice, each with
  NO extra denominator beyond the factorial ratio (both are exact
  identities on v in [2,40] all c, verified against the raw
  engine, plus spots v in {60,80,100}):
    s2 = (5v)!/(2v+c+2)! * Psi2,
      Psi2 = (5v+1)*Br2 - (2v+c-1)(2v+c)(2v+c+1)(2v+c+2)(4v+2c+16),
      Br2 = 4(5v)(5v-1)(5v-2)(5v-3) + 40(5v)(5v-1)(5v-2)
            + 5(v-c-2)(5v+4)(5v+3)(5v+2),
    s3 = (6v)!/(3v+c+3)! * Psi3,
      Psi3 = (6v+1)(6v+2)*Br3
           - (3v+c-1)(3v+c)(3v+c+1)(3v+c+2)(3v+c+3)(6v+2c+26),
      Br3 = 4(6v)(6v-1)(6v-2)(6v-3) + 60(6v)(6v-1)(6v-2)
            + 6(v-c-3)(6v+5)(6v+4)(6v+3).
- Exact margin identity:
  margin(v,c) = (6v)!*(2v+c+2)!*Psi3(v,c)
                / (6*(5v)!*(3v+c+3)!*Psi2(v,c)).
- R-MONO: margin(v,c+1) <= margin(v,c) iff
  Delta = (3v+c+4)*Psi3(v,c)*Psi2(v,c+1)
        - (2v+c+3)*Psi3(v,c+1)*Psi2(v,c) >= 0
  (the same shape as M=1: the factorial prefactor contributes only
  the step ratio (2v+c+3)/(3v+c+4)).  Delta > 0 on the whole step
  domain c in [0, v-1], v >= 3, by:
  * ONE quadrant 2D Newton certificate in coordinates v = c+2+e
    (covers exactly the steps c <= v-2): total degree 12, ALL 91
    nonzero b >= 0, b00 = 23509110643200, reconstruction exact;
  * ONE strip c = v-1: 1D Newton at v0 = 3; degree 12; ALL b >= 0;
    b0 = 1784669153817600;
  which together cover every step point of the domain.  Since every
  covered point satisfies Delta >= b00 (resp. b0) > 0, R-MONO is
  STRICT on the whole step domain.
- Psi2 > 0 and Psi3 > 0 on the whole v >= 3 domain, each by ONE
  quadrant 2D Newton certificate (v = c+2+e; degrees 6 and 5; ALL
  nonzero b >= 0; b00 = 18033120 and 529920) covering c <= v-2 plus
  TWO strips c = v-k, k in {0,1} (1D Newton at v0 = 3; degrees 6
  and 5; ALL b >= 0; b0 = 132557760/163271520 and 2644320/3217440)
  covering c in {v-1, v}; coverage is exhaustive (machine-checked).
  The M=2 slice needs only k in {0,1} (vs five strips for M=1):
  the quadrant starts at c = v-2 instead of c = v-5, because the
  Positivity pole structure moved with the M=2 factorials.
- V-MONO: margin(v+1,v+1) >= margin(v,v) iff NUM_X >= DEN_X with
    NUM_X = (6v+1)(6v+2)(6v+3)(6v+4)(6v+5)(6v+6)(3v+3)(3v+4)(3v+5)
            * Psi3(v+1,v+1)*Psi2(v,v),
    DEN_X = (5v+1)(5v+2)(5v+3)(5v+4)(5v+5)(4v+4)(4v+5)(4v+6)(4v+7)
            * Psi3(v,v)*Psi2(v+1,v+1),
  and D_exact := NUM_X - DEN_X has a 1D Newton certificate at v0=3
  (degree 20, ALL 21 coefficients >= 0,
  b0 = 171963879399028033486848000), so V-MONO holds STRICTLY for
  all v >= 3 (the M=2 corner chain starts at (3,3) itself).
- FINAL ASSEMBLY: for v >= 3, c in [0, v]:
  margin(v,c) > margin(v,v) (c < v; strict R-MONO chain),
  margin(v,v) >= margin(3,3) = 3129836/2506595 > 1 (strict V-MONO
  induction), equality iff (v,c) = (3,3).  No finite boards need
  special treatment (all certificates start at v0 = 3, exactly the
  first row of the domain).  Hence the uniform constant
  3129836/2506595 is SHARP and (uniquely) ATTAINED.  QED.

Consequences and observations (G7):
- Boundary: the three v=2 boards with exact margins; both failures
  genuine; (2,0,9) above the anchor, so the uniform bound extends
  to the full a >= 9 M=2 domain; threshold sharp.
- d6(0) = s3-6*s2+15*s1-20*s0 = (s3-6*s2) + 5*(3*s1-4*s0): the
  theorem gives s3-6*s2 > 0; finite censuses (v in [3,60] all c +
  spots v in {100,150}, NOT theorems) show d6(0) > 0 and
  3*s1 > 4*s0 everywhere on the domain.  With 3*s1 > 4*s0 the
  theorem implies d6(0) > 0, tying to the K8365 ROW-0-DOMINANCE
  row-0 chain (n=3, M=2 form; conditional on the 3*s1 > 4*s0
  slice, which remains census-only here).

## Contents
- scripts/verify_rawstep3_m2.py: verification kit. 7 gates,
  40,126 exact checks, 0 failures, ALL GATES PASS (deterministic;
  rerun identical up to the elapsed-time field, ~2.6 s). Gates:
  G1-REG (engine + TAIL-5TERM decomposition s_u = P_u*Br_u -
  corr_u, u in {0,1,2,3}, t = 3+u convention, w = v-c-u
  convention, on the M=2 domain v in [2,25] all c, plus cross-M
  anchor points and six published-value anchors from
  K8379/K8380/K8381),
  G2-CF (both closed forms exact on v in [2,40] all c + spots
  v in {60,80,100}; positivity grid v >= 3),
  G3-POS (Psi3 and Psi2 quadrant 2D certificates with FULL pinned
  nonzero b-tables (28 and 21 entries), two pinned strips each,
  exhaustive coverage check, grid positivity),
  G4-RMONO (exact margin identity and exact step ratio identity
  at every grid point; equivalence iff; Delta > 0 grid; pinned
  quadrant certificate with FULL 91-entry b-table + pinned strip;
  exhaustive step coverage; strict c-monotonicity grid),
  G5-VMONO (exact corner ratio identity; equivalence iff; pinned
  D_exact certificate; strict corner monotonicity grid),
  G6-FINAL (anchor margin(3,3) = 3129836/2506595; assembly chains
  on v in [3,80] all c; strict-uniform (equality only at (3,3));
  boundary board above anchor; uniform integer form
  2506595*s3 >= 18779016*s2 and direct s3 > 6*s2 on v in [3,60]
  all c + spots v in {100,150,200}; census worst = anchor at
  (3,3)),
  G7-CONSEQ (exact v=2 boundary margins and genuineness; sharp
  a >= 9 threshold; d6(0)/3*s1>4*s0 censuses clearly marked as
  OBSERVATIONS; d6 split identity).
- output/rawstep3_m2_verification.json: kit output (ALL GATES
  PASS, all certificate constants, boundary characterization,
  deterministic flag).
- MANIFEST.sha256.

check.py/build.py could not be run (PC unreachable from this
scheduled lane). 11x11 empty board remains UNKNOWN; no verdicts
consumed; WIN/LOSS adjudication remains the chain owner's
prerogative.

RAW-STEP-3 status after this kit: M=0 PROVED (K8380, sharp
uniform 4096/729), M=1 PROVED (K8381, sharp attained margin
149990/133437, boundary a >= 7 fully characterized), M=2 PROVED
(this, sharp attained margin 3129836/2506595, sharp threshold
a >= 9, boundary fully characterized), M >= 3 census-only
(K8380: M=3 v in [2,25] clean with worst 149591/140085 at
(2,0,10), M=4 v in [2,12], M=7 v in [2,8] clean). Next targets:
the M=3 slice (same machinery; the tightest remaining census
margin is 149591/140085 at (2,0,10)), or the 3*s1 > 4*s0 /
s1 > s0 slices to close the D(p,3) row-0 chains.
