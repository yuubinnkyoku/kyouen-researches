# caps-m4row-rawstep4-m6m7m8-20270101

Theorems RAW-STEP-4-M6/M7/M8 (K8391, 0330z fast lane): the three
remaining slices of the census-verified CLEAN BAND of the new
RAW-STEP-4 family are closed together with SHARP ATTAINED uniform
constants, one multi-slice kit (K8374 precedent).  With K8390
(M=5, published minutes earlier), this completes RAW-STEP-4 for
the whole band M in {5,6,7,8} of the conjecture RAW-STEP-4-M>=5
(K8389).  For every M=k board (v >= 2, c in [0,v],
a = (k+1)v-c+(k+1), r = v-c), with s_u = NumL_a(k+1+u, v):

    M=6: s4 > 11*s3,  margin := s4/(11*s3) >= 30654907/23193336,
    M=7: s4 > 12*s3,  margin := s4/(12*s3) >= 5524477157/3467012248,
    M=8: s4 > 13*s3,  margin := s4/(13*s3) >= 42492852200/22490229027,

with equality attained EXACTLY at (v,c) = (2,2) (boards a = 19/22/25)
and nowhere else, i.e. uniformly
    s4/s3 >= 337203977/23193336 (M=6, 14.538...),
    s4/s3 >= 66293725884/3467012248 (M=7, 19.121...),
    s4/s3 >= 552407078600/22490229027 (M=8, 24.562...).
All three anchors match the K8389 census worst margins EXACTLY.
Remaining for the conjecture: general M >= 9 (census beyond M=8 not
taken; the certificate structure continues unchanged so far).

Everything is built from the GENERAL-M CLOSED FORM (K8384 scope),
instantiated per slice at u = 4 (t = M+5):

- Closed forms (exact identities vs the raw engine on v in [2,40]
  all c, plus spots v in {60,80,100}, per slice):
    s3 = (T3 v)!/(3v+c+3)! * Psi3,   s4 = (T4 v)!/(4v+c+4)! * Psi4,
  with T3 = M+4, T4 = M+5.
- Exact margin identity:
  margin(v,c) = (T4 v)!*(3v+c+3)!*Psi4(v,c)
                / ((M+5)*(T3 v)!*(4v+c+4)!*Psi3(v,c)).
- Psi3 > 0, Psi4 > 0 per slice: one quadrant 2D Newton certificate
  each in coordinates v = c+1+e (offset e0 = 1, stagnation continues
  from RAW-STEP-3/4 M=3..M=6; Psi3 degrees 10/11/12, Psi4 degrees
  11/12/13; ALL nonzero b >= 0; Psi3 b00 = 1533922790400 /
  82252717747200 / 4601917819699200, Psi4 b00 = 54094129689600 /
  3306622769049600 / 206177181757747200) covering c <= v-1, plus one
  strip c = v per Psi (1D Newton at v0 = 2; ALL b >= 0).  Coverage
  exhaustive (machine-checked).  The M=6 Psi3 certificate is
  IDENTICAL to the published K8388 pins (G1 cross-check).
- R-MONO per slice with the M-independent-form comparison
  polynomial:
  margin(v,c+1) < margin(v,c) iff Delta4 > 0,
  Delta4 = (4v+c+5)*Psi4(v,c)*Psi3(v,c+1)
         - (3v+c+4)*Psi4(v,c+1)*Psi3(v,c).
  The offset-0 quadrant v = c+e is ALL-nonneg for Delta4 per slice
  (degrees 22/24/26; 276/325/378 nonzero entries, ALL >= 0; b00 =
  2897001676800000 / 382404221337600000 / 59655058528665600000),
  covering every step c+1 <= v -- no strips, the strong
  single-certificate form continues.
- V-MONO per slice: margin(v+1,v+1) > margin(v,v) iff D4_exact(v) >
  0; the 1D Newton certificate of D4_exact at v0 = 2 has degrees
  36/39/42 with ALL coefficients >= 0 (37/40/43 coefficients).
