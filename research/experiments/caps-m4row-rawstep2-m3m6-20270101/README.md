# caps-m4row-rawstep2-m3m6-20270101

Theorem RAW-STEP-2-M3-M6 (K8374, 0230z fast lane): for every M in {3,4,5,6},
every v >= 2, every r in [0,v]: s2 > (M+3)*s1. Together with K8373
(RAW-STEP-2-M2) this closes RAW-STEP-2 for all M in [2,6], i.e. the second
beyond-column D(p,2) row-0 coefficient G-CONV is positive for every board
with M in [2,6] (via K8365 ROW-0-DOMINANCE (i) n=2).

## Contents
- scripts/verify_rawstep2_m3456.py: verification kit. 9 gates, 66,114 exact
  checks, 0 failures, ALL GATES PASS (deterministic; rerun identical).
  Gates: G1-REG (engine anchors + published census constants + closed form),
  G2-RMONO (rb identity + r-monotonicity), G3-WBV (Wb v-monotonicity certs),
  G4-GAMMA (gamma(M) >= gamma(3) = 136000/65219 > 2, increasing cert),
  G5-RBBOUND (rb2x <= 1/2 for v >= 3), G6-WORST (worst-point census + closed
  form growth), G7-RATIO-M3 (Br2 >= 2Br1 at M=3: linearity + E0/EV Newton
  certs), G8-DIRECT (7 delta2<1 points exact + enumeration completeness),
  G9-CHAIN (structure ingredients + reformulation identity + assembled chain
  + final constants).
- output/rawstep2_m3456_verification.json: run record.
- MANIFEST.sha256: checksums.

## Proof structure (see script docstring for the full statement)
- WORST-POINT theorem (all M >= 3): the census m0-chain function is minimized
  at (v,r) = (2,0) for every fixed M. Lemmas R-MONO (r), WB-V (v), V-STEP
  (gamma(M) > 2 + RB-BOUND rb2x <= 1/2).
- M = 3: delta2 >= 1 everywhere; ratio Br2/Br1 >= 2 (Newton certs);
  chain >= 2*6*m0 >= 2*6*(6811/6864) > 6.
- M in {4,5,6}: ratio >= 1 (Br2 > Br1, K8373); chain >= (M+3)*m0 >=
  (M+3)*m0(2,M,0) > M+3 (exact endpoints / closed form); the 7 points with
  delta2 < 1 verified directly by exact integer computation.
- REMAINING for M >= 7 (next lane): corr2 <= 0 at delta2 <= -1 (obligation
  (b)) and an explicit tau2 bound at delta2 = 0 points; then WORST-POINT +
  closed form (M+1)(3M+5)^2/(128(M+3)) >= 3703/1152 close all M >= 7.

Engine identical to the K8368/K8373 kits (NumL_a row values, geom Br_u).
All arithmetic exact (fractions.Fraction). stdlib only. Deterministic.
check.py/build.py NOT run (PC unreachable from this sandbox).
11x11 empty board remains UNKNOWN; verdicts not consumed; WIN/LOSS
adjudication is the chain owner's prerogative.
