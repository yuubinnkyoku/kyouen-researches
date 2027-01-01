# caps-m4row-rawstep3-m6-20270101

Theorem RAW-STEP-3-M6 (K8388, 0330z fast lane): the M=6 slice of
conjecture RAW-STEP-3 is closed with a SHARP ATTAINED uniform
constant, and the slice is CLEAN (no boundary exceptions).  M=6
was, like M=5, in the UNCOVERED band of the K8380 census (which
covered only M in {0..4,7}).  For every M=6 board
(v >= 2, c in [0, v], a = 7v-c+7 in [6v+7, 7v+7], r = v-c),
with s_u = NumL_a(a, 7+u, v):

    s3 > 10*s2,  and uniformly  margin := s3/(10*s2) >= 73445564/30731139,
    i.e. s3/s2 >= 734455640/30731139  (73445564/30731139 = 2.38994...),

with equality attained EXACTLY at (v,c) = (2,2) (the board a=19)
and nowhere else.  With K8380..K8384 (M=0..4) and K8387 (M=5),
this resolves RAW-STEP-3 COMPLETELY for M in {0,1,2,3,4,5,6}.
Remaining: M >= 7 (K8380 census only: M=7 clean on v in [2,8]).

Everything is built from the GENERAL-M CLOSED FORM recorded in
the K8384 scope, instantiated at M=6 (t = 9/10, w = 5v-c-u):

- Closed forms (exact identities vs the raw engine on v in [2,40]
  all c, plus spots v in {60,80,100}):
    s2 = (9v)!/(2v+c+2)! * Psi2,   s3 = (10v)!/(3v+c+3)! * Psi3.
- Exact margin identity:
  margin(v,c) = (10v)!*(2v+c+2)!*Psi3(v,c)
                / (10*(9v)!*(3v+c+3)!*Psi2(v,c)).
- Psi2 > 0, Psi3 > 0: one quadrant 2D Newton certificate each in
  coordinates v = c+1+e (offset e0 = 1, stagnation continues from
  M=3/M=4/M=5; degrees 9 and 10; ALL nonzero b >= 0; b00 =
  46806439680 and 1533922790400; 55 and 66 nonzero entries)
  covering c <= v-1, plus one strip c = v per Psi (1D Newton at
  v0 = 2; degrees 9/10; ALL b >= 0; b0 = 7434477146880 and
  462901877222400).  Coverage exhaustive (machine-checked).
- R-MONO with the M-INDEPENDENT comparison polynomial (verified
  now for M in {1,2,3,4,5,6}):
  margin(v,c+1) < margin(v,c) iff Delta > 0,
  Delta = (3v+c+4)*Psi3(v,c)*Psi2(v,c+1)
        - (2v+c+3)*Psi3(v,c+1)*Psi2(v,c).
  As at M=4/M=5, the offset-0 quadrant v = c+e is ALL-nonneg for
  Delta (degree 20, ALL 231 nonzero b >= 0, b00 = 15801827328000),
  covering c <= v, more than the needed step domain -- no strips.
- V-MONO: margin(v+1,v+1) > margin(v,v) iff D_exact(v) > 0; the
  1D Newton certificate of D_exact at v0 = 2 has degree 32 and
  ALL 33 coefficients >= 0 (b0 =
  8620998872266262537021915860249301483520000000).  V-MONO
  strict everywhere.
- FINAL: margin(v,c) > margin(v,v) >= margin(2,2), equality only
  at (2,2).  Direct integer census (v in [2,60] all c, spots
  v in {100,150,200}): every point has
  30731139*s3 >= 734455640*s2 and s3 > 10*s2; census worst point
  IS the anchor (2,2).

ROW-0 SYSTEM (G7; see K8388): the TRUE row-0 Newton entry is
    d10(0) = s3 - 10*s2 + C(10,2)*s1 - C(10,3)*s0
           = s3 - 10*s2 + 45*s1 - 120*s0,
per K8365 TAIL-BINOMIAL D(M+1,3).  Verified against an
INDEPENDENT divided-difference route on v in [2,20] all c
(0 mismatches).  d10(0) > 0 is UNCONDITIONAL: the theorem gives
s3-10*s2 > 0 and G-STEP gives s1 > 8*s0, so
45*s1-120*s0 = 15(3*s1-8*s0) > 0.

COROLLARY (D(p,3) all-rows positive, unconditional for
M in {0..6}): row 0 is positive through Newton order 3 for
every board with floor((a-1)/(v+1)) <= 6 (BFP-ALL + G-STEP +
RAW-STEP-2 + RAW-STEP-3 slices K8380..K8384/K8387/K8388), so by
K8365 ROW-0-DOMINANCE(i) the third beyond column D(p,3) is
positive in every row, unconditionally, for ALL such boards.
For M >= 7 this remains conditional on RAW-STEP-3.

KIT: scripts/verify_rawstep3_m6.py -- stdlib only, exact
integer/Fraction arithmetic, fail-closed, deterministic.
7 gates, 23,411 checks, 0 failures, ALL GATES PASS (~3.5 s):
  G1-REG   2,542   TAIL-5TERM general-u identity, 6 published
                    anchor-value engine connections, cross-M
                    closed-form regression M in {1,2,3,4}
  G2-CF    1,740   closed forms vs raw engine (grid + spots)
  G3-POS   3,698   pinned quadrant tables re-derived, strips,
                    exhaustive coverage, positivity grids
  G4-RMONO 3,384   margin identity, Delta offset-0 quadrant
                    (pinned), step coverage, strict R-MONO grid
  G5-VMONO   228   corner identity, D_exact 1D certificate
                    (pinned), strict V-MONO grid, corner chain
  G6-FINAL 7,123   anchor, assembly + strict-uniform, direct
                    census + uniform integer form
  G7-CONSEQ 4,696  slice cleanliness, TRUE row-0 identity vs
                    divided differences, row-0 positivity
                    orders 0..3, G-STEP bracket, K8384-G7
                    erratum numerics (same M=4 block as K8387)

Run: python3 scripts/verify_rawstep3_m6.py [--json OUT.json]
Output record: output/rawstep3_m6_verification.json.

check.py / build.py not run (PC unreachable in this session).
The 11x11 empty board remains UNKNOWN; no verdicts consumed; all
rows adoption-pending scratch; WIN/LOSS adjudication is the chain
owner's exclusive prerogative.
