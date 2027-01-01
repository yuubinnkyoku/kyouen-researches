# caps-m4row-rawstep3-b0allm-m1316-20270101

K8395 (0415z fast lane).  Two universal all-M structure theorems for
the RAW-STEP-3 program (u=3, s_u = NumL_a(a, M+1+u, v), board family
a = (M+1)v-c+(M+1), r = v-c), plus Theorems RAW-STEP-3-M13..M16.

## Theorem RAW-STEP-3-B0-ALLM (all M >= 9, universal)

For every M >= 9 and all v >= 2 with 0 <= c <= min(v, M-1-3v)
(the B=0 sub-region 0 <= 3v+c <= M-1 of the M-slice, where the
B-product B = prod_{k=-M+1}^{3}(3v+c+k) vanishes):

    s_3(v,c) > (M+4) s_2(v,c).

Proof chain (each step machine-verified in this kit, 112277 checks,
0 failures, 52.4 s):

- A1 B0-STRUCT: B = 0 exactly on 0 <= uv+c <= M-1 (uniform
  index-range argument).  On that region Psi_u = A*Br_u and
  s_u(v,c) = (t(v+1)-4)!/(uv+c+u)! * Br_u(v,c) in closed form
  (t = M+1+u, Br_u = 4Q4+2(t-1)t*Q3+t*w*R3 with T = tv,
  Q4 = T(T-1)(T-2)(T-3), Q3 = T(T-1)(T-2),
  R3 = (T+t-1)(T+t-2)(T+t-3), w = (M-1)v-c-u), verified against the
  NumL_a engine for M in 2..24, u in {2,3}, v in 0..12, c in 0..12
  (7840 checks, zero mismatch).
- A2 LEMMA F: the factorial part
  F(v,c) = ((M+4)v+M)!/((M+3)v+M-1)! * (2v+c+2)!/(3v+c+3)!
  satisfies F(v,c) >= F(2,2) = (3M+6)(3M+7)(3M+8)/990 for all M >= 9.
  Hand proof: F strictly decreases in c (step ratio
  (2v+c+3)/(3v+c+4) < 1), so the row-v minimum sits at
  c* = min(v, M-1-3v).  c* is unimodal, NOT monotone (the earlier
  scope-claim draft wrongly asserted monotonicity); the corrected
  step control is c*(v+1) <= c*(v)+1 (since
  min(v+1, M-4-3v) <= min(v+1, M-3v) = c*(v)+1) plus the row-(v+1)
  c-step ratio (2v+c+5)/(3v+c+7) >= 1/2, giving
  Y(v+1, c*(v+1)) >= Y(v+1, c*(v))/2.  With X(v+1)/X(v) >=
  (M+4)v+2M+4 >= 48 and Y(v+1,c)/Y(v,c) >= 4/9 the row minima
  increase: chain factor 48*(4/9)/2 = 32/3 > 1.  Base row v=2 has
  c*(2) = 2 for M >= 9.  Every inequality is also checked on the
  M in 9..30 grid (1895 checks).
- A3 LEMMA G: Br_3(v,c) >= Br_2(v,c) > 0 on the region for ALL
  M >= 9, via a finite all-M certificate: parametrize the region
  v_actual = v+2 (v >= 0), c >= 0, M = g+3*v_actual+c+1 = g+3v+c+7
  (g >= 0).  Br_3-Br_2 is then an exact 95-monomial polynomial in
  (g,v,c) with ALL coefficients >= 0 and constant term 1792560 > 0
  (re-derived independently inside the kit with stdlib 3-variable
  dict arithmetic; cross-tied to the integer closed form on R(M)
  for M in 9..24, 875 checks).  Br_2 > 0 on the region is checked
  directly on M in 9..24.
- A4 FINAL-1D: F(2,2) > M+4 for all M >= 9
  (27M^3+189M^2-552M-3624 > 0; value 26400 at M=9, increasing).
- Hence s_3/s_2 = F * (Br_3/Br_2) >= F(2,2) > M+4.

## Theorem ANCHOR-ALLM (independent second route)

s_3(2,2) > (M+4) s_2(2,2) for M = 0 and ALL M >= 3.

- M >= 9: exact closed form
  margin(M) = 8!(3M+8)(3M+7)(3M+6)Br_3(2,2) / (11!(M+4)Br_2(2,2)),
  Br_3(2,2) = (M+3)(M+4)(70M^3+421M^2+305M-1078),
  Br_2(2,2) = 2(M+2)(M+3)(35M^3+146M^2+39M-264),
  N-D = 120960(M+2)(M+3)(M+4)Q(M) with Q's Taylor expansion at
  M = 9 having all coefficients positive
  [78587140, 40216336, 7964063, 762614, 35289, 630], so
  margin(M) > 1 for all M >= 9 (A5, 49 checks).
