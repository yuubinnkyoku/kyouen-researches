# 2027-01-01 0820z fast lane (continued 4): Theorem T7-EXACT (K8420)

## Context

Continuing the 0820z fast-lane session after publishing K8418
(Theorem T6-EXACT, commit c3a8f6c5) and K8419 (Lemma
BRACKET-DECOMP, commit c8ee2a0f).  K8419 pinned the B7 bracket
instance B7 = 21d_5+70d_4+105d_3+84d_2+35d_1 and listed k=7 EXACT
as the natural next consumer.  The K8418 structural notes guessed
the G7-POS certificate base would be a=12 = 2k-2 (following the
k=5/k=6 pattern); this session's first finding is that this guess
is wrong.

## What was done

1. Census a in [8,40] x v in [0,79]: zero set exactly the band
   (a-8)//7 for every a >= 9; a=8 has zeros {0}, negatives at
   v in {1,2} (-17670240, -1048320), positive from v=3.  Third
   consecutive a=k+1 exception row (k=5,6,7 all: v in {1,2}
   negative, v >= 3 positive).
2. THRESHOLD BREAK (main structural finding): M76 =
   NumL(7) - 7NumL(6) is negative not only at a in {9,10,11}
   (v=1 neighborhood) but also at a=12 (first negative at v=18,
   persisting).  So the general out-regime is a >= 13 = 2k-1,
   NOT 2k-2 = 12: the K8414/K8418 "base = 2k-2" law breaks at
   k=7.  The K8418/K8419 README guess "certificate base a0=12"
   is corrected to a0=13 here.  Whether 2k-1 is the new stable
   law or the threshold drifts is the key open question for
   T8 (M87 sign scan decides: base 14 or 15).
3. Regime structure: band7 < v <= band6 gives d_7 = NumL(7) > 0
   via TT-POSITIVITY-T18 t=7 (K8407, clean for a >= 9).
4. Bracket: B7 = 21d_5+70d_4+105d_3+84d_2+35d_1 (K8419 formula
   c_j = (k-1-j)C(k,j) at k=7) - first consumption of the
   universal bracket law.  d_j >= 0 for a >= 7 (T5/T4/T3/T2/T1-
   EXACT; note K8414's a=6 exception (6,1),(6,2) means the
   re-tie gate must start at a=7 - caught by the kit's own
   gate 13 during bring-up), B7 = 0 for v <= band5,
   B7 >= 21 d_5 > 0 for v >= band5+1.
5. PAIR-76: 6(7v-m) - 7(6v-m) = m >= 0 (weight 6 on the (7v-m)
   factor, mirroring PAIR-65/PAIR-54).  Product inequality
   W_7 >= (7/6)^(a-7) W_6/(6v-a+7) in the regime.
6. Lemma G7-POS: s := 6v-a+6 substitution,
   6^6 G7 = 7^(a-7) R7 - 7*6^(a-7) R6, degree-6 s-coefficients
   P_i/S_i (deg_a <= 7 / <= 6, closed forms pinned), dominance
   E13_i = 117649 P_i - 326592 S_i.  All S_i and E13_i have
   all-positive Taylor certificates at a=13.  Exponential bound
   7(6/7)^(a-7) <= 326592/117649 is an equality exactly at a=13
   (= 2k-1, the first kit where the base is not 2k-2).
7. Q7 closed form: degree 6 in v, coefficients deg <= 7 in a,
   lead 2470629(a-5) = 3*7^7*(a-5) - the K8417 Q-LEAD t=7
   instance.  T-FACTOR t=7 holds for a >= 7; the a=6 slice
   fails, which is outside the K8406 title domain
   (t <= a-1 requires a >= 7 for t=7) - no conflict, and this
   resolves the domain question left in the K8406 record.
8. Small-a polynomials: a=8 deg 7 (shift 3), a=9 deg 8,
   a=10 deg 9, a=11 deg 10, a=12 deg 11 (shifts at v=1)
   all-positive; a=8 exception values -17670240, -1048320.
   a=12 is the largest explicit closure so far in the t=0
   column and is load-bearing precisely because the 2k-2
   pattern would have put it in the general regime.

## Kit

caps-m4row-t7exact-20270101: 8 gates ALL PASS, 64,367 checks,
~3.1 s, deterministic (md5 d0ee454166da5cb3cf67e77b5d18d377,
timing excluded from the hash), stdlib-only exact Fraction
arithmetic, fail-closed.  Tamper 9/9 (band +1, Q7 lead +1,
P_0 lead +1, Taylor E13_0 +1, Taylor S_0 +1, engine t=7
selective +1, D7_8 v-coefficient +1, E13 identity +1, B7
coefficient 70 -> 71).  Bring-up note: the d_j >= 0 re-tie gate
initially ran from a=6 and correctly flagged K8414's known
d_5(6,1)/d_5(6,2) exception values - the gate range was
corrected to a >= 7 (the B7 >= 0 use only needs a >= 13), and
the tamper suite was re-run in full after the fix (the earlier
tamper pass against a failing base is not evidence).

## Publish

K8420-caps-m4row-t7exact.md + kit (4 files) + this log, pushed
to main after re-fetching latest (K8420 free, no path
collisions).  Fetch-back string-identity check on all 6 files.

## Open next

- T8-EXACT (k=8): M87 sign scan to decide the certificate base
  (14 = 2k-2 or 15 = 2k-1) - the single most informative next
  datum on the threshold law.  B8 = 28d_6+112d_5+280d_4+
  336d_3+210d_2+56d_1 already known from K8419.
- a=k+1 exception-row law: k in {5,6,7} all have v in {1,2}
  negative, v >= 3 positive; prove for general k or find the
  k where it breaks (k=8,9 census is cheap).
- Exception magnitude is not monotone in k (d_7(8,2) =
  -1048320 < d_6(7,2) = -924480 in absolute value) - no clean
  law yet, not pursued.
