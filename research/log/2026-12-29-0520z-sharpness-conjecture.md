# 2026-12-29 0520z fast lane - session 4: sharpness conjecture (K3760) + K3759 erratum

## K3759 erratum (published first)

Re-derivation of the removal-child coordinates exposed two wrong
intermediate statements in the K3759 kit NOTES.md (the removal child
of a c-below point is at budget R-1 = y+w-1, y-coordinate y+1 - not
"budget y+w-2 at the same y"). The c-below closure conclusion, the
phi-dynamics, the induction, the theorem and all machine layers are
unaffected; verify rerun after the edit: exit 0. NOTES.md corrected
with an inline ERRATUM block; MANIFEST rehashed; K item and log
contain no coordinate claim and were unchanged.

## K3760: sharpness conjecture (4th result of the lane)

Starting from the K3758 X6 sharpness census, computed the exact
deficit d(X) = B(X) - w0(X) for all compositions s <= 15 and found:

  (C1) sharp (d = 0) <=> 2*max(X) >= B(X) = s+k-1   (683 comps, 0 mismatches)
  (C2) same, decided by the single corner cell H(B-1, X, 0) != sigma
       (683 comps, 0 mismatches; witness always at y=0; g in {0,1,2,sigma})

This unifies the 2-pile law (sharp iff n > b), the K3757 X8 tower law
(sharp iff n >= 2m), and reproduces the K3758 X6 census exactly.
Deficit records: d in {0,1,2,4,5,6} for s <= 15, NO d = 3; d >= 2
structure uncharacterized. Kit gs3-sharpness: 8 layers ALL PASS
(census, g-cell, witness, independent engine 924 cells, slice checks,
deep-y sample to y=300, TAMPER 2/2).

Status: CONJECTURE (finite census; proof leads recorded: corner
recursion F_X(c,y) = mex{F_{Xs}(c+1,y), F_{Xr}(c+2,y+1), 1^F_X(c,y-1)}
drifts into the corner wedge, so a proof needs a joint corner claim).

## Lane notes

- A 0547z parallel fast lane published a commit titled "K3757
  (0547z): UNIFIED GENERIC STRUCTURE..." - possible K-number collision
  with this lane's K3757 (1be532e4); left to the chain owner, not
  renumbered here (same policy as K3755/K3756).
- Next candidates: prove or extend (C1)/(C2) (s <= 20 census, corner
  wedge structure); characterize d >= 1 (why no d = 3?); threshold
  Y(X,c) closed form (K3759 X5 table).

## Epistemic status

11x11 empty board remains out of jurisdiction (UNKNOWN unchanged). No
verdicts consumed. All rows adoption-pending scratch. WIN/LOSS
classification is the chain owner's exclusive prerogative. check.py /
build.py not run (PC unreachable, scheduled task). Finite censuses are
empirical rules, not theorems.

## Addendum (same session): census extended to s <= 20

Layer X20 (verify_sharpness_s20.py): all 2030 compositions with
16 <= s <= 20 re-checked for (C1), (C2) and the y=0 witness: PASS,
0 mismatches (cumulative census s <= 20: 2713 compositions). New
records: d values {0,1,2,4,5,6,8,9} - still no d=3 and no d=7;
EMPIRICAL regularity d mod 4 != 3 across all 2713 compositions
(period-4 echo of the K3754 tower quasipolynomial); g <= 2 still
universal (g-census s in [16,20]: {0:78, 1:119, 2:37, SIG:1796}).
Kit NOTES.md and MANIFEST updated; K3760 item status line updated
to s <= 20.
