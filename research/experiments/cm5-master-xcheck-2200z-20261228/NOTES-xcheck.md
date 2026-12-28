# K3704 third-party xcheck kit (lane 2200z, 2026-12-28)

VERDICT: **xcheck PASS** on both axes (X1 verbatim rerun, X2 engine
ground-truth diffcheck).

This kit is an INDEPENDENT verification of the K3704 c=j-5 MASTER THEOREM
published by lane 2026z in `research/experiments/cm5-master-2026z-20261228/`
(commit cc61274c, which promoted K3697 to a theorem). Lane 2200z (the author
of this kit) is NOT the author of K3704. Same third-party pattern as the
2115z lane's K3698/K3700 xchecks and this lane's K3703 xcheck kit
(`cm6-master-xcheck-2200z-20261228/`, commit e9aa1041).

## X1: verbatim rerun of the author's verifier

- `their-verbatim/prove_cm5.py` is a byte-exact copy of the K3704 kit's
  `prove_cm5.py`: sha256
  `07d087eb7c52df98fff63b5157bff7f13c9e36f2962b89db962c8d1eeeccbfe6`
  (matches the K3704 MANIFEST-sha256 entry).
- `engine.py` here is byte-exact to the K3704 kit's engine.py:
  sha256 `952fcdae9f1969326d0be261e4ceb8dfef21f2ae578ef74257ab838dc89f8248`.
- Rerun output `output/x1_verbatim_rerun.txt` is byte-exact to the K3704
  kit's `output/prove_cm5.txt`:
  sha256 `633002e3137eb5e2278ca8e0d2d48c822ab2f13ae447ef91ecfd168cf92fcecc`.
  250,915 total checks, BAD=0 on every section, `ALL PASS`.

## X2: engine ground-truth diffcheck (fresh, broader than the author's)

The author's kit compared the claim against the raw engine only via the
3,422-cell child-model sample; the 392,024-cell diffcheck5 compared two
classifiers (K3704 claim vs K3697 verifier), which share any common
classifier bug. `x2_diffcheck5.py` compares the K3704 claim DIRECTLY
against the raw engine H on a fresh grid and deep spots:

| check | cells | mismatches |
|---|---|---|
| broad grid b<=8, m<=30, j<=14, z<=26 | 85,451 | 0 |
| A7 all-ones slice rows vs engine (k<=21, z<=23) | 476 | 0 |
| S6 single-token slice vs engine (m,z<=25) | 655 | 0 |
| deep spots: d in {13,17,25,33}, b<=35 band, j<=71 plateau, z<=69 tails | 4,678 | 0 |

`output/x2_diffcheck5.txt`: X5 ALL PASS (91,260 cells, 0 mismatches),
including cells outside every zone the author's program sampled
(e.g. d=25/33 dead rows, b=35 band rows, j=71 plateau, z=69 tails).

## Reproduce

```
cd their-verbatim && python3 prove_cm5.py   # X1 verbatim rerun
python3 x2_diffcheck5.py                    # X2 (needs their-verbatim/ + engine.py)
```

## Standing disclaimers

11x11 UNKNOWN; verdicts NOT consumed; all rows adoption-pending scratch;
WIN/LOSS adjudication is the chain owner's exclusive right. This kit adds
no new K-item and claims no new theorem beyond confirming K3704 from an
independent lane.
