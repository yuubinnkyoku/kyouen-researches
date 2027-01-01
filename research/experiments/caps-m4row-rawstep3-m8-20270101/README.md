# caps-m4row-rawstep3-m8-20270101

Theorem RAW-STEP-3-M8 (K8393, 0415z fast lane): the M=8 slice of
conjecture RAW-STEP-3 is closed with a SHARP ATTAINED uniform
constant, and the slice is CLEAN (no boundary exceptions).  M=8
was in the UNCOVERED band of every earlier census (the K8380
census covered only M in {0..4,7}; the first M=8 evidence was
the K8391 G7 corroboration census, 0 violations on v in [2,40]);
this kit replaces corroboration with a full universal proof and
extends the verified band to v in [2,60] all c plus spots.
For every M=8 board (v >= 2, c in [0, v],
a = 9v-c+9 in [8v+9, 9v+9], r = v-c), with s_u = NumL_a(a, 9+u, v):

    s3 > 12*s2,  and uniformly  margin := s3/(12*s2) >= 7496743009/2123678700,
    i.e. s3/s2 >= 89960916108/2123678700  (7496743009/2123678700 = 3.530074...),

with equality attained EXACTLY at (v,c) = (2,2) (the board a=25)
and nowhere else.  With K8380..K8384 (M=0..4), K8387 (M=5),
K8388 (M=6) and the companion M=7 kit, this resolves RAW-STEP-3
COMPLETELY for M in {0,1,2,3,4,5,6,7,8}.  Remaining: M >= 9
(no census yet).

Everything is built from the GENERAL-M CLOSED FORM recorded in
the K8384 scope, instantiated at M=8 (t = 11/12, w = 7v-c-u):

- Closed forms (exact identities vs the raw engine on v in [2,40]
  all c, plus spots v in {60,80,100}):
    s2 = (11v)!/(2v+c+2)! * Psi2,   s3 = (12v)!/(3v+c+3)! * Psi3.
- Exact margin identity:
  margin(v,c) = (12v)!*(2v+c+2)!*Psi3(v,c)
                / (12*(11v)!*(3v+c+3)!*Psi2(v,c)).
- Psi2 > 0, Psi3 > 0: one quadrant 2D Newton certificate each in
  coordinates v = c+1+e (offset e0 = 1, stagnation continues from
  M=3..M=7; degrees 11 and 12; ALL nonzero b >= 0; b00 =
  110411305804800 and 4601917819699200; 78 and 91 nonzero
  entries) covering c <= v-1, plus one strip c = v per Psi
  (1D Newton at v0 = 2; degrees 11/12; ALL b >= 0; b0 =
  47265952301568000 and 3590951896099814400).  Coverage
  exhaustive (machine-checked).
- R-MONO with the M-INDEPENDENT comparison polynomial (verified
  now for M in {1,2,3,4,5,6,7,8}):
  margin(v,c+1) < margin(v,c) iff Delta > 0,
  Delta = (3v+c+4)*Psi3(v,c)*Psi2(v,c+1)
        - (2v+c+3)*Psi3(v,c+1)*Psi2(v,c).
  As at M=4..M=7, the offset-0 quadrant v = c+e is ALL-nonneg
  for Delta (degree 24, ALL 325 nonzero b >= 0, b00 =
  229442532802560000), covering c <= v, more than the needed
  step domain -- no strips.
- V-MONO: margin(v+1,v+1) > margin(v,v) iff D_exact(v) > 0; the
  1D Newton certificate of D_exact at v0 = 2 has degree 38 and
  ALL 39 coefficients >= 0 (b0 =
  4848675463242156042599077325840697048805560601804800000000).
  V-MONO strict everywhere.
- FINAL: margin(v,c) > margin(v,v) >= margin(2,2), equality only
  at (2,2).  Direct integer census (v in [2,60] all c, spots
  v in {100,150,200}): every point has
  2123678700*s3 >= 89960916108*s2 and s3 > 12*s2; census worst
  point IS the anchor (2,2).

ROW-0 SYSTEM (G7): the TRUE row-0 Newton entry is
    d12(0) = s3 - 12*s2 + C(12,2)*s1 - C(12,3)*s0
           = s3 - 12*s2 + 66*s1 - 220*s0,
per K8365 TAIL-BINOMIAL D(M+1,3).  Verified against an
INDEPENDENT divided-difference route on v in [2,20] all c
(0 mismatches).  d12(0) > 0 is UNCONDITIONAL: the theorem gives
s3-12*s2 > 0 and G-STEP gives s1 > 10*s0 > (10/3)*s0, so
66*s1-220*s0 = 66*(s1-(10/3)*s0) > 0.

COROLLARY (D(p,3) all-rows positive, unconditional for
M in {0..8}): row 0 is positive through Newton order 3 for
every board with floor((a-1)/(v+1)) <= 8 (BFP-ALL + G-STEP +
RAW-STEP-2 + RAW-STEP-3 slices K8380..K8384/K8387/K8388/the
companion M=7 kit/this), so by K8365 ROW-0-DOMINANCE(i) the
third beyond column D(p,3) is positive in every row,
unconditionally, for ALL such boards.

COROLLARY (D(p,4) M=8 UNCONDITIONAL, discharging the K8391
condition): K8391 stated the D(p,4) consequence for M=8 as
CONDITIONAL on RAW-STEP-3-M8.  With this theorem the condition
is discharged: row 0 is positive through Newton order 4 for
every M=8 board (orders 0..2 unconditional via BFP-ALL/G-STEP/
RAW-STEP-2-all-M, order 3 via this theorem + G-STEP, order 4
via RAW-STEP-4-M8 (K8391) + the RAW-STEP-2 bracket), so by
K8365 ROW-0-DOMINANCE(i) the FOURTH beyond column D(p,4) is
positive in every row, unconditionally, for all M=8 boards.
Together with K8390 (M=5), K8391+K8388 (M=6) and the companion
M=7 kit, D(p,4) is now all-rows positive unconditionally on the
whole clean band M in {5,6,7,8}.

KIT: scripts/verify_rawstep3_m8.py -- stdlib only, exact
integer/Fraction arithmetic, fail-closed, deterministic.
7 gates, 23,695 checks, 0 failures, ALL GATES PASS (~5.1 s):
  G1-REG   2,542   TAIL-5TERM general-u identity, 6 published
                    anchor-value engine connections, cross-M
                    closed-form regression M in {1,2,3,4}
  G2-CF    1,740   closed forms vs raw engine (grid + spots)
  G3-POS   3,794   pinned quadrant tables re-derived, strips,
                    exhaustive coverage, positivity grids
  G4-RMONO 3,572   margin identity, Delta offset-0 quadrant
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

Run: python3 scripts/verify_rawstep3_m8.py [--json OUT.json]
Output record: output/rawstep3_m8_verification.json.

check.py / build.py not run (PC unreachable in this session).
The 11x11 empty board remains UNKNOWN; no verdicts consumed; all
rows adoption-pending scratch; WIN/LOSS adjudication is the chain
owner's exclusive prerogative.
