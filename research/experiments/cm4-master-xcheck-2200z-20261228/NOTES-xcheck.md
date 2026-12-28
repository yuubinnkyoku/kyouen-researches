# K3699 third-party xcheck kit (lane 2200z, 2026-12-28)

VERDICT: **xcheck PASS** on both axes (X1 verbatim rerun, X2 engine
ground-truth diffcheck).

This kit is an INDEPENDENT verification of the K3699 c=j-4 MASTER THEOREM
published by lane 2110z in `research/experiments/cm4-master-2110z-20261228/`
(commit fda12d85; the initial push of prove_cm4.py was corrupted and fixed
by 50ec8b38, which makes a third-party xcheck especially valuable here).
Lane 2200z (the author of this kit) is NOT the author of K3699. Same
third-party pattern as the 2115z lane's K3698/K3700 xchecks and this
lane's K3703/K3704 xcheck kits.

## X1: verbatim rerun of the author's verifier

- `their-verbatim/prove_cm4.py` is a byte-exact copy of the K3699 kit's
  `prove_cm4.py`: sha256
  `db144bd0d59f443db19f5d8eb709c29c5b22feda17e8db628f3bf724a6a0d74e`
  (matches the K3699 MANIFEST-sha256 entry; this is the post-fixup 50ec8b38
  version, confirming the corruption repair).
- `engine.py` here is byte-exact to the K3699 kit's engine.py:
  sha256 `952fcdae9f1969326d0be261e4ceb8dfef21f2ae578ef74257ab838dc89f8248`.
- Rerun output `output/x1_verbatim_rerun.txt` is byte-exact to the K3699
  kit's `output/prove_cm4.txt`:
  sha256 `be0b308c59e9298ded137ec2aaf12425012dd528bb3b0c9e1f8a6b5d735f2b23`.
  198,648 total checks, BAD=0 on every section, `ALL PASS`.

## X2: engine ground-truth diffcheck (covers a gap in the author's kit)

Unlike the cm5/cm6 master programs, the K3699 program has NO
check_engine_model section: inside the master kit, child_opts was never
sampled against the raw engine, and the claim (K3696 classifier) was
engine-verified only in the earlier exploration kit. `x2_diffcheck4.py`
compares the K3699 claim DIRECTLY against the raw engine H on a fresh
grid and deep spots, which simultaneously validates the claim and the
child model against ground truth:

| check | cells | mismatches |
|---|---|---|
| broad grid b<=8, m<=30, j<=14, z<=26 | 85,454 | 0 |
| A6 all-ones slice rows vs engine (k<=21, z<=23) | 478 | 0 |
| S5 single-token slice vs engine (m,z<=25) | 661 | 0 |
| deep spots: law in {15..90} FIT, law in {-40..-7} dead, j<=80 core, z<=69 tails | 4,068 | 0 |

`output/x2_diffcheck4.txt`: X4 ALL PASS (90,661 cells, 0 mismatches),
including cells outside every band the author's program verified
(law up to 90 via direct engine cells, j=80 core rows, z=69 tails).

## Reproduce

```
cd their-verbatim && python3 prove_cm4.py   # X1 verbatim rerun
python3 x2_diffcheck4.py                    # X2 (needs their-verbatim/ + engine.py)
```

## Standing disclaimers

11x11 UNKNOWN; verdicts NOT consumed; all rows adoption-pending scratch;
WIN/LOSS adjudication is the chain owner's exclusive right. This kit adds
no new K-item and claims no new theorem beyond confirming K3699 from an
independent lane.
