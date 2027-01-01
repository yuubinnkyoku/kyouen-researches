# caps-m4row-rawstep2-m0-20270101

Theorem RAW-STEP-2-M0 + Lemma S0CF + Theorem SHARP-A5 (K8378, 0245z fast
lane): for every v >= 5 and every a in [6, v+1] (the M = 0 slice on the
framework domain a >= 6; r = a-1 in [5,v], c = v-r in [0, v-5]):
s2 > 3*s1, s_u = NumL_a(a, 1+u, v). Together with K8373 (M=2), K8374
(M in [3,6]) and K8377 (M >= 7), the M=1 slice is the ONLY remaining gap of
conjecture RAW-STEP-2 on the domain a >= 6.

New structural results:
- Lemma S0CF (universal on the same domain): s0 = NumL_a(a, 1, v)
  = 3*(v!/c!)*(a-5) > 0. Exact closed form; s0 > 0 unconditionally.
- Theorem SHARP-A5 (universal): the restriction a >= 6 is SHARP for
  RAW-STEP-2 at M = 0. At a = 5 (r = 4, requires v >= 4):
  s1 = 16v(v-1)(2v-1), s2 = 72v(3v-1), so 3*s1 - s2 = 24v(4v^2-15v+5) > 0
  for all v >= 4 (1D Newton certificate at v0=4: [864, 2736, 2160, 576]).
  RAW-STEP-2 FAILS at a = 5 for every admissible v, and s2/s1 -> 0.
  Boundary context for M=1: a=5 also fails there at both admissible points
  (v,r) = (2,1), (3,0) (finite exact facts).

## Contents
- scripts/verify_rawstep2_m0.py: verification kit. 7 gates, 49,162 exact
  checks, 0 failures, ALL GATES PASS (deterministic; rerun identical up to
  the elapsed-time field, 0.3-0.4 s). Gates:
  G1-REG (engine + TAIL-5TERM decomposition s_u = P_u*Br_u - corr_u with
  corr_u = 2*t5+t6, u in {0,1,2}, on the M=0 wedge v in [5,20] all c, plus
  M >= 2 anchor points tying to the K8373/K8374/K8377 engine),
  G2-CF (closed forms s1 = 2*E1*Psi/X, s2 = E2*A/Y exact on the full wedge
  v in [5,45] all c + spots to v=150),
  G3-POS (A, Psi strictly decreasing in c; A >= A(v,v-5) = 81v^2-63v+66 > 0,
  Psi >= Psi(v,v-5) = 6v-4 > 0; boundary identities to v=80),
  G4-ERATIO (E2/E1 = prod_{i=1..v} (2v+i)/(v+c+i-1) exact; denominator bound
  c <= v-5; telescope rho(v) = prod_{j=0..5} (3v-5+j)/(2v-5+j); factorwise
  >= 3/2 iff j <= 5; E2/E1 >= 729/64 on grid),
  G5-HCERT (H = A*X/(Psi*Y) >= 3/2 on grid v in [5,120] all c with argmin
  H = 222/143 at (v,c)=(5,0); identity H - 3/2 = D/(2*Psi*Y) with
  D = 2*A*X - 3*Psi*Y; 2D Newton certificate in QUADRANT coordinates
  v = c+5+e: b-table b_{jk} = sum (-1)^(j-m+k-n) C(j,m)C(k,n) Dq(m,n)
  recomputed from scratch, all 64 entries of [0,7]^2 >= 0, b_{jk} = 0 for
  j+k > 5 (total degree 5), b00 = 3600 > 0, reconstruction exact on
  [0,25]^2, Dq >= 3600; D spot checks to v=800),
  G6-FINAL (margin = s2/(3*s1) = (E2/E1)*H/6 exact identity; uniform
  constant (729/64)*(3/2)/6 = 729/256 > 1; direct integer census s2 > 3*s1
  on v in [5,80] all c + spots v in {150,250} all c; grid worst margin
  20451469/5258872 ~ 3.89 at (80,75) = the a=6 edge),
  G7-CONSEQ (S0CF exact on v in [5,45] all c; G-CONV
  d3(0) = s2 - 3*s1 + 3*s0 > 0 on v in [5,60] all c; SHARP-A5 closed forms
  + Newton certificate + failure census v in [4,60]; M=1 a=5 boundary
  facts).
- output/rawstep2_m0_verification.json: run record.
- MANIFEST.sha256: checksums.

## Proof structure (see script docstring for the full statement)
- Closed forms: E1 = (2v)!/(v+c-1)!, E2 = (3v)!/(2v+c-1)!,
  X = (v+c)(v+c+1), Y = (2v+c)(2v+c+1)(2v+c+2),
  Psi = 5v^2-4cv-21v-c^2-3c+6   [K8368 G-STEP-M0 reuse],
  A = 65v^3-237v^2-80v-24-51v^2c-75vc-28c-12vc^2-12c^2-2c^3   [new].
- margin = s2/(3*s1) = (E2/E1)*H/6 with H = A*X/(Psi*Y)  (exact algebra).
- POS: A, Psi strictly decreasing in c (all c-coefficients negative),
  hence A >= 81v^2-63v+66 > 0 and Psi >= 6v-4 > 0 on the wedge.
- ERATIO: E2/E1 = prod_{i=1..v} (2v+i)/(v+c+i-1) >= prod (2v+i)/(2v+i-6)
  (c <= v-5) = rho(v) = prod_{j=0..5} (3v-5+j)/(2v-5+j) (telescope)
  >= (3/2)^6 = 729/64 (each factor >= 3/2 iff j <= 5).
- HCERT: H >= 3/2 iff D := 2*A*X - 3*Psi*Y >= 0 (POS + Y > 0).
  D >= 0 by the 2D Newton certificate in quadrant coordinates v = c+5+e
  (the wedge becomes the full quadrant c,e >= 0): Dq has total degree 5,
  all 20 nonzero binomial-basis coefficients nonnegative, b00 = 3600 > 0.
  NOTE: the naive certificate in (v,d) coordinates at (5,0) FAILS (7
  negative mixed coefficients); the quadrant parametrization is the one
  that works.
- FINAL: margin >= (729/64)*(3/2)/6 = 729/256 > 1. QED.
- Consequences (same dependent chain as K8373/K8374/K8377): S0CF gives
  s0 > 0, so G-CONV d3(0) = s2 - 3*s1 + 3*s0 > 3*s0 > 0 on every M=0
  board with a in [6, v+1]; via K8365 ROW-0-DOMINANCE (i) n=2, the second
  beyond column D(p,2) has all-row positivity on M=0 boards; g-ascent
  step 2 for M=0 follows via the same weight identity
  (M+3)^{(M+1)} = ((M+3)/2)(M+2)^{(M+1)} as in K8373/K8377.

Engine identical to the K8368/K8373/K8374/K8377 kits (NumL_a row values,
geom Br_u). All arithmetic exact (fractions.Fraction). stdlib only.
Deterministic. check.py/build.py NOT run (PC unreachable from this
sandbox). 11x11 empty board remains UNKNOWN; verdicts not consumed; all
rows adoption-pending scratch; WIN/LOSS adjudication is the chain owner's
prerogative.
