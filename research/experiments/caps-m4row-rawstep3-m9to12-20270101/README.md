# caps-m4row-rawstep3-m9to12-20270101

Theorems RAW-STEP-3-M9/M10/M11/M12 (K8394, 0415z fast lane): four
more slices of conjecture RAW-STEP-3 are closed together in one
multi-slice single kit (K8391/K8392 precedent), each with a SHARP
ATTAINED uniform constant and a fully CLEAN slice.  For every
M in {9,10,11,12} board (v >= 2, c in [0, v],
a = (M+1)v-c+(M+1), r = v-c), with s_u = NumL_a(a, M+1+u, v):

    M=9:  s3 > 13*s2,  margin := s3/(13*s2) >= 5164481/1235124,
          s3/s2 >= 67138253/1235124, equality only at (2,2) (a=28)
    M=10: s3 > 14*s2,  margin >= 6682718/1367465,
          s3/s2 >= 93558052/1367465, equality only at (2,2) (a=31)
    M=11: s3 > 15*s2,  margin >= 45469/8052,
          s3/s2 >= 682035/8052, equality only at (2,2) (a=34)
    M=12: s3 > 16*s2,  margin >= 3959569/612810,
          s3/s2 >= 63353104/612810, equality only at (2,2) (a=37)

All four anchor BOARDS (a=28/31/34/37) coincide with the RAW-STEP-4
anchors of the same M published in K8392.  With K8380..K8384 (M=0..4),
K8387 (M=5), K8388 (M=6) and K8393 (M=7/M=8), this resolves
RAW-STEP-3 COMPLETELY for M in {0..12}.  Remaining: M >= 13 (no
census yet).  M in {9..12} had only the K8392 G7 corroboration
census (0 violations on v in [2,40]); this kit replaces
corroboration with full universal proofs and extends the verified
band to v in [2,60] all c plus spots v in {100,150,200}.

Everything is built from the GENERAL-M CLOSED FORM recorded in the
K8384 scope (t = M+1+u, w = (M-1)v-c-u); the certificate
architecture is IDENTICAL to K8388/K8393 through M=12:

- Closed forms (exact identities vs the raw engine on v in [2,40]
  all c, plus spots v in {60,80,100}), e.g. M=12:
    s2 = (14v)!/(2v+c+2)! * Psi2,   s3 = (15v)!/(3v+c+3)! * Psi3.
- Psi2 > 0, Psi3 > 0: one quadrant 2D Newton certificate each in
  coordinates v = c+1+e (offset e0 = 1, stagnation continues from
  M=3..M=8; degrees 12..15 and 13..16; ALL nonzero b >= 0;
  b00 = 5897212870348800/335706686822707200/20330951114996121600/
  1306823176600381440000 (Psi2) and
  270941934290227200/16833654478242201600/1103979971668654080000/
  76352980173611581440000 (Psi3); 91/105/120/136 and
  105/120/136/153 nonzero entries) covering c <= v-1, plus one
  strip c = v per Psi (1D Newton at v0 = 2; ALL b >= 0; b0 =
  4190507522353152000/397513370787550617600/40223030135662441267200/
  4327954840925567115264000 (Psi2) and
  346934858601313382400/35614765692027493171200/
  3876980548131222884352000/446527589283673116291072000 (Psi3)).
  Coverage exhaustive (machine-checked).
- R-MONO with the M-INDEPENDENT comparison polynomial (verified now
  for M in {1..12}):
  margin(v,c+1) < margin(v,c) iff Delta > 0,
  Delta = (3v+c+4)*Psi3(v,c)*Psi2(v,c+1)
        - (2v+c+3)*Psi3(v,c+1)*Psi2(v,c).
  As at M=4..M=8, the offset-0 quadrant v = c+e is ALL-nonneg for
  Delta (degrees 26/28/30/32; ALL 378/435/496/561 nonzero b >= 0;
  b00 = 35793035117199360000/6514332391330283520000/
  1368009802179359539200000/328322352523046289408000000),
  covering c <= v, more than the needed step domain -- no strips.
- V-MONO: margin(v+1,v+1) > margin(v,v) iff D_exact(v) > 0; the
  1D Newton certificate of D_exact at v0 = 2 has degrees 41/44/47/50
  and ALL coefficients >= 0 (b0 =
  5020534946148339502213165375215091883552185975590145228800000000 /
  6365653320458333540725798949630782090315932592627158676175585280000000 /
  9783968309643233118763506100783815909191979844237387067404912164864000000000 /
  18051669057804886465778874082252511373469476750484987363952549783666688000000000000).
  V-MONO strict everywhere.
