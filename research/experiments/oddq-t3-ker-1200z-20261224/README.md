# oddq-t3-ker-1200z-20261224

T3-INV: the rank-1 law T3-RANK1 of the anchor-transfer thread implies the
s-invariance of the mod-2 kernel, S(ker2 B(E_q)) = ker2 B(E_q), for every
odd prime q (proved implication, notes §2). UW alone is logically
insufficient (abstract counterexample, notes §4). T3-RANK1 verified 0
failures at all 15 saved primes q = 3..61 (extension of the 1100z C5
q <= 23 verification), tangent diagonal included, E reconstruction
byte-checked against the stored matrices (q = 41, 43).

## Contents

- `notes/notes-1200z.md` — proof of T3-INV (§2), conditional canonical-
  partition corollary (§3), UW-insufficiency proposition (§4), Case B
  negative result (§5), verification summary (§6), residuals (§7).
- `scripts/verify_t3_ker.py` — main verifier (C1-C9), runs from the
  published extraction data only.
- `scripts/abstract_lab.py` — abstract laboratory: complete h=4
  enumeration of all 2^16 ±1 matrices (UW class 4096 with 1024
  s-non-invariant kernels; T3 class 4096 all invariant), h=6 UW-class
  seeded sample.
- `outputs/t3_ker.json` — C1-C9 results, 15 primes.
- `outputs/abstract_lab.json` — enumeration/sample results with
  counterexample samples.

## Reproduce

```sh
python3 scripts/verify_t3_ker.py outputs/t3_ker.json \
  ../oddq-cprime-core-0400z-20261224/outputs/cprime_small.json \
  ../oddq-cprime-core-0400z-20261224/outputs/cprime_big.json \
  ../oddq-cprime-core-0400z-20261224/outputs/cprime_q37.json \
  ../oddq-cprime-core-0400z-20261224/outputs/ext_seq.json \
  ../oddq-neginv-q59-0830z-20261224/outputs/cprime_data_q59.json \
  ../oddq-snf-wlaw-0930z-20261224/outputs/cprime_data_q61.json
python3 scripts/abstract_lab.py outputs/abstract_lab.json
```

(The data files are byte-exact dependencies, sha256 in
MANIFEST-dependencies.txt; the kit does not re-extract.)

## Claims status

- T3-INV (T3-RANK1 ⟹ S(ker2 B) = ker2 B): **proved** (universal
  implication; the hypothesis T3-RANK1 is conjectural, verified q <= 61).
- UW insufficiency: **proved** (finite counterexample at h = 4, complete
  enumeration of the abstract class).
- T3-RANK1, mu-law, lam-law: **computed** (0 fails, 15 primes; the
  q <= 23 part was 1100z C5, independently re-implemented here).
- Case B (w-chart rank-1): **refuted** (12/15 primes).
