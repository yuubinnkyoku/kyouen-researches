# audit-a28-round29 — independent adversarial audit (task-139)

**Verdict:** restricted `a=28` S0-contained trade is impossible; `a=7,14,21` are also impossible; any nonempty restricted trade has `7|a` and `a>=35` (existence at 35 not claimed). No gap/counterexample found. Full derivation audit, reproduced counts, nuance, and residual assumptions are in [REPORT.md](REPORT.md).

## Files

* [REPORT.md](REPORT.md) — independent verdict and line-by-line logical/finite audit.
* [independent_audit.py](independent_audit.py) → [independent.out](independent.out), [independent_results.json](independent_results.json) — fresh field, 343-map classification, 7-prime ranks, 5040-permutation lemma, quotient and expanded strip checks. Exit 0.
* [cyclotomic_rank.py](cyclotomic_rank.py) → [cyclotomic_rank.out](cyclotomic_rank.out), [cyclotomic_rank_results.json](cyclotomic_rank_results.json) — exact `Q(zeta_7)` ranks showing D=4, I=5; supplies the upper bound not implied by modular rank alone. Exit 0.
* [moment_rref_audit.py](moment_rref_audit.py) → [moment_rref_audit.out](moment_rref_audit.out), [moment_rref_results.json](moment_rref_results.json), [moment_forced_J48.json](moment_forced_J48.json), [moment_forced_J480.json](moment_forced_J480.json) — independent reproduction of exploratory moment RREF. Exit 0.

All outputs are new scratch in this directory only; no tracked edits, no worker-script overwrites. Reproduce from the repo root with `python scratch/audit-a28-round29/<script>.py`.

## Key reproduced numbers

* R1: 13,776/13,776 full ranks over seven primes (worker's four primes: 7,872/7,872).
* Size-4 matrices: 2,520 D cases all mod-rank 4 and 2,520 I cases all mod-rank 5 (worker's four-prime counts 1,440 + 1,440 = 2,880). Exact cyclotomic arithmetic: all 120 representative matrices have rank D=4, I=5.
* Permutation lemma: 28 valid out of 5,040, exactly affine maps with slopes {1,2,5,6}.
* Quotient: `|Z|=4` for all 24 D-vectors; no 4-subset with `S1=S2=0`; exhaustive strip check zero solutions over 864,360 tuples (expanded from worker's 144,060).
* Exploratory moments: rank 168, nullity 126, 89 forced zero variables at both j=48 and j=480; forced list equals worker's exactly. Not used by the theorem.

## Main audit nuance

The worker's modular rank 4 in direction D only yields `rank_C >= 4`; their certificate does not by itself prove exact rank 4. My exact `Z[zeta_7]` computation confirms rank 4, so the assertion is true. Importantly the proof uses only R1 and the full-rank-5 I cases, never D-rank-4, so the theorem is unaffected even before that repair.
