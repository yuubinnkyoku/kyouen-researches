# 2027-01-01 0820z fast lane (continued 6): Theorem T9-EXACT (K8426)

## Context

Continuing the 0820z fast-lane session after K8424 (T8-EXACT,
commit 642e4b79).  The previous run derived all T9 data
(t9derive.py / t9dump.py / t9data.txt): Q9 closed form, the
TT-POS-T9 s-decomposition (C9_i with a=11 Taylor certificates,
exception (10,9) at s_min=8), the G9-POS s-decomposition
(P_i/S_i with a=19 Taylor certificates), the nine small-a slices
(a=10..18) with shifted all-positive forms, and the B9 bracket
coefficients.  This run mechanized the kit and published the
theorem.

## What was done

1. Kit assembly (t9kit/scripts/verify_t9exact.py, stdlib only,
   exact Fraction arithmetic, fail-closed, deterministic):
   engine, poly helpers, closed forms and Q_poly/Qstar_poly are
   byte-identical to the published t8kit; all embedded data
   literals cross-checked against t9data.txt (Q9C, C9, C9_TAY11,
   EXC109_TAY8, P, S, S_TAY19, E19_TAY19, D9_10..D9_18 + shifts).
   E19_i is derived in-kit from P_i/S_i (identity gate).
2. First run: ALL 8 GATES PASS (76,032 checks, ~4.6 s).  No
   debugging needed (unlike t8kit, where T-FACTOR alo and Q8C
   comparison order needed fixes).  Determinism: byte-identical
   re-run, output md5 15e72e5cf4a96d28b6efe8be0e558eee
   (timing excluded from the hash, same scheme as t7kit/t8kit).
3. Tamper 10/10 detected, all exit 1: band+1, Q9 lead+1, P0
   lead+1, Taylor E19_0+1, Taylor S_0+1, engine t=9-selective +1,
   D9_10 v-coef+1, E19 identity corruption, B9 coeff 168->169,
   C9 Taylor const+1.
4. Theorem T9-EXACT published as K8426 (renumbered from the
   provisional K8425: main's K8425 was taken by the 0830z lane's
   T0-CORNER commit 6147ec43; see the K-item for the
   full statement and 6-regime proof).  Cross-link: the k=9
   instances of K8425's AK1-UNIV (a=k+1 row, {1,2} pattern) and
   AK2-ROWS (a=k+2 row, v=1) observations are upgraded from
   finite observation to proven; k=10..13 remain census.
   Structural news:
   - SECOND exception row: a=11 has exactly one negative point
     (v=1, -22678548480); k=9 is the first k where the a=k+2 row
     is non-clean, making the K8411 near-diagonal census
     observation load-bearing at k=9.  The a=k+1 row keeps its
     two-negative-point shape (5th consecutive instance).
   - Threshold law: certificate base a >= 19 = a0(9) =
     floor(ln 9/ln(9/8))+1, second predictive consumption of
     K8422 THRESH-FLIP (base sequence 8/10/13/16/19 =
     a0(5..9)); certificate constant 9663676416/3486784401 =
     9(8/9)^10 exact at a=19, exponential bound pinned there.
   - TT-POS-T9: first t >= 9 instance of the K8407 threshold-
     substitution method (K8407 README anticipated this); all
     C9_i have all-nonnegative Taylor certificates at a=11 with
     positive constant terms, exception (10,9) closed at
     s_min=8.
   - Third consumption of K8419 BRACKET-DECOMP:
     B9 = 36d_7 + 168d_6 + 378d_5 + 504d_4 + 420d_3 + 216d_2
     + 63d_1 (first bracket instance containing d_7; the d_j >= 0
     re-tie starts at a=9 because of K8420's a=8 exception).
   - T-FACTOR t=9: identity NumL(9) = W_9 Q_9 holds for all
     a >= 9 (including the t=a borderline a=9, outside the K8423
     UNIV scope), fails for a in {2..8} (finite observation);
     K8423 Qstar == Q_pub for t=9 (lo=0 always), kit cross-tie.
     Q9 lead 1162261467(a-5) = 3*9^9*(a-5) is the K8417 Q-LEAD
     t=9 instance.

## Census observations recorded (NOT proofs)

- d_10(12,1) < 0 and d_11(13,1) < 0 (engine, corroborating the
  K8411 near-diagonal pattern a=k+2, v=1 for k >= 9; the k=9
  instance is now proven, k=10,11 remain census).
- The t=0 column is now exactly resolved for all k <= 9; T10
  feasibility sketched (a0(10)=22, E22_i = 10^12 P_i -
  10*9^12 S_i Taylor at 22, three exception rows expected:
  a=11 (v in {1,2}), a=12 (v=1), a=13 (v=1) if the near-diagonal
  pattern holds at k=10).

## Verification

Kit caps-m4row-t9exact-20270101: 8 gates ALL PASS, 76,032
checks, ~4.6 s, deterministic (md5 15e72e5cf4a96d28b6efe8be0e558eee),
tamper 10/10.  check.py/build.py not run (PC unreachable,
scheduled task).  Verdicts NOT consumed; WIN/LOSS adjudication
untouched.  Finite experiments (census) and universal claims are
kept strictly separated as above.
