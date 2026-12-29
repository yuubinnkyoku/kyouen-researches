# gs3: Sharpness conjecture for the grand stabilization boundary

Session: 0520z, 2026-12-29 (session 4 of this lane). Kit:
gs3-sharpness. Engine: pinned git blob 447f639d (engine.py, 1042 bytes,
sha256 952fcdae9f1969326d0be261e4ceb8dfef21f2ae578ef74257ab838dc89f8248).
Independent engine: indep_engine.py.

## Conjecture (NOT proved; census s <= 15, 683 compositions, 0 mismatches)

Let X be a composition with s stones, k parts, B(X) = s + k - 1, and
largest part n = max(X). Let sigma = s mod 2. Define w0(X) = the minimal
w such that the row H(y+w, X, y) is sigma for all valid y (exists by
K3758/K3759), and the deficit d(X) = B(X) - w0(X) >= 0. Call X SHARP
when d(X) = 0.

  (C1)  X is sharp  <=>  2*n >= B(X).

  (C2)  Equivalently, the single corner cell
            g(X) = H(B(X) - 1, X, 0)
        satisfies g(X) != sigma(X)  <=>  2*n >= B(X).

  Consequences observed in the census:
    - If 2n < B(X), the ENTIRE row w = B-1 is all-sigma: the single
      y=0 cell already decides the whole row.
    - If 2n >= B(X), the row w = B-1 fails at y = 0 (the first failing
      cell is always the corner cell; rows can fail at further y too,
      e.g. (2,) row 1 = [1,1,2,0,...]).
    - g(X) in {0,1,2,sigma} always (never 3); census s<=15:
      g=0: 61, g=1: 49, g=2: 26, g=sigma: 547.

## Known slices (all consistent, now unified by (C1))

  - Single pile (n): B = n, 2n >= n always: sharp for all n >= 1. ✓
  - 2-pile (n,b): sharp iff n > b (2n >= n+b+1 iff n >= b+1). ✓
    (verified s <= 15, 56 pairs, 0 mismatches)
  - Tower (n,1^m): sharp iff n >= 2m (2n >= n+2m iff n >= 2m) - this
    is exactly the K3757 X8 empirical law (their j = m-1).
    (verified s <= 15, 91 towers, 0 mismatches)
  - K3758 X6 sharpness census (s <= 8: 24 sharp, diff distribution
    {-4:1, -2:2, -1:39, 0:24}) is reproduced exactly by this census.

## Deficit records (empirical, s <= 15)

  d-distribution: {0: 136, 1: 450, 2: 29, 4: 26, 5: 41, 6: 1}.
  No composition with d = 3 exists for s <= 15 (also none for s <= 12).
  The d >= 2 structure is uncharacterized; d = 0 is (C1).

## Proof leads (recorded for future sessions; NOT a proof)

  Corner recursion. Let F_X(c, y) = H(B(X) - c, X, y) for c >= 1.
  The moves from a corner cell give
    F_X(c, y) = mex( { F_{Xs}(c+1, y) : stone moves v >= 2 }
                     u { F_{Xr}(c+2, y+1) : removal moves (v = 1) }
                     u { 1 ^ F_X(c, y-1) : toggle, if y >= 1 } ).
  Note the removal child moves UP in y (z-increment) and DOWN two
  rows; the stone child moves down one row at the same y; the toggle
  child stays on the row and steps down in y. All children of an
  s-stone composition have s-1 stones, so a strong induction on s is
  in principle available, but the child rows referenced (c+1, c+2)
  drift deeper into the corner, so a proof of (C2) needs a joint
  claim covering a wedge of the corner region, not just the g cell.
  The g-cell recursion alone is
    g(X) = mex( { g(Xs) : distinct v >= 2 } u { F_{Xr}(1, 1) } ),
  which already references the y=1 cell of the removal child.

## Machine layers (all PASS, output/verify_sharpness.txt)

  X1  (C1) census s <= 15: 683 compositions, 0 mismatches (y <= 70,
      d-scan <= 10).
  X2  (C2) g-cell census s <= 15: 0 mismatches; g in {0,1,2,sigma}.
  X3  witness position: every sharp X fails row B-1 first at y=0.
  X4  independent engine cross-check: 924 cells (s <= 7, row B-1,
      y <= 20), 0 mismatches.
  X5  records: d-distribution s <= 15; tower slice (91 towers,
      sharp iff n >= 2m, 0 bad); 2-pile slice (56 pairs, sharp iff
      n > b, 0 bad).
  X6  deep-y sample: 30 diverse non-sharp X, row B-1 all-sigma up
      to y = 300, 0 failures.
  TAMPER  off-by-one and loose predicates detected (5 and 12
      mismatches respectively).

## Status

  CONJECTURE. The census is finite (s <= 15, y windows bounded); no
  universal claim is proved. (C1) answers the sharpness question left
  open by K3758 X6 and unifies the K3757 X8 tower law and the 2-pile
  law as slices. 11x11 empty board remains out of jurisdiction
  (UNKNOWN unchanged). No verdicts consumed. All rows adoption-pending
  scratch. WIN/LOSS classification is the chain owner's exclusive
  prerogative. check.py/build.py not run (PC unreachable, scheduled
  task). Finite censuses are empirical rules, not theorems.

## Addendum (same session): census extended to s <= 20

verify_sharpness_s20.py (layer X20) extends the census to all
compositions with 16 <= s <= 20 (2030 compositions; cumulative
s <= 20 total: 2713). Result: PASS - 0 mismatches for (C1), (C2),
and the y=0 witness claim.

New empirical records from s in [16,20]:
  - d-distribution: {0: 234, 1: 1451, 2: 69, 4: 105, 5: 125, 6: 19,
    8: 13, 9: 14}. Combined with s <= 15 ({0,1,2,4,5,6}), the observed
    d values are {0,1,2,4,5,6,8,9}: still NO d = 3 and NO d = 7.
    Observed regularity (EMPIRICAL): d mod 4 != 3 in all 2713
    compositions - echoing the period-4 theme of the tower program
    (K3754 quasipolynomial).
  - g-census s in [16,20]: {0: 78, 1: 119, 2: 37, SIG: 1796}; g <= 2
    still holds universally.
