# 2026-12-29 0520z fast lane - session 3: horizontal eventual stabilization (K3759)

Third result of the 0520z fast-lane session, continuing from K3757 (tower
stabilization, 1be532e4) and K3758 (grand stabilization, 68eb01fe).

## What was done

1. Observed on one-below rows (w = s+k-2) that the value sequence in y
   ends with a single 2 then sigma forever; checked all compositions
   s <= 8, c = 1..6 (396 rows) plus general (X, w) spots: every row is
   eventually s mod 2.
2. Found the proof mechanism: the c-below family w = B(X) - c is CLOSED
   under game moves (stone child B-1 at w-1, removal child B-2 at w-2,
   toggle child same row), so a strong induction on s with the 1-D map
   phi(g) = mex{1-sigma, 1^g} (phi(sigma)=sigma, phi(2)=phi(3)=sigma,
   phi(1-sigma)=2) proves eventual stabilization for every fixed
   c >= 0. Combined with K3758 (c <= -1, Y = 0), this covers ALL integer
   widths: THEOREM (K3759).
3. Built the verification kit
   `research/experiments/gs2-horizontal-stabilization-0520z-20261229/`
   (pinned engine 447f639d byte-exact, independent iterative engine,
   5 layers + TAMPER, all PASS / 2/2 detected; full proof in NOTES.md).
4. Published K3759 item + this log.

## Empirical byproducts (recorded in kit output, NOT theorems)

- Threshold table Y(X, c) for s <= 6, c = 0..4: c = 0 -> Y = 0 always;
  single pile Y((n),1) = n+1, Y((n),3) = n+1 (n >= 3), Y((n),2) = 0
  (n >= 3); Y((1^k),2) = 3 for k >= 2. Closed form open.
- phi-dynamics census: pre-threshold values only in {0,1,2,sigma};
  the "single 2 before sigma" pattern is typical but sigma can also be
  reached from 3 or directly.

## Next candidates (this lane)

- Closed form / characterization of Y(X, c) (X5 table as seed).
- Sharpness characterization for the grand theorem (which X have
  w0 = B): 2-pile sharp iff n > b held for s <= 8; (n,b,1) mixed
  ((5,2,1),(6,2,1),(6,3,1) sharp, (4,2,1) not); law undetermined.
- Vertical (w-direction) analogues: for fixed y, how does H(y+w, X, y)
  behave as w -> infinity? (K3758 says constant sigma past B; the
  approach to it is unexplored.)

## Epistemic status

11x11 empty board remains out of jurisdiction (UNKNOWN unchanged). No
verdicts consumed. All rows adoption-pending scratch. WIN/LOSS
classification is the chain owner's exclusive prerogative. check.py /
build.py not run (PC unreachable, scheduled task). Finite censuses are
empirical rules unless covered by the proof.
