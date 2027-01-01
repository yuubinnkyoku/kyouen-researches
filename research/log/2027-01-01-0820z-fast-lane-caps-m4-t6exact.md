# 2027-01-01 0820z fast lane (continued 3): Theorem T6-EXACT (K8418)

## Context

Continuing the 0820z fast-lane session after publishing K8417
(Lemma Q-LEAD, commit 5ad78af9, fetch-back 6/6 match).  The K8414
postscript listed "k=6 EXACT" as the next target: complete zero set
of d_6(0)|(a,v), with the warning that the out-of-band comparison
might need a PAIR-65 analogue and that a=k+1 (a=7) and a=k+2 (a=8)
slices had to be checked for KMAP violations.

## What was done

1. Census a in [7,40] x v in [0,80]: zero set exactly the band
   (a-7)//6 for every a >= 8; a=7 has zeros {0}, negatives at
   v in {1,2}, positive from v=3.  Same a=k+1 exception pattern
   as k=5 (a=6, v in {1,2}).  No a=k+2 (a=8) violation - the
   K8414 worst-case guess did not materialize.
2. Regime structure pinned: band6 < v <= band5 gives
   d_6 = NumL(6) > 0 via TT-POSITIVITY-T18 t=6 (K8407 covers
   t in [1,8], a >= 7, including the (7,6) exception slice).
3. NEW MACHINERY - bracket decomposition:
   B6 = 15NumL(4) - 20NumL(3) + 15NumL(2) - 6NumL(1)
      = 15 d_4 + 40 d_3 + 45 d_2 + 24 d_1.
   This replaces K8414's three E_a sub-ranges with a single
   positive combination of the already-proven T_j-EXACT
   nonnegativities (j <= 4).  Exact identity, verified on
   a in [6,40] x v in [0,a]; the general-k coefficient formula
   is open (key structural question for k=7).
4. Main pair M65 = NumL(6) - 6NumL(5): negative exactly for
   a=8 (v >= 2) and a=9 (v >= 8); nonnegative for all a >= 10,
   v >= band5+1 (census a in [8,40] x v in [0,80]).  So the
   general regime is a >= 10 and a in {8,9} need explicit
   polynomial closure, exactly like a=7 in T5-EXACT.
5. PAIR-65: 5(6v-m) - 6(5v-m) = m >= 0.  Direction note: the
   weight 5 goes on the (6v-m) factor, mirroring PAIR-54's weight
   4 on (5v-m); the naive 6(5v-m)-5(6v-m) = -m is the wrong
   direction.  Product inequality W_6 >= (6/5)^(a-6) W_5/(5v-a+6)
   in the regime (all factors positive there).
6. Lemma G6-POS: s := 5v-a+5 substitution,
   5^5 G6 = 6^(a-6) R6 - 6*5^(a-6) R5, quintic s-coefficients
   P_i/S_i (deg_a <= 6 / <= 5, closed forms pinned), dominance
   E10_i = 216 P_i - 625 S_i.  All S_i and E10_i have
   all-positive Taylor certificates at a=10.  Exponential bound
   6(5/6)^(a-6) <= 625/216 is an equality exactly at a=10
   (= 2k-2), mirroring K8414's 320/125 = 5(4/5)^3 exact at a=8
   (= 2k-2 for k=5).
7. Q6 closed form derived symbolically from the K8406 Q_poly
   construction: degree 5 in v, coefficients deg <= 6 in a,
   lead 139968(a-5) = 3*6^6*(a-5) - the K8417 Q-LEAD instance,
   which also powers the s^5 dominance E10_5 = 936213(a-5) > 0.
   T-FACTOR t=6 (NumL(6) = W_6 Q_6) holds from a=6 on (checked
   a in {6,7,8} explicitly, then per-a complete in G1).
8. Small-a polynomials: a=7 deg 6, a=8 deg 7, a=9 deg 8 (the top
   v-degree cancels in the alternating sum), shifts at v=3 (a=7)
   / v=1 (a=8,9) all-positive; a=7 exception values -643680,
   -924480.

## Kit

caps-m4row-t6exact-20270101: 8 gates ALL PASS, 60,955 checks,
~2.6 s, deterministic (md5 254c1d0f431b828c8cf3df0304879dde,
byte-identical across reruns), tamper 9/9 fail-closed.
One dev-loop bug caught by the gates themselves: a stray
reverse() in taylor_shift (t5kit semantics are constant-first, no
reversal) - G6-SMALL failed until fixed.

## Status

K8418 published (t=0 column fully resolved for k <= 6).
Open next: k=7 EXACT (bracket B7 positive combination? PAIR-76,
certificate base a=12 = 2k-2); K8406 T-FACTOR domain observation
(failure witnesses (1,2,1),(1,3,2),(2,3,2) vs title domain
"a >= 2, 1 <= t <= a-1") still unconfirmed - small task.
