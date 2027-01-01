# caps-m4row-rawstep4-census-20270101

Landscape census for the RAW-STEP-4 family (K8389, 0330z fast
lane): the next rung of the tail-sequence step ladder after
RAW-STEP-2 (s2 > (M+3)*s1, resolved K8374-K8379) and RAW-STEP-3
(s3 > (M+4)*s2, resolved for M in {0..6} by K8380-K8384/K8387/
K8388).  RAW-STEP-4 asks

    s4 > (M+5)*s3   for all boards (v >= 2, c in [0, v],
    a = (M+1)v - c + (M+1), s_u = NumL_a(a, M+1+u, v)).

This is a CENSUS / OBSERVATION kit, NOT a proof: finite checks
are exact and rigorous, but the universal statements below are
conjectures supported by censuses.  The general-M closed form of
K8384 covers u = 4 (t = M+5 >= 4), so the K8387/K8388 Newton-
certificate machinery applies directly to the next-lane proof
attempt.

RESULTS (all numbers exact unless marked approximate):

1. M = 0 is REFUTED, rigorously, by the single board
   (v,c,a) = (5,0,6):  s3 = 31774080, s4 = 124347000 <=
   5*s3 = 158870400.  Violating-board structure over v in
   [5,60] (all c; pinned): v in [5,18] -> only c = v-5 (a=6);
   v >= 19 -> c in {v-6, v-5} (a in {7,6}).  The a=6 column
   margin s4/(5*s3) decreases monotonically over v = 10..200
   (0.7811 -> 0.7642, observed; limit not established).  So the
   all-M version of RAW-STEP-4 is FALSE; only per-M slices are
   meaningful.  98 violating boards found on v in [2,60].

2. M in {1,2,3,4}: FINITE boundary sets only (v in [2,60],
   all c, a >= 6, exhaustive):  M=1: 10 boards (max a = 8,
   all v <= 6) / M=2: 5 boards (max a = 10) / M=3: 2 boards
   (max a = 11) / M=4: 1 board (2,2,13).  All are small boards;
   the restricted conjectures "clean outside the boundary set"
   mirror the RAW-STEP-3-M1/M2 pattern and look provable by the
   existing machinery.

3. M in {5,6,7,8}: CLEAN (zero violations on v in [2,60] all c,
   plus spots v in {80,120}).  Worst point is (2,2) for every M
   (a = 16/19/22/25), with sharp attained census margins
   s4/((M+5)*s3):
     M=5: 10795325/10054023  = 1.07373...
     M=6: 30654907/23193336  = 1.32171...
     M=7: 5524477157/3467012248  = 1.59344...
     M=8: 42492852200/22490229027 = 1.88939...
   NEW CONJECTURE RAW-STEP-4-M>=5: for all M >= 5, all v >= 2,
   all c in [0,v]: s4 > (M+5)*s3, worst point (2,2).  NOTE:
   the M=5 margin 1.0737 is FAR tighter than the RAW-STEP-3
   margins (>= 1.90): a K8387-style certificate proof of M=5 is
   plausible (Psi4 exists at t = M+5 = 10) but the nonnegativity
   budget is much smaller; M=6 (1.3217) has more room.

4. Row-0 order-4 ladder (observation): by K8365 TAIL-BINOMIAL
   D(M+1,4) the TRUE row-0 Newton entry is
     d_{M+5}(0) = s4 - (M+5)s3 + C(M+5,2)s2 - C(M+5,3)s1
                + C(M+5,4)s0.
   Census (v in [2,30], all c, M in {0..8}): CLEAN for
   M in {0,3,4,5,6,7,8} -- notably M=0 is clean even though
   RAW-STEP-4-M0 is refuted (the binomial bracket
   10*s2-10*s1+5*s0 dominates there).  Violations only at
   M=1 (3 boards, all a=6: (2,0),(3,2),(4,4)) and M=2 (2
   boards: (2,1,8),(2,2,7)).  Consequently D(p,4) all-rows
   positivity may be reachable for M=0 WITHOUT RAW-STEP-4
   (direct row-0 route), and for M in {3..8} it follows from
   RAW-STEP-4-M>=5 once proved.

NEXT TARGETS: (i) universal proof of RAW-STEP-4-M5 by the
K8387 machine at u=4 (t = 10, a = 6v-c+6, general-M Psi4 closed
form); (ii) restricted slices M in {1..4} outside the pinned
boundary sets; (iii) M=6 as the roomier backup.

KIT: scripts/rawstep4_census.py -- stdlib only, exact
integer/Fraction arithmetic, fail-closed, deterministic.
9,774 checks, 0 failures, ALL SECTIONS PASS (~6.7 s):
  S1        2,140   engine sanity: raw 6-term engine vs K8365
                    TAIL-5TERM general-u identity, u in {0..4},
                    light grid, all M in {0..8}
  S2            8   RAW-STEP-4 violation census pins: 16,697
                    boards enumerated (M in {0..8}, v in
                    [2,60] all c, a >= 6), exact violating
                    board lists pinned per M
  S3        7,560   clean-slice census M in {5..8}: all
                    1,888 boards per M checked s4 > (M+5)*s3
                    (v in [2,60] all c), plus spot checks
                    v in {80,120} and the worst-point-at-(2,2)
                    pin, exact margin fractions recorded
  S4           57   M=0 refutation board + pinned violating-c
                    structure for every v in [5,60] + a=6
                    margin trend v in {10,50,100,200}
  S5            9   row-0 order-4 ladder pins: 4,292 boards
                    enumerated (M in {0..8}, v in [2,30] all
                    c, a >= 6), violation lists pinned
                    (M=1: 3 boards, M=2: 2 boards, M in
                    {0,3..8}: none)

Run: python3 scripts/rawstep4_census.py [--json OUT.json]
Output record: output/rawstep4_census.json.

check.py / build.py not run (PC unreachable in this session).
The 11x11 empty board remains UNKNOWN; no verdicts consumed;
all rows adoption-pending scratch; WIN/LOSS adjudication is the
chain owner's exclusive prerogative.
