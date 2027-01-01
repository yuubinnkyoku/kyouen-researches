# caps-m4row-rawstep2-m7inf-20270101

Theorem RAW-STEP-2-M7INF + Lemma CORR-EXACT (K8377, 0245z fast lane):
for every M >= 7, every v >= 2, every r in [0,v]: s2 > (M+3)*s1.
Together with K8373 (RAW-STEP-2-M2) and K8374 (RAW-STEP-2-M3-M6) this
closes conjecture RAW-STEP-2 for ALL M >= 2: the second beyond-column
D(p,2) row-0 coefficient G-CONV is positive for every board with M >= 2
(via K8365 ROW-0-DOMINANCE (i) n=2), hence D(p,2) has all-row positivity
there, and g-ascent step 2 g(M+3) > g(M+2) follows (M >= 2). M = 0 / M = 1
slices remain open (K8373 scope-out, coarse sufficient conditions fail).

## Contents
- scripts/verify_rawstep2_m7inf.py: verification kit. 8 gates, 116,629 exact
  checks, 0 failures, ALL GATES PASS (deterministic; rerun identical, 3.6 s).
  Gates: G1-REG (engine anchors + K8373/K8374 published constants + closed
  form to M=100 + TAIL-5TERM regression), G2-CORR-ID (CORR-EXACT identity
  corr_u = 2t5+t6 = F_u*(2*delta_u+(t_u-1)t_u) + trichotomy + engine
  cancellation 2v+t-a+w=0, u in {0,1,2}, M in [2,45]), G3-CANCEL (delta2 >= 1
  case: factorwise delta-cancellation identity + tau2 <= rb2x + Br2 > 4Q3 +
  preconditions Mv+r >= 7 / w2 >= 8, M in [7,40]), G4-ZERO (delta2 = 0 case:
  corr2 = tv2!*(M+2)(M+3) exact + tau2 <= B(v,M) <= Bs(M) = (M+3)/(16*3^(M+2))
  + Bs decreasing + zero-point enumeration completeness, M in [7,60]),
  G5-NEG (delta2 <= -1 case: corr2 = 0 exactly => tau2 = 0, s2 = P2*Br2
  exactly; corr1 >= 0 everywhere), G6-WORST (WORST-POINT census reuse
  M in [7,35] + m0cf increasing poly 18M^3+147M^2+363M+284 > 0 + telescope
  conditions + final constant (169/40)*(157459/157464) > 1), G7-ASSEMBLY
  (exact reformulation identity + per-case chain bounds + uniform constant,
  M in [7,35] x v in [2,10] all r), G8-DIRECT (direct integer census
  M in [7,30] x v in [2,8] + M in [7,15] x v in [9,12] + M in [2,6] closure
  regression + G-CONV d_{M+3}(0) > 0; worst census margin
  s2/((M+3)s1) = 7.0806).
- output/rawstep2_m7inf_verification.json: run record.
- MANIFEST.sha256: checksums.

## Proof structure (see script docstring for the full statement)
- CORR-EXACT (new, M-uniform): corr_u = 2*t5 + t6 = F_u*(2*delta_u+(t_u-1)t_u)
  with F_u = prod_{j=delta_u+1}^{tv_u} j. TRICHOTOMY: delta_u >= 1 =>
  corr_u > 0; delta_u = 0 => corr_u = tv_u!*(t_u-1)t_u > 0 (t6 origin);
  delta_u <= -1 => corr_u = 0 EXACTLY (F_u contains the factor 0). This
  strengthens TAIL-5TERM (corr_u >= 0) to an exact identity with the zero
  classification, and resolves K8374's obligation (b) at delta2 <= -1 in
  the strongest possible form (tau2 = 0 exactly, s2 = P2*Br2 exactly).
- Case delta2 >= 1 (v = 2 has no such points for M >= 7): DELTA-CANCEL-GEN:
  tau2 <= rb2x by exact factorwise cancellation, valid whenever Mv+r >= 7
  (automatic for M >= 7 since Mv >= 14) and Br2 >= 4*Q3 (w2 >= 5v-2 >= 8):
  the two cancellation identities are F2/Q3 = prod_{j=d2+1}^{tv2-4} j and
  [prod_{j=d2+1}^{tv2-4} j]/P2 = prod_{i=1}^{M+2}(d2+i)/prod_{i=0}^{M+2}(tv2-3+i),
  which compose with the rb2x definition to tau2 <= rb2x with equality of
  the bounding expressions. Chain >= Wb*(1-rb2x) = (M+3)*m0(v,M,r) >=
  (M+3)*m0cf(M) > M+3 (K8374 WORST-POINT, all M >= 3, reused).
- Case delta2 = 0 (M >= 7 forces v >= ceil(M/3) >= 3, r = 3v-M in [0,v]):
  ZERO-TAU: tau2 <= B(v,M) = (M+2)(M+3)(M+2)!*((M+3)v-4)!/(4*((M+3)(v+1)-4)!)
  via Br2 >= 4Q3 and P2 = ((M+3)(v+1)-4)!/(M+2)!; B(v,M) <= Bs(M) :=
  (M+3)/(16*3^(M+2)) (factorwise: (M+3)v-3+j >= 3M+6+j for v >= 3; pairing
  k/(3M+5+k) <= 1/3 for k <= M+2); Bs strictly decreasing, Bs(7) =
  5/157464 < 1/2. Chain >= Wb*(1-tau2) >= (M+3)*m0cf(M)*(1-Bs(M)) >=
  (M+3)*(169/40)*(157459/157464) > M+3.
- Case delta2 <= -1: corr2 = 0 => tau2 = 0. Chain >= Wb >= (M+3)*m0cf(M)
  > M+3 (m0 = Wb/(M+3) here since rb2x = 0 by definition).
- Final uniform constant (worst case, delta2 = 0 at M = 7):
  m0cf(7)*(1-Bs(7)) = (169/40)*(157459/157464) = 26610571/6298560 > 4.22 > 1.
- m0cf(M) = (M+1)(3M+5)^2/(128(M+3)) strictly increasing (exact difference
  numerator 18M^3+147M^2+363M+284, all coefficients positive), m0cf(7) =
  169/40; m0(2,M,0) = m0cf(M) for M >= 6 (delta2 = 6-M < 1 => rb2x = 0).

Engine identical to the K8368/K8373/K8374 kits (NumL_a row values, geom
Br_u, rb_ux, Wb_of, m0_of). All arithmetic exact (fractions.Fraction).
stdlib only. Deterministic. check.py/build.py NOT run (PC unreachable from
this sandbox). 11x11 empty board remains UNKNOWN; verdicts not consumed;
WIN/LOSS adjudication is the chain owner's prerogative.
