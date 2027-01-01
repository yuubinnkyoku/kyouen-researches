# caps-m4row-rawstep2-m1-20270101

Theorem RAW-STEP-2-M1 + Lemma S0CF-M1 (K8379, 0245z fast lane): for every
v >= 2 and every c in [0, min(v, 2v-4)] (the M = 1 slice on the framework
domain a >= 6; a = 2v-c+2 in [6, 2v+2], r = v-c): s2 > 4*s1, with
s_u = NumL_a(a, 1+u, v). Together with K8378 (M=0), K8373 (M=2), K8374
(M in [3,6]) and K8377 (M >= 7), this CLOSES conjecture RAW-STEP-2 on the
framework domain: it holds for ALL M >= 0 whenever a >= 6.

New structural results (both universal on the same domain):
- Lemma S0CF-M1: s0 = NumL_a(a, 2, v)
  = 2*(2v)!/c! * [2*(2v-2)^2 - (2v+1)c - c^2] > 0. The bracket is
  strictly decreasing in c; its worst case is c = min(v, 2v-4):
  v >= 4 -> c = v -> 5v^2-17v+8 (discrete monotonicity: P(v+1)-P(v) =
  10v-12 > 0 for v >= 2, P(3) = 2 > 0, so P > 0 for all v >= 3);
  v in {2,3} finite (8 and 14).
- R-MONO and V-MONO certificates for margin(v,c) = s2/(4*s1): margin is
  strictly decreasing in c and margin(v,v) is strictly increasing in v,
  with global minimum margin(4,4) = 3464/2035 > 1. The two monotonicity
  steps are certified by quadrant 2D Newton certificates (v = c+4+e) plus
  1D Newton strip certificates at v0 = 4, all coefficients nonnegative.

## Contents
- scripts/verify_rawstep2_m1.py: verification kit. 7 gates, 37,624 exact
  checks, 0 failures, ALL GATES PASS (deterministic; rerun identical up
  to the elapsed-time field, ~1.2 s). Gates:
  G1-REG (engine + TAIL-5TERM decomposition s_u = P_u*Br_u - corr_u with
  corr_u = 2*t5+t6, u in {0,1,2}, on the M=1 domain v in [2,25] all c,
  plus M in {0,2,3,7} anchor points tying to the
  K8368/K8373/K8374/K8377/K8378 engine),
  G2-CF (closed forms s1 = E1*Psi1/D1', s2 = E2*Psi2/D2, S0CF-M1,
  exact on the full domain v in [2,45] all c + spots to v=100),
  G3-PSI2 (Psi2 > 0: quadrant 2D Newton certificate in coordinates
  v = c+4+e covering c <= v-4 (total degree 4, all b >= 0, b00 = 190128,
  reconstruction exact on [0,20]^2) + strips c = v-k, k in {0,1,2,3}
  (1D Newton at v=4, degrees 4, all b >= 0, b[0] = 41568/84168/122736/
  157872) + grid v in [4,60] all c + finite v in {2,3};
  Psi1 > 0 via s1 = E1*Psi1/D1' with E1, D1' > 0 and s1 > 0 by
  G-STEP (K8367/K8368), grid-checked),
  G4-RMONO (margin = Er*H1/4 exact identity; equivalence
  margin(v,c+1) <= margin(v,c) iff Delta1(v,c) >= 0 with
  Delta1 = Psi2(v,c)*Psi1(v,c+1)*(2v+c+3) - Psi2(v,c+1)*Psi1(v,c)*(v+c+2),
  0 failures on the grid; quadrant 2D certificate for Delta1 (total
  degree 9, all b >= 0, b00 = 43482776832, reconstruction exact on
  [0,16]^2) + strips k in {1,2,3} (1D Newton at v=4, degree 9, all
  b >= 0); direct margin c-monotonicity grid),
  G5-VMONO (D_V = NUM - DEN, degree 22, 1D Newton certificate at v=4,
  all 23 b >= 0, b0 = 4905151100151489847296000, reconstruction exact
  v in [4,80]; equivalence margin(v+1,v+1) >= margin(v,v) iff
  D_V(v) >= 0, 0 failures; strict v-monotonicity grid),
  G6-FINAL (anchor margin(4,4) = 3464/2035 > 1 exact; finite margins
  v=2: 343/165, v=3: 3817/609, 2915/868, 550/303 all > 1; assembly
  chain margin(v,c) >= margin(v,v) >= margin(4,4) on v in [4,80] all
  c; direct integer census s2 > 4*s1 on v in [2,80] all c + spots
  v in {120,200}; grid worst margin = 3464/2035 at (v,c) = (4,4)),
  G7-CONSEQ (S0CF-M1 positivity: bracket strictly decreasing in c,
  worst-case identity 5v^2-17v+8 at c=v with discrete monotonicity
  certificate; s0 > 0 grid; G-CONV d4(0) = s2 - 4*s1 + 6*s0 > 6*s0 > 0
  grid; a=5 boundary: both M=1 admissible boards (v,r) = (2,1),(3,0)
  fail with margins -18/5 and -65/12).
