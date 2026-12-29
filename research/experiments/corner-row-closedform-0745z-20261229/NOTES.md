# corner-row-closedform: Universal closed form for the corner row (c = 1)

Session: 0745z fast lane, 2026-12-29. Kit: corner-row-closedform-0745z-20261229.
Engine: pinned git blob 447f639ded0c0a9e3857518bf643b5657862094d (engine.py,
1042 bytes, sha256 952fcdae9f1969326d0be261e4ceb8dfef21f2ae578ef74257ab838dc89f8248).

This kit PROVES the K3760 sharpness conjecture (C1)+(C2) by proving a strictly
stronger universal statement: an exact closed form for the entire corner row.

## Theorem (corner row closed form, universal)

For every composition X with s(X) >= 1 stones, k parts, B(X) = s+k-1,
n = max(X), sigma = s mod 2, define the surplus t = 2n - B(X) and the corner
row (the w = B-1 diagonal slice, c = B - w = 1):

    Row_1(X, y) = H(y + B(X) - 1, X, y)      (y >= 0).

Then for ALL y >= 0:

    P(t, sigma, y) = sigma                     if t < 0
                   = 1-sigma  for y < t
                   = 2        for y = t        if t >= 0
                   = sigma    for y > t

In words: a non-sharp composition (t < 0, i.e. 2n < B) has its ENTIRE corner
row equal to sigma; a sharp composition (t >= 0) has corner row consisting of
a prefix of t copies of 1-sigma, a single 2 at y = t, and sigma ever after.
The row depends only on (t, sigma) - in particular only on (max, s, k).

## Corollaries (all universal, all proved)

- (C2-exact) g(X) = Row_1(X, 0) = sigma if t < 0; 2 if t = 0; 1-sigma if t >= 1.
  In particular g(X) != sigma <=> t >= 0 <=> 2n >= B(X): the K3760 (C2).
- (C1) w0(X) = B(X) <=> 2n >= B(X): the K3760 sharpness conjecture. Proof:
  rows w >= B are all-sigma by K3758; the corner row w = B-1 is all-sigma
  iff t < 0 by the theorem; w0 is the least all-sigma width, and the corner
  cell y = 0 already decides the corner row. Hence d(X) = 0 iff t >= 0 and
  d(X) >= 1 iff t < 0.
- g(X) in {0,1,2,sigma} always (never 3): the K3760 g-census is proved.
- Slices: single pile (n): t = n >= 1 always sharp; 2-pile (n,b):
  t = n-b-1, sharp iff n > b (2-pile law); tower (n,1^m): t = n-2m,
  sharp iff n >= 2m (the K3757 X8 empirical law, now proved).
- When t >= 0 the corner row fails first exactly at y = 0 (the K3760
  witness claim); when t < 0 the whole row is all-sigma (the K3760
  "entire row" claim).

## Proof

### Lemma 1 (row recursion, c-invariance)

In diagonal coordinates w = R - z, y = z, and c-rows Row_c(X, y) =
H(y + B(X) - c, X, y), every engine move keeps c invariant:

- stone move (pile x >= 2 becomes x-1): child cell (R-1, Xs, z), so
  w' = w-1, y' = y, B(Xs) = B(X)-1, c' = B(Xs) - w' = c.
- removal move (pile x = 1 deleted): child cell (R-1, Xr, z+1), so
  w' = w-2, y' = y+1, B(Xr) = B(X)-2, c' = c.
- toggle move (z >= 1): child cell (R-1, X, z-1), so w' = w, y' = y-1,
  c' = c; the move value is 1 ^ child.

The engine returns 0 at R = 0 without decomposing; R = y + B(X) - c.
Hence for all X, y with R != 0:

    Row_c(X, y) = mex( {Row_c(Xs, y)} u {Row_c(Xr, y+1)} u {1 ^ Row_c(X, y-1)} )

where Xs ranges over distinct stone children (x >= 2 present in X) and Xr is
the removal child (unique, if 1 in X); the toggle term only if y >= 1.
All pile children have s-1 stones. Machine layer X1 cross-checks this
derivation against the raw pinned engine (3,783 cells, 0 bad).

### Lemma 2 (child parameters)

