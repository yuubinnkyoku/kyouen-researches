# 2026-12-29 0745z fast lane - corner row closed form (K3762): K3760 sharpness conjecture PROVED

## Selection

The 0520z lane left three next candidates: prove/extend (C1)/(C2), the
d >= 1 deficit structure, and the Y(X,c) threshold. Checked latest main
(tip 45fd1a34, 07:21Z): no lane is on the corner-row proof (searched
commits for corner row / sharpness proof candidates; recent hits are
older, unrelated topics). K3762 was free (K3761 taken by the 0730z width
lane). Selected the sharpness proof as the highest-value target.

## Route: derive a row recursion, then prove a STRONGER statement

Re-derived the engine move semantics in c-coordinates (c = B - w): all
three move types keep c invariant (stone: w-1/B-1; removal: w-2/B-2 at
y+1; toggle: w fixed at y-1), with the single exception of the engine's
R=0 base case (returns 0 without decomposing). This gives a well-founded
row recursion on (s, y) - the corner row of X needs only corner rows of
s-1 compositions (plus the R=0 special case, which only bites for
B(X) <= 1). Cross-checked against the raw pinned engine: 3,783 cells,
0 bad. NOTE: this corrects the 0520z kit NOTES.md corner-recursion
sketch, which had the children drifting to (c+1, c+2) - in the correct
c-coordinates there is NO drift; the "wedge" difficulty stated there
does not exist. The real difficulty is that the corner row is an
infinite object, resolved by finding its exact closed form.

## Discovery sequence

1. g(X) census (s <= 18, 1,596 comps): g is determined by (max, s, k)
   alone - 0 conflicts.
2. Tabulation suggested: g = sigma if t < 0; 2 if t = 0; 1-sigma if
   t >= 1, where t = 2n - B(X) (the "surplus"). 0 mismatches at s <= 18.
3. Full-row census: the ENTIRE corner row is [1-sigma x t, 2 at y=t,
   sigma forever] for t >= 0, and all-sigma for t < 0. Verified against
   the raw engine (7,859 cells s<=12) and the derived recursion
   (97,356 cells s<=18, plus 43,240 deep-sample cells).
4. Proof by strong induction on s with inner induction on y. The
   induction step reduces to a finite check once the realizability
   lemma (Lemma R) is established: combos with dm=0 (max multiplicity
   >= 2 or all-ones) never realize t >= 0; combo (1,0,0) never realizes
   t < 2; t=-1 only as (n,n) or (1,1), both sigma=0; t=-2 only with
   dm=1. An unrestricted grid FAILS exactly at these unrealizable
   spots (375 failures); the realizability-restricted grid passes
   (G1: 1,312 cases; G2 shift-form covering ALL t >= 1: 38 cases).
   Two tail lemmas (delta >= 3 and t >= 2, delta <= -2) are proved in
   prose and spot-checked (19,744 cases, 0 bad).
5. Two bugs found and fixed during verification: (a) the removal
   child's 2-position in delta-coordinates is delta = 1 (not 2 - it is
   evaluated at y+1 with t_r = t+2); (b) the raw-grid failures were
   initially misread as a contradiction with (C2) - they were grid
   alignment + realizability artifacts; direct engine calls confirmed
   the closed form everywhere.

## Results

- K3762 (status proved): universal corner-row closed form.
- K3760 (C1)+(C2) CONJECTURE -> THEOREM (corollary of K3762). The g
  census, the y=0 witness, the "entire row all-sigma" claim, and
  g in {0,1,2,sigma} are all now proved universally.
- K3757 X8 tower law (sharp iff n >= 2m) and the 2-pile law
  (sharp iff n > b) proved as slices.
- K3759's c=1 threshold: Y(X,1) = t+1 (t>=0) / 0 (t<0), closed form.

## Epistemic status

Universal theorem within pinned engine model 447f639d; the proof is a
complete strong induction (base cases s in {0,1} direct; step by the
realizability-restricted finite grids + two tail lemmas). The machine
layers verify the base cases, the realizability lemma (215,306 comps
s <= 40), the finite grids, and spot-check the tails. The deficit
d(X) for t < 0 (rows c >= 2), the d mod 4 != 3 regularity, and
Y(X,c) for c >= 2 remain OPEN. 11x11 empty board remains out of
jurisdiction (UNKNOWN unchanged). No verdicts consumed. All rows
adoption-pending scratch. WIN/LOSS classification is the chain
owner's exclusive prerogative. check.py / build.py not run
(PC unreachable, scheduled task).

## Next candidates (for later sessions)

- Row_2 (c=2) closed form: would characterize d(X) in {1,2} and possibly
  settle the "no d=3" / d mod 4 != 3 regularity. The same c-invariance
  machinery applies; the row structure is richer (K3759 thresholds).
- Y(X,c) closed form for general c (K3759 X5 table).
- Connect the corner-row 2-position (y = t) to the pile-map programs:
  the "staircase" structures in K3743-K3755 maps should be projections
  of this closed form.
