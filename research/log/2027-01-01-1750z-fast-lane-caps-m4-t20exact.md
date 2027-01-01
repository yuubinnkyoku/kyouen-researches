# 2027-01-01 1750z fast lane (cont): caps m4 T20-EXACT (K8472)

Second deliverable of the 1750z session, immediately after the
T19-EXACT publication (commit 43648247, K8471).  Session start
state for this leg: latest main 43648247; the t19 kit
(verify_t19exact.py, MANIFEST-verified) serves as the base
module and template.  No other lane had claimed T20 (commit
sweep); the 1745z long-term lane is on n11-31764 xcheck keys.

## Work

1. gen_t20_part1.py: Q20C bivariate table (21-point a-fits per
   v-coefficient, verified vs Q_poly(a,20) on a in [0,47), lead
   3*20^20*(a-5) = K8417 Q-LEAD t=20, deg_a(q_i) <= 20-i
   structure confirmed), C20_i / P_i / S_i by a-direction
   interpolation of the s-substitution coefficients.  One
   construction bug caught by the builder's own verification
   loop: the generalized (s+1)-multiply dropped the top
   s-coefficient (out2 had n entries instead of n+1 - the t19
   generator had 19 HARDCODED, which was correct for k=19 but
   silently wrong when generalized; R19p has s-degree 19, so S
   has 20 rows).  Pinned by direct-evaluation asserts before
   proceeding.

2. Threshold: a0(20) = 59 machine-found, N = 39 minimal
   (E_TAY fails at 56/57/58 on row i=19, passes at 59; S_TAY
   passes from 56 - the failure is exactly in the E-object,
   matching the t17/t18/t19 pattern).  a0(20) = 59 =
   floor(ln20/ln(20/19))+1, THIRTEENTH predictive consumption
   of K8422 THRESH-FLIP (base column now
   8/10/13/16/19/22/26/29/33/36/40/43/47/51/55/59 = a0(5..20)).

3. gen_t20_part2.py: C20_TAY22 (uniform base 22 = k+2, all >= 0,
   const > 0; per-coefficient minimal bases
   {6,11,16,18,19,20,21,22}, uniform base 22 dominates), EXC2020
   = P_20(21, 19+w) all-positive (20 coeffs, s_min = 19 at v=1),
   E59/S_TAY59/E_TAY59 all-positive at 59, B20_COEFF (18 coeffs,
   190 d_18 .. 360 d_1), D20_a slices a=21..58 (38 slices) with
   shifts exactly as forecast (21,22 -> 3; 23,24 -> 2; 25..40 ->
   1; 41..58 -> 2; all 38 shift forms all-positive on first
   construction), M20 first-negative drift scan (per-a M20
   polynomials, early-exit, cap 20000), k=21 peek.

## Results

- Theorem T20-EXACT proved (universal, hand proof + machine
  verification): d_20(0)|(a,v) = 0 iff 0 <= v <= (a-21)//20 for
  all a >= 21; strictly positive outside for a >= 25. Exception
  rows a=21 {1,2}, a=22 {1,2}, a=23 {1}, a=24 {1}; a=25 clean.
  w(20)=4 PROVED - the THIRD CONSECUTIVE four-row band, exactly
  as the K8461/K8471 k=20 peek forecast. THIRD EVER PROVED
  a=k+4 negative row.  t=0 column now exactly resolved for all
  k <= 20.
- Kit caps-m4row-t20exact-20270101: 8 gates ALL PASS 125,784
  checks ~37.2 s, deterministic md5 4156b817645fe13e31c458b1f566e59e,
  byte-identical re-run, tamper 10/10 fail-closed.  ALL PASS on
  the FIRST run (the t15/t16 lessons - G7 skip structure,
  T-FACTOR alo - were pre-applied).
- k=21 peek (finite observation, T21 candidate): w(21)=4, the
  FOURTH consecutive four-row band, same shape as k=18/19/20
  (a=22 {1,2}, a=23 {1,2}, a=24 {1}, a=25 {1}, a=26 clean).
  18 pins in G5.
- NEW QUALITATIVE FACT: the M20 negative region does NOT close
  within the scan window for upper a (a=58: negative from
  v=223 through 59999, machine-checked), unlike the t19
  windows which closed by v=180.  First-negative drift
  1,1,1,1,1,1,1,1,1,1,1,2,2,2,2,2,2,2,3,3,3,3,4,4,4,5,5,6,7,
  8,9,10,12,15,19,25,36,63,223 for a in [20,58]; a >= 59 clean
  by the G20-POS chain.  Below the base the bracket B20
  dominates M20, so the explicit small-a closure is essential.
- K8422 THRESH-FLIP 13th predictive consumption (a0(20)=59);
  K8419 BRACKET-DECOMP 14th consumption (B20 first bracket
  containing d_18, re-tie a >= 23 per K8461 exceptions).
- band20=1 slices: 18 slices a=41..58 (count grew
  1->3->4->6->7->9->10->12->14->16->18).

## Notes for the next session

- T21-EXACT is the natural next target: all objects follow the
  same template; forecast base a0(21) = floor(ln21/ln(21/20))+1
  (compute EXACTLY before writing it in any log - the a0(15)/
  a0(17) miswrite lesson), exponent N = a0-21, Taylor base
  23 = k+2, exception rows a=22 {1,2}, a=23 {1,2}, a=24 {1},
  a=25 {1} (pinned in this kit's G5 peek), band21=1 slices
  a=43..62 (20 slices, count 18->20), B21 first bracket with
  d_19 (re-tie a >= 25 per K8471's d_19 exceptions a=20..23),
  G7-DKX skips k=21 {22..25}/k=20 {21..24}/k=19 {20..23}/k=18
  {19..22}/k=17 {18..20}/k=16 {17..19}/k=15 {16..18}.
- The k=21 peek shows the a=k+4 row negative for the FOURTH
  time; if w stays 4 at k=21 the four-row band becomes a
  stable stage across k=18..21 - consider a bandwidth-census
  cross-check against the bandlaws lane's w(k) table.
- The M20 non-closing negative window suggests checking whether
  M21's window closes or persists; if the persistence is
  structural (LC sign + root layout), a small remark in the
  next K item would sharpen the M_k drift semantics.
- check.py/build.py not run (PC unreachable, scheduled task).

11x11 empty board UNKNOWN, verdicts NOT consumed, WIN/LOSS
adjudication remains with the chain owner.
