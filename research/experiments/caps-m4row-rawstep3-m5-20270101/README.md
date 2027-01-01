# caps-m4row-rawstep3-m5-20270101

Theorem RAW-STEP-3-M5 (K8387, 0330z fast lane): the M=5 slice of
conjecture RAW-STEP-3 is closed with a SHARP ATTAINED uniform
constant, and like M=3/M=4 the slice is CLEAN (no boundary
exceptions).  M=5 was in the UNCOVERED band of the K8380 census
(which covered only M in {0..4,7}), so this is the first complete
result for the slice.  For every M=5 board
(v >= 2, c in [0, v], a = 6v-c+6 in [5v+6, 6v+6], r = v-c),
with s_u = NumL_a(a, 6+u, v):

    s3 > 9*s2,   and uniformly   margin := s3/(9*s2) >= 24416913/12848650,
    i.e. s3/s2 >= 219752217/12848650  (24416913/12848650 = 1.90035...),

with equality attained EXACTLY at (v,c) = (2,2) (the board a=16)
and nowhere else.  With K8380..K8384 (M=0..4) and K8388 (M=6),
this resolves RAW-STEP-3 for M in {0,1,2,3,4,5,6}.

Everything is built from the GENERAL-M CLOSED FORM recorded in
the K8384 scope (the parametric Psi_u construction with
t = M+1+u, w = (M-1)v-c-u), instantiated at M=5:

- Closed forms (exact identities vs the raw engine on v in [2,40]
  all c, plus spots v in {60,80,100}):
    s2 = (8v)!/(2v+c+2)! * Psi2,   s3 = (9v)!/(3v+c+3)! * Psi3,
    Psi_u = [(tv+1)..(tv+t-4)] * [4*Q4 + 2(t-1)t*Q3 + t*w*R3]
            - [2(uv+c-M)+(t-1)t] * [(uv+c-M+1)..(uv+c+u)],
  t = 8/9, w = 4v-c-u, Q4 = tv(tv-1)(tv-2)(tv-3), Q3 =
  tv(tv-1)(tv-2), R3 = (tv+t-1)(tv+t-2)(tv+t-3).
- Exact margin identity:
  margin(v,c) = (9v)!*(2v+c+2)!*Psi3(v,c)
                / (9*(8v)!*(3v+c+3)!*Psi2(v,c)).
- Psi2 > 0, Psi3 > 0: one quadrant 2D Newton certificate each in
  coordinates v = c+1+e (offset e0 = 1, the same stagnation as
  M=3/M=4; degrees 8 and 9; ALL nonzero b >= 0; b00 = 1045820160
  and 29163214080; 45 and 55 nonzero entries) covering c <= v-1,
  plus one strip c = v per Psi (1D Newton at v0 = 2; degrees 8/9;
  ALL b >= 0; b0 = 103611513600 and 5733206075520).  Coverage is
  exhaustive (machine-checked point by point).
- R-MONO with the M-INDEPENDENT comparison polynomial (verified
  now for M in {1,2,3,4,5}):
  margin(v,c+1) < margin(v,c) iff Delta > 0,
  Delta = (3v+c+4)*Psi3(v,c)*Psi2(v,c+1)
        - (2v+c+3)*Psi3(v,c+1)*Psi2(v,c).
  As at M=4, the offset-0 quadrant v = c+e is ALL-nonneg for
  Delta (degree 18, ALL 190 nonzero b >= 0, b00 = 175575859200),
  which covers c <= v, i.e. MORE than the needed step domain
  c in [0,v-1] -- no strips.
- V-MONO: margin(v+1,v+1) > margin(v,v) iff D_exact(v) > 0 with
  the exact cross-multiplication corner identity; the 1D Newton
  certificate of D_exact at v0 = 2 has degree 29 and ALL 30
  coefficients >= 0 (b0 =
  16045096712752437817599790975077580800000).  V-MONO is strict
  everywhere; hence margin(v,v) > margin(2,2) for v > 2.
