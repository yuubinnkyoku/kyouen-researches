# caps-m4row-rawstep3-m3-20270101

Theorem RAW-STEP-3-M3 (K8383, 0245z fast lane): the M=3 slice of
conjecture RAW-STEP-3 is closed with a SHARP ATTAINED uniform
constant -- and, unlike M=1 and M=2, the slice is CLEAN: there
are no boundary exceptions anywhere.  For every M=3 board
(v >= 2, c in [0, v], a = 4v-c+4 in [3v+4, 4v+4], r = v-c),
with s_u = NumL_a(a, 4+u, v):

    s3 > 7*s2,   and uniformly   margin := s3/(7*s2) >= 149591/140085,
    i.e. s3/s2 >= 1047137/140085  (149591/140085 = 1.06786...),

with equality attained EXACTLY at (v,c) = (2,2) (the board a=10)
and nowhere else.  The K8380 census worst point (v,r,a) =
(2,0,10) IS the anchor.  With K8380 (M=0), K8381 (M=1) and
K8382 (M=2), this resolves RAW-STEP-3 for M in {0,1,2,3}.

New structural results:
- Closed forms for BOTH numerator rows of the M=3 slice, each
  with NO extra denominator beyond the factorial ratio (both
  exact identities on v in [2,40] all c, verified against the
  raw engine, plus spots v in {60,80,100}):
    s2 = (6v)!/(2v+c+2)! * Psi2,
      Psi2 = (6v+1)(6v+2)*Br2 - (2v+c-2)(2v+c-1)(2v+c)(2v+c+1)
             *(2v+c+2)*(4v+2c+24),
      Br2 = 4(6v)(6v-1)(6v-2)(6v-3) + 60(6v)(6v-1)(6v-2)
            + 6(2v-c-2)(6v+5)(6v+4)(6v+3),
    s3 = (7v)!/(3v+c+3)! * Psi3,
      Psi3 = (7v+1)(7v+2)(7v+3)*Br3
           - (3v+c-2)(3v+c-1)(3v+c)(3v+c+1)(3v+c+2)(3v+c+3)
             *(6v+2c+36),
      Br3 = 4(7v)(7v-1)(7v-2)(7v-3) + 84(7v)(7v-1)(7v-2)
            + 7(2v-c-3)(7v+6)(7v+5)(7v+4).
- Exact margin identity:
  margin(v,c) = (7v)!*(2v+c+2)!*Psi3(v,c)
                / (7*(6v)!*(3v+c+3)!*Psi2(v,c)).
- R-MONO with the SAME linear coefficients as M=1/M=2:
  margin(v,c+1) <= margin(v,c) iff
  Delta = (3v+c+4)*Psi3(v,c)*Psi2(v,c+1)
        - (2v+c+3)*Psi3(v,c+1)*Psi2(v,c) >= 0.
  This is M-INDEPENDENT: the factorial prefactor of the margin
  always carries the c-dependence (2v+c+2)!/(3v+c+3)!, so the
  step ratio is (2v+c+3)/(3v+c+4) for every M.  The single
  quadrant 2D Newton certificate in coordinates v = c+1+e
  (total degree 14, ALL 120 nonzero b >= 0, b00 =
  12458722752000, recon exact) covers EVERY step point
  c in [0, v-1], v >= 2 -- NO strips are needed for Delta.
  Every covered point has Delta >= b00 > 0, so R-MONO is
  STRICT.
- Psi2 > 0 and Psi3 > 0 on the whole domain, each by ONE
  quadrant 2D Newton certificate (v = c+1+e; degrees 6 and 7;
  ALL nonzero b >= 0; b00 = 483840 and 6441120) covering
  c <= v-1 plus ONE strip c = v (1D Newton at v0 = 2; degrees 6
  and 7; ALL b >= 0; b0 = 22821120 and 927924480); coverage is
  exhaustive (machine-checked).  The quadrant offset moved
  again: M=1 needed v = c+5+e with 5 strips, M=2 needed
  v = c+2+e with 2 strips, M=3 needs only v = c+1+e with 1
  strip.
- V-MONO: margin(v+1,v+1) >= margin(v,v) iff NUM_X >= DEN_X
  with
    NUM_X = (7v+1)(7v+2)(7v+3)(7v+4)(7v+5)(7v+6)(7v+7)
            *(3v+3)(3v+4)(3v+5)*Psi3(v+1,v+1)*Psi2(v,v),
    DEN_X = (6v+1)(6v+2)(6v+3)(6v+4)(6v+5)(6v+6)(4v+4)(4v+5)
            *(4v+6)(4v+7)*Psi3(v,v)*Psi2(v+1,v+1),
  and D_exact := NUM_X - DEN_X has a 1D Newton certificate at
  v0 = 2 (degree 23, ALL 24 coefficients >= 0, b0 =
  97696032434931564026265600000), so V-MONO holds STRICTLY for
  all v >= 2 (the corner chain starts at (2,2) itself).
