# 2027-01-01 1750z fast lane: caps m4 T19-EXACT (K8471)

Session start: latest main was 1fe2a2df (n11-31764 xcheck, 18:05:53Z;
before that bandlaws addendum 10 = 26b37298 at 18:03:55Z with K8469,
and K8470 at 17:28:40Z). Re-read AGENTS.md, the t18 kit
(K8461/caps-m4row-t18exact-20270101), the 1615z t18 log. Task
selection: the 1615z t18 log's "Notes for the next session"
designated T19-EXACT the natural next target; no lane had claimed it
(commit sweep); bandlaws (1615z) is on k=724..800 census and the
k=769 probe (addendum 10: THIRD transition does NOT fire at 769),
n11-31764 xcheck (1630z/1745z) is on battery keys - no contact.

## Work

1. Fetched verify_t18exact.py (260,294 bytes, sha256 6144ecef...,
   MANIFEST-verified) and cross-checked the engine against the 10
   published K8461 k=19 peek pins (d19(20..24, v in {1,2})):
   ALL PINS MATCH on first run.

2. gen_t19_part1.py: Q19C bivariate table (20-point a-fits per
   v-coefficient, verified vs Q_poly(a,19) on a in [0,46),
   lead 3*19^19*(a-5) v^18 = K8417 Q-LEAD t=19, deg_a(q_i) <= 19-i
   structure confirmed), C19_i / P_i / S_i by a-direction
   interpolation of the s-substitution coefficients (C19: s :=
   19v-(a-19), 19^18 scaling; P: s := 18v-(a+18)... s = 18v-a+18,
   18^18 scaling; S: R18' = 18^18(s+1)Q_18(a,u/18), deg_a <= 18).
   Two construction bugs caught by the builder's own verification
   loops ((a-center) vs constant center in the binomial expansion;
   18^18 vs 18^17 scaling off-by-one for the S table) - both
   pinned by direct-evaluation asserts before proceeding.

3. Threshold: a0(19) = 55 machine-found (S_TAY all-positive from
   52, E_TAY fails at 52/53/54, passes at 55). N = 36 minimal -
   at base a0=54 an E54_i Taylor coefficient goes negative
   (1/19 rows, i=18), S_i certificates still pass at 54; the
   failure is exactly in the E-object, matching the t17/t18
   pattern. a0(19)=55 = floor(ln19/ln(19/18))+1, TWELFTH
   predictive consumption of K8422 THRESH-FLIP (base column now
   8/10/13/16/19/22/26/29/33/36/40/43/47/51/55 = a0(5..19)).

4. gen_t19_part2.py: C19_TAY21 (uniform base 21 = k+2, all >= 0,
   const > 0; per-coefficient minimal bases
   {6,11,15,17,18,19,20,21}, uniform base 21 dominates - the
   t18 set {6,11,15,17,18,19,20} extended by one), EXC2019 =
   P_19(20, 18+w) all-positive (19 coeffs, s_min = 18 at v=1),
   E55/S_TAY55/E_TAY55 all-positive at 55, B19_COEFF (17 coeffs,
   171 d_17 .. 323 d_1), D19_a slices a=20..54 (35 slices, deg
   a-1, engine-verified on v in [0,41)) with shifts exactly as
   forecast (20,21->3; 22,23->2; 24..38->1; 39..54->2; all 35
   shift forms all-positive on first construction), M19
   first-negative drift scan (semantics re-validated by
   reproducing the published t18 M18 drift list exactly), k=20
   peek.

5. build_verify_t19.py assembled verify_t19exact.py (312,350
   bytes, 1,432 lines): engine + poly helpers + closed forms
   Q2..Q18 verbatim from the t18 script (byte-identical
   segments, tamper hook re-targeted to t=19), Q18C table
   carried over unchanged, new tables spliced, gates
   hand-adapted (ranges +1-shifted, base 51->55, N=33->36,
   exception rows a=20..23, G7 skip structure k=19 {20,21,22,23}
   / k=18 {19,20,21,22} / k=17 {18,19,20} / k=16 {17,18,19} /
   k=15 {16,17,18} / k=14 {15,16,17}), tamper 10 adapted.

## Results

- Theorem T19-EXACT proved (universal, hand proof + machine
  verification): d_19(0)|(a,v) = 0 iff 0 <= v <= (a-20)//19 for
  all a >= 20; strictly positive outside for a >= 24. Exception
  rows a=20 {1,2}, a=21 {1,2}, a=22 {1}, a=23 {1}; a=24 clean.
  w(19)=4 PROVED - the FIRST REPEAT of the w=4 stage, exactly as
  the K8461 k=19 peek forecast. SECOND EVER PROVED a=k+4
  negative row.
- Kit caps-m4row-t19exact-20270101: 8 gates ALL PASS, 114,329
  checks ~29.3 s, deterministic md5 35a04d1f2ed309be6528c3304b677ace,
  byte-identical re-run, tamper 10/10 fail-closed.
- k=20 peek (finite observation, T20 candidate): w(20)=4, the
  THIRD consecutive four-row band, same shape as k=18/19
  (a=21 {1,2}, a=22 {1,2}, a=23 {1}, a=24 {1}, a=25 clean).
  10 pins in G5. T20-EXACT will need four exception rows.
- t=0 column now exactly resolved for all k <= 19 (K8409, 8411,
  8413, 8414, 8418, 8420, 8424, 8426, 8428, 8431, 8433, 8437,
  8450, 8451, 8452, 8455, 8461, +this).
- K8422 THRESH-FLIP 12th predictive consumption (a0(19)=55);
  K8419 BRACKET-DECOMP 13th consumption (B19 first bracket
  containing d_17, re-tie a >= 21 per K8455 exceptions).
- M19 drift (finite observation): first-negative v
  1,1,1,1,1,1,1,1,1,1,1,2,2,2,2,2,2,3,3,3,4,4,4,5,5,6,7,8,9,11,
  13,17,22,32,55,180 for a in [19,54]; a >= 55 clean.
- Regime (ii) first nonempty at a=37 (band19=0, band18=1) -
  same first-a as the t18 kit's structural band-1 start.

## Notes for the next session

- T20-EXACT is the natural next target: all objects follow the
  same template; forecast base a0(20) = floor(ln20/ln(20/19))+1
  (= 59, exponent 39 = a0-k; recompute exactly), Taylor base
  22 = k+2, exception rows a=21 {1,2}, a=22 {1,2}, a=23 {1},
  a=24 {1} (pinned in this kit's G5 peek), band20=1 slices
  a=41..58 (18 slices, count 16->18), B20 first bracket with
  d_18 (re-tie a >= 23 per K8461's d_18 exceptions a=19..22).
- The k=20 peek shows the a=k+4 row negative for the THIRD
  time; if w stays 4 at k=20 the four-row band becomes a
  stable stage - worth a bandwidth-census cross-check against
  the bandlaws lane's w(k) table for small k if their kit
  engine covers k <= 20.
- check.py/build.py not run (PC unreachable, scheduled task).

11x11 empty board UNKNOWN, verdicts NOT consumed, WIN/LOSS
adjudication remains with the chain owner.
