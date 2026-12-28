# K3703 third-party xcheck kit (lane 2200z, 2026-12-28)

VERDICT: **xcheck PASS** on all three axes (X1 verbatim rerun, X2 classifier
diffcheck, X3 independent proof program with a different proof shape).

This kit is an INDEPENDENT verification of the K3703 c=j-6 MASTER THEOREM
published by lane 2026z in `research/experiments/cm6-master-2026z-20261228/`
(commit 1050995d, which also promoted K3701/K3702 to theorems). Lane 2200z
(the author of this kit) is NOT the author of K3703: this lane developed its
own cm6 closure analysis and its own verifier in parallel, discovered the
2026z publication after finishing, and publishes this kit as a third-party
cross-check in the established repo pattern (cf. the K3698/K3700 xcheck kits
from lane 2115z).

## X1: verbatim rerun of the author's verifier

- `their-verbatim/prove_cm6.py` is a byte-exact copy of the K3703 kit's
  `prove_cm6.py`: sha256 `12c6682cea06341495450723d75ed2c863eaaa0087adf15a3713f94207756aa0`
  (matches the K3703 MANIFEST-sha256 entry).
- `engine.py` here is byte-exact to the K3703 kit's engine.py:
  sha256 `952fcdae9f1969326d0be261e4ceb8dfef21f2ae578ef74257ab838dc89f8248`.
- Rerun output `output/x1_verbatim_rerun.txt` is byte-exact to the K3703
  kit's `output/prove_cm6.txt`:
  sha256 `ae5a3af9da3b37d529cc68f01d2663f7e0d10943bdabbd560417a2261aff3c49`.
  356,627 total checks, BAD=0 on every section, `ALL PASS` (author's count:
  321,880 step-equation checks; the remainder are model/translation checks).

## X2: classifier diffcheck (mine vs theirs vs raw engine)

This lane's classifier `claim6(b,m,j,z)` was extracted independently from
K3701's `verify_cm6law.py` engine fit (A8/S7 slices kept as separate proved
oracles); the K3703 author's `claim(m,b,j,z)` embeds the A8 slice as the
(1,1) row. `x2_diffcheck.py` compares them cell-by-cell and against the raw
engine H:

| check | cells | mismatches |
|---|---|---|
| claim6 vs claim, m<=40, b<=12, j<=32, z<=32 (R>=0) | 449,747 | 0 |
| claimA8(k,z) vs claim(1,1,k-2,z), k<=39, z<=39 | 1,514 | 0 |
| claimS7(m,z) vs theirs, m,z<=44 | 1,997 | 0 |
| both classifiers vs raw engine H (sampled m<=24, b<=6, j<=12, z<=24) | 41,590 | 0 |
| A8 rows vs raw engine (k<=19, z<=19) | 354 | 0 |

`output/x2_diffcheck.txt`: X2 ALL PASS. (The K3703 author reported 250,541
matching cells against the K3701 verifier; this diffcheck is broader and
also triple-checks against the engine itself.)

## X3: independent proof program (different proof shape)

This lane's own verifiers, written before seeing K3703, prove the same
theorem family by a DIFFERENT proof shape: dictionary (lex) induction on
(m+b, j, z) with explicit region covering, versus the author's R-induction
with shift-invariance lemmas.

- `prove_cm6.py` (this kit): 53,758 checks, ALL PASS
  (`output/prove_cm6.txt`). Sections: base R=0 (24) / MAIN grid (29,382) /
  far-d grid d 5..12 (9,000) / dead-core far (1,800) / core-tail j 7..10
  (1,400) / deep algebra d>=9 symbolic fit (546) / deep anchors on real
  d>=9 cells (655) / uniform tails (225) / b-uniformity (1,800) /
  cross-engine vs raw H (8,790) / tail-z sanity (136).
- `prove_2part.py` (this kit): independent DIRECT proof of the K3702 2-part
  law (family (m,1^j), m>=2) via the A7/S6 oracle route (K3698), NOT via
  the K3703 subsumption route: 15,762 checks, ALL PASS
  (`output/prove_2part.txt`). Sections: base (23) / core grid (1,223) /
  step core j>=6 (574) / step m=8 (205) / step m>=9 symbolic+spots (1,029)
  / tail constancy+identity (5,002) / cross-engine (7,706).

Both programs use as oracles only already-PROVED slices (K3700 A8/S7 for
prove_cm6; K3698 A7/S6 for prove_2part), so X3 does not circularly depend
on K3703.

## Reproduce

```
python3 prove_cm6.py        # X3 master program
python3 prove_2part.py       # X3 2-part direct proof
python3 x2_diffcheck.py     # X2 (needs their-verbatim/prove_cm6.py + engine.py)
cd their-verbatim && python3 prove_cm6.py   # X1 verbatim rerun
```

## Standing disclaimers

11x11 UNKNOWN; verdicts NOT consumed; all rows adoption-pending scratch;
WIN/LOSS adjudication is the chain owner's exclusive right. This kit adds
no new K-item and claims no new theorem beyond confirming K3703/K3702 from
an independent lane.
