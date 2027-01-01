# caps-m4row-rawstep3-m4-20270101

Theorem RAW-STEP-3-M4 (K8384, 0245z fast lane): the M=4 slice of
conjecture RAW-STEP-3 is closed with a SHARP ATTAINED uniform
constant -- and like M=3, the slice is CLEAN: there are no
boundary exceptions anywhere.  For every M=4 board
(v >= 2, c in [0, v], a = 5v-c+5 in [4v+5, 5v+5], r = v-c),
with s_u = NumL_a(a, 5+u, v):

    s3 > 8*s2,   and uniformly   margin := s3/(8*s2) >= 610559/417505,
    i.e. s3/s2 >= 4884472/417505  (610559/417505 = 1.46240...),

with equality attained EXACTLY at (v,c) = (2,2) (the board a=13)
and nowhere else.  The K8380 census worst point (v,r,a) =
(2,0,13) IS the anchor.  With K8380 (M=0), K8381 (M=1), K8382
(M=2) and K8383 (M=3), this resolves RAW-STEP-3 for
M in {0,1,2,3,4}.

New structural results:
- Closed forms for BOTH numerator rows of the M=4 slice, each
  with NO extra denominator beyond the factorial ratio (both
  exact identities on v in [2,40] all c, verified against the
  raw engine, plus spots v in {60,80,100}):
    s2 = (7v)!/(2v+c+2)! * Psi2,
      Psi2 = (7v+1)(7v+2)(7v+3)*Br2
           - (2v+c-3)(2v+c-2)(2v+c-1)(2v+c)(2v+c+1)(2v+c+2)
             *(4v+2c+34),
      Br2 = 4(7v)(7v-1)(7v-2)(7v-3) + 84(7v)(7v-1)(7v-2)
            + 7(3v-c-2)(7v+6)(7v+5)(7v+4),
    s3 = (8v)!/(3v+c+3)! * Psi3,
      Psi3 = (8v+1)(8v+2)(8v+3)(8v+4)*Br3
           - (3v+c-3)(3v+c-2)(3v+c-1)(3v+c)(3v+c+1)(3v+c+2)
             *(3v+c+3)*(6v+2c+48),
      Br3 = 4(8v)(8v-1)(8v-2)(8v-3) + 112(8v)(8v-1)(8v-2)
            + 8(3v-c-3)(8v+7)(8v+6)(8v+5).
- GENERAL-M CLOSED FORM (derived this session, recorded as the
  groundwork for a general-M theorem; OBSERVATION-grade until
  formalized): for any M >= 1 and u with t = M+1+u >= 4,
    s_u = (t*v)!/(u*v+c+u)! * Psi_u,
    Psi_u = [(tv+1)..(tv+t-4)] * [4*Q4 + 2(t-1)t*Q3 + t*w*R3]
            - [2(uv+c-M)+(t-1)t] * [(uv+c-M+1)..(uv+c+u)],
  with Q4 = tv(tv-1)(tv-2)(tv-3), Q3 = tv(tv-1)(tv-2), R3 =
  (tv+t-1)(tv+t-2)(tv+t-3), w = (M-1)v-c-u.  Validated by
  reproducing the published M=3 kit's pinned constants exactly
  and by exact agreement with the raw engine for M in {1,2,4}
  on v in [2,14] all c (all u with t >= 4) and for M=3 on
  v in [2,25] all c.  The t < 4 corner cases (M=1 u<2, M=2 u<1)
  are exactly where the (N-4)!/(tv)! prefactor stops being a
  polynomial -- the closed-form shape degenerates there.
- Exact margin identity:
  margin(v,c) = (8v)!*(2v+c+2)!*Psi3(v,c)
                / (8*(7v)!*(3v+c+3)!*Psi2(v,c)).
- R-MONO with the SAME M-INDEPENDENT linear coefficients
  (now verified for M in {1,2,3,4}):
  margin(v,c+1) <= margin(v,c) iff
  Delta = (3v+c+4)*Psi3(v,c)*Psi2(v,c+1)
        - (2v+c+3)*Psi3(v,c+1)*Psi2(v,c) >= 0.
  The single quadrant 2D Newton certificate in coordinates
  v = c+1+e (total degree 16, ALL 153 nonzero b >= 0, b00 =
  24017094936576000, recon exact) covers EVERY step point
  c in [0, v-1], v >= 2 -- NO strips are needed for Delta.
  REMARK (stronger than needed): at M=4 the offset-0 quadrant
  v = c+e is ALSO all-nonneg for Delta (b00 = 2438553600 > 0),
  i.e. Delta > 0 even on the c = v line itself.
- Psi2 > 0 and Psi3 > 0 on the whole domain, each by ONE
  quadrant 2D Newton certificate (v = c+1+e; degrees 7 and 8;
  ALL nonzero b >= 0; b00 = 23768640 and 526901760) covering
  c <= v-1 plus ONE strip c = v (1D Newton at v0 = 2; degrees
  7 and 8; ALL b >= 0; b0 = 1530345600 and 73853216640);
  coverage is exhaustive (machine-checked).  The hoped-for
  offset-0 collapse did NOT happen for the Psi's: each
  offset-0 quadrant table has exactly ONE negative entry
  (b00 = -10080 for Psi2, -120960 for Psi3), so the strip
  count stabilizes at 1 per Psi (M=2: 2, M=3: 1, M=4: 1).
