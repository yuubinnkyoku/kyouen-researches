# Brief (2026-12-22, round 5): F_2 -> F_8 base change of the 36 cubic-surface classes

State: 36 F_2-isomorphism classes of smooth cubic surfaces (K2950).  Base change to F_4:
36 -> 25 F_4-isomorphism classes, with 9 merged groups (explicit isomorphisms) and the
unique profile-equal non-isomorphic pair {73248, 73250} separated by the 2-point tangent
invariant (K2953).

New this round: base change to F_8 (same 0/1 coefficients).  F_8-Frobenius = g^3.
PG(3,8) has 585 points and 4745 lines.  Computed for all 36 reps:
  #X(F8) = 65 + 8 t3 (verified); #F8-lines = #1-cycles + 3*#3-cycles of the 27-line
  type (verified by enumerating 4745 lines); F8-Eckardt; F8 tangent profile; F8
  2-point tangent-plane invariant.

Results:
* F_8-Frobenius classes: 12 (sizes: 2x6, 3x2, 4x3, 6x1): C1:2 [66912,67195],
  C2:2, C3:4, C4:4, C11:2, C15:2, C16:4 [66880,67144,68173,69968],
  C17:3 [66881,67145,68169], C18:2, C19:3, C20:6, C25:2.
* F8 tangent profile: 30 distinct values, 5 collision groups:
  {66912,67195} (27 lines, 13 F8-Eckardt each, profile {(3,24):96,(3,25):13,(1,17):12}),
  {66913,67194}, {66880,67144,69968} (15 lines, 15 Eckardt),
  {66881,67145}, {66891,69969}.
* F8 2-point tangent invariant: same 30 values (no refinement; same collision groups).
* F8-Eckardt histogram {0:18, 1:11, 2:1, 3:1, 13:2, 15:3};
  F8-lines histogram {0:4, 1:9, 2:2, 3:11, 5:2, 7:2, 15:4, 27:2}.
* F4-isomorphism does NOT pass to F8 (F4 is not a subfield of F8): all nine F4-merged
  groups have distinct F8 tangent profiles (e.g. 66912 vs 66913: #X(F8)=121 vs 57,
  F8-Frobenius classes C1 vs C3).  Conversely the 5 F8-profile collisions lie between
  F4-distinct classes.  So the F4- and F8-isomorphism relations among the 36 classes
  share no nontrivial pair.
* Only 66912 (C6) and 67195 (C11) have 27 F8-lines (cube -> identity class C1);
  mass_C1(8)=|C1|P_C1(8)/51840 = 270/51840 = 1/192.
* "At least 30 F8-isomorphism classes among the 36" (30 distinct invariant values).
  Whether the 5 collision groups are actually F8-isomorphic is open (frame search
  over 57-121 F8-points is infeasible in our Python implementation).

QUESTIONS:
1. Red flags / interpretation.  In particular: (a) is it correct that F4-isomorphism
   does not imply F8-isomorphism (F4 not a subfield of F8; compositum F64)?  (b) Is
   the claim "F8 split class has 13 Eckardt points and (if unique) Aut_F8=192,
   mass_C1(8)=1/192" consistent with Betten-Karaoglu / literature on split cubic
   surfaces over F8?  (c) can the 5 collision groups be F8-isomorphic at all, and what
   cheap invariant could separate/confirm them (e.g. F8 27-line configuration,
   tritangent data)?  Note 66912 and 67195 both have 27 F8-lines.
2. What is the most interesting next computation (F16? twist/descent? Aut_F8? the
   pair 73248/73250? Dickson/Karaoglu matching?)?
3. Any known literature on q=8 cubic-surface counts / F8 split classification?
Be critical and concise.