For X with s >= 2 (so every pile child has 1 <= s' <= s-1):
- every child has sigma_child = 1 - sigma;
- stone child decreasing the unique max (if max multiplicity m = 1, n >= 2):
  t_child = t - 1;
- stone child decreasing a non-max pile (2 <= x < n) or one copy of a
  repeated max (m >= 2): t_child = t + 1;
- removal child (1 in X): t_child = t + 2, evaluated at y+1 (its 2-position
  in parent delta-coordinates delta = y - t is delta = 1).

Direct algebra from t = 2n - B and B(child) = B - 1 (stone) resp. B - 2
(removal). Note the removal child keeps the max, so n_child = n.

### Lemma R (realizability; machine-checked, scan s <= 40, 215,306 comps)

For X with s >= 2 write n = max, m = multiplicity of n, R = the multiset of
non-max piles, and the combo (dm, dp, r) where dm = [m = 1 and n >= 2],
dp = [m >= 2 or R contains a pile >= 2], r = [1 in X]:

(i) n = 1: X = 1^k (k >= 2), combo (0,0,1), t = 3-2k <= -1 odd, and
    t = -1 forces k = 2, sigma = 0.
(ii) n >= 2, m = 1, R empty: combo (1,0,0), t = n >= 2.
(iii) n >= 2, m = 1, R = 1^j (j >= 1): combo (1,0,1), and every (t, sigma)
      is realized (t = n - 2j, sigma = (t+3j) mod 2; j -> j+1 flips sigma).
(iv) n >= 2, m = 1, R contains a pile >= 2: combos (1,1,0)/(1,1,1), and
     every (t, sigma) is realized (t = n - sum(R) - |R|).
(v) n >= 2, m >= 2: combos (0,1,0)/(0,1,1), t = -(m-2)n - sum(R) - (m-1) - |R|
    <= -1; t = -1 iff m = 2 and R empty iff X = (n,n), which forces combo
    (0,1,0) and sigma = 0; t = -2 is impossible (sum(R) + |R| = 1 has no
    solution); m >= 3 gives t <= -4.

So: combos with dm = 0 never occur with t >= 0; combo (1,0,0) never occurs
with t < 2; t = -1 occurs only as (n,n) [sigma 0, combo (0,1,0)] or 1^2
[sigma 0, combo (0,0,1)]; t = -2 occurs only with dm = 1.

### Theorem proof (strong induction on s, inner induction on y)

Base s = 0: X = () has Row_1((), y) = H(y-2, (), y) = 0 for all y (empty
position lemma; machine layer X4). Base s = 1: X = (1) has t = 1, sigma = 1
and Row_1((1), y) = [0, 2, 1, 1, 1, ...] = P(1, 1, y) (direct; X4).

Inductive step, s >= 2: assume the theorem for all compositions with
1 <= s' < s (all pile children of X; the empty composition only appears as
a child of (1), already handled). Fix X and prove Row_1(X, y) = P(t, sigma, y)
by inner induction on y = 0, 1, 2, ...  At each cell the option set is
determined by (sigma, combo(X), y) through the CHILD CLOSED FORMS (Lemma 2 +
IH) and the toggle term 1 ^ P(t, sigma, y-1) (inner IH). Write
delta = y - t.

Tail T1 (delta >= 3): every pile-child option equals 1-sigma - a sharp
child (t_c >= 0) contributes its tail value sigma_c = 1-sigma because
delta > d for all child offsets d in {-1, +1} and the removal child's
2-position delta = 1 < delta; a non-sharp child is constantly
sigma_c = 1-sigma. The toggle is 1 ^ P(t,sigma,y-1) = 1 ^ sigma = 1-sigma
(inner IH; delta-1 >= 2 > 0, and non-sharp rows are sigma throughout).
The option set is a nonempty subset of {1-sigma}, so the mex is sigma,
which is P at delta >= 3 (both regimes). This covers ALL cells of every
composition with t <= -3 (their delta = y - t >= 3).

Tail T2 (t >= 2, delta <= -2): all children are sharp (t_c >= t-1 >= 1).
Every pile-child option is its prefix value 1-sigma_c = sigma (delta < d),
the removal child's 2-position delta = 1 > delta, and the toggle is
1 ^ P(t,sigma,y-1) = 1 ^ (1-sigma) = sigma (inner IH, delta-1 <= -3 < 0).
The option set is a nonempty subset of {sigma}, so the mex is 1-sigma,
which is P at delta <= -2 < 0. (For t <= 1 the region delta <= -2 is
empty: y >= 0 > t-2.)

