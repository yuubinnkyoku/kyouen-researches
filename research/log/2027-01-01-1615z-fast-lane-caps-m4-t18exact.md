# 2027-01-01 1615z fast lane: caps m4 T18-EXACT (K8459)

Session start: latest main was a07f3dab (1630z long-term lane,
16:22:46Z). Re-read AGENTS.md, research/knowledge/README.md,
K8458 (1545z lane bandlaws), K8455/K8456/K8457 (1500z lane),
1545z/1500z logs. Task selection: T18-EXACT was unclaimed by any
lane (commit sweep), the 1545z resume designated it the next
fast-lane target, and the battery (n11-30645) is claimed by the
1620z long-term lane (08a6740f) - no contact.

## Work

1. Fetched the t17 kit (verify_t17exact.py sha256 ed8ad1f4...,
   MANIFEST-verified) and reverse-engineered the full gate
   structure (G1..G7, 1,299 lines). Key semantics pinned
   numerically: Q_poly(a,t) is the univariate-in-v quotient
   polynomial (peval at v), T-FACTOR applies to NumL itself
   (not to d_k), the exception closure certificate closes
   NumL-positivity on the a=k+1 row (d_k negativity there comes
   from the binomial combination, not from NumL).

2. build_t18.py: exact construction of all T18 objects from the
   generic engine - Q18C bivariate table (19-point a-fits per
   v-coefficient, verified vs Q_poly on a in [0,46) x v in
   [0,24), lead 3*18^18*(a-5) v^17 = K8417 Q-LEAD t=18,
   deg_a(q_j) <= 18-j structure confirmed), C18_i
   (s-substitution 18^17, deg_a <= 18-i), C18_TAY20 (all >= 0,
   const > 0; per-coefficient minimal bases
   {6,11,15,17,18,19,20}, uniform base 20 = k+2 dominates),
   EXC1918 = P_18(19,17+w) all-positive (18 coeffs), P_i/S_i
   (17-substitution for G18-POS, deg_a <= 18/17, verified vs
   R18_direct/R17_direct on a in [51,80)), E51_i = 18^33 P_i -
   18*17^33 S_i with S_TAY51/E51_TAY51 all-positive, D18_a
   (a=19..50, deg a-1, 6 extra-point verifications each) with
   shifts exactly as forecast (19,20->3; 21,22->2; 23..36->1;
   37..50->2), B18 two independent code paths, M18 drift scan.

   Two transcription bugs caught by the builder's own
   verification loops (Q_poly B/C factor ranges from the
   hand-copy; taylor_shift reimplemented wrong once) - both
   fixed by byte-matching the t17 engine, a good reminder that
   the builder must re-verify every copied object.

3. Threshold minimality: N=33 machine-confirmed minimal - at
   base a0=50 an E50_i Taylor coefficient goes negative
   (1/18 rows), S_i certificates still pass at 50; the failure
   is exactly in the E-object, matching the t17 pattern (N=29
   fails). a0(18)=51 = floor(ln18/ln(18/17))+1, exponent 33 =
   a0-k, equality pinned at a=51.

4. gen_t18.py assembled verify_t18exact.py (260,294 bytes,
   1,342 lines): engine + poly helpers + closed forms Q2..Q17
   verbatim from the t17 script (byte-identical segments), new
   tables spliced, gates hand-adapted (ranges +1-shifted, base
   47->51, exception rows a=19..22, G7 skip structure
   k=18 {19,20,21,22} / k=17 {18,19,20} / k=16 {17,18,19} /
   k=15 {16,17,18} / k=14 {15,16,17}), tamper 10 adapted.

## Results

- Theorem T18-EXACT proved (universal, hand proof + machine
  verification): d_18(0)|(a,v) = 0 iff 0 <= v <= (a-19)//18
  for all a >= 19; strictly positive outside for a >= 23.
  Exception rows a=19 {1,2}, a=20 {1,2}, a=21 {1}, a=22 {1};
  a=23 clean. w(18)=4 PROVED - the first ever band-width jump,
  exactly as the K8455 k=18 peek forecast and the K8437 census
  schedule predicted. First ever PROVED a=k+4 negative row.
- Kit caps-m4row-t18exact-20270101: 8 gates ALL PASS, 104,627
  checks ~23.5 s, deterministic md5
  37a83af6435e4116714ad8e197903ee6, byte-identical re-run,
  tamper 10/10 fail-closed, clean re-run ALL PASS.
- k=19 peek (finite observation, T19 candidate): w(19)=4, the
  FIRST REPEAT of the w=4 stage, same shape as k=18 (a=20
  {1,2}, a=21 {1,2}, a=22 {1}, a=23 {1}, a=24 clean). 10 pins
  in G5. T19-EXACT will need four exception rows.
- t=0 column now exactly resolved for all k <= 18 (K8409, 8411,
  8413, 8414, 8418, 8420, 8424, 8426, 8428, 8431, 8433, 8437,
  8450, 8451, 8452, 8455, +this).
- K8422 THRESH-FLIP 11th predictive consumption (a0(18)=51,
  base column now 8/10/13/16/19/22/26/29/33/36/40/43/47/51 =
  a0(5..18)); K8419 BRACKET-DECOMP 12th consumption (B18 first
  bracket containing d_16, re-tie a >= 20 per K8452 exceptions).

## Notes for the next session

- T19-EXACT is the natural next target: all objects follow the
  same template; forecast base a0(19) = floor(ln19/ln(19/18))+1
  (= 55, exponent 36 = a0-k; recompute exactly), Taylor base
  21 = k+2, exception rows a=20 {1,2}, a=21 {1,2}, a=22 {1},
  a=23 {1} (pinned in this kit's G5 peek), band19=1 slices
  a=39..54 (16 slices, count 14->16), B19 first bracket with
  d_17 (re-tie a >= 21 per K8455's d_17 exceptions a=18,19,20).
- The bandlaws discriminators (w(261)=60, depth2 onset 266,
  depth3 onset 262) from the K8458 addendum remain unrun (time
  ran out); cheap census extension if the bandlaws kit engine
  is fetched.
- check.py/build.py not run (PC unreachable, scheduled task).

11x11 empty board UNKNOWN, verdicts NOT consumed, WIN/LOSS
adjudication remains with the chain owner.
