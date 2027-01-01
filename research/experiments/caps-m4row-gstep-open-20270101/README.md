# caps m=4 row: G-STEP-OPEN kit (2345z fast lane, 2027-01-01)

Theorem G-STEP-OPEN closes the remaining open set M <= c of conjecture G-STEP
(K8365 (6): g(M+2) > g(M+1), all v >= 2, a >= 6). K8367 (G-STEP-S1) proved
M >= c+1; this kit proves the remaining rows M <= c (M + r <= v) completely,
in three slices (A) M = 0, (B) M = 1, (C) M >= 2. Together with K8367 this
CLOSES conjecture G-STEP. By COL1-AFFINE (K8365 (4)) the first beyond column
D(p,1) = Num(M+2) - (p+1)Num(M+1) is then positive in ALL rows.

## Slice structure (all exact, stdlib Fraction, no floating point)

- (A) G-STEP-M0 (M = 0, 6 <= a <= v+1, c in [0, v-5], v >= 5): exact closed
  forms s0 = 3(v!/c!)(v-c-4), s1 = 2C*Psi/(2v+1), elementary chain
  Psi >= 6v-4, C*c!/v! >= ((2v+1)/v)^n > 2^n, 2^(n+1) >= 3(n-4) => s1 > 2 s0.
- (B) G-STEP-M1 (M = 1, 1 <= c <= min(v, 2v-4), v >= 3): exact closed forms
  s0 = 2C0*Psi0/(2v+1), s1 = D*Phi1; chain D/C0 >= (3/2)^(v+1) >= 243/32,
  Phi1 >= Phi1(v,v) = P(v)/((3v+2)(3v+1)), Psi0 <= 8v^2-18v+6, polynomial
  certificate 243 P(v)(2v+1) > 192(8v^2-18v+6)(3v+2)(3v+1) => s1 > 3 s0;
  v = 3 finite.
- (C) G-STEP-M2C (M >= 2, M <= c <= v, v >= 2): K8367-style chain with the
  u = 0 correction kept as an upper bound s0 <= P0*Br0; sufficient condition
  W*(Br1/Br0)*(1-tau1) > M+2 with W = P1/P0, tau1 = corr1/(P1*Br1):
  - Br1 > Br0 > 0: M = 2: Br1-Br0 = A(v)r + B(v) (A all-coeff-pos,
    B(v) = 700v^4+68v^3-904v^2-80v-24, binomial certs at 2); M >= 3: part3
    ratio chain w0(4M+10) > M^2+6M+11 via w0 >= M-1 and 3M^2-21 > 0.
  - Br1 > 4*Q3'_1: M = 2: 320v^3-384v^2+4v-6 > 0 (cert at 2); M >= 3:
    part3_1 > 0 (w1 >= M-2 >= 1).
  - W telescope (K8366, unconditional): W = prod_{i=0}^{v}(N0-3+i)/(c+1+i)
    >= f^(v+1), f = (N0-3+v)/(c+1+v) >= ((M+2)v+M-2)/(2v+1);
    M = 2: W >= (8/5)^(v+1); M >= 3: W >= 2^(v+1).
  - tau1 <= relb(delta1) (K8367 telescope, delta1 = 2v-M-r in [v, 2v-2]):
    M = 2: relb(2v-2) = v(v+2)/((4v-3)(4v-1)) <= 8/35 (exact identity
    8/35 - relb = 3(v-2)(31v-4)/(35(4v-3)(4v-1))); M >= 3: relb <=
    v^2(4v-4+x^2-x)/(xv-3)^3 <= 1/4 via G(x,v) = (xv-3)^3 - 4v^2(4v-4+x^2-x)
    >= 0 (G(5,3) = 720, 2D Newton certificate).
  - Br1/Br0 >= 3 for M = 2 (ratio monotone in r, r-free sign S(v) >= 0 for
    v >= 3 by Newton cert; v = 2 single point 451/120 >= 3; v >= 3 min at
    r = v-2: Br1-3Br0 = 65v^4+831v^3-1208v^2-300v-72, binomial cert at 3).
  - final: M = 2: (8/5)^(v+1)*3*(27/35) >= (512/125)(81/35) > 4;
    M >= 3: 2^(v+1)*(3/4) > v+2 >= M+2.

## Run

    python3 scripts/verify_gstep_open.py

9 gates, 186,148 checks, 0 failures, ALL GATES PASS (3.4 s, deterministic,
stdlib only, exact Fraction). Re-run reproduces byte-identical stdout and
output/gstep_open_verification.json. check.py / build.py not run (no PC
access from this lane; repo tooling unaffected).

## Epistemic status

- Theorem G-STEP-OPEN: PROVED (hand proof above, machine-checked chain).
- Conjecture G-STEP: CLOSED = K8367 (M >= c+1) + this kit (M <= c).
- Corollary: first beyond column D(p,1) positive in all rows (COL1-AFFINE).
- 11x11 empty board: UNKNOWN (unchanged). Verdicts not consumed. All-row
  adoption-pending scratch. WIN/LOSS adjudication remains chain-owner-only.
- Kit provenance: the first build of this kit was lost to a sandbox
  environment reset before push; this is an independent rebuild from the
  recorded proof structure, re-verified end to end (all anchors match the
  K8365/K8367 published values, e.g. worst open-set census point
  (a,v,M,r) = (7,2,2,0): s1/s0 = 3836/195, s1/((M+2)s0) = 959/195).

## Files

- scripts/verify_gstep_open.py — the verifier (9 @gate gates, fail-closed).
- output/gstep_open_verification.json — machine-readable summary.
- MANIFEST.sha256 — sha256 of the three files above.