- FINAL per slice: margin(v,c) > margin(v,v) >= margin(2,2),
  equality only at (2,2).  Direct integer census (v in [2,60] all
  c, spots v in {100,150,200}) per slice: uniform integer form and
  s4 > (M+5)*s3 everywhere; census worst point IS the anchor (2,2).

ROW-0 SYSTEM (G7, per slice): the TRUE row-0 order-4 Newton entry is
    d_{M+5}(0) = s4 - (M+5)*s3 + C(M+5,2)*s2 - C(M+5,3)*s1
               + C(M+5,4)*s0,
per K8365 TAIL-BINOMIAL D(M+1,4).  Verified against an INDEPENDENT
divided-difference route (nodes M+1..M+5, x (M+5)!; 0 mismatches on
v in [2,20] all c).  Order 4 splits as
    d_{M+5}(0) = (s4-(M+5)*s3) + [C(M+5,2)*s2 - C(M+5,3)*s1
                                 + C(M+5,4)*s0],
both parts unconditionally positive for every M >= 2: the first by
the theorems of this kit, the bracket by RAW-STEP-2 (K8377, all M:
s2 > (M+3)*s1), since
    C(M+5,2)*s2 - C(M+5,3)*s1 + C(M+5,4)*s0
      > (C(M+5,2)*(M+3) - C(M+5,3))*s1 + C(M+5,4)*s0 > 0
(the reduction constants are gate-checked: 330/440/572 and
C(M+5,4) = 330/495/715 for M = 6/7/8).

COROLLARY (conditional structure, stated precisely):
  - M=6: row 0 is positive through Newton order 4 for every M=6
    board UNCONDITIONALLY (BFP-ALL + G-STEP + RAW-STEP-2 + K8388
    RAW-STEP-3-M6 + this kit), so by K8365 ROW-0-DOMINANCE(i) the
    FOURTH beyond column D(p,4) is positive in every row,
    unconditionally, for ALL M=6 boards.
  - M=7/M=8: the order-4 entry d_{M+5}(0) > 0 is unconditional
    (split above), but full row-0 positivity through order 4 needs
    order 3 = d_{M+4}(0) > 0, i.e. RAW-STEP-3-M7/M8, which are NOT
    yet proved (only K8380-census corroborated; the G7 census here
    finds 0 violations on v in [2,40] all c).  D(p,4) all-rows
    positivity for M in {7,8} is therefore CONDITIONAL on
    RAW-STEP-3-M7/M8.

KIT: scripts/verify_rawstep4_m6m7m8.py -- stdlib only, exact
integer/Fraction arithmetic, fail-closed, deterministic.
7 gates x 3 slices, 77,488 checks, 0 failures, ALL GATES PASS
(~12.8 s):
  G1-REG    6,826   TAIL-5TERM general-u identity (u in 0..4) per
                    slice, K8389 census connections (M=0 refutation
                    values, all three worst-margin anchors, all 18
                    boundary boards of M in {1..4} re-violated),
                    K8388 Psi3 pin cross-consistency (M=6),
                    cross-M closed-form regression M in {0..4}
  G2-CF     5,220   closed forms vs raw engine (grid + spots, x3)
  G3-POS   11,386   pinned quadrant tables re-derived, strips,
                    exhaustive coverage, positivity grids (x3)
  G4-RMONO 10,724   margin identities, Delta4 offset-0 quadrants
                    (pinned), step coverage, strict R-MONO grids
  G5-VMONO    684   corner identities, D4_exact 1D certificates
                    (pinned), strict V-MONO grids, corner chains
  G6-FINAL 21,369   anchors, assemblies + strict-uniform, direct
                    censuses + uniform integer forms
  G7-CONSEQ 21,279  slice cleanliness, TRUE row-0 order-4
                    identities vs divided differences, row-0
                    positivity orders 0..4, RAW-STEP-2 bracket
                    reductions, G-STEP bracket censuses

Run: python3 scripts/verify_rawstep4_m6m7m8.py [--json OUT.json]
Output record: output/rawstep4_m6m7m8_verification.json.

check.py / build.py not run (PC unreachable in this session).
The 11x11 empty board remains UNKNOWN; no verdicts consumed; all
rows adoption-pending scratch; WIN/LOSS adjudication is the chain
owner's exclusive prerogative.
