# K8434 kit: Lemma STIR-TOP5 + Theorem J4-ROW-CLOSED (J4-BIVAR) + LEADFLIP-J4 + J4-SIGN + LEADFLIP-J5

Kit for `research/knowledge/items/K8434-caps-m4row-j4row.md`.
Bivariate two-base closed form of the j=4 slice (k=a-3 row) of the t=0 column
d_k(0)|(a,v) of the CAPS cross-divisor problem, normalized
D_j4(a,v) = d_{a-3}(0)|(a,v)/(a-3)!, its complete sign theory, and the
j=5 lead-coefficient confirmation that pins the LEADFLIP general pattern
c_j = 2^j * j! at a 4th data point.

## Claims

- **Lemma STIR-TOP5** (5-coefficient Stirling reduction, extends K8427
  STIR-TOP2 / K8429 STIR-TOP3 / K8432 STIR-TOP4): for deg P <= a+1,
  Delta^{a-3} P(0) = (a-3)! * ([t^{a-3}]P + C(a-2,2)[t^{a-2}]P
  + (C(a-1,3)+3C(a-1,4))[t^{a-1}]P
  + (C(a,4)+10C(a,5)+15C(a,6))[t^a]P
  + (C(a+1,5)+25C(a+1,6)+105C(a+1,7)+105C(a+1,8))[t^{a+1}]P),
  via S(n,n-4) = C(n,5) + 25C(n,6) + 105C(n,7) + 105C(n,8)
  (type count: 5-set=C(n,5), 4+1 pair=15C(n,6), 2 triples=10C(n,6),
  triple+2 pairs=105C(n,7), 4-set+pair=210C(n,8)... totals 25 on C(n,6),
  105 on C(n,7), 105 on C(n,8); hand proof + triangle pin n in [5,19]).
- **Theorem J4-ROW-CLOSED (J4-BIVAR)**: for all a >= 5, v >= 0,
  D_j4(a,v) = (v+1)^(a-8) P4(a,v) + v^(a-5) Q4(a,v)
  with P4 = sum_{i=0..8} p4_i(v) a^i (deg_a 8, deg_v 8) and
  Q4 = sum_{i=0..8} q4_i(v) a^i (deg_a 8, deg_v 5), all 18 v-polynomial
  coefficient tables explicit in the verifier.  Derived symbolically
  (STIR-TOP5 + top-5 coefficient pipeline: e_0..e_4 symmetric-function
  a-polynomial formulas x convolution x degree alignment), cross-checked
  by per-v 18-unknown pins (216 coefficients, v in [1,12]) and engine
  grids (255+ points).  Resolves open problem (b) of the K8432 item.
- **Theorem LEADFLIP-J4**: the a^8-coefficient of P4 is
  p4_8(v) = (v^4/384)(v^3-3v^2-3v-1) and q4_8(v) = -(v-1)^4/384.
  The SAME CUBIC f(v) = v^3-3v^2-3v-1 governs j=2,3,4; the denominators
  8, 48, 384 are exactly c_j = 2^j * j! for j=2,3,4.
- **Corollary VDIR-J4**: same v-direction dichotomy - v <= 3 rows
  eventually negative, v >= 4 rows eventually positive, at the same
  algebraic boundary v* = 1+cbrt(4)+cbrt(2) in (3,4).
- **Theorem J4-SIGN** (machine certificates): v=1: D=0 at a=5 (exact zero),
  D>0 on [6,17), D<0 iff a >= 17; v=2: D<0 iff a >= 27; v=3: iff a >= 67;
  for every v in [4,25]: D > 0 for ALL a >= 5 (empty negative set).
  All with a in [5,999] enumerated exactly and a >= 1000 closed by
  monotone inequality certificates.  v=0: identically zero.
  Ties: 27 (v=2) and 67 (v=3) reproduce K8401 STAIR-T0's A_4 values
  exactly (independent re-derivation, universalized to a >= 5 with the
  small-a side proved positive); v=1 (A=17, plus the exact zero at a=5)
  is outside K8401's EXP-POLY domain and is new.
- **LEADFLIP-J5 (G6)**: for the j=5 slice (k=a-4),
  S(n,n-5) = C(n,6) + 56C(n,7) + 490C(n,8) + 1260C(n,9) + 945C(n,10)
  (type count incl. (6)-block and (5,2) types; triangle pin n in [6,15]),
  and the per-v 22-unknown pin (v in [1,8], held-out points a in {27,28,29})
  gives p5_10(v) = (v^5/3840)(v^3-3v^2-3v-1) and q5_10(v) = -(v-1)^5/3840:
  c_5 = 3840 = 2^5 * 5!.  This is the 4th data point of the
  **Conjecture LEADFLIP-GEN**: for all j >= 2 the a^{2j}-coefficient of P_j
  is (v^j/(2^j*j!)) * f(v) and of Q_j is -(v-1)^j/(2^j*j!), so the
  v-direction dichotomy (v* boundary, v<=3 vs v>=4) is j-universal.
  Observed j=5 sign map (enumeration only, certificates not in this kit):
  v=1: first zero at a=6,7, positive [8,22), negative iff a >= 22;
  v=2: iff a >= 35 (= K8401 A_5(v=2)); v=3: iff a >= 85 (= A_5(v=3));
  v in [4,7]: no negative in a in [6,150].

## Contents

- `scripts/verify_j4row.py` - self-contained verifier (stdlib only, exact
  int/Fraction arithmetic, deterministic, fail-closed).
- `output/j4row_verification.json` - gate results (written by the script).
- `MANIFEST.sha256` - checksums.

## Run

```sh
python3 scripts/verify_j4row.py            # normal run, exit 0 = ALL PASS
python3 scripts/verify_j4row.py --self-test  # tamper detection (8/8 expected)
```

## Result

7 gates ALL PASS, 25,567 checks, ~6 s, deterministic.
Tamper detection 8/8 (p4_8 lead, p4_1 v^8 lead, q4_8 sign,
S(n,n-4) 105->106, v=2 threshold 27->26, engine t5, certificate
threshold A0, j=5 c_5 3840->3841).

Gates: G1-IDENT 255, G2-PIN 216, G3-STIR5 35 (S(n,n-4) triangle pins
n in [5,19] + STIR-TOP5 reduction on test polynomials), G4-LEADFLIP 63,
G5-SIGN 24,925 (3 threshold certificates with full enumeration + 22
all-positive certificates), G6-J5LEAD 51 (S(n,n-5) triangle pins +
8 per-v 22-unknown lead pins with held-out checks), G7-V0 22.

## Relation to other lanes

- K8429/K8430 own the j=2 slice (k=a-1), K8432 the j=3 slice (k=a-2);
  this kit is the j=4 slice (k=a-3) and adds the j=5 lead confirmation.
- K8401 STAIR-T0's A_j staircase at fixed v: our thresholds 27 (v=2) and
  67 (v=3) are their A_4 values; 35/85 (j=5, observed) are their A_5.
- The c_j = 2^j*j! pattern is now pinned at j=2,3,4,5; a hand proof for
  general j (all m-correction terms of the Stirling x NumL lead convolution
  collapsing into f(v)) is the main open problem of the K8434 item.
