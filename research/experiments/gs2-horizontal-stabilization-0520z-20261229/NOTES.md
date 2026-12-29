# gs2: Horizontal (y-direction) eventual stabilization - universal theorem

Session: 0520z, 2026-12-29. Kit: gs2-horizontal-stabilization.
Engine: pinned git blob 447f639d (engine.py, 1042 bytes, sha256
952fcdae9f1969326d0be261e4ceb8dfef21f2ae578ef74257ab838dc89f8248).
Independent engine: indep_engine.py (explicit stack, no lru_cache).

## Theorem (universal)

For every composition X (multiset of piles, k parts, s = sum(X) stones,
empty composition allowed) and every integer w, the row

    f(X, y) = H(y + w, X, y)

is eventually constant with value sigma(X) = s mod 2. That is, there
exists Y(X, w) >= 0 such that for all y >= Y(X, w):

    H(y + w, X, y) = s mod 2.

Combined with K3758 (grand stabilization: for w >= B(X) = s + k - 1 the
value is s mod 2 for ALL y >= 0), this says: along every horizontal row
of the (w, y) plane, for every composition, the value is eventually the
stone parity. K3758 is the Y = 0 slice (c = B - w <= -1).

## Proof (full)

Fix c >= 0 and induct on s (strong). Claim C(s): for every composition X
with s stones, the c-below row w = B(X) - c is eventually sigma(X).

Base s = 0: X = (), B = -1, row w = -1 - c. Every valid cell
(R = y + w >= 0) has value 0 = sigma(()) (empty position, no moves).
So the row is sigma everywhere (Y = max(0, c - B) works).

Step s >= 1: take X, w = B(X) - c, and consider the moves from the cell
(y + w, X, y), R = y + w >= 1:

  * Stone move (part value v >= 2, decrement to v - 1): child Xs has
    s - 1 stones, k parts, so B(Xs) = (s - 1) + k - 1 = B(X) - 1. The
    child cell sits at budget R - 1 = y + w - 1 = y + B(Xs) - c, i.e.
    on the c-below row of Xs, at the SAME y.
  * Removal move (part value 1, delete the part): child Xr has s - 1
    stones, k - 1 parts, so B(Xr) = (s - 1) + (k - 1) - 1 = B(X) - 2.
    The engine's removal child is (R - 1, Xr, z + 1): budget R - 1,
    z-coordinate y + 1, hence row (R - 1) - (y + 1) = w - 2 = B(Xr) - c,
    i.e. on the c-below row of Xr, at y + 1 (one step UP in y).

    [ERRATUM 2026-12-29, same session: the original text here said
    "budget R - 1 = y + w - 2" and "at the SAME y"; both were wrong
    (the correct budget is R - 1 = y + w - 1, and the removal child
    sits at y + 1, not y). The conclusion - the child is on the
    c-below row of Xr - was and remains correct, so the c-closure
    argument and the theorem are unaffected. The induction threshold
    below is the (still valid, slightly stronger) published choice.]
  * Toggle move (z >= 1): child (R - 1, X, y - 1): same row, y - 1,
    value taken as 1 XOR f(X, y - 1).

By the induction hypothesis applied to Xs and Xr (both have s - 1
stones), their c-below rows are eventually constant with value
sigma(Xs) = sigma(Xr) = (s - 1) mod 2 = 1 - sigma(X). Let

    Y0 = max(Y(Xs, c), Y(Xr, c) - 1, 1)

(over the children that exist; at least one part move exists since
s >= 1; the removal child is queried at y + 1, hence the Y(Xr, c) - 1
term - the originally published max(Y(Xs, c), Y(Xr, c), 1) is the
stronger, also valid choice). Then for all y >= Y0 the part-move
options contribute exactly {1 - sigma} and the toggle option
contributes 1 ^ f(X, y - 1), so

    f(X, y) = mex{1 - sigma, 1 ^ f(X, y - 1)}   for all y >= Y0.

Define phi(g) = mex{1 - sigma, 1 ^ g}. Case check (sigma in {0, 1}):

    phi(sigma)    = sigma     (1 ^ sigma = 1 - sigma, opts = {1 - sigma})
    phi(2)        = sigma     (1 ^ 2 = 3;  mex{1 - sigma, 3} = sigma)
    phi(3)        = sigma     (1 ^ 3 = 2;  mex{1 - sigma, 2} = sigma)
    phi(1-sigma)  = 2         (1 ^ (1 - sigma) = sigma; mex{1 - sigma, sigma} = 2)

Also f(X, y) = mex of at most 3 option values, so f(X, y) <= 3 always.
Hence whatever value the row has at y = Y0 - 1 (in {0,1,2,3}), iterating
phi reaches sigma within at most 2 steps and then stays at sigma (the
fixed point). Explicitly:

    Y(X, c) := Y0 + 2

satisfies the claim. This closes the induction on s, for every fixed
c >= 0. QED.

Since every integer w equals B(X) - c for c = B(X) - w (c <= -1 being
K3758 with Y = 0, c >= 0 being the claim above), the theorem follows
for all compositions X and all integers w. ∎

## Remark on the mechanism

The proof shows the row is governed, after the part children stabilize,
by the 1-D dynamics phi, whose only fixed point is sigma, with the
transient 1 - sigma -> 2 -> sigma. The finite census (X3) confirms:
pre-threshold values lie in {0, 1, 2, sigma} and the value at Y - 1
lies in {1 - sigma, 2, sigma} (330 rows, c = 0..4, s <= 8, 0 bad).

## Machine layers (all PASS, see output/verify_horizontal_stab.txt)

  X1  396 c-below rows (all comps s <= 8, c = 1..6, y <= 50): all
      eventually sigma, max observed threshold 9.
  X2  21 general (X, w) spot checks (y <= 70), incl. w << B
      ((3,2,1,1) @ w = -3) and wide compositions ((6,6,6,6,6,6) @ 0):
      all eventually sigma.
  X3  phi-dynamics census: 330 rows, 0 bad.
  X4  Independent engine cross-check: 1400 cells (s <= 5, c = 1..3,
      y <= 25), 0 mismatches.
  X5  Threshold table Y(X, c) for s <= 6, c = 0..4 (empirical record;
      see output). Notable empirical facts (NOT theorems):
        - c = 0 gives Y = 0 for every X (consistent with K3758).
        - Single pile (n): Y((n), 1) = n + 1; Y((n), 3) = n + 1 for
          n >= 3; Y((n), 2) = 0 for n >= 3 (row sigma from the start).
        - Y((1^k), 2) = 3 for all k >= 2; Y((1^k), 3) = 2 for
          k in {2, 3}, 0 for k >= 4; Y((1^k), 4) = 3 for k = 2,
          0 for k >= 3 (structure not yet characterized).
  TAMPER  flip / xor corruptions both detected (2/2).

## Scope and status

  - The theorem is universal over compositions and widths, but the
    threshold Y(X, w) is only shown to EXIST (with the recursive bound
    Y(X, c) <= max(Y(Xs, c), Y(Xr, c), 1) + 2); no closed form is
    claimed. The X5 table is an empirical record.
  - 11x11 empty board remains out of jurisdiction (UNKNOWN unchanged).
    No verdicts consumed. This is adoption-pending scratch material.
    WIN/LOSS classification remains the chain-owner's prerogative.
    check.py/build.py not run (PC unreachable, scheduled task).
    Finite censuses are stated as empirical rules, not theorems.
