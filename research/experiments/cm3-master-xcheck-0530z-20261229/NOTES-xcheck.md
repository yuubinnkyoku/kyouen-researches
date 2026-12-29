# K3693 third-party xcheck kit (lane 0510z, 2026-12-29)

VERDICT: **xcheck PASS** on both axes (X1 verbatim rerun, X2 engine
ground-truth diffcheck).

This kit is an INDEPENDENT verification of the K3693 c=j-3 MASTER
THEOREM published by lane 2035z in
`research/experiments/cm3-theorem-2035z-20261228/` (commit 584bdd44).
Lane 0510z (the author of this kit) is NOT the author of K3693.
Same third-party pattern as the 2115z lane's K3698/K3700 xchecks and
the 2200z lane's K3703/K3704/K3699 xcheck kits. With this kit, all
four cm-series master theorems s=3,4,5,6 carry a third-party xcheck
(s=4: f76dd88d, s=5: c8cf76f3, s=6: e9aa1041, s=3: this kit).

## X1: verbatim rerun of the author's verifiers

- `check_cm3.py`, `prove_cm3.py`, `prove_slices.py` at the kit root
  (and archived under `their-verbatim/`) are byte-exact copies of
  the K3693 kit's scripts: sha256
  - check_cm3.py `60b2f195433a420523fedb8f840b3d74371af987cee65e850257b28487b4876e`
  - prove_cm3.py `c31770d74a180dcc58121982ae58f50035f29c0c6cea5b5fd3aded02d35f3019`
  - prove_slices.py `feab60e0479cf794d7cf1ec5c1b051017cfa09832aa377e3a8aed0d7a6c7730d`
  (all match the K3693 MANIFEST-sha256 entries).
- `engine.py` here is byte-exact to the K3693 kit's engine.py:
  sha256 `952fcdae9f1969326d0be261e4ceb8dfef21f2ae578ef74257ab838dc89f8248`
  (the common blob, engine pin 447f639d).
- All six published outputs reproduce BYTE-EXACT from the kit root
  (run X1 from the kit root so `from engine import H` resolves;
  their-verbatim/ is the archival copy):
  - `python3 check_cm3.py 1 10 24 10 32`  -> output/x1_check_main.txt
    == output/check_cm3_main.txt (70,422 cells BAD=0)
  - `python3 check_cm3.py 11 14 26 11 36` -> output/x1_check_hi_b.txt
    == output/check_cm3_hi_b.txt (25,752 cells BAD=0)
  - `python3 check_cm3.py 1 2 12 6 50`    -> output/x1_check_far_z.txt
    == output/check_cm3_far_z.txt (7,854 cells BAD=0)
  - `python3 prove_cm3.py 14 18 10 16`    -> output/x1_prove_grid.txt
    == output/prove_cm3_grid.txt (29,920 steps BAD=0)
  - `python3 prove_cm3.py 6 12 6 40`      -> output/x1_prove_far.txt
    == output/prove_cm3_far.txt (16,072 steps BAD=0)
  - `python3 prove_slices.py`             -> output/x1_prove_slices.txt
    == output/prove_slices.txt (666+642+478 BAD=0)
  Total X1: 104,028 claim-vs-engine cells + 46,992 induction steps +
  1,786 slice cells, all ALL PASS, all byte-identical to the
  published outputs.

## X2: engine ground-truth diffcheck (fresh, broader than the author's)

The author's check_cm3.py already compares the claim directly
against the raw engine, but only on b<=14, m<=26, j<=11, z<=50
(plus the far-z spot b<=2, m<=12, j<=6, z<=50).
`x2_diffcheck.py` re-runs the same direct engine comparison on
strictly wider grids and deep bands, importing the claim VERBATIM
from their-verbatim/check_cm3.py and the slice laws VERBATIM from
their-verbatim/prove_slices.py (no claim logic in this file):

| check | cells | mismatches |
|---|---|---|
| broad main grid b in [1,16], m in [2,40], j in [0,14], z in [0,64] | 506,025 | 0 |
| deep spots: m in {45..120 step 5} band; j in [15,40] band; z in [65,200 step 5] band; b in [1,16] x m in [41,60] band | 301,190 | 0 |
| slice A all-ones direct vs engine, k in [0,60], z in [0,60] | 3,712 | 0 |
| slice S single-token direct vs engine, m in [1,60], z in [0,60] | 3,654 | 0 |

`output/x2_diffcheck.txt`: X2 ALL PASS (**814,581 cells, 0
mismatches**) - 7.8x the author's engine-direct coverage, including
zones the author's program never sampled (m up to 120, j up to 40,
z up to 200, slice A/S up to 60). The slice A/S rows here are
checked directly against the engine rather than only through the
self-closed slice induction.

## Reproduce

```
python3 check_cm3.py 1 10 24 10 32   # X1 (from kit root)
python3 x2_diffcheck.py              # X2 (~3 min, memory-bounded by per-b cache_clear)
```

## Standing disclaimers

11x11 UNKNOWN; verdicts NOT consumed; all rows adoption-pending
scratch; WIN/LOSS adjudication is the chain owner's exclusive right.
This kit adds no new K-item and claims no new theorem beyond
confirming K3693 from an independent lane. X3 (an independent proof
program with a different proof shape, as the 2200z lane built for
K3703) remains open for a future lane.
