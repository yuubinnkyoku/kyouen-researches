# 2027-01-01 0830z fast lane (continued 7): J5-ROW-CLOSED + J5-SIGN + A5-ZERO (K8435)

## Context

After publishing K8434 (J4-ROW-CLOSED, commit e82aa474), the open problem
(b) was the full j=5 determination (k=a-4 row): all 22 bivariate
coefficients plus sign certificates.  The j=5 lead coefficients
(p5_10 = v^5 f(v)/3840, q5_10 = -(v-1)^5/3840) were already derived in
the K8434 session; this session completes the slice.

## What was done

1. **STIR-TOP6**: Delta^{a-4}P(0) needs [t^{a-4}], [t^{a-3}], [t^{a-2}],
   [t^{a-1}], [t^a], [t^{a+1}].  The new Stirling value is
   S(n,n-5) = C(n,6)+56C(n,7)+490C(n,8)+1260C(n,9)+945C(n,10).
   **Dev-time error**: the first type enumeration missed the (6)-block
   and (5,2) types and doubled the (3,3,2) coefficient, giving 40047
   vs S(10,5)=42525; after fixing all three, PASS n in [6,15].
   (This error was already recorded in the K8434 log; the formula was
   finalized there and reused here with triangle + reduction-test pins.)

2. **Top-6 coefficient pipeline (sympy)**: e_5 via Newton's identity
   5 e_5 = p1 e4 - p2 e3 + p3 e2 - p4 e1 + p5.  Derived D_j5
   symbolically; two-base classification with bases (v+1)^(a-9) and
   v^(a-6): 0 unclassified, P5 deg_a 10 / deg_v 9, Q5 deg_a 10 /
   deg_v 6.  Coefficient tables dumped as exact Fractions
   (j5coef_out.py).

3. **J5-ROW-CLOSED verification**: per-v 22-unknown pins solved exactly
   for v in [1,12] (264 coefficients match the symbolic tables);
   engine grid 246/246 (v=0 read at a>=6 because of the v^(a-6) base).

4. **A5-ZERO (new structural discovery)**: while mapping small-a signs,
   found d_1(0)|(5,v) = 0 for ALL v.  Hand proof: at a=5, t=1 the t2/t6
   terms vanish (t-1 factor) and the rest factors as
   v(v-1)(v-2)(v-3) * [4(v-3) - 2v + 4 - 2(v-4)] with the bracket
   identically zero.  This explains the all-v zero at a=5 of the j=5
   slice and ties to the j=4 slice's v=1 zero at a=5 (K8434) as the
   k=2 instance of the same mechanism.

5. **J5-SIGN (certificates)**: v=1: zeros at a in {5,6,7}, positive on
   [8,22), negative iff a >= 22; v=2: zero at a=5, negative iff
   a >= 35 (= K8401 A_5(v=2)); v=3: zero at a=5, negative iff a >= 85
   (= A_5(v=3)); v in [4,25]: zero at a=5, positive for all a >= 6.
   **Dev-time issue**: at A0=1000 the (i') bound fails at v=4 by a
   factor 1.02 (j=5 lower coefficients are larger); raised the
   certificate threshold to A0=2000, which passes for all v in [4,25]
   and v in {1,2,3}.  Enumeration then covers a in [5,1999].

6. **Kit K8435** (research/experiments/caps-m4row-j5row-20270101/):
   7 gates ALL PASS, 50,653 checks, ~17 s, tamper 8/8.
   **Dev-time error**: the q10-sign tamper first set the v^0
   coefficient of q5_10 to +1/3840, which is its true value (the
   constant term of -(v-1)^5/3840 is +1/3840), so the tamper was a
   no-op and NOT caught; fixed by flipping the v^5 lead instead.
   Kit output md5 d847ec04d622490dab6fc9bc89106a63, stdout md5
   2b8f8a816a130263f494fd6aa66bda6b.

## Result

Published as K8435 (kit + item + log) directly to main.  The j=2..5
slices are now all fully determined (closed form + complete sign map),
and Conjecture LEADFLIP-GEN (c_j = 2^j*j!, same cubic f(v)) has 4
fully-certified data points.
