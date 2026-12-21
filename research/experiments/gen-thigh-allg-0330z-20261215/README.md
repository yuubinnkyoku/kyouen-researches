# GEN-THIGH kit (K2373): lattice-wide band edges for ALL pairs, any g >= 1

Settles K2372 next-task (a): the g >= 2 lattice-level closed form, and
unifies it with K2372 (g = 1) into ONE formula valid for every pair
{q1, q1+d} with d != 0.

## Theorem (hand proof; identities and finite instances machine-checked)

Let g = gcd(d) >= 1, dg = d/g (primitive), vg = perp(dg), d2g = |dg|^2,
d2 = |d|^2 = g^2 d2g. Let w be any solution of vg.w = 1 (extended
Euclid), sigma_1 = (w.dg) mod d2g in [0, d2g), rho = sigma_1/d2g,
delta_1 = dist(rho - g/2, Z). Then:

  **T_plus_lat = [1/d2g - d2/4 + d2g*delta_1^2] / (2g)**,
  T_minus_lat = -T_plus_lat, binder = q1 + w + s1*dg
  (s1 = nearest integer(s) to g/2 - rho; two-way tie iff delta_1 = 1/2).

Row analysis: rows are t' = vg.u in Z (B = g*t'), points on row t' are
u = t'*w + s*dg, and A(u) = d2g*(s - s*)^2 + t'^2/d2g - d2/4 with
s* = g/2 - t'*(w.dg)/d2g. For g >= 2 every row t' >= 2 loses STRICTLY
to row 1:

  A_min(t') - t'*A_min(1) = (t'^2-t')/d2g + (t'-1)*d2/4
                            + d2g*(delta(t')^2 - t'*delta_1^2)
                          >= d2g*(3t'-4)/4 > 0   (t' >= 2, g >= 2)

using delta(t')^2 >= 0 and t'*delta_1^2 <= t'/4. The Kronecker-type
diophantine structure feared in K2372(a) is NOT needed: the (t'-1)*d2/4
term dominates. For g = 1 the same statement is exactly K2372's Diff
identity, and the formula reduces to K2372's
(1/d2 - d2*rho*(1-rho))/2 verbatim (delta_1 = |rho - 1/2|).

## Corollaries

* TIE-CLASS-ALLG: two-way tie iff (g odd AND d2g = 1) or
  (g even AND d2g = 2). g = 1 recovers TIE-ONLY-UNIT. New-part proof:
  g odd needs sigma_1 = 0, i.e. rho = 0 for the primitive pair (0, dg),
  i.e. d2g = 1 by K2372; g even needs sigma_1 = d2g/2, and then
  2w = dg + (2/d2g)*vg in the orthogonal frame forces d2g | 2, excluding
  d2g = 1 (sigma_1 = 1/2 not integral), so d2g = 2 with rho = 1/2.
* BAND-EMPTY-G2: for g >= 2, T_plus_lat <= 0, with equality exactly for
  d in {+/-(2,0), +/-(0,2)}. So the lattice-wide band
  (T_minus_lat, T_plus_lat) = (-T_plus_lat, T_plus_lat) is EMPTY for
  every g >= 2 pair. Scope note: domain bands are supersets of the
  lattice band (T_plus(D) >= T_plus_lat, T_minus(D) <= T_minus_lat),
  so lattice emptiness does NOT by itself imply domain emptiness;
  K2368 BBOX-EMPTY's midrow killers remain the right tool for
  domains. Both levels are empty for bbox domains, and the lattice
  level is now closed for every pair.
* d = (2,0): T_plus_lat = 0, binder q1 + (1,1), exactly as predicted
  in K2372(a).

## Verification (this kit)

* scripts/gen_thigh.py: stdlib only, no floats (Fraction only),
  deterministic (LCG seed 20261215).
* part A: row membership, row quadratic decomposition (exact, all
  s in a window, t' <= 6), sigma homomorphism, dist(s*,Z) identity,
  reflection symmetry u -> d-u, label-swap invariance
  (pair {q2, q2-d}: same T_plus, binder = reflected binder in world
  coords).
* part B: exact row minima t' = 1..16 vs closed form; strict gap
  gap = rowmin(t') - t'*A_min(1) > 0 for t' >= 2 (all g), and the
  quantitative bound gap >= d2g*(3t'-4)/4 for g >= 2.
* part C: row-1 argmin set, tie iff delta_1 = 1/2 iff classification,
  binder A/B values, reflected binder f = -T_plus.
* part D: census over ALL d with |dx|,|dy| <= 6 (168 pairs): tie
  classification (24 ties, exactly the predicted ds), TIE-ONLY-UNIT
  for the g = 1 subset, band-empty census (T_plus <= 0 for all
  g >= 2, zeros exactly the 4 axis doubles).
* part E: brute-force box (208 g >= 2 pairs, 73601 points, 0 skipped):
  every scanned point satisfies f >= T_plus (B > 0) / f <= -T_plus
  (B < 0) by integer cross-multiplication; box min = T_plus attained
  exactly at the predicted binder set; box max = -T_plus at the
  reflected binders; second min/max strictly beyond.
* part F: g = 1 unification: 100 random primitive pairs, the new
  formula equals K2372's (|u1|^2 - sigma_1)/2 and the binder sets
  coincide (u1 = the canonical K2372 solution).
* Independent throwaway cross-check (not part of the kit): big-window
  brute (R up to 40) on 9 instances incl. all tie families and
  d = (10,4): min/max/argmin all match the closed form.

GENTHIGH_OK checks=148416 failures=0, 3 runs byte-identical
(status line, JSON, stderr sha256 equal), ~0.35 s/run.

## Dev disclosure

One bug during development, caught by the kit itself before any
passing run: the label-swap binder check compared OFFSET sets from
different frames (q1 vs q2); fixed to compare world-coordinate sets.
No false PASS at any point (the check failed loudly on every pair).