Window W (delta in [max(-t,-1), 2] intersect y >= 0): for t >= 1 all
children are sharp, so child options take the shift-invariant f-form
f(d, sigma_c, delta) (prefix 1-sigma_c below the child's 2-position
delta = d, 2 at it, sigma_c above), the removal child contributes
f(1, 1-sigma, delta), and the toggle 1 ^ Pshift(sigma, delta-1): the
entire check depends only on (sigma, combo, delta, toggle-present).
Layer G2 performs this complete check for the realizable combos
(dm = 1 combos; (1,0,0) only t >= 2) over delta in {-1, 0, 1, 2} with
both toggle variants at delta = -1: 38 cases, 0 bad. This covers EVERY
cell with t >= 1 and delta <= 2, for ALL t >= 1 (shift invariance).
For t in {-2, -1, 0} (and as an independent re-check for t in [1, 40])
layer G1 performs the exact check (children via the true P, including
non-sharp children) over all realizable (combo, sigma) and
delta windows: 1,312 cases, 0 bad.

Every cell of every composition with s >= 2 is covered: t >= 1 by
G2 (+T1, +T2 for t >= 2); t in {0, -1, -2} by G1 (+T1); t <= -3 by T1.
The inner induction on y is legitimate at every step (the toggle term
references y-1 only). QED.

### Why the K3760 census gaps are unrealizable (sanity)

The raw grid over ALL combos fails exactly at spots excluded by Lemma R:
combos with dm = 0 at t >= 0 (never realized), combo (1,0,0) at t in
{0, 1} (never realized), and (t=-1, sigma=1) for dm = 0 combos (never
realized). The restricted grid (G1/G2) over the realizable region passes
with 0 failures, and the realizability scan (layer R) confirms that all
215,306 compositions with s <= 40 lie inside the characterized region.

## Machine layers (all PASS; output/verify_corner_row.txt)

- X0 engine pin: sha256 + git blob byte-exact (447f639d).
- X1 derivation cross-check vs raw engine: 3,783 cells (s <= 9, c in 1..3,
  y <= 12), 0 bad.
- X2 closed form vs RAW engine: 7,859 cells (all comps s <= 12, y <= 28), 0 bad.
- X3 closed form vs derived recursion: 97,356 cells (all comps s <= 18,
  y <= 60), 0 bad.
- X4 base cases () and (1) vs raw engine (y <= 60), 0 bad.
- R realizability scan: 215,306 comps (s <= 40), 0 outside region.
- G1 exact induction grid (realizable, t in [-2,40]): 1,312 cases, 0 bad.
- G2 shift-form grid (ALL t >= 1, realizable combos): 38 cases, 0 bad.
- T1 tail spot checks (delta in [3,30], t in [-40,40]): 13,944 cases, 0 bad.
- T2 tail spot checks (delta in [-30,-2], t in [2,40]): 5,800 cases, 0 bad.
- X6 corollary census vs raw engine: 271 comps (s <= 12): g closed form and
  sharpness witness, 0 bad (69 sharp).
- X7 deep sample: 43,240 cells (single piles n <= 40 y <= 80; towers;
  random comps), 0 bad.
- TAMPER 4/4: 2<->sigma tail swap (394), t -> t+1 (73), prefix = sigma (25),
  grid with removal child dropped (3) all detected.

## Epistemic status

Universal theorem within the pinned engine model 447f639d: quantified over
ALL compositions with s >= 1 (no bound on stones, parts, or y) - the proof
is a complete strong induction; the machine layers verify the base cases,
the realizability lemma, the finite induction-step grids, and spot-check
the two tail lemmas, besides exhaustive empirical censuses. The unbounded
directions are covered by the shift-invariance argument (G2) and the two
tail lemmas (T1/T2), both stated and proved above; their machine layers
are confirmation, not the proof itself. The empty composition is excluded
from the theorem statement (its row is constantly 0; it appears only as the
removal child of (1), handled in the base case).

What remains OPEN (not claimed here): the deficit d(X) for t < 0 (rows
c >= 2), the d mod 4 != 3 empirical regularity, and the threshold Y(X, c).
The theorem determines d(X) = 0 exactly and proves d(X) >= 1 iff t < 0.

11x11 empty board remains out of jurisdiction (UNKNOWN unchanged). No
verdicts consumed. All rows adoption-pending scratch. WIN/LOSS
classification is the chain owner's exclusive prerogative. check.py /
build.py not run (PC unreachable, scheduled task).
