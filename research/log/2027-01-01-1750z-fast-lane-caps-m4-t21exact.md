# 2027-01-01 1750z fast lane (cont): caps m4 T21-EXACT (K8473)

Third deliverable of the 1750z session, immediately after the
T20-EXACT publication (commit a65c8b31, K8472).  Session start
state for this leg: latest main a65c8b31; the t20 kit
(verify_t20exact.py, MANIFEST-verified) serves as the base
module and template.  No other lane had claimed T21 (commit
sweep); the 1830z long-term lane is on n11-30645 battery
takeover / n11-31764 xcheck keys.

## Work

1. gen_t21_part1.py: Q21C bivariate table (22-point a-fits per
   v-coefficient, verified vs Q_poly(a,21) on a in [0,47), lead
   3*21^21*(a-5) = K8417 Q-LEAD t=21, deg_a(q_i) <= 21-i
   structure confirmed), C21_i / P_i / S_i by a-direction
   interpolation of the s-substitution coefficients.  The
   generalized (s+1)-multiply top-coefficient fix from the t20
   round (out2[n] = out[n-1]) was applied from the start; S has
   21 rows (R20p has s-degree 20).  All objects verified by
   direct evaluation before proceeding.

2. Threshold: a0(21) = 63 machine-found, N = 42 minimal
   (E_TAY fails at 60/61/62 on row i=20, passes at 63; S_TAY
   passes earlier - the failure is exactly in the E-object,
   matching the t17..t20 pattern).  a0(21) = 63 confirmed
   independently by exact integer comparison 21^62 > 20^63 and
   21^61 < 20^62.  FOURTEENTH predictive consumption of K8422
   THRESH-FLIP (base column now
   8/10/13/16/19/22/26/29/33/36/40/43/47/51/55/59/63 =
   a0(5..21)).

3. gen_t21_part2.py: C21_TAY23 (uniform base 23 = k+2, all >= 0,
   const > 0; per-coefficient minimal bases
   {6,11,16,19,20,21,22,23}, uniform base 23 dominates), EXC2021
   = P_21(22, 20+w) all-positive (21 coeffs, s_min = 20 at v=1),
   E63/S_TAY63/E_TAY63 all-positive at 63, B21_COEFF (19 coeffs,
   210 d_19 .. 399 d_1), D21_a slices a=22..62 (41 slices) with
   shifts exactly as forecast (22,23 -> 3; 24,25 -> 2; 26..42 ->
   1; 43..62 -> 2; all 41 shift forms all-positive on first
   construction), M21 first-negative drift scan (per-a M21
   polynomials, early-exit, cap 20000), k=22 peek.

4. build_verify_t21.py + patch_gates_t21.py: engine and carried
   (Q18/Q19/Q20 closed forms) spliced from verify_t20exact.py;
   the gates were transformed from t20_parts_gates.py by 41
   explicit single-count replacements (each asserted to occur
   exactly once) plus a programmatic smalls-tuple splice - no
   blind mechanical sed (the t17 lesson).  Assembled
   verify_t21exact.py = doc + engine + carried + tables + gates.

## Results

- Theorem T21-EXACT proved (universal, hand proof + machine
  verification): d_21(0)|(a,v) = 0 iff 0 <= v <= (a-22)//21 for
  all a >= 22; strictly positive outside for a >= 26. Exception
  rows a=22 {1,2}, a=23 {1,2}, a=24 {1}, a=25 {1}; a=26 clean.
  w(21)=4 PROVED - the FOURTH CONSECUTIVE four-row band, exactly
  as the K8471/K8472 k=21 peek forecast.  FOURTH EVER PROVED
  a=k+4 negative row.  t=0 column now exactly resolved for all
  k <= 21.
- Kit caps-m4row-t21exact-20270101: 8 gates ALL PASS 137,633
  checks ~46.2 s, deterministic md5 1fad2af5d178ac2cd0ef0609c70c75d7,
  md5-identical re-run, tamper 10/10 fail-closed.  ALL PASS on
  the FIRST run (the t15/t16/t20 lessons - G7 skip structure,
  T-FACTOR alo, (s+1) top-coefficient - were pre-applied).
- k=22 peek (finite observation, T22 candidate): w(22)=4, the
  FIFTH consecutive four-row band, same shape as k=18..21
  (a=23 {1,2}, a=24 {1,2}, a=25 {1}, a=26 {1}, a=27 clean).
  10 pins in G5 (15 scan points in the generator).
- QUALITATIVE FACT (repeat of t20): the M21 negative region does
  NOT close within the scan window for upper a (a=62: negative
  from v=245 through 59999, machine-checked), unlike the t19
  windows which closed by v=180.  First-negative drift
  1,1,1,1,1,1,1,1,1,1,1,1,2,2,2,2,2,2,2,3,3,3,3,4,4,4,5,5,5,6,
  7,8,9,10,11,13,16,20,27,39,68,245 for a in [21,62]; a >= 63
  clean by the G21-POS chain.  Below the base the bracket B21
  dominates M21, so the explicit small-a closure is essential.
  The t20/t21 persistence (two consecutive k) suggests the
  non-closing window is structural from k=20 on.
- K8422 THRESH-FLIP 14th predictive consumption (a0(21)=63);
  K8419 BRACKET-DECOMP 15th consumption (B21 first bracket
  containing d_19, re-tie a >= 24 per K8471 exceptions).
- band21=1 slices: 20 slices a=43..62 (count grew
  1->3->4->6->7->9->10->12->14->16->18->20).

## Notes for the next session

- T22-EXACT is the natural next target: all objects follow the
  same template; forecast base a0(22) = floor(ln22/ln(22/21))+1
  (compute EXACTLY before writing it in any log - the a0(15)/
  a0(17) miswrite lesson; integer-compare 22^N vs 21^(N+1)
  directly), exponent N = a0-22, Taylor base 24 = k+2, exception
  rows a=23 {1,2}, a=24 {1,2}, a=25 {1}, a=26 {1} (pinned in
  this kit's G5 peek), band22=1 slices a=45..66 (22 slices,
  count 20->22), B22 first bracket with d_20 (re-tie a >= 25 per
  K8472's d_20 exceptions a=21..24), G7-DKX skips k=22 {23..26}/
  k=21 {22..25}/k=20 {21..24}/k=19 {20..23}/k=18 {19..22}/
  k=17 {18..20}/k=16 {17..19}.
- The a=k+4 row is now negative for the fifth consecutive k in
  the peeks (k=22); the four-row band w=4 is stable across
  k=18..22 (five consecutive k, four proved + one peek) -
  consider a bandwidth-census cross-check against the bandlaws
  lane's w(k) table and a candidate "w(k)=4 for all k >= 18"
  conjecture with an explicit proof strategy search.
- The M_k non-closing negative window is now confirmed at two
  consecutive k (t20, t21); if it persists at t22 the drift
  semantics remark should be promoted to a structural note in
  the next K item.
- check.py/build.py not run (PC unreachable, scheduled task).

11x11 empty board UNKNOWN, verdicts NOT consumed, WIN/LOSS
adjudication remains with the chain owner.
