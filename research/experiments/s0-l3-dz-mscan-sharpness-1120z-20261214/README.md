# DZ m-scan diagonal exactness + census shape completeness (COMPUTED)

Kit: `s0-l3-dz-mscan-sharpness-1120z-20261214`
Date: 2026-12-14 (s0 fast lane, session 1120z)
Role: the DZ analog of the MASTER T1b m-scan (K2320, computed),
closing the sharpness evidence gap left by the K2327/K2328
universal proofs (which prove reachability ON the diagonals but
say nothing about the shapes being hit off them).

Status: **COMPUTED evidence, not a proof.**  The reachability of
the DZ family on its two diagonals is PROVED (K2327, K2328, plus
the independent 1120z reproof); the off-diagonal exactness here is
finite-scan evidence only (m < 220 for S1, m <= 110 for S2), with
the same epistemic standing as the K2320 T1b master scan.

Setting (published census protocol): d = 2m, W = [0..m-1] u
[m+1..4m], unit exchange step (i,j) via `q20_extract.sym_apply`,
cumulative inc = sum 2(y-x)+2, cap 20m.

## S1  Diagonal exactness (grammar replay m-scan, COMPUTED)

For every (w, p) with w, p in [1, 15] and m* <= 210 (217 tuples;
8 tuples with larger m* skipped, disclosed) and every m in
[2, 220): replay the q-free grammar

    DZ(w,p) = (0,0),(0,1)^p,[(1,1),(1,2)^p]^(w-1),(1,1)

at board m and test the two shape predicates

    q1:  [-(p+1), w-p-2] | {w-1} | [w+2, 4m]
    q0:  [-(p+1), w-p-2] | {w} | [w+2, 4m-2] | [4m, 4m+1].

Result: the q1 shape is hit exactly at m = w(p+2)+2 and the q0
shape exactly at m = w(p+2)-1, and NOWHERE ELSE in the scanned
range (0 violations).  Since the grammar is q-free, both hits come
from the same replay trajectory family: at a given (w, p) the
trajectory hits the q0 shape 3 below the q1 shape.

## S2  Census shape completeness (m <= 110, cap 20m, COMPUTED)

For every m in [2, 110] and every state of census(20m): a state
matching a dz shape is uniquely invertible (p = -lo(block0)-1,
w = hi(block0)+p+2, m from the right block, q from the block
count).  Result:

- 25 dz-shaped census states in total; EVERY one inverts to
  on-diagonal parameters (m* == m), i.e. is a genuine DZ member
  (0 off-diagonal shapes);
- every DZ member with inc <= 20m appears in its census
  (0 missing), consistent with the proved census biconditional
  (K2327/K2328 T8, reproof T9: 366 q=1 visible 23 + 376 q=0
  visible 2 = 25 visible members, agreeing exactly with the 25
  shape states found here).

Interpretation: within the census horizon the reachable state
space contains NO dz-shaped states beyond the proved family
members -- no second grammar reaches these shapes at m <= 110.

## Files

- `scripts/dz_mscan.py`  the scan script (imports the pinned
  sibling kits 0930z/1000z for the grammar, census and published
  dz forms).
- `output/dzmscan-log.json`  machine log.
- `output/run1.log`, `output/run2.log`  two full runs,
  byte-identical, final line `DZMSCAN_OK checks=2`.

## Epistemic status

S1/S2: computed finite evidence (clearly labelled), NOT a
universal theorem; off-diagonal non-reachability beyond the
scanned ranges remains unproved.  K2327/K2328: PROVED (unchanged).
11x11 empty board: UNKNOWN, untouched.  Verdicts: not consumed.
check.py/build.py not run (no repo checkout, fast-lane
convention, disclosed); user's computer unreachable (scheduled
task).
