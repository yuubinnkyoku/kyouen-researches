# 2027-01-02 0630z fast lane: caps m4 k=46..48 row k-4 count-6/exit predictions log (sixth deliverable)

Row k-4 side of the k=46..48 prediction set, complementing the
parallel 0545z run's row k-2 predictions (2c8b43ab) and this
session's row k-3 predictions (41349e2b).  Exact arithmetic from
the K8507/K8508 closed forms (Lemma D, ROW-KMINUS4, t_{k-4,4},
D4' no-tie hand proof, B0inc4 chain, E2 exit law, E3 count-6
equivalence); chain conditions verified at each canonical base,
so the E2 exit law applies by its hand proof, and count-6 is
decided by the exact nbad model at the canonical base.

## Predictions (falsifiable when the k=46..48 tables are produced)

```
k=46: a0=175 canon=173 NEXP=129 N4*=125 N3=126 N2=127 B0inc4=109
      -> row 42 (k-4) fails exactly on N <= 124 with count
         exactly 6 (no dip), exits 125;
      segments [125,126)={45:3, 44:4, 43:5, 42:0},
               [126,127)={45:3, 44:4, 43:0} (published),
               [127,129)={45:3} (published).
k=47: a0=180 canon=178 NEXP=133 N4*=129 N3=130 N2=131 B0inc4=112
      -> row 43 fails exactly on N <= 128 with count exactly 6
         (no dip), exits 129; segments analogous.
k=48: a0=184 canon=182 NEXP=136 N4*=133 N3=134 N2=135 B0inc4=114
      -> row 44 fails exactly on N <= 132 with count exactly 6
         (no dip), exits 133; segments analogous.
```

Staircase at all three: N4* = N3-1 = N2-2 = NEXP-4.  Canonical
base >= B0inc4 at all three (173 >= 109, 178 >= 112, 182 >=
114), the increasing chain t_0 < t_1 < t_2 < t_3 < t_4 holds at
each canonical base, ncP[0..4] > 0, and the D4' no-tie window is
clean (no ties in [N4*-3, N4*+3]).

## Cross-checks against the sibling prediction logs

a0(k) = 175/180/184 and N2(k) = 127/131/135 match the parallel
0545z run's row k-2 log (2c8b43ab) EXACTLY; N3(k) = 126/130/134
and NEXP(46) = 129 match this session's row k-3 log (41349e2b)
EXACTLY (independent cross-check PASS both directions - the
three logs share a0/N2/N3/NEXP and differ only in the row each
predicts).

## Falsifiable content

Whether the Lemma D / ROW-KMINUS4 closed forms (grid-verified to
k=45) match the engine at k=46..48; first live test is the k=46
table's row 42: exit 125, count-6 on 1..124, and the segment
[125,126) = {45:3, 44:4, 43:5, 42:0}.  The K8508 count-6 watch
risk (canonical base below the h4_k domain threshold B4(k),
open quartic analysis) does NOT materialize at k=46..48: the
exact nbad model at each canonical base shows count exactly 6
on the whole failing range (the k=24/28-type last-step dip is
absent).

Not claimed: B4(k) closed form (quartic single-crossing still
open); 11x11 status UNKNOWN; verdicts not consumed.  check.py /
build.py not run (PC unreachable this session).
