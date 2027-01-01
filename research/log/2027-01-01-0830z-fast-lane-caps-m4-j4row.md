# 2027-01-01 0830z fast lane (continued 6): J4-ROW-CLOSED + LEADFLIP-J4/J5 (K8434)

## Context

After publishing K8432 (J3-ROW-CLOSED, commit 12ca321), the open problems
were (b) j=4 (k=a-3 row) and (c) LEADFLIP generality.  K8433 was taken by
the 0930z lane (T12-EXACT, commit c99eee0e), so this work is numbered
K8434.

## What was done

1. **STIR-TOP5**: Delta^{a-3}P(0) needs [t^{a-3}], [t^{a-2}], [t^{a-1}],
   [t^a], [t^{a+1}].  The new Stirling value is
   S(n,n-4) = C(n,5)+25C(n,6)+105C(n,7)+105C(n,8), derived by hand type
   counting (5-set; 4-set+pair=15C(n,6); 2 triples=10C(n,6);
   triple+2 pairs=105C(n,7); 4 pairs=105C(n,8)).  **Dev-time error**: the
   first Stirling-triangle checker initialized S(n,0)=1 instead of 0, so
   every row was shifted and the check failed at n=5 (the formula itself
   was fine - engine 78/78 PASS had already validated it).  Fixed triangle:
   PASS n in [5,13].

2. **Top-5 coefficient pipeline (sympy)**: extended the j=3 pipeline with
   e_4 = (p1^4 - 6 p1^2 p2 + 3 p2^2 + 8 p1 p3 - 6 p4)/24 (Newton).
   Derived D_j4 symbolically; engine check 78/78 PASS (a in [5,17],
   v in [0,5]).

3. **J4-ROW-CLOSED**: two-base classification with bases (v+1)^(a-8) and
   v^(a-5): 0 unclassified terms, P4 deg_a 8 / deg_v 8 (62 terms),
   Q4 deg_a 8 / deg_v 5 (50 terms).  Two-base identity vs engine:
   176/176 PASS.  Coefficient tables dumped as exact Fractions
   (j4coef_out.py); independent numeric extraction of the a^8 lead
   (Lagrange over 10 points, v=2,3) confirmed p4_8 = v^4 f(v)/384.

4. **LEADFLIP-J4**: p4_8(v) = (v^4/384)(v^3-3v^2-3v-1),
   q4_8(v) = -(v-1)^4/384.  **Dev-time analysis error (recorded)**: a
   hand "lead product only" derivation (Stirling lead x NumL lead,
   binomial-summed over s) yields v^4 g(v)/384 with
   g(v) = 4v^4+v^3-3v^2-3v-1, which CONTRADICTS the measured
   p4_8 = v^4 f(v)/384.  The flaw: the a^{2j} coefficient also receives
   m >= 1 corrections (NumL a^{2s-m} x Stirling a^{2(j-s)+m}), and only
   the full sum collapses to the f(v) form.  This is exactly why a
   general-j hand proof is nontrivial (open problem (a) of the item).

5. **J4-SIGN (certificates)**: v=1: D(5,1) = 0 exactly (new in-row zero),
   positive on [6,17), negative iff a >= 17; v=2: iff a >= 27
   (= K8401 A_4(v=2)); v=3: iff a >= 67 (= A_4(v=3)); v in [4,25]:
   positive for ALL a >= 5.  Certificates: 24,925 checks, ~6 s.

6. **LEADFLIP-J5**: derived S(n,n-5) = C(n,6)+56C(n,7)+490C(n,8)
   +1260C(n,9)+945C(n,10) by type counting - **dev-time error**: the
   first enumeration missed the (6)-block and (5,2) types and used a
   wrong factor for (3,3,2) (280, not 560), giving 40047 vs S(10,5)=42525;
   after fixing all three, PASS n in [6,15].  Top-6 pipeline (e_5 via
   Newton) derived D_j5; two-base form (v+1)^(a-9) P5 + v^(a-6) Q5 with
   P5 deg_a 10 / deg_v 9, Q5 deg_a 10 / deg_v 6; leads
   p5_10(v) = (v^5/3840) f(v), q5_10(v) = -(v-1)^5/3840.
   c_5 = 3840 = 2^5 * 5!: the c_j = 2^j*j! pattern now has 4 data points
   (8, 48, 384, 3840) -> Conjecture LEADFLIP-GEN formulated.
   j=5 sign map observed (enumeration only): v=1 zeros at a=6,7,
   threshold 22; v=2: 35 (= A_5(v=2)); v=3: 85 (= A_5(v=3)).

7. **Kit K8434** (research/experiments/caps-m4row-j4row-20270101/):
   7 gates ALL PASS, 25,567 checks, ~6.1 s, tamper 8/8.
   **Dev-time errors in the kit**: (i) embedding P4C/Q4C with leading
   zeros stripped shifted the v-degree indices (G1 failed 228/228);
   fixed by copying the full rows from j4coef_out.py.  (ii) STIR-TOP5
   reduction test used a degree-7 polynomial at a=5 (degree must be
   <= a+1); fixed by slicing coefs[:a+2].  Kit output md5
   dcc60ec2e7d5f5e25f1898afd90a50a3, stdout md5
   a013ab6f13ca736d8f36024cc9085242.

## Result

Published as K8434 (kit + item + log) directly to main.
