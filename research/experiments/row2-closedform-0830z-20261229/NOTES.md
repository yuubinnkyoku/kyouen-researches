# row2-closedform: Universal closed form for the second row (c = 2)

Session: 0830z fast lane, 2026-12-29. Kit: row2-closedform-0830z-20261229.
Engine: pinned git blob 447f639ded0c0a9e3857518bf643b5657862094d (engine.py,
sha256 952fcdae9f1969326d0be261e4ceb8dfef21f2ae578ef74257ab838dc89f8248).

This kit proves the c = 2 analogue of the K3762 corner-row theorem: an exact
closed form for the ENTIRE second row Row_2(X, y) = H(y + B(X) - 2, X, y),
for every composition. As a corollary it settles the d(X) >= 2 threshold
(d = number of leading all-sigma rows) exactly: d(X) >= 2 iff t(X) < 0 and
tau2(X) < 0. The d = 3 hole (empirically no composition has d = 3, while
d = 4, 5 exist) remains open and is now precisely a Row_3/Row_4 question.

## Theorem (second row closed form, universal)

For every composition X with s(X) >= 1 stones, k parts, B(X) = s+k-1 >= 3,
n = max(X), sigma = s mod 2, define the SECOND-row surplus

    tau2(X) = s - k - 2n + 4          (= 5 - 2k - t(X),  t = 2n - B(X)).

Then for ALL y >= 0 the second row (the w = B-2 diagonal slice, c = 2)

    Row_2(X, y) = H(y + B(X) - 2, X, y)

equals P(tau2, sigma, y), where (as in K3762)

    P(tau, sig, y) = sig                    if tau < 0   (all-sigma row)
                   = 1-sig  for y < tau
                   = 2       for y = tau     if tau >= 0
                   = sig     for y > tau.

The single exception is X = (3,): tau2 = 0 but Row_2((3,), .) is all-sigma
(all 1). Compositions with B(X) <= 2, i.e. (), (1,), (2,), have their own
base patterns (given below); they are not P-forms.

In words: a composition with tau2 < 0 has its ENTIRE second row equal to
sigma; a composition with tau2 >= 0 has second row consisting of tau2
copies of 1-sigma, a single 2 at y = tau2, and sigma ever after. The row
depends only on (tau2, sigma) - in particular only on (max, s, k).

## Corollaries (all universal, all proved)

- (d >= 2 threshold) d(X) >= 2 <=> t(X) < 0 AND tau2(X) < 0, where
  t = 2n - B is the corner surplus. (d >= 1 <=> t < 0 is K3762; the
  exception (3,) has t = 3 >= 0 so it never affects d >= 2.)
  Since t + tau2 = 5 - 2k, d >= 2 forces k >= 4: no composition with
  k <= 3 parts has two leading all-sigma rows.
- (Y threshold) In K3759 terms the second-row stabilization threshold is
  Y(X, 2) = tau2 + 1 if tau2 >= 0, and Y(X, 2) = 0 (row all-sigma from
  the start) if tau2 < 0.
- (Band extension) K3758 proves all-sigma for the c <= 0 band (w >= B);
  K3762 closes c = 1; this kit closes c = 2. The rows c >= 3 are NOT
  P-forms in general (e.g. Row_5(1,1,1) = [0,2,0,2,1,1,...] has two 2s),
  so this method does not directly extend; c = 3 is open.
- (Slice census, proved) (n^m) (m copies of n): tau2 = (m-2)(n-1) + 2,
  in particular (n,n): tau2 = 2 always, (2^m): tau2 = m, (1^k): tau2 = 2;
  (n,1^j): tau2 = 3 - n (independent of j); single pile (n): tau2 = 3 - n,
  all-sigma for n >= 3 (with (3,) the tau2 = 0 exception).

## Base patterns (B(X) <= 2 and s <= 4, direct machine check X4)

    Row_2((),    .) = [0, 0, 0, 0, ...]         (all 0)
    Row_2((1,),  .) = [1, 0, 2, 1, 1, ...]      (sigma=1; NOT a P-form)
    Row_2((2,),  .) = [0, 2, 0, 0, ...]        (sigma=0; NOT a P-form)
    Row_2((3,),  .) = [1, 1, 1, 1, ...]        (the exception)
