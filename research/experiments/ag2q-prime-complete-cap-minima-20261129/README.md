# ag2q complete-cap minima, prime q = 7, 11, 13 (+ bounds 17, 19) — kit 2026-11-29

Fast-lane follow-up to K1410/K1411: exact minimum sizes of complete caps in
AG(2,q) and complete arcs in PG(2,q) for the prime fields not covered there.

## Results

- min complete cap AG(2,q) = 6, 7, 8 for q = 7, 11, 13 (exact; new)
- min complete arc PG(2,q) = 6, 7, 8 for q = 7, 11, 13 (exact; new)
- AG(2,17), AG(2,19): 8 <= min <= 10 (lemmas + verified greedy k=10 terminals)
- first-admissible-k table for all q in {4,5,7,8,9,11,13,16,17,19,23,25,27,29,31,32,37}

## Method (see PROOF.md)

1. K1410 Lemmas A/B2/C reimplemented and calibrated against published minima.
2. New exhaustive step `ecc`: enumerates all k-caps through a fixed triangle
   (AGL(2,q) normalization) and tests completeness — EXHAUSTED proves
   nonexistence of complete k-caps. Deterministic, double-run byte-identical.
3. Witnesses by seeded SA and seeded greedy growth; every witness re-checked
   by an independent line-census/completeness verifier.
4. PG minima via the published D4/D5 external-line reduction + all-direction
   witnesses (D2).

## Reproduce

```sh
sh scripts/fresh_run.sh   # rebuilds ecc (needs zig cc or any C compiler), reruns
                          # all lemma/bounds/witness computations and diffs
                          # against the committed outputs in out/
```

Point-index conventions: ecc, greedy_cap.py, verify_witness.py use i = y*q+x;
witness_search.py uses i = x*q+y internally (transposed before verification;
transpose is a linear automorphism). q must be prime for the C/Python search
tools; the lemma table is valid for all prime powers.

## Files

- PROOF.md — proofs, calibration, disclosures (3 fixed bugs), scope
- out/results.json — machine-readable results incl. witnesses + verification
- out/lemma_bounds.json — per-(q,k) lemma verdicts
- out/ecc_runs.log — deterministic ecc runs (incl. double runs)
- out/ecc_q13_k7_run1.txt / _run2.txt — double-run determinism evidence
- out/verify_outputs.json — independent verification of every witness
- out/w_q*.json, out/greedy_q*.json — raw witness outputs
- scripts/ — exhaustive_complete.c, lemma_bounds.py, witness_search.py,
  greedy_cap.py, verify_witness.py, fresh_run.sh

Status: 11x11 and all game positions UNKNOWN (bookkeeping only).