- FINAL: margin(v,c) > margin(v,v) >= margin(2,2), equality only
  at (2,2).  Direct integer census (v in [2,60] all c, spots
  v in {100,150,200}): every point satisfies the uniform integer
  form (den*s3 >= num*(M+4)*s2) and s3 > (M+4)*s2; census worst
  point IS the anchor (2,2) for every slice.

ROW-0 SYSTEM (G7): the TRUE row-0 Newton entries are
    d13(0) = s3 - 13*s2 + 78*s1 - 286*s0   (M=9)
    d14(0) = s3 - 14*s2 + 91*s1 - 364*s0   (M=10)
    d15(0) = s3 - 15*s2 + 105*s1 - 455*s0  (M=11)
    d16(0) = s3 - 16*s2 + 120*s1 - 560*s0  (M=12)
per K8365 TAIL-BINOMIAL D(M+1,3).  Verified against an INDEPENDENT
divided-difference route on v in [2,20] all c (0 mismatches).
Each is > 0 UNCONDITIONAL: the theorem gives s3-(M+4)*s2 > 0 and
G-STEP gives s1 > (M+2)*s0, so the s1/s0 bracket is positive
(78*(s1-(11/3)s0), 91*(s1-4*s0), 35*(3*s1-13*s0),
40*(3*s1-14*s0), all > 0 via s1 > (M+2)*s0).

COROLLARY (D(p,3) all-rows positive, unconditional for
M in {0..12}): row 0 is positive through Newton order 3 for every
board with floor((a-1)/(v+1)) <= 12 (BFP-ALL + G-STEP +
RAW-STEP-2 + RAW-STEP-3 slices K8380..K8384/K8387/K8388/K8393/
this), so by K8365 ROW-0-DOMINANCE(i) the third beyond column
D(p,3) is positive in every row, unconditionally, for ALL such
boards.

COROLLARY (D(p,4) M in {9..12} UNCONDITIONAL, discharging the
K8392 condition; D(p,4) unconditional on the whole proved band
M in {5..12}): K8392 stated the D(p,4) consequence for
M in {9..12} as CONDITIONAL on RAW-STEP-3-M9..M12.  With these
theorems the condition is discharged: row 0 is positive through
Newton order 4 for every M in {9..12} board (orders 0..2
unconditional via BFP-ALL/G-STEP/RAW-STEP-2-all-M, order 3 via
this kit + G-STEP, order 4 via RAW-STEP-4-M9..M12 (K8392) + the
RAW-STEP-2 bracket with the machine-checked reduction constants
728/910/1120/1360), so by K8365 ROW-0-DOMINANCE(i) the FOURTH
beyond column D(p,4) is positive in every row, unconditionally,
for all M in {9..12} boards.  Together with K8390 (M=5),
K8391+K8388 (M=6) and K8393 (M=7/M=8), D(p,4) is now all-rows
positive unconditionally on the ENTIRE RAW-STEP-4 proved band
M in {5,6,7,8,9,10,11,12}.

OBSERVATION (not a theorem here): the u=3 anchor margins are
strictly increasing in M on the published band
(2.38994 at M=6 (K8388), 2.93301 (M=7), 3.53007 (M=8),
4.18064 (M=9), 4.88623 (M=10), 5.64687 (M=11), 6.46245 (M=12)),
mirroring the u=4 anchor monotonicity recorded in K8392.

KIT: scripts/verify_rawstep3_m9to12.py -- stdlib only, exact
integer/Fraction arithmetic, fail-closed, deterministic.
7 gates x 4 slices, 96,500 checks, 0 failures, ALL GATES PASS
(~30.4 s).  Per-slice check counts:
  M=9:  G1 2,542  G2 1,740  G3 3,848  G4 3,678  G5 228  G6 7,123  G7 4,696  (23,855)
  M=10: G1 2,542  G2 1,740  G3 3,906  G4 3,792  G5 228  G6 7,123  G7 4,696  (24,027)
  M=11: G1 2,542  G2 1,740  G3 3,968  G4 3,914  G5 228  G6 7,123  G7 4,696  (24,211)
  M=12: G1 2,542  G2 1,740  G3 4,034  G4 4,044  G5 228  G6 7,123  G7 4,696  (24,407)
Gate logic is IDENTICAL to the single-slice kits K8388/K8393
(G1: TAIL-5TERM identity, 6 published anchor-value engine
connections, cross-M closed-form regression M in {1,2,3,4};
G7: TRUE row-0 identity vs divided differences, row-0 positivity
orders 0..3, G-STEP bracket, K8384-G7 erratum numerics).

Run: python3 scripts/verify_rawstep3_m9to12.py [--json OUT.json]
Output record: output/rawstep3_m9to12_verification.json.

check.py / build.py not run (PC unreachable in this session).
The 11x11 empty board remains UNKNOWN; no verdicts consumed; all
rows adoption-pending scratch; WIN/LOSS adjudication is the chain
owner's exclusive prerogative.