All twelve compositions with s <= 4 (including the above and (1,1), (2,1),
(1,1,1), (4,), (3,1), (2,2), (2,1,1), (1,1,1,1)) are verified directly
against the raw pinned engine (layer X4, y <= 40).

## Proof

### Lemma 1 (row recursion, c-invariance; identical to K3762)

In diagonal coordinates every engine move keeps c = B(X) - w invariant
(stone: w-1, B-1; removal: w-2, B-2 at y+1; toggle: w fixed at y-1), with
R = y + B(X) - c = 0 the only non-decomposing base case. Hence for
R != 0:

    Row_c(X, y) = mex( {Row_c(Xs, y)} u {Row_c(Xr, y+1)} u {1 ^ Row_c(X, y-1)} )

with the toggle term only for y >= 1. Layer X1 re-cross-checks the c = 2
slice against the raw pinned engine (2,898 cells, 0 bad).

### Lemma L2 (child parameters for tau2; the MIRROR of K3762 Lemma 2)

Every pile child of X has s' = s - 1 stones, hence sigma_child = 1 - sigma.
Writing tau2 = s - k - 2n + 4:

- stone child splitting the UNIQUE max (multiplicity m = 1, n >= 2):
  the child keeps k, loses one stone, and its max is n - 1 (the rest of X
  is < n), so tau2_child = (s-1) - k - 2(n-1) + 4 = tau2 + 1.
- stone child splitting any other pile (a repeated max copy, or a non-max
  pile x with 2 <= x < n): the child's max stays n, so
  tau2_child = (s-1) - k - 2n + 4 = tau2 - 1.
- removal child (a 1 is deleted; k >= 2 so the max is kept):
  tau2_child = (s-1) - (k-1) - 2n + 4 = tau2, evaluated at y + 1, so its
  2-position in parent coordinates is y = tau2 - 1 (delta = -1).

Compare K3762: corner children sit at delta = -1 (unique-max split),
+1 (other splits), +1 (removal, 2-position t+2-1). Here the roles of the
two sides are SWAPPED: +1 (unique-max split), -1 (other splits), -1
(removal). The whole proof below is the K3762 argument with delta -> -delta
and a new realizability lemma. Layer L2 machine-checks all three laws over
every child of every composition with 5 <= s <= 20 (8,252 children, 0 bad);
the laws themselves are one-line algebra.

### Lemma R2 (realizability; machine-checked, scan s <= 40)

With the combo (dm, dp, r), where dm = [unique max >= 2 exists],
dp = [a pile >= 2 that is not the unique max exists] (a repeated max copy
counts; all-ones compositions have dp = 0), r = [a 1 exists]:

(i) all-ones X = 1^k (k >= 2): combo (0,0,1), tau2 = 2, both sigmas.
(ii) m >= 2 (repeated max): tau2 = (m-2)n + (sum(R) - |R|) + 4 - m >= 2;
     in particular NO combo with dm = 0 realizes tau2 <= 1.
(iii) unique max, rest empty (X = (n)): tau2 = 3 - n <= 1 for n >= 2;
      this combo (1,0,0) is NOT realizable with tau2 >= 1 at s >= 5
      (tau2 >= 1 forces n <= 2, i.e. s <= 2).
(iv) unique max, rest = 1^j: tau2 = 3 - n <= 1; both sigmas; tau2 = 1
      exactly for (2, 1^j), tau2 = 0 exactly for (3, 1^j).
(v) unique max, rest contains a pile >= 2: tau2 = (sum(R) - |R|) + 3 - n,
      unbounded in both directions.

So: tau2 <= 1 => dm =1; tau2 >= 1 => combo in {(0,0,1), (0,1,0), (0,1,1),
(1,0,1), (1,1,0), (1,1,1)} (never (1,0,0)); and the per-value realizable
(combo, sigma) sets for tau2 in {-2,-1,0,1,2,3} are exactly those enumerated
by the census (printed in the verify output). Layer R2 checks claims
(i)-(iii) over all s <= 40 (0 violations) and builds the census.

