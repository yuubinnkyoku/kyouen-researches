# caps-m4row-rawstep3-m7-20270101

Theorem RAW-STEP-3-M7 (K8393, 0415z fast lane): the M=7 slice of
conjecture RAW-STEP-3 is closed with a SHARP ATTAINED uniform
constant, and the slice is CLEAN (no boundary exceptions).  M=7
had only the K8380 census (clean on v in [2,8], worst point
(2,0,22) in (v,r,a) coordinates = the board (v,c)=(2,2), a=22);
this kit replaces the census with a full universal proof and
extends the verified band to v in [2,60] all c plus spots.
For every M=7 board (v >= 2, c in [0, v],
a = 8v-c+8 in [7v+8, 8v+8], r = v-c), with s_u = NumL_a(a, 8+u, v):

    s3 > 11*s2,  and uniformly  margin := s3/(11*s2) >= 433376531/147758325,
    i.e. s3/s2 >= 4767141841/147758325  (433376531/147758325 = 2.933009...),

with equality attained EXACTLY at (v,c) = (2,2) (the board a=22,
the K8380 census worst point) and nowhere else.  With
K8380..K8384 (M=0..4), K8387 (M=5) and K8388 (M=6), this
resolves RAW-STEP-3 COMPLETELY for M in {0,1,2,3,4,5,6,7} (M=8
is closed by the companion kit caps-m4row-rawstep3-m8-20270101,
completing M in {0..8}).  Remaining: M >= 9 (no census yet).

Everything is built from the GENERAL-M CLOSED FORM recorded in
the K8384 scope, instantiated at M=7 (t = 10/11, w = 6v-c-u):

- Closed forms (exact identities vs the raw engine on v in [2,40]
  all c, plus spots v in {60,80,100}):
    s2 = (10v)!/(2v+c+2)! * Psi2,   s3 = (11v)!/(3v+c+3)! * Psi3.
- Exact margin identity:
  margin(v,c) = (11v)!*(2v+c+2)!*Psi3(v,c)
                / (11*(10v)!*(3v+c+3)!*Psi2(v,c)).
- Psi2 > 0, Psi3 > 0: one quadrant 2D Newton certificate each in
  coordinates v = c+1+e (offset e0 = 1, stagnation continues from
  M=3/M=4/M=5/M=6; degrees 10 and 11; ALL nonzero b >= 0; b00 =
  2204365363200 and 82252717747200; 66 and 78 nonzero entries)
  covering c <= v-1, plus one strip c = v per Psi (1D Newton at
  v0 = 2; degrees 10/11; ALL b >= 0; b0 = 571931103744000 and
  39540581285990400).  Coverage exhaustive (machine-checked).
- R-MONO with the M-INDEPENDENT comparison polynomial (verified
  now for M in {1,2,3,4,5,6,7}):
  margin(v,c+1) < margin(v,c) iff Delta > 0,
  Delta = (3v+c+4)*Psi3(v,c)*Psi2(v,c+1)
        - (2v+c+3)*Psi3(v,c+1)*Psi2(v,c).
  As at M=4/M=5/M=6, the offset-0 quadrant v = c+e is ALL-nonneg
  for Delta (degree 22, ALL 276 nonzero b >= 0, b00 =
  1738201006080000), covering c <= v, more than the needed step
  domain -- no strips.
- V-MONO: margin(v+1,v+1) > margin(v,v) iff D_exact(v) > 0; the
  1D Newton certificate of D_exact at v0 = 2 has degree 35 and
  ALL 36 coefficients >= 0 (b0 =
  5790589726995915857388619685846760999931084800000000).  V-MONO
  strict everywhere.
- FINAL: margin(v,c) > margin(v,v) >= margin(2,2), equality only
  at (2,2).  Direct integer census (v in [2,60] all c, spots
  v in {100,150,200}): every point has
  147758325*s3 >= 4767141841*s2 and s3 > 11*s2; census worst point
  IS the anchor (2,2).

ROW-0 SYSTEM (G7): the TRUE row-0 Newton entry is
    d11(0) = s3 - 11*s2 + C(11,2)*s1 - C(11,3)*s0
           = s3 - 11*s2 + 55*s1 - 165*s0,
per K8365 TAIL-BINOMIAL D(M+1,3).  Verified against an
INDEPENDENT divided-difference route on v in [2,20] all c
(0 mismatches).  d11(0) > 0 is UNCONDITIONAL: the theorem gives
s3-11*s2 > 0 and G-STEP gives s1 > 9*s0, so
55*s1-165*s0 = 55*(s1-3*s0) > 0.

COROLLARY (D(p,3) all-rows positive, unconditional for
M in {0..8}): row 0 is positive through Newton order 3 for
every board with floor((a-1)/(v+1)) <= 8 (BFP-ALL + G-STEP +
RAW-STEP-2 + RAW-STEP-3 slices K8380..K8384/K8387/K8388/this),
so by K8365 ROW-0-DOMINANCE(i) the third beyond column D(p,3)
is positive in every row, unconditionally, for ALL such boards.

COROLLARY (D(p,4) M=7 UNCONDITIONAL, discharging the K8391
condition): K8391 stated the D(p,4) consequence for M=7 as
CONDITIONAL on RAW-STEP-3-M7.  With this theorem the condition
is discharged: row 0 is positive through Newton order 4 for
every M=7 board (orders 0..2 unconditional via BFP-ALL/G-STEP/
RAW-STEP-2-all-M, order 3 via this theorem + G-STEP, order 4
via RAW-STEP-4-M7 (K8391) + the RAW-STEP-2 bracket), so by
K8365 ROW-0-DOMINANCE(i) the FOURTH beyond column D(p,4) is
positive in every row, unconditionally, for all M=7 boards.
Together with K8390 (M=5) and K8391+K8388 (M=6) and the
companion M=8 kit, D(p,4) is now all-rows positive
unconditionally on the whole clean band M in {5,6,7,8}.

KIT: scripts/verify_rawstep3_m7.py -- stdlib only, exact
integer/Fraction arithmetic, fail-closed, deterministic.
7 gates, 23,547 checks, 0 failures, ALL GATES PASS (~4.2 s):
  G1-REG   2,542   TAIL-5TERM general-u identity, 6 published
                    anchor-value engine connections, cross-M
                    closed-form regression M in {1,2,3,4}
  G2-CF    1,740   closed forms vs raw engine (grid + spots)
  G3-POS   3,744   pinned quadrant tables re-derived, strips,
                    exhaustive coverage, positivity grids
  G4-RMONO 3,474   margin identity, Delta offset-0 quadrant
                    (pinned), step coverage, strict R-MONO grid
  G5-VMONO   228   corner identity, D_exact 1D certificate
                    (pinned), strict V-MONO grid, corner chain
  G6-FINAL 7,123   anchor, assembly + strict-uniform, direct
                    census + uniform integer form
  G7-CONSEQ 4,696  slice cleanliness, TRUE row-0 identity vs
                    divided differences, row-0 positivity
                    orders 0..3, G-STEP bracket, K8384-G7
                    erratum numerics (same M=4 block as
                    K8387/K8388)

Run: python3 scripts/verify_rawstep3_m7.py [--json OUT.json]
Output record: output/rawstep3_m7_verification.json.

check.py / build.py not run (PC unreachable in this session).
The 11x11 empty board remains UNKNOWN; no verdicts consumed; all
rows adoption-pending scratch; WIN/LOSS adjudication is the chain
owner's exclusive prerogative.
