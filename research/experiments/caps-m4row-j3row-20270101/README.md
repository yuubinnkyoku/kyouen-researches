# K8432 kit: Lemma STIR-TOP4 + Theorem J3-ROW-CLOSED (J3-BIVAR) + LEADFLIP-J3 + J3-SIGN

Kit for `research/knowledge/items/K8432-caps-m4row-j3row.md`.
Bivariate two-base closed form of the j=3 slice (k=a-2 row) of the t=0 column
d_k(0)|(a,v) of the CAPS cross-divisor problem, normalized
D_j3(a,v) = d_{a-2}(0)|(a,v)/(a-2)!, and its complete sign theory.

## Claims

- **Lemma STIR-TOP4** (4-coefficient Stirling reduction, extends K8427
  STIR-TOP2 / K8429 STIR-TOP3): for deg P <= a+1,
  Delta^{a-2} P(0) = (a-2)! * ([t^{a-2}]P + C(a-1,2)[t^{a-1}]P
  + (C(a,3)+3C(a,4))[t^a]P + (C(a+1,4)+10C(a+1,5)+15C(a+1,6))[t^{a+1}]P),
  via S(n,n-3) = C(n,4) + 10C(n,5) + 15C(n,6).
- **Theorem J3-ROW-CLOSED (J3-BIVAR)**: for all a >= 5, v >= 0,
  D_j3(a,v) = (v+1)^(a-7) P3(a,v) + v^(a-4) Q3(a,v)
  with P3 = sum_{i=0..6} p3_i(v) a^i (deg_a 6, deg_v 7) and
  Q3 = sum_{i=0..6} q3_i(v) a^i (deg_a 6, deg_v 4), all 14 v-polynomial
  coefficients explicit in the verifier.  Derived symbolically (STIR-TOP4 +
  top-4 coefficient pipeline over the six NumL terms), cross-checked by
  per-v 14-unknown pins (168 coefficients) and engine grids (256+ points).
  Resolves open problem (c) of the K8430 item (j=3 bivariate method).
- **Theorem LEADFLIP-J3**: the a^6-coefficient of P3 is
  p3_6(v) = (v^3/48)(v^3-3v^2-3v-1) = (v/6) * p4(v),
  where p4 is the K8430 j=2 lead coefficient: THE SAME CUBIC
  f(v) = v^3-3v^2-3v-1 governs both rows, with root
  v* = 1+cbrt(4)+cbrt(2) in (3,4).  Also q3_6(v) = -(v-1)^3/48
  (j=2 had q4(v) = -(v-1)^2/8; pattern: q_lead = -(v-1)^{j-1}/c_j).
- **Corollary VDIR-J3**: same v-direction dichotomy as j=2 - v <= 3 rows
  eventually negative, v >= 4 rows eventually positive; the v-staircase
  again terminates at v=3, at the same algebraic boundary v*.
- **Theorem J3-SIGN** (machine certificates): for v=1: D<0 iff a >= 11;
  v=2: iff a >= 19; v=3: iff a >= 50 (all with a in [5,999] enumerated
  exactly and a >= 1000 by monotone inequality certificates);
  for every v in [4,25]: D > 0 for ALL a >= 5 (empty negative set,
  same certificate structure).  v=0: identically zero.
  Ties: A_3(v=2)=19 and A_3(v=3)=50 reproduce K8401 STAIR-T0's
  A_j table exactly (independent re-derivation, now universal over
  a >= 5 with the small-a side [5,A_v) proved positive); v=1 (A=11)
  is outside K8401's EXP-POLY domain (v >= 2) and is new.

## Contents

- `scripts/verify_j3row.py` - self-contained verifier (stdlib only, exact
  int/Fraction arithmetic, deterministic, fail-closed).
- `output/j3row_verification.json` - gate results (written by the script).
- `MANIFEST.sha256` - checksums.

## Run

```sh
python3 scripts/verify_j3row.py            # normal run, exit 0 = ALL PASS
python3 scripts/verify_j3row.py --self-test  # tamper detection (7/7 expected)
```

## Result

6 gates ALL PASS, 25,532 checks, ~4.6 s, deterministic
(output JSON md5 7117064e688c52644ed34144a0ab29d5, byte-identical reruns).
Tamper detection 7/7 (p3_6 lead, p3_1 v^7 lead, q3_6 sign, STIR 15->16,
v=1 threshold 11->10, engine t5, certificate threshold A0).

Gates: G1-IDENT 256 (dense a in [5,23] x v in [0,12] + sparse
a in {24,30,40} x v in {13,20,30} + v=0), G2-PIN 168,
G3-STIR4 40 (direct forward-difference Stirling pins + reduction test),
G4-LEADFLIP 48, G5-SIGN 25,006 (3 threshold certificates with full
enumeration + 22 all-positive certificates), G6-V0 22.

## Relation to other lanes

- K8429/K8430 own the j=2 slice (k=a-1); this kit is the j=3 slice (k=a-2).
- K8401 STAIR-T0's A_j staircase at fixed v: our thresholds 19 (v=2) and
  50 (v=3) are their A_3 values; the bivariate form here gives their
  per-j existence claims an explicit two-base realization at j=3.
- The lead-coefficient pattern (same cubic f(v), q_lead = -(v-1)^{j-1}/c_j)
  across j=2,3 motivates a universal-j conjecture (K8432 open problem (c)).
