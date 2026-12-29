# K3759: Horizontal (y-direction) eventual stabilization - universal theorem (all compositions, all widths)

- **Status**: proved (universal theorem, full proof in kit NOTES.md; machine layers BAD=0)
- **Session / lane**: 0520z fast lane, 2026-12-29 (session 3 of this lane)
- **Kit**: `research/experiments/gs2-horizontal-stabilization-0520z-20261229/` (engine pinned git blob 447f639d)
- **Relation**: strictly extends K3758 (grand stabilization) from the band w >= s+k-1 to ALL integer widths, with a y-threshold; K3757 is the tower slice of the K3758 part.

## Theorem

For every composition X (multiset of piles, k parts, s = sum(X) stones, empty
composition allowed) and every integer w, the row

    f(X, y) = H(y + w, X, y)

is eventually constant with value sigma(X) = s mod 2. That is, there exists
Y(X, w) >= 0 such that for all y >= Y(X, w):

    H(y + w, X, y) = s mod 2.

Regimes:
- w >= B(X) = s + k - 1 (c = B - w <= -1): Y = 0, constant for ALL y >= 0
  (this is exactly K3758).
- w = B(X) - c, c >= 0 fixed: eventual stabilization (new). Every integer
  w is of one of these two forms.

## Proof sketch (full proof in kit NOTES.md)

Fix c >= 0; strong induction on s. The c-below family is closed under the
game moves: a stone child Xs has B(Xs) = B(X) - 1 and sits at width w - 1
= B(Xs) - c; a removal child Xr has B(Xr) = B(X) - 2 and sits at width
w - 2 = B(Xr) - c; the toggle child stays on the same row. By IH the part
children's rows are eventually (s-1) mod 2 = 1 - sigma, so for large y

    f(X, y) = mex{1 - sigma, 1 ^ f(X, y - 1)}.

The map phi(g) = mex{1 - sigma, 1 ^ g} satisfies phi(sigma) = sigma (unique
fixed point), phi(2) = phi(3) = sigma, phi(1 - sigma) = 2, and row values
are bounded by 3, so the row reaches sigma within 2 steps of the children
stabilizing and stays there. Base s = 0: the empty row is 0 = sigma
everywhere. QED.

## Machine layers (all PASS; output/verify_horizontal_stab.txt)

- X1: 396 c-below rows (all compositions s <= 8, c = 1..6, y <= 50): all
  eventually sigma, max observed threshold 9, notEventual = 0.
- X2: 21 general (X, w) spot checks (y <= 70), incl. w << B and wide
  compositions: all eventually sigma.
- X3: phi-dynamics census, 330 rows (c = 0..4, s <= 8): pre-threshold
  values in {0,1,2,sigma}, value at Y-1 in {1-sigma, 2, sigma}, 0 bad.
- X4: independent iterative engine cross-check, 1400 cells, 0 mismatches.
- X5: threshold table Y(X, c), s <= 6, c = 0..4 (EMPIRICAL record, not a
  theorem): c = 0 gives Y = 0 for all X (K3758 consistency); single pile
  Y((n),1) = n+1 and Y((n),3) = n+1 for n >= 3, but Y((n),2) = 0 for
  n >= 3; Y((1^k),2) = 3 for all k >= 2; structure not yet characterized.
- TAMPER: flip / xor corruptions detected 2/2.

## Consequences and connections

- Together with K3758: the entire (w, y) plane for a fixed composition is
  eventually stone-parity along every horizontal row; the "stable band"
  w >= B is exactly the set of rows that need no y-threshold.
- The threshold Y(X, c) measures how far the unstable region extends in
  the y direction below the band; its closed form is open (X5 table is
  the empirical starting point; the recursive bound
  Y(X,c) <= max(Y(Xs,c), Y(Xr,c), 1) + 2 is proved).
- Consistent with (and gives a common explanation for) the observed
  "far" behavior in pile-map programs: rows far below B still die into
  the parity value eventually.

## Epistemic status

11x11 empty board remains out of jurisdiction (UNKNOWN unchanged). No
verdicts consumed. All rows adoption-pending scratch. WIN/LOSS
classification is the chain owner's exclusive prerogative. check.py /
build.py not run (PC unreachable in this scheduled session). Finite
censuses (X1-X5) are empirical unless covered by the proof; the
threshold closed form is explicitly NOT claimed.
