# caps-m4row-rawstep4-m9to12-20270101

Theorems RAW-STEP-4-M9/M10/M11/M12 (K8392, 0330z fast lane, second
batch): four MORE clean slices of the RAW-STEP-4 family are closed
together with SHARP ATTAINED uniform constants, one multi-slice kit
(K8374/K8391 precedent).  These slices lie BEYOND the K8389 census
band (M in {0..8}): this is the first RAW-STEP-4 band extension past
the census, driven by the structural stability observed through
M=8.  With K8390 (M=5) and K8391 (M=6,7,8), the PROVED band of the
conjecture RAW-STEP-4-M>=5 (K8389) now covers M in {5..12}.
For every M=k board (v >= 2, c in [0,v], a = (k+1)v-c+(k+1),
r = v-c), with s_u = NumL_a(k+1+u, v):

    M=9:  s4 > 14*s3,  margin := s4/(14*s3) >= 133375382817/60357289447,
    M=10: s4 > 15*s3,  margin := s4/(15*s3) >= 935686813595/366266408144,
    M=11: s4 > 16*s3,  margin := s4/(16*s3) >= 1770611/605514,
    M=12: s4 > 17*s3,  margin := s4/(17*s3) >= 27805482/8379553,

with equality attained EXACTLY at (v,c) = (2,2) (boards
a = 28/31/34/37) and nowhere else, i.e. uniformly
    s4/s3 >= 1867255359438/60357289447   (M=9,  30.936...),
    s4/s3 >= 14035302203925/366266408144 (M=10, 38.319...),
    s4/s3 >= 28329776/605514             (M=11, 46.786...),
    s4/s3 >= 472693194/8379553           (M=12, 56.410...).
The four anchors are strictly MONOTONE increasing in M (gate-checked),
continuing the pattern from M=5..8.  The K8391 published anchors
(M=6/7/8) are re-verified inside this kit as cross-kit regression
(G1).  Remaining for the conjecture: general M >= 13 (conjectured;
certificate structure unchanged through M=12).

Everything is built from the GENERAL-M CLOSED FORM (K8384 scope),
instantiated per slice at u = 4 (t = M+5):

- Closed forms (exact identities vs the raw engine on v in [2,40]
  all c, plus spots v in {60,80,100} at c in {0,v/2,v-1,v}, per
  slice):
    s3 = (T3 v)!/(3v+c+3)! * Psi3,   s4 = (T4 v)!/(4v+c+4)! * Psi4,
  with T3 = M+4, T4 = M+5.
- Exact margin identity:
  margin(v,c) = (T4 v)!*(3v+c+3)!*Psi4(v,c)
                / ((M+5)*(T3 v)!*(4v+c+4)!*Psi3(v,c)).
- Psi3 > 0, Psi4 > 0 per slice: one quadrant 2D Newton certificate
  each in coordinates v = c+1+e (offset e0 = 1, stagnation continues
  from RAW-STEP-3/4 M=3..M=12; Psi3 degrees 13/14/15/16, Psi4 degrees
  14/15/16/17; ALL nonzero b >= 0; Psi3 b00 = 270941934290227200 /
  16833654478242201600 / 1103979971668654080000 /
  76352980173611581440000, Psi4 b00 = 13336357841488281600 /
  901136766736926720000 / 63776701467844485120000 /
  4730709225417745489920000) covering c <= v-1, plus one strip c = v
  per Psi (1D Newton at v0 = 2; ALL b >= 0).  Coverage exhaustive
  (machine-checked).
- R-MONO per slice with the M-independent-form comparison
  polynomial:
  margin(v,c+1) < margin(v,c) iff Delta4 > 0,
  Delta4 = (4v+c+5)*Psi4(v,c)*Psi3(v,c+1)
         - (3v+c+4)*Psi4(v,c+1)*Psi3(v,c).
  The offset-0 quadrant v = c+e is ALL-nonneg for Delta4 per slice
  (degrees 28/30/32/34; 435/496/561/630 nonzero entries, ALL >= 0;
  b00 = 10857220652217139200000 / 2280016336965599232000000 /
  547203920871743815680000000 / 148839466477114317864960000000),
  covering every step c+1 <= v -- no strips, the strong
  single-certificate form continues through M=12.
- V-MONO per slice: margin(v+1,v+1) > margin(v,v) iff D4_exact(v) >
  0; the 1D Newton certificate of D4_exact at v0 = 2 has degrees
  45/48/51/54 with ALL coefficients >= 0 (46/49/52/55 coefficients).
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
(the reduction constants are gate-checked: 728/910/1120/1360 and
C(M+5,4) = 1001/1365/1820/2380 for M = 9/10/11/12).

COROLLARY (conditional structure, stated precisely): for every
M in {9,10,11,12} the order-4 entry d_{M+5}(0) > 0 is UNCONDITIONAL
(split above), but full row-0 positivity through order 4 needs
order 3 = d_{M+4}(0) > 0, i.e. RAW-STEP-3-Mk for k in {9..12},
which is NOT yet proved (RAW-STEP-3 is proved only through M=6,
K8388; the G7 census here finds 0 violations on v in [2,40] all c
per slice).  D(p,4) all-rows positivity for M in {9..12} is
therefore CONDITIONAL on RAW-STEP-3-M9/M10/M11/M12.  (The row-0
order-4 entry itself needs no condition.)

KIT: scripts/verify_rawstep4_m9to12.py -- stdlib only, exact
integer/Fraction arithmetic, fail-closed, deterministic.
7 gates x 4 slices, 105,244 checks, 0 failures, ALL GATES PASS
(~30.1 s):
  G1-REG    8,564   TAIL-5TERM general-u identity (u in 0..4) per
                    slice, K8389 census connections (M=0 refutation
                    values, all 18 boundary boards of M in {1..4}
                    re-violated), K8391 published anchors (M=6/7/8)
                    re-verified as cross-kit regression, anchor
                    monotonicity M=9<10<11<12, cross-M closed-form
                    regression M in {0..4}
  G2-CF     6,960   closed forms vs raw engine (grid + spots, x4)
  G3-POS   16,012   pinned quadrant tables re-derived, strips,
                    exhaustive coverage, positivity grids (x4)
  G4-RMONO 15,932   margin identities, Delta4 offset-0 quadrants
                    (pinned), step coverage, strict R-MONO grids
  G5-VMONO    912   corner identities, D4_exact 1D certificates
                    (pinned), strict V-MONO grids, corner chains
  G6-FINAL 28,492   anchors, assemblies + strict-uniform, direct
                    censuses + uniform integer forms
  G7-CONSEQ 28,372  slice cleanliness, TRUE row-0 order-4
                    identities vs divided differences, row-0
                    positivity orders 0..4, RAW-STEP-2 bracket
                    reductions, G-STEP bracket censuses

Run: python3 scripts/verify_rawstep4_m9to12.py [--json OUT.json]
Output record: output/rawstep4_m9to12_verification.json.

check.py / build.py not run (PC unreachable in this session).
The 11x11 empty board remains UNKNOWN; no verdicts consumed; all
rows adoption-pending scratch; WIN/LOSS adjudication is the chain
owner's exclusive prerogative.
