# K8436 kit: Theorem K1-ROW-CLOSED - complete closed form of the k=1 row

Kit for `research/knowledge/items/K8436-caps-m4row-k1row.md`.
Complete closed form and zero/sign characterization of the k=1 row of
the t=0 column d_k(0)|(a,v) of the CAPS cross-divisor problem.

## Claims

- **Theorem K1-ROW-CLOSED (hand proof + machine verification)**:
  for all a >= 5, v >= 0,
    d_1(0)|(a,v) = NumL(a,1,v) = 3(a-5) * prod_{i=0}^{a-2}(v-i).
  Hand proof: at t=1 the t2 and t6 terms vanish (t-1 factor).  With
  F = prod_{j=1}^{a-1}(v+1-j) = prod_{i=0}^{a-2}(v-i), the remaining
  terms are t1 = 4F(v-3), -2t3 = -2vF, -t4 = (a-1)F, -2t5 = -2F(v-a+1),
  and the bracket [4(v-3) - 2v + (a-1) - 2(v-a+1)] = 3a-15 collapses
  to the single prefactor 3(a-5).
- **Corollary K1-ZEROSET**: a=5 is identically zero for ALL v
  (K8435 A5-ZERO, second independent proof); for a >= 6 the zero set
  is exactly v in [0, a-2].
- **Corollary K1-SIGN**: for a >= 6, d_1(0)|(a,v) > 0 for all
  v >= a-1 (all factors positive, prefactor positive).  The k=1 row is
  the first row of the t=0 column with a complete closed form and a
  complete zero/sign characterization, and it is everywhere positive
  outside its explicit zero set - in contrast to the near-diagonal
  rows (k = a-O(1)) whose sign maps have the v-staircase structure.

## Contents

- `scripts/verify_k1row.py` - self-contained verifier (stdlib only,
  exact int arithmetic, deterministic, fail-closed).
- `output/k1row_verification.json` - gate results.
- `MANIFEST.sha256` - checksums.

## Run

```sh
python3 scripts/verify_k1row.py            # normal run, exit 0 = ALL PASS
python3 scripts/verify_k1row.py --self-test  # tamper detection (5/5 expected)
```

## Result

4 gates ALL PASS, 5,567 checks, ~2 s, deterministic.
Tamper detection 5/5 (prefactor 3(a-5)->3(a-4), extra root,
engine t5, polynomial constant, zero-set off-by-one).

Gates: G1-IDENT 2,201 (dense a in [5,40] x v in [0,60] + sparse
points up to a=60, v=1000), G2-POLY 26 (exact coefficient-list
identity of the hand-proof factorization, a in [5,30]),
G3-ZEROSET 1,905, G4-SIGN 1,435.

## Relation to other lanes

- Generalizes K8435 A5-ZERO (the a=5 instance) and gives it a second,
  one-line proof; explains the all-v zero of the j=5 slice at a=5
  (K8435) and the v=1 zero at a=5 of the j=4 slice (K8434) as
  instances of the k=1/k=2 small-a mechanism.
- The near-diagonal slices (j=2..5, k=a-j+1) have staircase sign maps
  (K8430/K8432/K8434/K8435); the k=1 row shows the opposite extreme:
  an explicit product formula with no staircase at all.
