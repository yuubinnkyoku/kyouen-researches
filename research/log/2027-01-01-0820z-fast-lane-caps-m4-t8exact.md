# 2027-01-01 0820z fast lane (continued 5): Theorem T8-EXACT (K8424)

## Context

Continuing the 0820z fast-lane session after K8420 (T7-EXACT,
commit 124e4c6a), K8422 (NUML-LEAD + THRESH-FLIP, commit 55309a7b),
and the two log addenda (T8 census 1be2d526, G8-POS viability
4799d3c4).  The G8-POS addendum assembled T8 at derivation level
(all 8 S_i and all 8 E16_i Taylor certificates all-positive at
a=16, all 7 small-a slices pinned) and left only kit
mechanization.  K8423 (0830z lane, commit 6a3e28ab) published
T-FACTOR-DOMAIN/UNIV in between; its corrected lower limit
max(0,min(4-t,a-t)) = 0 for t=8, so Q* == Q_pub there and the
T8 kit incorporates the K8423 form as a cross-tie gate.

## What was done

1. Fresh re-derivation of ALL kit data from the engine
   (t8derive.py, sympy): Q8 closed form by double interpolation
   (independently of the g8pos_data.py saved last session - full
   cross-check passed), D8_a polynomials for a in {9..15} with
   Taylor shifts (a=9 shift 3, a=10..15 shift 1, all shifted
   coefficients positive), P_i/S_i from the R8/R7 s-decomposition
   (all match g8pos_data.py), S_TAY16/E16_TAY16 certificates,
   B8 bracket coefficients.
2. B8 CORRECTION: the K8419 formula c_j = (k-1-j)C(k,j) at k=8
   gives B8 = 28d_6 + 112d_5 + 210d_4 + 224d_3 + 140d_2 + 48d_1
   (the continuation-notes value "280d_4+336d_3+210d_2+56d_1" was
   wrong; re-derived and machine-verified against the raw NumL
   bracket on a in [8,40] x v in [0,a+1]).  This is the second
   consumption of K8419 BRACKET-DECOMP (after K8420's B7) and the
   first bracket instance containing d_6 (so the d_j >= 0 re-tie
   must start at a=8 because of K8418's a=7 exception for d_6,
   mirroring the t7kit gate-13 lesson).
3. T-FACTOR t=8 domain pinned: identity NumL(8) = W_8 Q_8 holds
   for all a >= 8 (including the t=a borderline a=8, outside the
   K8423 UNIV scope t <= a-1) and fails for all a in {2..7}
   (finite observation; also outside K8423 scope).  For t=8 the
   K8423 corrected form equals the published form (lo=0 always),
   verified as a kit gate.  Q8 lead 50331648(a-5) = 3*8^8*(a-5)
   is the K8417 Q-LEAD t=8 instance.
4. Threshold: the out-regime certificate base is a >= 16 =
   a0(8) = floor(ln 8/ln(8/7))+1, the K8422 THRESH-FLIP value -
   the FIRST k where the base is neither 2k-2 nor 2k-1, i.e. the
   first predictive success of the THRESH-FLIP law as a
   certificate base (published bases 8/10/13/16 =
   a0(5)/a0(6)/a0(7)/a0(8)).  The certificate constant
   46118408/16777216 = 8(7/8)^8 is exact at a=16.  M87 < 0 on
   a in {9..15}, so the six explicit small-a closures
   {10..15} are load-bearing (a=15 is where the dead 2k-1
   pattern would have been the base).
5. Kit caps-m4row-t8exact-20270101: 8 gates ALL PASS 69,639
   checks ~3.8s, deterministic (output md5
   573e75a3a92b30cb68c06a3be13aedc0, byte-identical re-run),
   tamper 9/9 fail-closed (band+1, Q8 lead+1, P0 lead+1, Taylor
   E16_0+1, Taylor S_0+1, engine t=8-selective +1, D8_9 v-coef+1,
   E16 identity corruption, B8 coeff 112->113).
6. Theorem statement: (1) all a >= 9: d_8 = 0 iff
   0 <= v <= (a-9)//8, strictly positive outside for a >= 10;
   (2) a=9 exception: negatives exactly at v in {1,2}
   (-518999040, -446100480), positive from v=3.  The a=k+1
   exception-row law is now 4-for-4 proven (k=5,6,7,8), with the
   k=9 census row (d_9(10,.) same pattern, addendum 1be2d526)
   next in line for T9.

## Notes and caveats

- check.py/build.py not run (PC unreachable, scheduled task);
  verdicts NOT consumed; WIN/LOSS adjudication untouched.
- The census is a finite observation and is labeled as such in
  the K item; the theorem itself is a hand proof with machine
  verification of every algebraic identity, certificate, and
  regime boundary used.
- K-number: K8424 was free at push time (K8423 taken by the 0830z
  lane).  Latest main re-fetched immediately before push.

## Next

- T9-EXACT is the natural next consumer: base a0(9) = 19
  (THRESH-FLIP), B9 = 36d_7+168d_6+378d_5+... (K8419 formula),
  E19_i = 9^9 P_i - 9*8^9 S_i Taylor certificates at a=19,
  small-a closures {10..18} (9 slices), exception row a=10
  (census pattern already observed).
- Exception-row law (a=k+1: negatives exactly at v in {1,2}) is
  proven for k in {5,6,7,8} as a byproduct of the T_k-EXACT
  family; a direct uniform proof for all k >= 5 would close the
  pattern (the v=1,2 slices of d_k(k+1,v) have a fixed 2-term
  structure worth examining).
