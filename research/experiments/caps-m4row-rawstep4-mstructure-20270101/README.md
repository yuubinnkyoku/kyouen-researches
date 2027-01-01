# caps-m4row-rawstep4-mstructure-20270101

M-DEPENDENCE STRUCTURE SURVEY of the RAW-STEP-4 certificate
families (K8396, 0330z fast lane, third batch): the missing piece
between the proved band M in {5..12} (K8390/K8391/K8392) and the
GENERAL-M theorem.  Every RAW-STEP-4-Mk proof to date uses the same
four-family certificate architecture (Psi positivity, Delta4
R-MONO quadrant, D4_exact V-MONO certificate, anchor FINAL chain);
this experiment measures, in exact integer arithmetic, how those
families depend on M, proves one universal lemma about their
common origin, and states the census-backed generalization
conjecture that would close RAW-STEP-4 for ALL M >= 5.

## LEMMA DELTA4-ORIGIN (universal, every M >= 2, PROVED)

    Delta4(0,0) = 20*(M+4)!*(M+5)!  > 0,

where Delta4 is the R-MONO comparison polynomial of the
general-M closed form (K8384 scope):
    Delta4 = (4v+c+5)*Psi4(v,c)*Psi3(v,c+1)
           - (3v+c+4)*Psi4(v,c+1)*Psi3(v,c).

PROOF (algebraic, from the build_psi product structure; every
step machine cross-checked in gate G2/G3).  Write
t = M+1+u and evaluate the closed-form factors at v = 0:
  - A = prod_{k=1..t-4}(t*v+k) -> A(0,c) = (t-4)! = (M+u-3)!,
    and the bracket Br at (0,c) collapses because Q4 = Q3 = 0
    there (both carry the factor T = t*v):
    Br(0,c) = t*(-(u+c))*(t-1)(t-2)(t-3),
  - B = prod_{k=-M+1..u}(u*v+c+k) -> contains the factor k = -c,
    hence B(0,c) = 0 whenever -M+1 <= -c <= u, i.e. B(0,0) = 0
    (M >= 1) and B(0,1) = 0 (M >= 2),
  - therefore Psi_u(0,0) = -u*(t-4)!*t(t-1)(t-2)(t-3)
                         = -u*(M+1+u)!,
    and       Psi_u(0,1) = -(u+1)*(M+1+u)!   (both u in {3,4}).
Substituting into Delta4(0,0) = 5*Psi4(0,0)*Psi3(0,1)
- 4*Psi4(0,1)*Psi3(0,0):
    5*(-4)(M+5)!*(-4)(M+4)! - 4*(-5)(M+5)!*(-3)(M+4)!
      = (80-60)*(M+4)!(M+5)! = 20*(M+4)!(M+5)!.
The Newton-table entry b00 of the offset-0 quadrant IS Delta4(0,0),
so the b00 column of the R-MONO certificates satisfies
    b00(M) = 20*(M+4)!*(M+5)!   (every M >= 2),
    b00(M+1)/b00(M) = (M+5)(M+6) (ratio corollary),
both now THEOREMS.  M=1 is the sole exception (B(0,1) has no zero
factor there): b00(1) = 3456000 = 2*20*5!*6!.  M=0: b00(0) = 207360.

## CENSUS FACTS (machine-verified finite bands; NOT universal claims)

- Delta4 offset-0 quadrant: 14 negative entries at M=0; ZERO
  negative entries for EVERY M in {1..30}.  The R-MONO machinery
  NEVER fails past M=0 -- including the boundary slices M in
  {1..4} where RAW-STEP-4 itself fails on boundary boards (the
  failure there is purely the anchor margin(2,2) <= 1, not
  monotonicity).  Degree 2M+10 throughout.
- Psi3/Psi4 e0=1 quadrants: negative entries 6/9 (M=0), 2/2 (M=1),
  1/1 (M=2), ZERO for EVERY M in {3..30}; Psi b00 < 0 exactly for
  M in {0,1,2} (the positivity failure starts at the quadrant
  ORIGIN); degrees M+4 / M+5.
