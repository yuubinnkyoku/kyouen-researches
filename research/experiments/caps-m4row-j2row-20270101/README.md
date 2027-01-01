# K8429 kit: Theorem J2-ROW-CLOSED (k=a-1 row of the t=0 column, a=k+1 exception row)

Kit for `research/knowledge/items/K8429-caps-m4row-j2row.md`.
Verifies the complete determination of the j=2 slice (k=a-1) of the
t=0 column d_k(0)|(a,v) of the CAPS cross-divisor problem.

## Claims

- **Lemma STIR-TOP3** (3-coefficient Stirling reduction, extends K8427 STIR-TOP2):
  Delta^{a-1} P(0) = (a-1)! * ([t^{a-1}]P + C(a,2)[t^a]P + S(a+1,a-1)[t^{a+1}]P)
  for deg P <= a+1, with S(a+1,a-1) = C(a+1,3) + 3C(a+1,4).
- **Theorem J2-ROW-CLOSED**: for all a >= 5, all v >= 0,
  d_{a-1}(0)|(a,v) = (a-1)! * (e_{a-1}(v) + C(a,2) e_a(v) + S(a+1,a-1) c_a(v)),
  with e_{a-1} an explicit 11-term form (new), e_a / c_a identical to K8427 DA-ROW-CLOSED.
- **Corollary J2-V1-NEG (AK1-V1-UNIV)**: d_{a-1}(0)|(a,1) < 0 for all a >= 5 via the
  collapse D1(a) = 2^{a-6} F(a) + G(a), F = -(3a^4-26a^3+73a^2-50a+216)/4,
  G = -(a-1)(a-2); quartic positivity chain q(5)=416, q'(5)=230, q''(5)=266, q'''>0.
  With K8425 pins (a=3: -16, a=4: -144): the a=k+1 row is v=1-negative for ALL a >= 3
  (k >= 2). Answers the v=1 part of K8425 AK1-UNIV open problem (a).
- **Corollary J2-V2-NEG**: d_{a-1}(0)|(a,2) < 0 for all a >= 5 via
  D2(a) = 3^{a-6} P(a) + 2^{a-1} Q(a) with certificates P<0 (a>=15:
  33*15-464=31>0, disc -18509552<0), Q<0 (a>=3), window [5,15) enumerated.
  With the K8425 pin a=4 (-1152): v=2-negative for all a >= 4; a=3 (+8) is the
  unique exception. Sharpens K8401 STAIR-T0 (v=2, j=2) from a>=6 to a>=4 and
  gives an independent second proof.
- **Theorem J2-V3-CLASS**: d_{a-1}(0)|(a,3) < 0 iff a in {5} u [32,inf), positive on
  [6,31], via D3(a) = 4^{a-6} P3(a) + 3^{a-3} Q3(a) with certificates
  (45*35-1526=49>0, disc<0; Q3<0 for a>=2) and complete window enumeration.
  Independently re-derives K8401 STAIR-T0 A_2(v=3)=32 (their j=2 is this row);
  the a=5 pin (-41472) is outside their domain a>=max(6,j).
- **Corollary J2-V0-ZERO**: d_{a-1}(0)|(a,0) = 0 for all a >= 5 (j=2 instance of
  the K8425 v=0 structural vanishing for k <= a; consistency tie, not a new claim).
- **Structural ties**: [v^{a-1}] d_{a-1} = 3(a-5)C(a,2)(a-1)! (K8422 NUML-LEAD at
  k=a-1); exponential-polynomial recurrences (K8401 TIE-UNIV structure, order
  10 for v>=2, order 8 at v=1); NumL(a,t,0) = -(t)_{a+1} falling factorial.

## Contents

- `scripts/verify_j2row.py` - self-contained verifier (stdlib only, exact
  int/Fraction arithmetic, deterministic, fail-closed).
- `output/j2row_verification.json` - gate results (written by the script).
- `MANIFEST.sha256` - checksums.

## Run

```sh
python3 scripts/verify_j2row.py            # normal run, exit 0 = ALL PASS
python3 scripts/verify_j2row.py --self-test  # tamper detection (8/8 expected)
```

## Result

9 gates ALL PASS, 9,378 checks, ~3.6 s, deterministic
(output JSON md5 6f7485719617a695d2cb9f69c010d352, byte-identical reruns).
Tamper detection 8/8 (engine t-dependent shift, the actual t5-pin derivation
error v^(a-1)->v^(a-2) that occurred during development, v=3 threshold 32->31,
quartic constant, v=2 certificate base 15->14, v-lead coefficient, v=0
structural shift, recurrence coefficient).

Gates: G1-IDENT 2345 (dense grid a in [5,25] x v in [0,20] + sparse
a in {30,40,60,100} + TIE-UNIV consecutive runs v in [0,150] u {200,500,1000}
x a in [5,14] (10 = 4j+2 points, j=2) + per-term [t^{a-1}] pins a in [6,14]
x v in {0,..,3} + e_a/c tie to K8427) / G2-STIR3 56 / G3-V1 418 / G4-V2 2963 /
G5-V3 3001 / G6-V0 176 / G7-VLEAD 14 / G8-REC 227 / G9-AK1 178.

check.py/build.py not run (PC unreachable). Verdicts NOT consumed.
