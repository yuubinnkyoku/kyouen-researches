# 2027-01-01 0820z fast lane (continued 4, fourth result): G8-POS
# certificate viability CONFIRMED + all 7 small-a shifts pinned
# (log only; T8-EXACT assembly data for the next session)

## Context

After K8422 (THRESH-FLIP, base a0(8)=16) and the T8 census
addendum, the only unvalidated ingredient of T8-EXACT was the
G8-POS certificate (E16_i all-positivity at a=16) and the small-a
explicit closures.  Both are now confirmed; T8-EXACT is fully
assembled at the derivation level and needs only kit
mechanization (Q8 closed-form table + census gates + tamper
suite) to publish.

## G8-POS viability (exact sympy derivation, integer-verified)

Construction (identical shape to G6-POS/G7-POS):
- PAIR-87: 7(8v-m) - 8(7v-m) = m >= 0 gives
  W8 >= (8/7)^(a-8) W7/(7v-a+8), hence
  NumL(8) - 8NumL(7) >= W7 G8_a(v)/(7^(a-8)(7v-a+8)),
  G8_a(v) := 8^(a-8) Q8(v) - 8*7^(a-8)(7v-a+8) Q7(v).
- s := 7v-a+7, u := a-7+s = 7v:
  7^7 G8 = 8^(a-8) R8(a,s) - 8*7^(a-8) R7(a,s),
  R8 = 7^7 Q8(a,u/7), R7 = 7^7 (s+1) Q7(a,u/7), both degree 7
  in s; P_i/S_i integer polys in a with deg_a <= 8 / <= 7
  (pattern continues).  Identity 7^7 G8 = 8^(a-8) R8 -
  8*7^(a-8) R7 verified exactly at (16,3), (20,5), (17,9),
  (16,12), (25,30).
- Constant: 8(7/8)^(a-8) <= 8(7/8)^8, equality exactly at
  a=16 = a0(8) (the K8422 value); E16_i = 8^8 P_i - 8*7^8 S_i
  (16777216 P_i - 46118408 S_i).

RESULT: all 8 S_i and all 8 E16_i have ALL-POSITIVE Taylor
certificates at a=16 (constants below; full lists in the
session record).  So Lemma G8-POS (universal a >= 16) is
provable with the same one-line finish as G6/G7-POS:
S_i > 0 and 8(7/8)^(a-8) <= 8(7/8)^8 give
c_i >= 8^(a-8) E16_i/8^8 > 0 for all real a >= 16, s >= 0.

Taylor constants (leading = value at a=16):
- S_i: 192719142166320, 292969331325972, 122486018162424,
  24965145212217, 2925521211480, 204869497938, 8854734336,
  190238433 (all 8 with every higher coefficient positive).
- E16_i: 99672921378435229476480, 52797198946466661001056,
  12030153656773103433792, 1531908384379031572536,
  117696255682207083840, 5559801549552357744,
  140615506862788608, 515180561076984 (all 8 with every
  higher coefficient positive).

## Small-a explicit closures (all 7 pinned)

d_8(0)|(a,v) as a per-a polynomial in v (deg a-1), all-positive
shifted forms:
- a=9: deg 8, p(w+3) all-positive (exception row: negatives
  exactly at v in {1,2}: -518999040, -446100480; positive from
  v=3, d_8(9,3) = 197954426880).
- a=10, 11, 12, 13, 14, 15: degs 9-14, p(w+1) all-positive
  (positivity for v >= 1; zero set {0} = band).
a=15 is the slice where the dead 2k-2 pattern would have placed
the certificate base; it needs the explicit closure, as
predicted by K8422.

## T8-EXACT assembly checklist (next session)

All ingredients validated; remaining work is mechanization:
1. Q8 closed form: 8 coefficients, deg_a <= 8 (lead
   3*8^8*(a-5) = 50331648(a-5), the K8417 t=8 instance;
   verified symbolically here).
2. Kit gates (mirror the t7 kit): T-FACTOR t=8 per-a complete
   (a >= 8; check the a=8 domain edge against the K8406 title
   domain t <= a-1), band (DK-ZEROS k=8), mid (TT-POSITIVITY
   t=8, K8407 covers t in [1,8] a >= 10), out (PAIR-87 +
   G8-POS + B8 = 28d_6+112d_5+280d_4+336d_3+210d_2+56d_1,
   K8419 formula, d_j >= 0 for a >= 7 by T_j-EXACT j <= 6),
   census, small-a, DKX cross-tie.
3. Conjecture being proven (census-confirmed): all a >= 10:
   d_8 = 0 iff 0 <= v <= (a-9)//8, strictly positive outside;
   a=9 exception row as above.

No kit was built for this note (derivation-level validation;
the T8 kit re-verifies everything).  Verdicts not consumed;
WIN/LOSS adjudication remains the chain owner's exclusive
right.