- D4_exact V-MONO certificate: ALL 15 coefficients negative at
  M=0 (b0 = -71383767417667584000); ZERO negative coefficients for
  EVERY M in {1..30}; degree 3M+18 (M=0 exceptional: 14).
- Anchor margin(2,2)(M), EXACT for M in {1..40} (board a = 3M+1):
  <= 1 for M in {1..4}, > 1 for M in {5..40}; STRICTLY INCREASING
  on [2..40] (the sequence dips from M=1 to M=2, then rises
  forever).  M in {5..12} coincide exactly with the published
  K8390/K8391/K8392 anchors (cross-kit regression, gate G7).
- M=0 is the ONLY fully dirty slice (all four families negative);
  M in {1,2} dirty only in the Psi quadrants; M in {3,4} fully
  clean certificates with anchor <= 1; M >= 5 fully clean with
  anchor > 1.

## CONJECTURE RAW-STEP-4-GEN (census-backed, stated in K8396)

  (a) Delta4 offset-0 quadrant all-nonneg for every M >= 1
      [census M in {1..30}; origin PROVED positive for M >= 2],
  (b) D4_exact all-nonneg for every M >= 1  [census M in {1..30}],
  (c) Psi3/Psi4 e0=1 quadrants all-nonneg for every M >= 3
      [census M in {3..30}],
  (d) margin(2,2)(M) strictly increasing for M >= 2
      [census M in {2..40]].
(a)-(d) plus the proved chain (P3)-(P6) of the slice kits imply
RAW-STEP-4 (s4 > (M+5)*s3) for ALL M >= 5, i.e. the full
conjecture RAW-STEP-4-M>=5 (K8389).  The remaining gap to the
general theorem is exactly the nonnegativity-in-M of the three
certificate families; the origin lemma above is the first entry
of each family handled universally, and the M-structure of every
family is now pinned (degrees 2M+10 / M+4 / M+5 / 3M+18).

NOTE (cross-lane): while this experiment ran, the 0415z fast-lane
instance published RAW-STEP-3-M7/M8 (K8393) and RAW-STEP-3-
M9..M12 (K8394).  Together with K8388 (M <= 6) this DISCHARGES the
order-3 conditions flagged in K8391/K8392: D(p,4) all-rows
positivity is now UNCONDITIONAL for every M in {6..12}.

KIT: scripts/verify_rawstep4_mstructure.py -- stdlib only, exact
integer/Fraction arithmetic, fail-closed, deterministic.
7 gates, 2,185 checks, 0 failures, ALL GATES PASS (~81 s):
  G1-ENGINE    1,512  closed forms vs raw engine (M in 1..12,
                     v in 2..10 all c, s3 and s4)
  G2-PSIPT      116  Psi_u(0,0) and Psi_u(0,1) point identities
                     (the lemma's evaluations), M in 2..30, u 3,4
  G3-B00         59  Delta4(0,0) == 20(M+4)!(M+5)!, M in 2..30;
                     M=1 exception pinned; ratio corollary
  G4-QUAD        93  Delta4 offset-0 quadrants, M in 0..30: nneg
                     pattern (14 at M=0, else 0), degree 2M+10,
                     b00 re-derived through the newton2d table
                     (cross-checks G3's direct evaluation)
  G5-PSI        186  Psi3/Psi4 e0=1 quadrants, M in 0..30: nneg
                     pattern, degrees, b00 sign pattern
  G6-D4EXACT     93  D4_exact certificates, M in 0..30: nneg
                     pattern (15 at M=0, else 0), degrees, b0 sign
  G7-ANCHOR     126  pinned exact anchors M in 1..40, gt1 iff
                     M >= 5, strict increase on [2..39], published
                     anchor regression (K8390/K8391/K8392)

Run: python3 scripts/verify_rawstep4_mstructure.py [--json OUT.json]
Output record: output/rawstep4_mstructure_verification.json.

check.py / build.py not run (PC unreachable in this session).
The 11x11 empty board remains UNKNOWN; no verdicts consumed; all
rows adoption-pending scratch; WIN/LOSS adjudication is the chain
owner's exclusive prerogative.
