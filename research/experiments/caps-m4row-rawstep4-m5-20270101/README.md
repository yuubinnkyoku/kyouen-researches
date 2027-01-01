# caps-m4row-rawstep4-m5-20270101

Theorem RAW-STEP-4-M5 (K8390, 0330z fast lane): the M=5 slice of the
new RAW-STEP-4 family is closed with a SHARP ATTAINED uniform
constant, and the slice is CLEAN.  This is the FIRST proved slice of
RAW-STEP-4 (s4 > (M+5)*s3), whose all-M version was refuted at M=0
earlier in this session (K8389: counterexample board (5,0,6)), and
it is the base case of the new conjecture RAW-STEP-4-M>=5.  For
every M=5 board (v >= 2, c in [0, v], a = 6v-c+6, r = v-c), with
s_u = NumL_a(6+u, v):

    s4 > 10*s3,  and uniformly  margin := s4/(10*s3) >= 10795325/10054023,
    i.e. s4/s3 >= 107953250/10054023  (10795325/10054023 = 1.07373...),

with equality attained EXACTLY at (v,c) = (2,2) (the board a=16)
and nowhere else.  The census margin 1.0737 (K8389) is far tighter
than the RAW-STEP-3 margins (>= 1.90), but the K8387/K8388
certificate machinery went through UNCHANGED in structure.

Everything is built from the GENERAL-M CLOSED FORM recorded in the
K8384 scope, instantiated at M=5, u = 4 (t = 10):

- Closed forms (exact identities vs the raw engine on v in [2,40]
  all c, plus spots v in {60,80,100}):
    s3 = (9v)!/(3v+c+3)! * Psi3,   s4 = (10v)!/(4v+c+4)! * Psi4.
- Exact margin identity:
  margin(v,c) = (10v)!*(3v+c+3)!*Psi4(v,c)
                / (10*(9v)!*(4v+c+4)!*Psi3(v,c)).
- Psi3 > 0, Psi4 > 0: one quadrant 2D Newton certificate each in
  coordinates v = c+1+e (offset e0 = 1, stagnation continues from
  RAW-STEP-3 M=3..M=6; degrees 9 and 10; ALL nonzero b >= 0; b00 =
  29163214080 and 863480217600; 55 and 66 nonzero entries)
  covering c <= v-1, plus one strip c = v per Psi (1D Newton at
  v0 = 2; degrees 9/10; ALL b >= 0; b0 = 5733206075520 and
  353803754304000).  Coverage exhaustive (machine-checked).  The
  Psi3 certificate is IDENTICAL to the published K8387 pins
  (cross-kit consistency is a G1 check).
- R-MONO with the u-shifted comparison polynomial:
  margin(v,c+1) < margin(v,c) iff Delta4 > 0,
  Delta4 = (4v+c+5)*Psi4(v,c)*Psi3(v,c+1)
         - (3v+c+4)*Psi4(v,c+1)*Psi3(v,c).
  The offset-0 quadrant v = c+e is ALL-nonneg for Delta4 (degree
  20, ALL 231 nonzero b >= 0, b00 = 26336378880000), covering
  c <= v, i.e. every step with c+1 <= v -- the strong
  single-certificate form continues from RAW-STEP-3 (no strips).
- V-MONO: margin(v+1,v+1) > margin(v,v) iff D4_exact(v) > 0; the
  1D Newton certificate of D4_exact at v0 = 2 has degree 33 and
  ALL 34 coefficients >= 0 (b0 =
  151666961655790878975538768315172121477120000000).  V-MONO
  strict everywhere.
- FINAL: margin(v,c) > margin(v,v) >= margin(2,2), equality only
  at (2,2).  Direct integer census (v in [2,60] all c, spots
  v in {100,150,200}): every point has
  10054023*s4 >= 107953250*s3 and s4 > 10*s3; census worst point
  IS the anchor (2,2).

ROW-0 SYSTEM (G7): the TRUE row-0 order-4 Newton entry is
    d10(0) = s4 - 10*s3 + 45*s2 - 120*s1 + 210*s0,
per K8365 TAIL-BINOMIAL D(M+1,4).  Verified against an INDEPENDENT
divided-difference route (nodes 6..10, x 10!; 0 mismatches on v in
[2,20] all c).  d10(0) > 0 is UNCONDITIONAL: this theorem gives
s4-10*s3 > 0, and RAW-STEP-2-M5 (K8374: s2 > 8*s1) gives
45*s2-120*s1+210*s0 = 15*(3*s2-8*s1+14*s0) > 15*(16*s1+14*s0) > 0.

COROLLARY (D(p,4) all-rows positive, unconditional for M=5): row 0
is positive through Newton order 4 for every M=5 board (BFP-ALL +
G-STEP + RAW-STEP-2-M5 + RAW-STEP-3-M5 + RAW-STEP-4-M5), so by
K8365 ROW-0-DOMINANCE(i) the FOURTH beyond column D(p,4) is
positive in every row, unconditionally, for ALL M=5 boards.  This
is the first unconditional D(p,4) result.  The G7 census
corroborates each order 0..4 directly.

KIT: scripts/verify_rawstep4_m5.py -- stdlib only, exact
integer/Fraction arithmetic, fail-closed, deterministic.
7 gates, 26,607 checks, 0 failures, ALL GATES PASS (~2.9 s):
  G1-REG    3,342   TAIL-5TERM general-u identity (u in 0..4),
                    K8389 census connections (M=0 refutation
                    values, M=5 worst margin, all 18 boundary
                    boards of M in {1..4} re-violated), K8387
                    Psi3 pin cross-consistency, cross-M
                    closed-form regression M in {0..4} u in
                    {..4}
  G2-CF     1,740   closed forms vs raw engine (grid + spots)
  G3-POS    3,698   pinned quadrant tables re-derived, strips,
                    exhaustive coverage, positivity grids
  G4-RMONO  3,384   margin identity, Delta4 offset-0 quadrant
                    (pinned), step coverage, strict R-MONO grid
  G5-VMONO    228   corner identity, D4_exact 1D certificate
                    (pinned), strict V-MONO grid, corner chain
  G6-FINAL  7,123   anchor, assembly + strict-uniform, direct
                    census + uniform integer form
  G7-CONSEQ 7,092   slice cleanliness, TRUE row-0 order-4
                    identity vs divided differences, row-0
                    positivity orders 0..4, RAW-STEP-2-M5 and
                    G-STEP bracket censuses

Run: python3 scripts/verify_rawstep4_m5.py [--json OUT.json]
Output record: output/rawstep4_m5_verification.json.

check.py / build.py not run (PC unreachable in this session).
The 11x11 empty board remains UNKNOWN; no verdicts consumed; all
rows adoption-pending scratch; WIN/LOSS adjudication is the chain
owner's exclusive prerogative.
