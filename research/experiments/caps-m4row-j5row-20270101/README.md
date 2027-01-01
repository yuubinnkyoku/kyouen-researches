# K8435 kit: Lemma STIR-TOP6 + Theorem J5-ROW-CLOSED (J5-BIVAR) + LEADFLIP-J5 + J5-SIGN + Corollary A5-ZERO

Kit for `research/knowledge/items/K8435-caps-m4row-j5row.md`.
Bivariate two-base closed form of the j=5 slice (k=a-4 row) of the t=0
column d_k(0)|(a,v) of the CAPS cross-divisor problem, normalized
D_j5(a,v) = d_{a-4}(0)|(a,v)/(a-4)!, its complete sign theory, and the
structural zero of the k=1 row at a=5.

## Claims

- **Lemma STIR-TOP6** (6-coefficient Stirling reduction, extends
  K8427 STIR-TOP2 / K8429 STIR-TOP3 / K8432 STIR-TOP4 / K8434 STIR-TOP5):
  for deg P <= a+1, Delta^{a-4} P(0) = (a-4)! * ([t^{a-4}]P + C(a-3,2)[t^{a-3}]P
  + (C(a-2,3)+3C(a-2,4))[t^{a-2}]P
  + (C(a-1,4)+10C(a-1,5)+15C(a-1,6))[t^{a-1}]P
  + (C(a,5)+25C(a,6)+105C(a,7)+105C(a,8))[t^a]P
  + (C(a+1,6)+56C(a+1,7)+490C(a+1,8)+1260C(a+1,9)+945C(a+1,10))[t^{a+1}]P),
  via S(n,n-5) = C(n,6)+56C(n,7)+490C(n,8)+1260C(n,9)+945C(n,10)
  (type count: 6-block=C(n,6); 5+pair=21C(n,7); 4+3=35C(n,7);
  4+2pairs=210C(n,8); 2triples+pair=280C(n,8); triple+3pairs=1260C(n,9);
  5pairs=945C(n,10); hand proof + triangle pin n in [6,15]).
- **Theorem J5-ROW-CLOSED (J5-BIVAR)**: for all a >= 5, v >= 0
  (v=0 read at a >= 6), D_j5(a,v) = (v+1)^(a-9) P5(a,v) + v^(a-6) Q5(a,v)
  with P5 = sum_{i=0..10} p5_i(v) a^i (deg_a 10, deg_v 9) and
  Q5 = sum_{i=0..10} q5_i(v) a^i (deg_a 10, deg_v 6), all 22 v-polynomial
  coefficient tables explicit in the verifier.  Derived symbolically
  (STIR-TOP6 + top-6 coefficient pipeline with e_5 via Newton's identity),
  cross-checked by per-v 22-unknown pins (264 coefficients, v in [1,12])
  and engine grids (252 points).  Resolves open problem (b) of the K8434
  item.
- **Theorem LEADFLIP-J5**: the a^10-coefficient of P5 is
  p5_10(v) = (v^5/3840)(v^3-3v^2-3v-1) and q5_10(v) = -(v-1)^5/3840.
  c_j = 2^j*j! now pinned at j=2,3,4,5 (8, 48, 384, 3840), the 4 data
  points of Conjecture LEADFLIP-GEN (K8434), now with full certificates.
- **Corollary VDIR-J5**: same v-direction dichotomy (v <= 3 eventual
  negative, v >= 4 eventual positive, boundary v* = 1+cbrt(4)+cbrt(2)).
- **Theorem J5-SIGN** (machine certificates, A0=2000):
  v=1: D=0 at a in {5,6,7}, D>0 on [8,22), D<0 iff a >= 22;
  v=2: D=0 at a=5, D<0 iff a >= 35 (K8401 A_5(v=2)=35 tie);
  v=3: D=0 at a=5, D<0 iff a >= 85 (K8401 A_5(v=3)=85 tie);
  v in [4,25]: D=0 at a=5, D>0 for ALL a >= 6 (empty negative set).
  All with a in [5,1999] enumerated exactly and a >= 2000 closed by
  monotone inequality certificates.  v=0: identically zero.
- **Corollary A5-ZERO**: the k=1 row at a=5 is identically zero for ALL v:
  d_1(0)|(5,v) = NumL(5,1,v) = 0.  Hand proof: at a=5, t=1 the t2 and t6
  terms vanish (t-1 factor), and the remaining terms factor as
  v(v-1)(v-2)(v-3) * [4(v-3) - 2v + 4 - 2(v-4)] with the bracket
  identically 0.  This is the structural reason the j=5 slice has an
  all-v zero at a=5, and the first fully-proved in-row zero of the
  t=0 column family (ties to K8425 AK1-UNIV's a=k+1 exception-row
  structure; the j=4 slice's v=1 zero at a=5 (K8434) is the k=2
  instance of the same small-a mechanism).

## Contents

- `scripts/verify_j5row.py` - self-contained verifier (stdlib only, exact
  int/Fraction arithmetic, deterministic, fail-closed).
- `output/j5row_verification.json` - gate results (written by the script).
- `MANIFEST.sha256` - checksums.

## Run

```sh
python3 scripts/verify_j5row.py            # normal run, exit 0 = ALL PASS
python3 scripts/verify_j5row.py --self-test  # tamper detection (8/8 expected)
```

## Result

7 gates ALL PASS, 50,653 checks, ~17 s, deterministic.
Tamper detection 8/8 (p5_10 lead, p5_1 v^9 lead, q5_10 v^5 sign,
S(n,n-5) 1260->1261, v=2 threshold 35->34, engine t5, certificate
threshold A0, A5-ZERO bracket 4->5).

Gates: G1-IDENT 252, G2-PIN 264, G3-STIR6 26 (S(n,n-5) triangle pins
n in [6,15] + STIR-TOP6 reduction on test polynomials), G4-LEADFLIP 64,
G5-SIGN 49,925 (3 threshold certificates with full enumeration to 2000 +
22 all-positive certificates + structural-zero pins), G6-V0 42,
G7-A5ZERO 80.

## Relation to other lanes

- K8429/K8430 own the j=2 slice (k=a-1), K8432 the j=3 slice (k=a-2),
  K8434 the j=4 slice (k=a-3); this kit completes the j=5 slice (k=a-4).
- K8401 STAIR-T0's A_j staircase at fixed v: thresholds 35 (v=2) and
  85 (v=3) are their A_5 values (independent re-derivation, universalized
  with the small-a side proved positive and the a=5 structural zero
  characterized); v=1 (A=22, zeros at a in {5,6,7}) is outside their
  EXP-POLY domain and is new.
- The certificate threshold had to be raised from A0=1000 (j=3, j=4) to
  A0=2000 because the j=5 lower coefficients are larger ((i') fails at
  v=4 with A0=1000); the enumeration range grows accordingly.