- FINAL ASSEMBLY: for v >= 2, c in [0, v]:
  margin(v,c) > margin(v,v) (c < v; strict R-MONO chain),
  margin(v,v) >= margin(2,2) = 149591/140085 > 1 (strict V-MONO
  induction), equality iff (v,c) = (2,2).  QED.

Consequences and observations (G7):
- The M=3 slice is clean: min a = 3v+4 >= 10, no a-threshold,
  no boundary boards -- the theorem covers the ENTIRE slice.
  Contrast: M=1 had three a=6 failures, M=2 had two v=2
  failures.
- d7(0) = s3-7*s2+21*s1-35*s0 = (s3-7*s2) + 7*(3*s1-5*s0): the
  theorem gives s3-7*s2 > 0; finite censuses (v in [2,60] all c
  + spots v in {100,150}, NOT theorems) show d7(0) > 0 and
  3*s1 > 5*s0 everywhere on the domain.  With 3*s1 > 5*s0 the
  theorem implies d7(0) > 0, tying to the K8365
  ROW-0-DOMINANCE row-0 chain (n=3, M=3 form; conditional on
  the 3*s1 > 5*s0 slice, which remains census-only here).

DEVELOPMENT NOTE (recorded): an early exploration script built
Delta with the WRONG linear coefficients (4v+c+5)/(3v+c+4)
(mechanically incrementing the M=2 ones).  The correct
comparison polynomial is M-INDEPENDENT,
(3v+c+4)/(2v+c+3), because the margin prefactor's c-dependence
(2v+c+2)!/(3v+c+3)! does not involve M.  The kit's full pinned
b-table discipline caught the mismatch immediately (106 pinned
check failures on first run), the certificate was regenerated
for the correct Delta (also all-nonneg, b00 = 12458722752000),
and the exact step-ratio identity + iff checks (which passed
with the correct Delta from the start) pinned down the right
polynomial.  Same lesson class as the K8381/K8382 errata:
grid iff checks alone cannot distinguish a wrong comparison
polynomial when both sides agree on the grid; exact ratio
identities plus pinned certificates do.

## Contents
- scripts/verify_rawstep3_m3.py: verification kit. 7 gates,
  40,412 exact checks, 0 failures, ALL GATES PASS
  (deterministic; rerun identical up to the elapsed-time
  field, ~4.1 s). Gates:
  G1-REG (engine + TAIL-5TERM decomposition, t = 4+u and
  w = 2v-c-u conventions, on the M=3 domain v in [2,25] all c,
  plus cross-M anchor points and eight published-value anchors
  from K8379/K8380/K8381/K8382, including the K8382 anchor
  3129836/2506595 and the K8380 M=3 census worst
  149591/140085),
  G2-CF (both closed forms exact on v in [2,40] all c + spots
  v in {60,80,100}; positivity grid),
  G3-POS (Psi3 and Psi2 quadrant 2D certificates with FULL
  pinned nonzero b-tables (36 and 28 entries), pinned strip
  c=v for each, exhaustive coverage check, grid positivity),
  G4-RMONO (exact margin identity and exact step ratio identity
  at every grid point; equivalence iff; Delta > 0 grid; pinned
  quadrant certificate with FULL 120-entry b-table; step
  coverage machine check; strict c-monotonicity grid),
  G5-VMONO (exact corner ratio identity; equivalence iff;
  pinned D_exact certificate; strict corner monotonicity grid),
  G6-FINAL (anchor margin(2,2) = 149591/140085; assembly chains
  on v in [2,80] all c; strict-uniform (equality only at (2,2));
  uniform integer form 140085*s3 >= 1047137*s2 and direct
  s3 > 7*s2 on v in [2,60] all c + spots v in {100,150,200};
  census worst = anchor at (2,2)),
  G7-CONSEQ (slice cleanliness: min a = 10, worst point
  in-domain; d7(0)/3*s1>5*s0 censuses clearly marked as
  OBSERVATIONS; d7 split identity).
- output/rawstep3_m3_verification.json: kit output (ALL GATES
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
(K8382, sharp attained margin 3129836/2506595, sharp threshold
a >= 9, boundary fully characterized), M=3 PROVED (this, sharp
attained margin 149591/140085, slice clean), M >= 4 census-only
(K8380: M=4 v in [2,12] clean with worst at (2,0,13), M=7
v in [2,8] clean with worst at (2,0,22)). Next targets: the
M=4 slice (same machinery; the quadrant offsets keep moving
toward c=v, so strips may vanish entirely), or a GENERAL-M
theorem for the R-MONO step-ratio shape (the linear comparison
coefficients (3v+c+4)/(2v+c+3) are now verified M-independent
for M in {1,2,3}).