- M = 0, 3..8: direct engine checks (A6).
- ERRATUM vs the scope claim 0ee26c08: the claim's "ALL M >= 0" was
  WRONG.  margin(2,2) < 1 at M = 1 (251/352) and M = 2
  (10234/15705): the point (2,2) is NOT the worst point of those
  slices (K8381/K8382 prove RAW-STEP-3-M1/M2 with other anchors).
  The correct statement is "M = 0 and all M >= 3".  A6 records the
  exact regression values.

## Corner closed forms (A8, 314 checks)

- delta-quad b00 = 12(M+4)!(M+3)! (M >= 2), all four M=13..16
  slices tie to the pinned Delta tables.
- psi-quad b00 = (2t-4)!/t! * Br_u(1,0) with factored
  Br_2(1,0) = 2(M+2)(M+3)(5M^3+12M^2-20M-39) (positive for all
  M >= 3) and Br_3(1,0) = 2(M+3)(M+4)(5M^3+19M^2-29M-112)
  (positive for all M >= 4); each cubic is increasing-positive
  from its base (value+derivative positive, f'' = 30M+24 resp.
  30M+38 > 0).
- strip b0 = Psi_u(2,2) = (3t-4)!/(2t)! * Br_u(2,2) (M >= 2u+3).
- d_exact b0 = (3T3)!/(2T3)! * 990 * Psi_3(3,3) Psi_2(2,2)
             - (3T2)!/(2T2)! * 32760 * Psi_3(2,2) Psi_2(3,3)
  (T2 = M+3, T3 = M+4), an exact identity for M >= 13, verified
  13..24 and tied to the pinned d_exact b0 of M in {13..16}.
  Positivity verified on 13..24 only; all-M positivity NOT claimed.

## Part B: Theorems RAW-STEP-3-M13/M14/M15/M16 (universal, per slice)

For every M in {13,14,15,16} board (v >= 2, c in [0, v],
a = (M+1)v-c+(M+1)), with s_u = NumL_a(a, M+1+u, v):

    M=13: s3 > 17*s2,  s3/s2 >= 697793067/5599660,
          anchor margin 41046651/5599660 at (2,2) (a=40)
    M=14: s3 > 18*s2,  s3/s2 >= 102087090/687159,
          anchor margin 5671505/687159 at (2,2) (a=43)
    M=15: s3 > 19*s2,  s3/s2 >= 547321619/3120480,
          anchor margin 28806401/3120480 at (2,2) (a=46)
    M=16: s3 > 20*s2,  s3/s2 >= 9293620/45274,
          anchor margin 464681/45274 at (2,2) (a=49)

Each constant is SHARP and attained only at (v,c) = (2,2).  All four
anchor boards (a=40/43/46/49) coincide with the RAW-STEP-4 anchors of
the same M published in K8392.  Certificate architecture IDENTICAL to
K8388/K8393/K8394: closed forms vs engine, Psi quadrant (e0=1) + strip
certificates (all b >= 0), R-MONO via the M-independent Delta (offset-0
quadrant, all b >= 0, degrees 44/47/50/53... nz 630/703/780/861),
V-MONO via D_exact (1D Newton at v0=2, degrees 53/56/59/62, all b >= 0),
FINAL uniform ratio, G7 corroboration census v in [2,40] all c plus
spots v in {60,80,100} (0 violations).

## Consequences

- RAW-STEP-3 (s3 > (M+4)s2 on the full M-slice) is now COMPLETELY
  resolved for M in {0..16} (K8380..K8384: M=0..4; K8387: M=5;
  K8388: M=6; K8393: M=7,8; K8394: M=9..12; this kit: M=13..16).
- D(p,3) is unconditional for M in {0..16}.
- The K8392 D(p,4) condition (needs RAW-STEP-3 of the same M) is now
  also resolved for M in {13..16} on top of K8394's M in {9..12}.
- Remaining for RAW-STEP-3: M >= 17.  For those M this kit's Part A
  covers the B=0 sub-region (0 <= 3v+c <= M-1) unconditionally; the
  open gap is the B>0 region (3v+c >= M, v >= M/4... c <= min(v,
  M-1-3v) empty there), where the B-product contributes.

## Files

- scripts/verify_rawstep3_b0allm_m1316.py : the kit (stdlib only,
  python3, ~52 s, 112277 checks).  Run:
  python3 verify_rawstep3_b0allm_m1316.py --json out.json
- output/rawstep3_b0allm_m1316_verification.json : verification
  record of the published run (all_gates_pass: true, 0 failures).

11x11 empty board remains UNKNOWN; no verdicts were consumed; WIN/LOSS
adjudication stays with the chain owner.
