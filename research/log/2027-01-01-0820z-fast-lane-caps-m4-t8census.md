# 2027-01-01 0820z fast lane (continued 4, third result): T8-EXACT
# conjecture census + exception-row law extended to k=8,9 (log only,
# finite observation, no K-item; to be formalized by T8-EXACT)

## Context

Right after publishing K8422 (Lemma NUML-LEAD + Theorem
THRESH-FLIP, commit 55309a7b), which pinned the T8 certificate
base at a0(8) = 16 and predicted the explicit-closure load
a in {9..15}.  This note records the census that establishes the
T8-EXACT conjecture shape and extends the a=k+1 exception-row
law, so the next session (or a parallel lane) can assemble
T8-EXACT without redoing the exploration.

## Census (finite observation; exact integer engine, v in [0,79],
## a in [9,40] for d_8, a=10 slice for d_9)

1. d_8(0)|(a,v) zero set = band8 := (a-9)//8 for EVERY a in
   [9,40] on v in [0,79] - including the a=9 exception row
   (zeros {0} = band).  No a in [10,40] has any negative value
   on v in [0,79].  So the T8-EXACT conjecture shape is:
   (1) all a >= 10 (conjecturally all a >= 9 outside the band):
   d_8 = 0 iff 0 <= v <= (a-9)//8, strictly positive outside;
   (2) a = 9 exception: d_8(9,0) = 0, negatives at v in {1,2}
   (-518999040, -446100480), positive from v = 3
   (d_8(9,3) = 197954426880).
2. Exception-row law, 5th and 6th consecutive instances:
   d_8(0)|(9,v): negative exactly at v in {1,2}, first positive
   v = 3;  d_9(0)|(10,v): negative exactly at v in {1,2}
   (-16016071680, -67010146560), first positive v = 3
   (d_9(10,3) = 11156021291520).  The law "a=k+1 row: negatives
   exactly at v in {1,2}, positivity from v=3" now holds for
   k in {5,6,7,8,9} (k <= 7 proven: K8414/K8418/K8420; k=8,9
   census v <= 79).
3. Regime map for the T8 assembly (from K8422 + this census):
   (i) band: DK-ZEROS k=8 (K8406, all a >= 9);
   (ii) band8 < v <= band7 (a >= 10): d_8 = NumL(8) > 0 needs
   TT-POSITIVITY t=8 - K8407 covers t in [1,8] with a >= 10
   clean, so this regime is already covered;
   (iii) v >= band7+1, a >= 16: G8-POS with base a0(8)=16,
   constant 8(7/8)^8 exact at a=16, E16_i = 8^8 P_i -
   8*7^8 S_i (16777216 P_i - 46118408 S_i) Taylor certificates
   at a=16, bracket B8 = 28d_6+112d_5+280d_4+336d_3+210d_2+
   56d_1 (K8419 formula, nonnegative for a >= 7 by
   T_j-EXACT j <= 6);
   (iv) a in {10,...,15}: explicit per-a polynomials (degrees
   9..14 in v; a=15 is the slice where the dead 2k-2 pattern
   would have placed the base);
   (v) a = 9: exception row, deg-8 polynomial with shift at v=3.

No kit was built for this census (the numbers above are exact
integer evaluations from the standard NumL engine; the T8 kit
will re-verify everything).  Verdicts not consumed; WIN/LOSS
adjudication remains the chain owner's exclusive right.

## Open next (for the T8-EXACT assembly session)

- Derive R8/R7 s-decomposition (s = 7v-a+7, degree 7 in s,
  P_i/S_i deg_a <= 8/<= 7), pin the E16_i Taylor certificates,
  then the 7 explicit slices a in {9..15}.
- d_9 zero-set census a in [11,40] (only the a=10 slice was
  checked here) to confirm the T9 shape band9 = (a-10)//9.
- Exception-row law: prove for general k, or push the census to
  k=10,11 (cheap) while the pattern is 6-for-6.
