# K8430 kit: Theorem J2-BIVAR + LEADFLIP + VDIR-DICHOTOMY + A5-NEG + NEGFUN

Kit for `research/knowledge/items/K8430-caps-m4row-j2bivar.md`.
Bivariate two-base closed form of the j=2 slice (k=a-1 row) of the t=0 column
d_k(0)|(a,v) of the CAPS cross-divisor problem, normalized D(a,v) = d/(a-1)!,
and its v-direction sign theory.

## Claims

- **Theorem J2-BIVAR**: for all a >= 5, v >= 0,
  D(a,v) = (v+1)^(a-6) P(a,v) + v^(a-3) Q(a,v)
  with P(a,v) = sum_i p_i(v) a^i (deg_a 4, deg_v 6) and
  Q(a,v) = sum_i q_i(v) a^i (deg_a 4, deg_v 3), all 10 v-polynomial
  coefficients explicit. Derived symbolically from the K8429 J2-ROW-CLOSED
  form by structural term classification (each expanded term of the K8429 form
  is poly(a,v) (v+1)^(a-j) or poly(a,v) v^(a-m), so the split is exact and
  unclassified-free); the derived P, Q match the per-v pinned coefficients.
  Resolves open problem (d) of the K8429 log (bivariate collapse).
- **Theorem J2-LEADFLIP**: the a^4-coefficient of P is
  p4(v) = (v^2/8)(v^3 - 3v^2 - 3v - 1) = (v^2/8) f(v).
  f(1)=-6, f(2)=-11, f(3)=-10 < 0; f(4)=3 > 0; f'(v) = 3(v-1)^2 - 6 > 0 for
  v >= 3, so f < 0 exactly on {1,2,3} and f > 0 for all v >= 4.
  f(v) = (v-1)^3 - 6(v-1) - 6; w^3 - 6w - 6 has a unique real root
  w* in (2,3) (g(2)=-10, g(3)=3, g' > 0 for w >= 2), so
  v* = 1 + w* = 1 + cbrt(4) + cbrt(2) in (3,4)
  (Cardano check: (cbrt(4)+cbrt(2))^3 = 4 + 2 + 3 cbrt(8) w = 6 + 6w).
- **Corollary J2-VDIR-DICHOTOMY** (v-direction dichotomy; the v-staircase
  terminates at v=3): for fixed v <= 3 the row is eventually negative
  (K8429: A_1 = 3, A_2 = 4, A_3 = 32), while for every fixed v >= 4 the row
  is eventually POSITIVE: D = (v+1)^(a-6) S_v with
  S_v(a) = P_v(a) + (v/(v+1))^(a-3) (v+1)^3 Q_v(a), the exponential part
  vanishes as a -> infinity and P_v(a) ~ p4(v) a^4 with p4(v) > 0.
- **Theorem J2-A5-NEG**: D_v(5) = -8v(7v^3+11v^2+v-3)/(v+1) < 0 for ALL
  v >= 1 (g5(v) = 7v^3+11v^2+v-3 has g5(1)=16 and g5' = 21v^2+22v+1 > 0
  for v >= 0). The a=5 row is universally negative.
- **Corollary J2-NEGFUN** (machine certificate): for every v in [4,60],
  D_v(a) < 0 iff a = 5. Proof per v: a=5 by J2-A5-NEG; a in [6,999]
  enumerated exactly (Fraction arithmetic); a >= 1000 by the inequality
  certificate P_v(a) >= (p4(v)/2) a^4 and
  (v/(v+1))^(a-3)(v+1)^3 C_v <= p4(v)/4 (both sides monotone in a,
  checked at a=1000), giving S_v(a) >= (p4(v)/4) a^4 > 0.
- **Ties**: v=0 vanishing (K8429 J2-V0-ZERO); v=3 threshold A_3 = 32
  (K8429 J2-V3-CLASS, reconfirmed on [5,40]); engine identity at a=5.

## Contents

- `scripts/verify_j2bivar.py` - self-contained verifier (stdlib only, exact
  int/Fraction arithmetic, deterministic, fail-closed).
- `output/j2bivar_verification.json` - gate results (written by the script).
- `MANIFEST.sha256` - checksums.

## Run

```sh
python3 scripts/verify_j2bivar.py            # normal run, exit 0 = ALL PASS
python3 scripts/verify_j2bivar.py --self-test  # tamper detection (8/8 expected)
```

## Result

7 gates ALL PASS, 58,744 checks, ~7.0 s, deterministic
(output JSON md5 3a72a858220c1d3fd1791c1958c573e8, byte-identical reruns).
Tamper detection 8/8 (p4 v^5 lead, p1 v-degree drop to 5 - the actual
dev-time fit failure, q1 v^3, LEADFLIP f definition, K8429 closed-form
e_{a-1} term, engine t5 term, A5 cubic 7->8, certificate threshold A0).

Gates: G1-BIVAR 581 (dense a in [5,25] x v in [0,20] + sparse
a in [26,40] x v in {21..25,30,40} + v=0 structural), G2-ENGINE 108
(dense a in [5,12] x v in [0,8] + sparse large spots up to a=40, v=24),
G3-PIN 480 (per-v 10-unknown collapses re-solved for v in [2,25]),
G4-LEADFLIP 43, G5-A5NEG 46, G6-NEGFUN 56,829 (57 v-certificates:
3 inequality checks + 994 exact enumerations each), G7-VDIR 1,655.

## Relation to other lanes

- K8429 (J2-ROW-CLOSED) is the per-(a,v) closed form; this kit compresses it
  into a two-base bivariate form and completes the v-direction sign theory.
- K8401 STAIR-T0 studies the j-direction staircase at fixed v; the
  v-direction dichotomy here is orthogonal: the v-staircase ends at v=3.
- The 0745z lane's fixed-j rows in the v >= 4 region concern d_{a-j}(0)
  positivity for their j; J2-NEGFUN's "negative iff a=5" claim is specific
  to the j=2 slice (k=a-1 row) and proved for v in [4,60] with certificate.