### Theorem proof (strong induction on s, inner induction on y)

Base s <= 4: all twelve compositions verified directly against the raw
engine (X4). This includes the exceptional children (): (1,), (2,) (own
patterns), (3,) (all-sigma exception), and the two compositions whose
children include an exceptional one: (4,) -> (3,) and (3,1) -> (3,).

Inductive step, s >= 5: every pile child has s' = s-1 >= 4 stones, hence
B' >= 4 >= 3 and child != (3,), so EVERY child satisfies the theorem
(outer IH). Fix X and prove Row_2(X, y) = P(tau2, sigma, y) by inner
induction on y = 0, 1, 2, ... (the toggle term uses the inner IH; pile
children use the outer IH). At each cell the option set is determined by
(sigma, combo, tau2, y) through the CHILD CLOSED FORMS (Lemma L2 + IH):

    unique-max split:  P(tau2 + 1, 1-sigma, y)      (2 at delta = +1)
    other splits:     P(tau2 - 1, 1-sigma, y)      (2 at delta = -1)
    removal child:    P(tau2,     1-sigma, y + 1)   (2 at delta = -1)
    toggle (y >= 1):  1 ^ P(tau2, sigma, y - 1)

where delta = y - tau2. The option set is nonempty (s >= 5 gives at least
one split or removal child). Write delta = y - tau2. Three regions:

Tail T1 (delta >= 3): every pile-child option sits in a child SUFFIX
(all child 2-positions are at delta in {-1, +1} and the removal child's
at -1, all < 3), so a sharp child contributes its suffix sigma_child =
1 - sigma and a non-sharp child is constantly 1 - sigma. The toggle is
1 ^ P(tau2, sigma, y-1) = 1 ^ sigma = 1 - sigma (inner IH, delta - 1 >= 2).
The option set is a nonempty subset of {1-sigma}, so the mex is sigma,
which is P at delta >= 3 (both regimes). This covers ALL cells of every
composition with tau2 <= -3. Layer T1 machine-checks delta in {3,4,5} for
tau2 in {-4,-3} over all dm=1 combos (the only ones realizable there,
by R2(ii)) and for tau2 in {-2..3} over the per-value realizable combos,
plus tau2 in {4,6} over all tau2 >= 1 combos: 235 cases, 0 bad. The
suffix/prefix region argument makes the check delta- and tau2-free beyond
the child 2-positions, so delta in {3,4,5} covers all delta >= 3.

Tail T2 (tau2 >= 2, delta <= -2): all children are sharp (tau2 - 1 >= 1).
Every pile-child option is its PREFIX value 1 - sigma_child = sigma
(delta < -1 < all child 2-positions... the unique-max split's 2 sits at
delta = +1 > delta), the removal child contributes its prefix sigma, and
the toggle is 1 ^ P(tau2, sigma, y-1) = 1 ^ (1-sigma) = sigma (inner IH,
delta - 1 <= -3 < 0). The option set is a nonempty subset of {sigma}, so
the mex is 1 - sigma, which is P at delta <= -2 < 0. (For tau2 <= 1 the
region delta <= -2 is empty: y >= 0 > tau2 - 2.) Layer T2 machine-checks
both toggle variants (the cell y = 0, i.e. delta = -tau2, has no toggle)
at delta in {-2,-3} for all tau2 >= 1 combos at representatives tau2 = 4
(48 cases, 0 bad) and the tau2-independence of the option sets for
tau2 in 2..6 (168 comparisons, 0 bad).

Window G1 (tau2 in {-2, -1, 0}): the cells are delta in [-tau2, 2] (y >= 0)
together with T1 beyond. Here the children need NOT all be sharp (an
"other split" child has tau2 - 1 < 0 and contributes the constant
1 - sigma; the removal child is sharp exactly when tau2 = 0), so the check
is done exactly, per realizable (combo, sigma, tau2), using the child
closed forms for every y in the window with the toggle present exactly
when y >= 1 (i.e. delta > -tau2). Layer G1: 96 cases over the per-value
realizable combos from the R2 census, 0 bad. Expected values: all-sigma
(tau2 < 0), resp. P(0, sigma, .) = [2 at y = 0, sigma after] (tau2 = 0).

