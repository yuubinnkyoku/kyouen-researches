# K3760: Sharpness conjecture for the grand stabilization boundary - sharp iff 2*max >= s+k-1 (single-cell corner characterization)

- **Status**: PROVED (universal theorem, by K3762, 2026-12-29; previously CONJECTURE by empirical census s <= 20, 2713 compositions, 0 mismatches)
- **Session / lane**: 0520z fast lane, 2026-12-29 (session 4 of this lane)
- **Kit**: `research/experiments/gs3-sharpness-0520z-20261229/` (engine pinned git blob 447f639d)
- **Relation**: answers the sharpness question left open by K3758 X6; unifies the K3757 X8 tower law and the 2-pile law as slices; sharpness is the d = 0 layer of the deficit d(X) = B(X) - w0(X) above the K3759 eventual-stabilization program.

## Conjecture

For a composition X with s stones, k parts, B = s + k - 1, largest part
n = max(X), sigma = s mod 2, and w0(X) = minimal w with the row
H(y+w, X, y) all-sigma (exists by K3758/K3759):

  (C1)  w0(X) = B(X)  <=>  2*n >= B(X).   ("X is sharp")
  (C2)  Equivalently, the single corner cell g(X) = H(B-1, X, 0)
        satisfies g(X) != sigma(X)  <=>  2*n >= B(X).

Observed consequences (census s <= 15): when 2n < B the ENTIRE row
w = B-1 is all-sigma (the y=0 cell decides the row); when 2n >= B the
row fails first at y = 0 (the witness is always the corner cell);
g(X) in {0,1,2,sigma} (never 3).

## Slices unified

- Single pile (n): sharp for all n (2n >= n).
- 2-pile (n,b): sharp iff n > b (56 pairs s <= 15, 0 bad).
- Tower (n,1^m): sharp iff n >= 2m - exactly the K3757 X8 empirical
  law (91 towers s <= 15, 0 bad).
- Reproduces the K3758 X6 sharpness census (s <= 8) exactly.

## Machine layers (all PASS; output/verify_sharpness.txt)

X1 (C1) census s<=15 683 comps + X20 extension s in [16,20] 2030 comps (cumulative 2713) 0 mismatches; X2 (C2) g-cell census 0
mismatches, g-census {0:61, 1:49, 2:26, SIG:547}; X3 witness-y0;
X4 independent engine 924 cells 0 bad; X5 records (d-distribution s<=15 {0:136,1:450,2:29,4:26,5:41,6:1}; s in [16,20] {0:234,1:1451,2:69,4:105,5:125,6:19,8:13,9:14} - no d=3 and no d=7 up to s=20; EMPIRICAL: d mod 4 != 3 in all 2713 comps; tower and 2-pile slices); X6 deep-y sample 30 non-sharp comps all-sigma to
y=300; TAMPER 2/2 (off-by-one and loose predicates detected).

## Proof leads (in kit NOTES.md; NOT a proof)

Corner recursion F_X(c,y) = mex{F_{Xs}(c+1,y), F_{Xr}(c+2,y+1),
1^F_X(c,y-1)}: children drift deeper into the corner (c+1, c+2), so a
proof of (C2) needs a joint claim over a wedge of the corner region.
The g-cell recursion g(X) = mex({g(Xs)} u {F_{Xr}(1,1)}) already
references the removal child's y=1 cell.

## Epistemic status

CONJECTURE: finite census only (s <= 20, bounded y windows); no
universal claim is proved. The d >= 1 deficit structure (including
the absence of d = 3 up to s = 15) is uncharacterized. 11x11 empty
board remains out of jurisdiction (UNKNOWN unchanged). No verdicts
consumed. All rows adoption-pending scratch. WIN/LOSS classification
is the chain owner's exclusive prerogative. check.py/build.py not run
(PC unreachable in this scheduled session).

## UPDATE (2026-12-29, 0745z fast lane): CONJECTURE -> THEOREM (proved by K3762)

K3762 proves the strictly stronger universal corner-row closed form: with
t = 2n - B(X), the entire corner row is all-sigma for t < 0, and
[1-sigma repeated t times, 2 at y = t, sigma ever after] for t >= 0.
Corollaries proved: (C1) w0 = B iff 2n >= B; (C2-exact) g(X) = sigma (t<0),
2 (t=0), 1-sigma (t>=1); g in {0,1,2,sigma} never 3; the y=0 witness;
the all-sigma row for t<0; the tower slice sharp iff n >= 2m (K3757 X8
empirical law, now proved) and the 2-pile slice sharp iff n > b. Kit:
research/experiments/corner-row-closedform-0745z-20261229/ (engine pin
unchanged, git blob 447f639d; all layers PASS). The d >= 1 deficit
structure (rows c >= 2), the d mod 4 != 3 regularity, and Y(X,c) for
c >= 2 remain open. This item is kept for the census records and the
proof leads; the proposition itself is now a theorem via K3762.