- V-MONO: margin(v+1,v+1) >= margin(v,v) iff NUM_X >= DEN_X
  with
    NUM_X = (8v+1)(8v+2)(8v+3)(8v+4)(8v+5)(8v+6)(8v+7)(8v+8)
            *(3v+3)(3v+4)(3v+5)*Psi3(v+1,v+1)*Psi2(v,v),
    DEN_X = (7v+1)(7v+2)(7v+3)(7v+4)(7v+5)(7v+6)(7v+7)
            *(4v+4)(4v+5)(4v+6)(4v+7)
            *Psi3(v,v)*Psi2(v+1,v+1),
  and D_exact := NUM_X - DEN_X has a 1D Newton certificate at
  v0 = 2 (degree 26, ALL 27 coefficients >= 0, b0 =
  36861534905051867854904937676800000), so V-MONO holds STRICTLY
  for all v >= 2 (the corner chain starts at (2,2) itself).
- FINAL ASSEMBLY: for v >= 2, c in [0, v]:
  margin(v,c) > margin(v,v) (c < v; strict R-MONO chain),
  margin(v,v) >= margin(2,2) = 610559/417505 > 1 (strict V-MONO
  induction), equality iff (v,c) = (2,2).  QED.

Consequences and observations (G7):
- The M=4 slice is clean: min a = 4v+5 >= 13, no a-threshold,
  no boundary boards -- the theorem covers the ENTIRE slice.
  Contrast: M=1 had three a=6 failures, M=2 had two v=2
  failures; M=3 and M=4 have none.
- d8(0) = s3-8*s2+24*s1-40*s0 = (s3-8*s2) + 8*(3*s1-5*s0): the
  theorem gives s3-8*s2 > 0; finite censuses (v in [2,60] all c
  + spots v in {100,150}, NOT theorems) show d8(0) > 0 and
  3*s1 > 5*s0 everywhere on the domain.  With 3*s1 > 5*s0 the
  theorem implies d8(0) > 0, tying to the K8365
  ROW-0-DOMINANCE row-0 chain (n=3, M=4 form; conditional on
  the 3*s1 > 5*s0 slice, which remains census-only here).

## Contents
- scripts/verify_rawstep3_m4.py: verification kit. 7 gates,
  40,774 exact checks, 0 failures, ALL GATES PASS
  (deterministic; rerun identical up to the elapsed-time
  field, ~6 s). Gates:
  G1-REG (engine + TAIL-5TERM decomposition, t = 5+u and
  w = 3v-c-u conventions, on the M=4 domain v in [2,25] all c,
  plus cross-M anchor points M in {1,2,3,4,7} and nine
  published-value anchors from K8379/K8380/K8381/K8382/K8383,
  including the K8383 anchor 149591/140085 and the new K8380
  M=4 census worst 610559/417505),
  G2-CF (both closed forms exact on v in [2,40] all c + spots
  v in {60,80,100}; positivity grid),
  G3-POS (Psi2 and Psi3 quadrant 2D certificates with FULL
  pinned nonzero b-tables (36 and 45 entries), pinned strip
  c=v for each, exhaustive coverage check, grid positivity),
  G4-RMONO (exact margin identity and exact step ratio identity
  at every grid point; equivalence iff; Delta > 0 grid; pinned
  quadrant certificate with FULL 153-entry b-table; step
  coverage machine check; strict c-monotonicity grid),
  G5-VMONO (exact corner ratio identity; equivalence iff;
  pinned D_exact certificate; strict corner monotonicity grid),
  G6-FINAL (anchor margin(2,2) = 610559/417505; assembly chains
  on v in [2,80] all c; strict-uniform (equality only at (2,2));
  uniform integer form 417505*s3 >= 4884472*s2 and direct
  s3 > 8*s2 on v in [2,60] all c + spots v in {100,150,200};
  census worst = anchor at (2,2)),
  G7-CONSEQ (slice cleanliness: min a = 13, worst point
  in-domain; d8(0)/3*s1>5*s0 censuses clearly marked as
  OBSERVATIONS; d8 split identity).
- output/rawstep3_m4_verification.json: kit output (ALL GATES
  PASS, all certificate constants, boundary characterization,
  deterministic flag).
- MANIFEST.sha256.

check.py/build.py could not be run (PC unreachable from this
scheduled lane).  11x11 empty board remains UNKNOWN; no verdicts
consumed; WIN/LOSS adjudication remains the chain owner's
prerogative.

RAW-STEP-3 status after this kit: M=0 PROVED (K8380, sharp
uniform 4096/729), M=1 PROVED (K8381, sharp attained margin
149990/133437, boundary a >= 7 fully characterized), M=2 PROVED
(K8382, sharp attained margin 3129836/2506595, sharp threshold
a >= 9, boundary fully characterized), M=3 PROVED (K8383, sharp
attained margin 149591/140085, slice clean), M=4 PROVED (this,
sharp attained margin 610559/417505, slice clean), M >= 5
census-only (K8380: M=7 v in [2,8] clean with worst at
(2,0,22)).  Next targets: a GENERAL-M theorem (the general
closed form is now derived and engine-validated for all
t = M+1+u >= 4, and the Delta linear coefficients are verified
M-independent for M in {1,2,3,4}; the remaining M-dependent
piece is the nonnegativity of the Psi/Delta certificates and
the Br correction term w = (M-1)v-c-u), the M=7 slice (same
machinery, t = 8+u), or the 3*s1 > 5*s0 family to close the
K8365 row-0 chain for M in {2,3,4}.
