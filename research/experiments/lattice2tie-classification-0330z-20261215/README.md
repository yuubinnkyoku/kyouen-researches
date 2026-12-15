# LATTICE-2TIE-CLASSIFICATION kit (K2374): the unrestricted-lattice
# exact 2-tie trichotomy

Closes the THIGH line (K2366/K2368/K2369/K2371/K2372/K2373) at the
lattice level with a complete classification.

## Framework (K2364)

Pair {q1, q2}, d = q2 - q1, v = perp(d), A_p = (p-q1).(p-q2),
B_p = v.(p-q1), phi_lam(p) = A_p - 2*lam*B_p (= |p-s|^2 - R^2, the
witness circle through q1, q2 at parameter lam). EXACT 2-TIE at lam:
phi_lam >= 0 on Z^2 with equality EXACTLY on {q1, q2}. Admissible lam
form the open band (T_minus_lat, T_plus_lat) = (-T_plus, T_plus).

## Theorems (hand proofs; machine-checked here)

* TRICHOTOMY (from the K2372/K2373 closed forms):
  - T_plus_lat > 0 iff d in {+/-(1,0), (0,+-1)} (value 1/2);
  - T_plus_lat = 0 iff d in {(+-1,+-1)} (g=1, d2=2, sigma_1=1 forced)
    or d in {+/-(2,0), (0,+-2)} (g=2, d'2=1);
  - T_plus_lat < 0 otherwise.
  g=1: T_plus = (1 - sigma_1*(d2 - sigma_1))/(2*d2); sigma_1 = 0 iff
  d2 = 1 (K2372 TIE-ONLY-UNIT); product = 1 iff sigma_1 = 1, d2 = 2;
  otherwise product >= 2. g >= 2: K2373 BAND-EMPTY-G2.
* LATTICE-2TIE-CLASS: an exact 2-tie exists on the unrestricted
  lattice IFF d is an axis unit vector; the admissible band is
  (-1/2, 1/2). If T_plus < 0, EVERY lam has a strictly-inside lattice
  point (lam > T_plus -> binder; lam <= T_plus < T_minus -> reflected
  binder). If T_plus = 0: g=1 diagonals have phi_0 = A >= 0 with a
  4-way tie on the circle (a(a-1) + b(b-1) >= 0); g=2 axis doubles
  have the midrow killer u = d/2 with B = 0, A = -1 strictly inside
  EVERY circle (K2368's midrow insight as the sharp boundary case).
* Hence TIEDIR(Z^2) = TIEDIR2(Z^2) = {+(1,0), -(1,0), +(0,1), -(0,1)}
  (K2362's definitions): the unrestricted lattice is the minimal
  tie-direction set. Every other tie direction -- the diagonals of
  TIEDIR(H1), the (1,2) of TIEDIR(H2), the metallic families -- is
  intrinsically a DOMAIN phenomenon: the domain must exclude the
  binder/midrow/reflection points that violate the lattice level.
* COR-BOARD-220: on the 11x11 board the lattice-admissible pairs are
  exactly the 220 axis-adjacent pairs, matching K2367 B1's census of
  nonempty board bands. Board trichotomy counts (d normalized):
  220 POS / 398 ZERO / 6642 NEG; g >= 2: 2768, g = 1: 4492 (both
  match K2367 B1's published numbers).

## Verification (this kit)

* part A: trichotomy census over ALL d with |dx|,|dy| <= 8 (288 ds):
  POS 4 / ZERO 8 / NEG 276, values and membership as predicted; g=1
  NEG pairs satisfy sigma_1*(d2-sigma_1) >= 2 and the closed form.
* part B: admissibility brute (32 pairs x 13 lams, box scan of
  phi_lam): POS pairs give exact 2-tie exactly on lam in (-1/2, 1/2)
  (zeros == {q1, q2}, no inside points), 3-way at lam = +-1/2,
  inside points outside; ZERO g=1 diagonals: lam=0 has no inside but
  >= 4 zeros (binders + reflections on the circle); ZERO g=2 axis
  doubles: midrow killer strictly inside at EVERY lam; NEG pairs:
  inside point at every lam, and the PREDICTED violator (binder for
  lam > T_plus, reflected binder otherwise) is in the box with
  phi < 0 and B != 0.
* part C: 11x11 board cross-walk: 7260 pairs classified; 220 POS ==
  the axis-adjacent pairs (exact set equality with the board graph);
  398 ZERO / 6642 NEG; g >= 2 == 2768 and g == 1 == 4492, both
  matching K2367 B1's published census.

LATTICE2TIE_OK checks=2513 failures=0, 3 runs byte-identical
(status line, JSON, stderr sha256 equal), ~1.4 s/run.

## Dev disclosure

Two expectation bugs during development, both caught by the kit
itself before any passing run (no false PASS):
1. The g=2 ZERO class (axis doubles) was expected to admit lam=0
   with a 4-way tie, but the midrow killer (B=0, A=-1) is strictly
   inside EVERY circle -- phi_lam(midrow) = -1 for all lam. The
   trichotomy statement itself is unaffected (no exact 2-tie either
   way); the part-B expectation was corrected and the midrow fact
   is now asserted explicitly.
2. Board expected counts used unnormalized d (796); with d
   normalized per unordered pair the ZERO class on the board is
   exactly {(1,1),(1,-1),(2,0),(0,2)} x their counts = 398.
