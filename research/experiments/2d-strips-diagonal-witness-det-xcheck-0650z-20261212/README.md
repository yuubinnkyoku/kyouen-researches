# 2d strips diagonal witness det-predicate xcheck (0650z, 2026-12-12)

Third-party verification of the diagonal constructive-chain capacity
witnesses published by the fast-lane sessions in commits d595c48f and
a701f695: ext88 (8,8)@15 and extdiag (9,9)@16 .. (17,17)@24, the
constructive lower bounds cap(a,a) >= a+7 for a=8..17 (K2160 and its
a701f695 addendum). Authored 2026-12-12 ~06:4xZ by a fresh repo-side
long-term-lane (n11) session while the class-18683 closeout lane was
running; non-overlapping with any in-flight n11 work.

## What is different here

The published kit verified each witness with BOTH ablib predicates
(Ptolemy-equality on BigInt squared distances; coplanarity + rational
circumcenter). This kit re-verifies all 10 witnesses with a THIRD,
mechanically different predicate: the generalized-circle determinant.
4 distinct planar points lie on a common circle or line iff

    det [ x^2+y^2  x  y  1 ]  (rows = the 4 points)  == 0

computed by exact integer cofactor expansion (no floats, no BigInt
Ptolemy, no circumcenter). Per the K2161 lesson (three same-family
bitOf bugs were caught only by cross-implementation contradiction),
predicate diversity is the cheap insurance that matters.

## Inputs (transport integrity)

input/ carries the 10 published JSON records fetched from main at
a701f695. All 10 are byte-exact against the published kit's
MANIFEST-sha256 pins (sha256 computed locally, 10/10 MATCH; the
extdiag records carry no trailing newline, ext88 does -- both as
published). No transcription was involved in the verification itself:
the verifier reads the JSON records directly.

## Verification performed (all deterministic, 2x byte-identical, exit 0)

1. Per record: a == b (diagonal), status SAT, T == len(witness) ==
   a+7, indices distinct and in range, colProfile string == published,
   quadsScanned == C(T,4) == published.
2. Full C(T,4) scan with the determinant predicate per witness:
   1365 / 1820 / 2380 / 3060 / 3876 / 4845 / 5985 / 7315 / 8855 /
   10626 quads scanned, ZERO forbidden quads. FINALDIAGDET_OK=10
   BAD=0 (output/run1.log == output/run2.log).
3. Positive controls for the predicate itself (K2161 lesson: no
   negative claim without an explicit positive control on the same
   predicate): 2 concyclic families + 2 collinear families detected,
   2 generic quads and a 3-collinear-plus-1-off quad rejected.
   CONTROLS_OK=8 BAD=0 (output/controls.log).

## Result

All 10 diagonal witnesses are independently confirmed by a third
predicate. The constructive lower bounds cap(8,8) >= 15 and
cap(a,a) >= a+7 for a=9..17 stand on three mechanically different
predicate implementations (published Ptolemy, published rational
circumcenter, this kit's generalized-circle determinant). No upper
bound is claimed here; no UNSAT claim is involved; the witnesses are
adoption-independent constructive certificates.

## Epistemic state

Standard 11x11 empty board UNKNOWN. No verdict consumed; WIN/LOSS
adjudication chain-owner only. check.py/build.py not run (no repo
checkout; n11-lane convention). The class-18683 lane was NOT touched
read-write by this kit.