- output/rawstep2_m1_verification.json: run record.
- MANIFEST.sha256: checksums.

## Proof structure (see script docstring for the full statement)
- Closed forms: E1 = (3v)!/(v+c-2)!, E2 = (4v)!/(2v+c-2)!,
  D1' = 3v(v+c-1)(v+c)(v+c+1), D2 = (2v+c-1)(2v+c)(2v+c+1)(2v+c+2),
  Psi1 = 4(3v)(3v-1)(3v-2)(3v-3) + 12(3v)(3v-1)(3v-2)
         - 3(c+1)(3v)(3v+1)(3v+2) - 6v(v+c)(v+c+1)(v+c+2),
  Psi2 = 4(4v)(4v-1)(4v-2)(4v-3) + 24(4v)(4v-1)(4v-2)
         - 4(c+2)(4v+1)(4v+2)(4v+3)
         - 2*D2 - 12(2v+c)(2v+c+1)(2v+c+2),
  s1 = E1*Psi1/D1',  s2 = E2*Psi2/D2.
- margin = s2/(4*s1) = Er*H1/4, where
  Er = (4v)!/(3v)! * (v+c-2)!/(2v+c-2)!,  H1 = Psi2*D1'/(Psi1*D2).
- PSI2 > 0: quadrant certificate (covers c <= v-4) + strips
  c = v-k, k in {0,1,2,3} (cover c in {v-3,...,v}) + finite v in {2,3}.
  Psi1 > 0 from G-STEP (K8367/K8368: s1 > 0 for all a >= 6) since
  E1, D1' > 0. All later divisions are by positive quantities.
- R-MONO: margin(v,c+1) <= margin(v,c) iff Delta1 >= 0 (exact
  cross-multiplication; every factor positive). Delta1 >= 0 by quadrant
  certificate + strips k in {1,2,3} (these plus the quadrant cover every
  step c in [0, v-1] for v >= 4). Hence margin(v,c) >= margin(v,v).
- V-MONO: margin(v+1,v+1) >= margin(v,v) iff D_V(v) >= 0 (degree 22,
  all-nonnegative 1D Newton certificate at v=4). By induction
  margin(v,v) >= margin(4,4) = 3464/2035 > 1 for all v >= 4.
- FINAL: v >= 4: margin(v,c) >= margin(4,4) > 1; v in {2,3}: finite
  exact check. QED: s2 > 4*s1 on the whole M=1 domain.
- Consequences (same dependent chain as K8373/K8374/K8377/K8378):
  S0CF-M1 gives s0 > 0, so G-CONV d4(0) = s2 - 4*s1 + 6*s0 > 6*s0 > 0
  on every M=1 board with a >= 6; via K8365 ROW-0-DOMINANCE (i) n=2,
  the second beyond column D(p,2) has all-row positivity on M=1
  boards; g-ascent step 2 for M=1 via the weight identity
  (M+3)^(M+1) = ((M+3)/2)(M+2)^(M+1) with M=1. With K8378 (M=0),
  K8373 (M=2), K8374 (M in [3,6]), K8377 (M >= 7): D(p,2) all-row
  positivity and g-ascent step 2 are now UNCONDITIONAL on the whole
  framework domain a >= 6, all M >= 0.

NOTE on two derivation bugs found and fixed during development (kept
for the record): an early R-MONO candidate used a weighted
cross-multiplication Delta1' = (v+c)(2v+c+2)A - (v+c+1)(2v+c)B that is
NOT equivalent to margin monotonicity (it is strictly weaker for
c >= 1); and an early V-MONO NUM/DEN pair had (2v)^2 in place of
3v*(2v) in DEN, again proving only a weaker claim. The kit certifies
the EXACT cross-multiplications, and its equivalence gates check the
claimed iff against direct margins at every grid point.

Engine identical to the K8368/K8373/K8374/K8377/K8378 kits (NumL_a row
values, geom Br_u). All arithmetic exact (fractions.Fraction). stdlib
only. Deterministic. check.py/build.py NOT run (PC unreachable from
this sandbox). 11x11 empty board remains UNKNOWN; verdicts not
consumed; all rows adoption-pending scratch; WIN/LOSS adjudication is
the chain owner's prerogative.
