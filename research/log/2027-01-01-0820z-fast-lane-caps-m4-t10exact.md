# 2027-01-01 0820z fast lane (continued 6, second publication): Theorem T10-EXACT (K8428)

## Context

Same session as K8426 (T9-EXACT, commit 729fe780).  With the
t9derive/t9dump/t9kit pipeline proven, the same machinery was
pointed at k=10 immediately: t10derive.py (viability), t10dump.py
(data), t10kit (mechanization).  All structural lemmas carried
over with the predicted parameters (base a0(10)=22, uniform
TT-POS base 12, exception rows a=11 {1,2} and a=12 {1}).

## What was done

1. T10 viability (t10derive.py, all checks passed on first run):
   - T-FACTOR t=10: identity holds for a >= 10 (incl. the t=a
     borderline a=10), fails for a in {2..9}.
   - Q10 closed form: deg_v 9, deg_a <= 10, lead 30000000000(a-5)
     = 3*10^10*(a-5) (K8417 Q-LEAD t=10 instance).
   - TT-POS-T10: A_10 = 12 (per-coefficient minimal cert bases
     {6,8,10,11,12}, uniform base 12 dominates); exception
     (11,10) closed at s_min=9, all-positive.
   - G10-POS at base 22 = a0(10): S_TAY22 and E22_TAY22 all
     positive (third predictive THRESH-FLIP consumption; M910
     sign scan: negatives a in [11,21], none from a=22 up to
     v=400).
   - B10 = 45d_8+240d_7+630d_6+1008d_5+1050d_4+720d_3+315d_2
     +80d_1 (K8419 formula, 4th consumption; first bracket with
     d_8, re-tie from a=10 per the K8424 a=9 exception).
   - Census a in [11,45] x v in [0,89]: violations NONE with the
     predicted shape; d_10(13,1) = 79053030604800 > 0 (a=k+3
     row CLEAN - the near-diagonal exception pattern is exactly
     the two rows a=k+1, a=k+2).
   - Small slices a=11..21: shifts 3/2/1x8/2.  NEW: a=21 (just
     below the base 22) has band10(21)=1, zero set {0,1}, and
     needs shift 2 - first non-exception slice with a nontrivial
     band (structural, not a sign pathology; initially missed in
     the kit's G6 gate design, caught by the fail-closed gate as
     "small a21 pos 1" and corrected).
2. Kit (t10kit/scripts/verify_t10exact.py): generated from a
   skeleton + t10data.txt splice (gen_t10kit.py) to eliminate
   transcription risk; all literals sourced from the derivation
   dump.  Bring-up needed 2 gate-design fixes, both caught by
   fail-closed gates: (a) G6 a=21 zero set {0,1} (see above),
   (b) G7 converse for k=9 must skip a=11 (the K8426 exception
   row lies inside the a >= 11 range here, unlike the t9 kit
   where the range started above it).
3. Final: 8 gates ALL PASS, 79,431 checks, ~7.8 s, deterministic
   (md5 f34a8ec86ccbb9381229b0e28ab6e7ee, timing excluded from
   the hash).  Tamper 10/10 detected, all exit 1: band+1, Q10
   lead+1, P0 lead+1, Taylor E22_0+1, Taylor S_0+1, engine
   t=10-selective +1, D10_11 v-coef+1, E22 identity corruption,
   B10 coeff 240->241, C10 Taylor const+1.
4. Published as K8428 (renumbered from the provisional K8427:
   main's K8427 was taken by the 0830z lane's DA-ROW-CLOSED
   commit d4c83f6c; kit 4 files + K-item + log, single commit).

## Structural news

- t=0 column now exactly resolved for all k <= 10
  (K8409/K8411/K8413/K8414/K8418/K8420/K8424/K8426/K8428).
- Near-diagonal exception pattern pinned to exactly two rows at
  k=10: a=k+1 ({1,2}) and a=k+2 ({1}); a=k+3 clean.  K8425
  T0-CORNER's AK1-UNIV/AK2-ROWS k=10 census instances upgraded
  to proven; k=11 (d_11(13,1) < 0, census) is the T11 candidate.
- Threshold law: base sequence 8/10/13/16/19/22 = a0(5..10),
  three consecutive predictive hits (K8424/K8426/K8428).
- a=21 slice: first non-exception small slice with nontrivial
  band (zero set {0,1}); the G6 gate initially over-claimed
  positivity at v=1 and the fail-closed design caught it.

## Census observations recorded (NOT proofs)

- d_11(13,1) < 0 (engine; k=11's a=k+2 row - T11 candidate).
- M910 negatives for a in [11,21] with first-negative v drifting
  1,1,1,2,2,3,4,5,7,12,29 (v <= 400 scan).

## Verification

Kit caps-m4row-t10exact-20270101: 8 gates ALL PASS, 79,431
checks, ~7.8 s, deterministic (md5 f34a8ec86ccbb9381229b0e28ab6e7ee),
tamper 10/10.  check.py/build.py not run (PC unreachable,
scheduled task).  Verdicts NOT consumed; WIN/LOSS adjudication
untouched.  Finite experiments (census) and universal claims are
kept strictly separated as above.