Window G2 (tau2 >= 1): here ALL children are sharp, and in delta
coordinates every option value is tau2-free (P(tau2', sig', y) at fixed
delta depends only on delta), so the entire check is shift-invariant in
tau2. Layer G2a verifies this tau-independence of the option sets for
tau2 in 2..6 (192 comparisons, 0 bad); layer G2b performs the complete
window check at the representative tau2 = 2 for every (combo, sigma)
realizable with tau2 >= 1 (48 cases, 0 bad); layer G2c handles the
tau2 = 1 boundary, where the cell delta = -1 is y = 0 and has NO toggle
(24 cases, 0 bad). Together with T1 (delta >= 3) and T2 (delta <= -2)
this covers every cell of every composition with tau2 >= 1.

The exception X = (3,): tau2 = 0 but the only child is the exceptional
(2,) (B = 2), whose row [0, 2, 0, 0, ...] places sigma at y = 0 (base
cell R = 0) instead of 1 - sigma; the mex chain then locks the whole
row to sigma = 1. This is a base case (s = 3), not a step case: no
composition with s >= 5 has (3,) as a child.

### Why the induction never meets an exceptional child (s >= 5)

Children of an s >= 5 composition have s' = s - 1 >= 4 stones, so they are
never (), (1,), (2,) (s' <= 2) nor (3,) (s' = 3). All children have
B' >= 4 - 1 + 1 - 1 >= 3, so the theorem (not just a base pattern) applies
to each of them by the outer IH.

## Machine layers (all PASS; output/verify_row2.txt)

X0 engine pin (sha256 match, pinned blob 447f639d).
X1 derived row recursion vs raw engine, c = 2: 2,898 cells, 0 bad.
X2 closed form vs raw engine: all B >= 3 comps s <= 14, y <= 30:
   15,655 cells, 0 bad.
X3 closed form vs derived recursion: s <= 18, y <= 60: 97,234 cells, 0 bad.
X4 base cases s <= 4 (incl. the two non-P patterns and the (3,)
   exception): 12 comps, y <= 40, 0 bad.
L2 child parameter laws: every child of every comp 5 <= s <= 20:
   8,252 children, 0 bad.
R2 realizability census s <= 40: claims (i)-(iii), 0 violations; census
   of realizable (combo, sigma) per tau2 in {-2..3}; tau2 >= 1 excludes
   (1,0,0).
G1 exact window tau2 in {-2,-1,0}: 96 cases, 0 bad.
G2a tau-independence tau2 in 2..6: 192 comparisons, 0 bad.
G2b window at tau2 = 2 representative: 48 cases, 0 bad.
G2c tau2 = 1 boundary (no-toggle cell at delta = -1): 24 cases, 0 bad.
T1 tail delta >= 3 (covers all tau2 <= -3): 235 cases, 0 bad.
T2 tail tau2 >= 2, delta <= -2, both toggle variants: 48 cases, 0 bad.
T2tau tau-independence tau2 in 2..6: 168 comparisons, 0 bad.
X6 d >= 2 census law (t < 0 AND tau2 < 0) vs direct double row check,
   s <= 16: 912 comps, 0 mismatches.
TAMPER negative controls: wrong closed form (tau2 + 1) is caught on 377
   comps; wrong removal child law (corner's t+2 instead of tau2) is
   caught in 3 G1 cases.

## Epistemic boilerplate

Pinned engine model 447f639d semantics only. The 11x11 empty board is
out of jurisdiction (UNKNOWN invariant); no verdicts are consumed; all
n11 rows are adoption-pending scratch; WIN/LOSS adjudication is the
chain owner's exclusive right. check.py / build.py were NOT run (no PC
access from this sandbox). Universal claims above are proved within the
machine-audited proof structure (base + induction + finite grids +
region arguments); the finite machine layers are evidence and coverage,
not the proof itself.
