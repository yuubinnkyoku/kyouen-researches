# caps-m4row-rawstep3-dexb0allm-20270101

K8397 (0415z fast lane).  Theorem DEXB0-ALLM: **d_exact b0(M) > 0 for
every M >= 13**, universal.  d_exact b0 = D_exact(2) = NUM_X(2) -
DEN_X(2) is the V-MONO corner numerator of the u=3 RAW-STEP-3 program
at the anchor step (v,c) = (2,2) -> (3,3) (K8388/K8394/K8395 lineage);
K8395's A8 gate had verified positivity only on the band M in 13..24.
This kit removes the band restriction.

Proof chain (each step machine-verified, 657 checks, 0 failures,
0.8 s, deterministic, stdlib only, exact Fraction):

- D1 IDENTITY: d_exact b0 = 990*p3*Psi_3(3,3)Psi_2(2,2) -
  32760*p2*Psi_3(2,2)Psi_2(3,3) with p3 = (3T3)!/(2T3)!,
  p2 = (3T2)!/(2T2)! (T2 = M+3, T3 = M+4); exact for M in 13..24
  against the Psi-table construction, tied for M in {13..16} to the
  pinned D_exact b0 values of the published K8395 kit, and tied to
  the NumL_a engine via the corner identity
  margin(3,3)/margin(2,2) = NUM_X(2)/DEN_X(2).
- D2 BRPOS: Psi_u = (tv+t-4)!/(tv)! * Br_u at the four corner points
  (3,3,3), (2,2,2), (3,2,2), (2,3,3) (all inside the B=0 region for
  M >= 13), and Br_u there is positive for ALL M >= 13: shifted 1D
  certificates (M -> M+13), 6 monomials each, all coefficients >= 0,
  constants 238552500 / 48869760 / 61968672 / 186672096 > 0
  (re-derived with stdlib dict arithmetic, cross-tied to the integer
  closed form on M in 13..30).
- D3 LHS > 1: dividing d_exact b0 > 0 by the positive quantity
  32760*p2*Psi_3(2,2)Psi_2(3,3) reduces it to LHS > RHS with
  LHS = Psi_3(3,3)Psi_2(2,2)/(Psi_3(2,2)Psi_2(3,3)) and
  RHS = (32760/990)*p2/p3.  After the exact factorial cancellation
  LHS = F' * Br_3(3,3)Br_2(2,2)/(Br_3(2,2)Br_2(3,3)) with
  F' = (4M+9)(4M+10)(4M+11)(4M+12)(2M+7)(2M+8) /
       ((3M+6)(3M+7)(3M+8)(3M+10)(3M+11)(3M+12)),
  so LHS >= 1 iff N(M) := fnum*Br_3(3,3)Br_2(2,2) -
  fden*Br_3(2,2)Br_2(3,3) >= 0, and N carries a shifted 1D
  certificate (M -> M+13): exactly 17 monomials, ALL coefficients
  >= 0, constant 58838598932977299469824000 > 0.  Hence LHS > 1 for
  all M >= 13 (also confirmed on an exact-fraction grid M in 13..40).
- D4 RHS < 1: p2/p3 = (2T2+1)(2T2+2)/((3T2+1)(3T2+2)(3T2+3)) =: h(T2)
  and h is decreasing for x >= 16 (shifted certificate x -> x+16,
  5 monomials, all >= 0, constant 9543528 > 0), so
  RHS(M) <= RHS(13) = 52/175 < 1 for all M >= 13.
- D5 FINAL: LHS > 1 > 52/175 >= RHS, hence d_exact b0 > 0 for ALL
  M >= 13; direct exact confirmation on M in 13..60.

## Files

- scripts/verify_rawstep3_dexb0allm.py : the kit (stdlib only,
  python3, ~1 s, 657 checks).  Run:
  python3 verify_rawstep3_dexb0allm.py --json out.json
- output/rawstep3_dexb0allm_verification.json : verification record
  of the published run (all_gates_pass: true, 0 failures).

11x11 empty board remains UNKNOWN; no verdicts were consumed; WIN/LOSS
adjudication stays with the chain owner.
