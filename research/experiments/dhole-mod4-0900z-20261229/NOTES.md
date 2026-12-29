# dhole-mod4: the d=3 hole is a mod-4 phenomenon (rigorous finite verification + laws)

Session: 0900z fast lane, 2026-12-29. Kit: dhole-mod4-0900z-20261229.
Engine: pinned git blob 447f639ded0c0a9e3857518bf643b5657862094d (engine.py,
sha256 952fcdae9f1969326d0be261e4ceb8dfef21f2ae578ef74257ab838dc89f8248,
identical to the K3763 / K3762 / K3734-series kits).

This kit takes the open thread left by K3763 ("d=3 hole: no composition with
d=3 exists at s<=12 while d=4,5 do - now precisely a Row_3/Row_4 question")
and resolves its structure as far as rigorous finite verification reaches.

## Setup

d(X) = number of leading all-sigma rows Row_c(X,.) (c = 1, 2, 3, ...),
where Row_c(X, y) = H(y + B(X) - c, X, y), sigma(X) = s mod 2,
B(X) = s + k - 1, t(X) = 2*max - B (corner surplus, K3762),
tau2(X) = s - k - 2*max + 4 (second-row surplus, K3763).
C = {X : t(X) < 0 and tau2(X) < 0} is exactly the d >= 2 class (K3763).

**Decision procedure (rigorous).** K3759 proves the stabilization bound
Y(X,c) <= max(Y(Xs,c), Y(Xr,c), 1) + 2 with Y(empty) = 0, whence by
induction on s: Y(X,c) <= 2s + 1. A row is all-sigma iff it equals sigma
on all of y in [0, 2s+1] (if it is not all-sigma, a non-sigma value occurs
at some y < Y <= 2s+1). So all-sigma, P-form classification and d(X)
are DECIDED by the finite window y <= 2s+1. Every number below is exact,
not sampled.

## Results (all machine-verified in output/verify_dhole.txt)

### R1 (finite theorem, X2): d(X) =/= 3 (mod 4) for every composition with 1 <= s <= 16

d distribution over all 1,215 compositions with s <= 16 (window-certified,
cmax = 12 with a no-capping assertion - no composition reached the cap):

    {0: 168, 1: 610, 2: 38, 4: 37, 5: 58, 6: 2, 8: 1}

Observed d values: {0, 1, 2, 4, 5, 6, 8}. No d = 3 (the K3763 hole) and
no d = 7. Both missing values are = 3 (mod 4). d = 6 witnesses:
(8,1^7), (9,1^7); d = 8 witness: (8,1^8). All d >= 4 witnesses have a
unique max >= 4 and k >= 5 parts.

### R2 (law, X3): inside C, Row_3 depends on t alone

For every X in C with s <= 17 (187 compositions):

    Row_3(X) = P(t+2)   if t in {-1, -2}      (P(0) resp. P(1))
    Row_3(X) = all-sigma if t <= -3.

Zero violations. Consequences: inside C, d(X) >= 3 iff t(X) <= -3, and
Row_3 is never OTHER-shaped and never P(tau >= 2) inside C.

### R3 (the hole mechanism, X3): inside C, t <= -3 forces Row_4 all-sigma

For every X in C with s <= 17: t <= -3 => Row_4(X) all-sigma.
Zero violations. Together with R2: inside C the first non-all-sigma row
is Row_3 when t in {-1,-2} (d = 2 exactly), and when t <= -3 the run of
leading all-sigma rows always spans Row_4 as well - d jumps from 2 to
>= 4. d = 3 is impossible in the verified range, and the obstruction
lives in the pair (Row_3, Row_4) exactly as K3763 conjectured.

Secondary (X3): the only X in C with Row_4 = P-form are 11 compositions
at (t, tau2) in {(-2,-1), (-1,-2)} (both force k = 4) with >= 2 ones,
where Row_4 = P(tau2 + 2); all other C-compositions have Row_4 all-sigma.

### R4 (law, X4): closed form of the tower d-map, d(n, j) for X = (n, 1^j)

Verified on 172 cells (full grid n, j <= 11; n = 12, 13 with j = 5..13,
s up to 26), zero violations:

    d(n, j) = min( 2 * max(0, j - floor(n/2)),  4*floor(n/4) + 1 )

- staircase: d climbs by 2 per added one, starting at j = floor(n/2)+1;
- saturation: d(n, j) = 4*floor(n/4) + 1 exactly when
  j >= floor(n/2) + 2*floor(n/4) + 1
  (d-infinity = 1 for n <= 3, 5 for 4 <= n <= 7, 9 for 8 <= n <= 11,
  13 for 12 <= n <= 13 - i.e. 4*floor(n/4)+1);
- the realized d values on the staircase are even, the cap is 1 (mod 4),
  so the tower family NEVER produces d = 3 (mod 4): the holes 3, 7, 11
  are structural, and d = 13 (n = 12, 13) is realized.

The full map (n down the side, j across):

    n= 1:   0  1  1  1  1  1  1  1  1  1  1  1  1  1
    n= 2:   0  0  1  1  1  1  1  1  1  1  1  1  1  1
    n= 3:   0  0  1  1  1  1  1  1  1  1  1  1  1  1
    n= 4:   0  0  0  2  4  5  5  5  5  5  5  5  5  5
    n= 5:   0  0  0  2  4  5  5  5  5  5  5  5  5  5
    n= 6:   0  0  0  0  2  4  5  5  5  5  5  5  5  5
    n= 7:   0  0  0  0  2  4  5  5  5  5  5  5  5  5
    n= 8:   0  0  0  0  0  2  4  6  8  9  9  9  9  9
    n= 9:   0  0  0  0  0  2  4  6  8  9  9  9  9  9
    n=10:   0  0  0  0  0  0  2  4  6  8  9  9  9  9
    n=11:   0  0  0  0  0  0  2  4  6  8  9  9  9  9
    n=12:   (j>=5) 2  4  6  8 10 12 13
    n=13:   (j>=5) 2  4  6  8 10 12 13

## Conjectures (universal, NOT proved here)

- U1: d(X) =/= 3 (mod 4) for every composition X. (Verified s <= 16;
  the tower family satisfies it structurally via R4.)
- U2: R2 and R3 hold for all of C (verified s <= 17).
- U3: the tower law R4 holds for all (n, j) (verified on the 172-cell
  grid; consistent with, and an interesting cross-check target for, the
  K3741-K3748 per-j tower maps).

## Mechanism notes (observations, not proofs)

- Why the hole is a PAIR phenomenon: Row_3(X) = all-sigma roughly requires
  every child's Row_3 to be all-(1-sigma); the removal child is evaluated
  at y+1, which hides its harmful y = 0 cell and lands its 2 at parent
  y = tau_child - 1. The same protection propagates one row further down
  (Row_4), because the children of a t <= -3 composition stay in classes
  where rows 3 and 4 are P(0)/P(1)/all-sigma only. A clean induction
  should close U2; the window/tail decomposition of K3762/K3763 is the
  template.
- Why mod 4: the staircase contributes even d (steps of 2 across a
  2-periodic row structure), and the saturation cap contributes
  1 (mod 4). The same 4-periodicity appeared in K3754 (exception count
  of the reference-row tower is a period-4 quasipolynomial). Weakening
  either half breaks the hole: a staircase of step 1 or a cap of a
  different residue would realize d = 3.

## Verification layers (output/verify_dhole.txt, all PASS)

- X0: engine.py sha256 pin match.
- X1: rowengine (c-invariant row recursion) vs raw pinned engine,
  10,842 cells (all comps s <= 10, c = 1..6, y <= 12), 0 bad.
- X2: R1 census (s <= 16), no d = 3 (mod 4), no capping.
- X3: R2 + R3 + secondary r4 law (C, s <= 17), 0 violations each.
- X4: R4 tower map, 172 cells, 0 violations.
- X5: TAMPER - toggle-xor-removed engine detected on 39 cells;
  tampered rowengine toggle detected on 7 cells; off-by-one tower law
  detected. 3/3.

## Epistemic boilerplate

Pinned engine model 447f639d semantics only. 11x11 empty board out of
jurisdiction (UNKNOWN invariant); verdicts not consumed; all n11 rows
adoption-pending scratch; WIN/LOSS adjudication is the chain owner's
exclusive right. check.py / build.py NOT run (no PC access from this
sandbox). R1 is a machine-proved finite statement (exhaustive over
s <= 16 with a proved decision window); R2-R4 are exact finite
verifications whose universal extensions (U1-U3) are conjectures.