- FINAL: margin(v,c) > margin(v,v) >= margin(2,2) with equality
  only at (2,2).  Direct integer census (v in [2,60] all c,
  spots v in {100,150,200}): every point has
  12848650*s3 >= 219752217*s2 and s3 > 9*s2; census worst point
  IS the anchor (2,2).

ROW-0 SYSTEM (G7, new; see K8387 for the statement and the
K8384-G7 erratum): the TRUE row-0 Newton entry is
    d9(0) = s3 - 9*s2 + C(9,2)*s1 - C(9,3)*s0
          = s3 - 9*s2 + 36*s1 - 84*s0,
per K8365 TAIL-BINOMIAL D(M+1,3) = sum_{u<=3} (-1)^{3-u}
C(9,6+u) s_u.  The kit verifies this identity against an
INDEPENDENT divided-difference route ((M+4)! times the 3rd
divided difference of g = NumL/t^{(M+1)} over the nodes
M+1..M+4) on v in [2,20] all c (0 mismatches).  d9(0) > 0 is
UNCONDITIONAL: the theorem gives s3-9*s2 > 0 and G-STEP
(K8367/K8368, universally resolved) gives s1 > 7*s0, so
36*s1-84*s0 = 12(3*s1-7*s0) > 0.  Together with BFP-ALL,
G-STEP and RAW-STEP-2 (all-M, K8373/K8374/K8377/K8378/K8379),
the M=5 row 0 is positive through Newton order 3, so by K8365
ROW-0-DOMINANCE(i) the third beyond column D(p,3) is positive in
every row for ALL boards with floor((a-1)/(v+1)) <= 5 (extended
to <= 6 by K8388).

K8384-G7 ERRATUM (numerically established in this kit's G7, on
M=4 boards v in [2,12] all c): the polynomial K8384 recorded as
d8(0) (s3-8s2+24s1-40s0) differs from the TRUE row-0 entry
(s3-8s2+28s1-56s0) on EVERY checked board; the true identity
holds against the divided-difference route and the true d8(0)
is positive on the census (v in [2,60] all c checked in
session: 0 violations).  K8384 has been updated with the
erratum in the same push.

KIT: scripts/verify_rawstep3_m5.py -- stdlib only, exact
integer/Fraction arithmetic, fail-closed, deterministic (a
re-run reproduces every value; only elapsed time varies).
7 gates, 23,287 checks, 0 failures, ALL GATES PASS (~3 s):
  G1-REG   2,542   TAIL-5TERM general-u identity (v in [2,25] all c),
                    engine connection to 6 published anchor values of
                    K8381/K8382/K8383/K8384 (3645/5488, 19679/13248,
                    16478/16525, 10234/15705, 149591/140085,
                    610559/417505 at their exact boards), cross-M
                    closed-form regression M in {1,2,3,4}
  G2-CF    1,740   closed forms vs raw engine (grid + spots)
  G3-POS   3,656   pinned quadrant tables re-derived by inclusion-
                    exclusion, strips, exhaustive coverage check,
                    positivity grids
  G4-RMONO 3,302   margin identity, step-ratio equivalence iff,
                    Delta offset-0 quadrant (pinned), step coverage,
                    strict R-MONO grid
  G5-VMONO   228   corner identity, D_exact 1D certificate (pinned),
                    strict V-MONO grid, corner chain v in [2,80]
  G6-FINAL 7,123   anchor, assembly + strict-uniform (v in [2,80]),
                    direct census + uniform integer form
  G7-CONSEQ 4,696  slice cleanliness, TRUE row-0 identity vs divided
                    differences, row-0 positivity orders 0..3,
                    G-STEP bracket, K8384-G7 erratum numerics

Run: python3 scripts/verify_rawstep3_m5.py [--json OUT.json]
Output record: output/rawstep3_m5_verification.json.

check.py / build.py not run (PC unreachable in this session).
The 11x11 empty board remains UNKNOWN; no verdicts consumed; all
rows adoption-pending scratch; WIN/LOSS adjudication is the chain
owner's exclusive prerogative.
