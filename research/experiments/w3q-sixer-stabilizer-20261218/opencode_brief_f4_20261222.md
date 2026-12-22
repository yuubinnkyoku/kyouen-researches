# Brief (2026-12-22, round 4): F_2 -> F_4 base change of the 36 cubic-surface classes

State: 36 F_2-isomorphism classes of smooth cubic surfaces (K2950, GL_4(F_2)-orbits on the
322,560 smooth forms), with a complete rational-geometric invariant at q=2 (K2952:
tangent-plane profile, 36 distinct values).

New this round: base-change the 36 representatives to F_4 (same integer coefficients,
0/1).  Facts computed:

* F_4-Frobenius of a base-changed surface = g^2 if g is its F_2-Frobenius; the F_4
  class is the square class.  36 orbits map to 10 square classes with sizes:
  C1:2 (C16,C17), C2:3, C4:6, C6:7, C8:2, C9:4, C11:2, C12:4, C14:2, C15:4.
* F_4-rational geometry for each base change: #X(F4)=17+4 t2; #F4-rational lines =
  #points fixed by g^2 on the 27 lines (= #1-cycles + 2*#2-cycles of the 27-line cycle
  type) -- verified by enumerating the 357 lines of PG(3,4); F_4 tangent profile
  (multiset over P in X(F4) of (#F4-lines in T_P X, #F4-points in T_P X));
  F_4-Eckardt (3 F4-lines).
* The F_4 tangent profile takes only 24 distinct values on the 36 base changes
  (10 collision groups: nine 2-groups and one 4-group) -> NOT complete at q=4.
* Isomorphism search F_4 between base changes:
  - 9 collision groups are F_4-isomorphic: eight pairs and one 4-group
    {66912,66913,66920,66921} (C6,C7,C7,C8).  Most isomorphisms are simple
    transvections over F4: e.g. x0 -> x0 + 2 x3 or x0 -> x0 + 2 x2; two were found
    by exhaustive frame search: 66912 -> 66920 and 66882 -> 66891.
  - the remaining collision pair {73248 (C15 class, aut_F2=1), 73250 (C25 class,
    aut_F2=1)} is NOT F_4-isomorphic: x has 25 F4-points and the exhaustive frame
    search over all 303,600 ordered 4-tuples of them (with 81 diagonal scalings)
    found no M with T(Mx)=lam S(x).
* Therefore the 36 F_2 classes base-change to 25 F_4-isomorphism classes:
  9 merged groups (one of size 4, eight of size 2) and 16 singletons.
* C16,C17 both base-change to the split class C1: over F4 Fermat has Aut=25920
  (Vikulova), C1 has mass |C1|P_C1(4)/51840 = 2/51840 = 1/25920 -> C1 is a single
  F4-class (Fermat).  Explicitly: transvection x0->x0+2x3 maps 66880 to 66881.
  F4 profile of both: {(3,13):45}: 45 F4-points, 27 lines, all 45 points Eckardt
  (3 F4-lines in T_P, 13 F4-points in T_P).
* Frame-search method: pick a basis P0..P3 from X_S(F4); any isom maps it to an
  ordered independent 4-tuple Q of X_T(F4) plus diagonal scalings c in (F4*)^4:
  M=[c_i Q_i][P_i]^{-1}; filter 3 more points of X_S(F4); final check T(Mx)=lam S(x)
  on coefficients and all 85 points.

QUESTIONS:
1. Any red flag in the method (exhaustiveness of frame search, F4 Frobenius =
   square, mass argument for C1, Aut_F4(Fermat)=25920)?  Is "36 F2 classes -> 25 F4
   classes" a reasonable statement, and is the failure of the tangent profile to be
   complete at q=4 (pair 73248/73250) plausible?
2. Known literature on isomorphism classes of smooth cubic surfaces over F_4
   (Dickson/Karaoglu/Betten) -- do you recall counts?  (We could not check.)
3. What next: e.g. F_8, F_16 base change; geometric distinction of the pair
   73248/73250 (why equal F4 tangent profile but non-isomorphic: what invariant
   separates them?); twist census via Aut_{Fbar}; anything else?
Be critical and concise.
