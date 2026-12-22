# Brief (2026-12-22, round 6): F_8-isomorphism classes resolved: exactly 30

State: 36 F2-isomorphism classes (K2950).  F4 base change: 25 F4-classes (K2953,
explicit isomorphisms + 2-point invariant for the one non-isomorphic pair).
F8 base change (K2954): F8-Frobenius = g^3 -> 12 Frobenius classes; F8 tangent profile
(30 values, 5 collision groups); F8 2-point invariant same 30 values; F4-isomorphism
does NOT pass to F8 (F4 not a subfield; all 9 F4-merged groups split at F8).

New this round (K2955): we resolved the 5 F8-profile collision groups by
**structured frame searches** restricted by F8-rational geometry:
  * eck4: basis = 4 independent F8-Eckardt points; Q from F8-Eckardt points.
    (group {66880,67144,69968}, 15 Eckardt, 15 F8-lines)
  * H_out: unique Eckardt point E; H = tangent plane at E = union of 3 lines
    (25 pts); basis = E, point on line1, point on line2, point outside H.
    (groups {66913,67194}, {66881,67145})
  * line_type: unique F8-line L; on L: 3 points of tangent type (1,9), 6 of (1,17);
    48 off-line points (0,9); basis from 2 type-(1,9) line points + 2 off-line.
    (group {66891,69969})
  * G1_plane: split surface (27 F8-lines): all 13 Eckardt points lie in a plane H;
    H cap X = 3 lines through a centre C (25 pts); 96 points outside H;
    basis = C, point on line1, point on line2, point outside H.
    (group {66912,67195})
Each search enumerates M = [c_i Q_i][P_i]^{-1} (c0=1) with a 3-point filter and a
coefficient check; all 6 found isomorphisms were verified by
Fval(T, M p) = lambda * Fval(S, p) for all 585 points of PG(3,8) (homogeneous check;
normalising M p would multiply by s^3 != 1 over F8 - a bug fixed during the round).
Result: 5 merged groups (one triple {66880,67144,69968}, four pairs) + 25 singletons
= **exactly 30 F8-isomorphism classes**; 30 F8 tangent-profile values = 30 classes,
so the F8 tangent profile is complete on these 30 classes.  F4- and F8-isomorphism
relations now have counterexamples both ways (F4-iso not F8-iso: 66912/66913;
F8-iso not F4-iso: 66912/67195) -> incomparable.

QUESTIONS:
1. Red flags: is the structured-search completeness argument sound (basis from
   geometry, candidate set forced by invariants)?  Anything wrong with "exactly 30"
   or with the claim that the F8 tangent profile is complete here?  (30 profiles =
   30 classes, and no pair with different profile can be isomorphic.)
2. Does this match literature (Karaoglu 2021 reports 20 "types" for F8, not
   isomorphism classes; Betten-Karaoglu split q=8: 1 class 13 Eckardt)?
3. Next: F16 base change (power[4]: 36 -> 7 F16-Frobenius classes; PG(3,16) 4369
   points, 70161 lines), Aut_F8 order, twist/descent, or something else?  Keep it
   concrete and feasible.
Be critical and concise.
