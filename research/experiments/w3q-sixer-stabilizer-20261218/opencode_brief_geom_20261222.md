# Brief (2026-12-22, round 3): rational-geometric fingerprints of the 36 cubic surfaces over F_2

State: We classified smooth cubic surfaces over F_2 up to F_2-isomorphism: 36 classes,
via the GL_4(F_2)-orbits on the 322,560 smooth cubic forms (K2950).  Data:
output/f2_isomorphism_classes.json (36 orbits: rep = 20-bit form, class C6..C25
(Frobenius class of W(E6)), aut_order = |Stab_{GL4(F2)}(rep)|).

New this round: for each orbit X = {F=0} over F_2 we computed its F_2-rational
geometry:
  - |X(F_2)| (rational points), #F_2-rational lines on X (with the q=2 trap: a
    line is tested on its 5 F_4-points, not its 3 F_2-points),
  - incidence: # rational lines through each rational point,
  - Eckardt points (rational points with 3 rational lines through them),
  - rational tritangent planes: total T from the class function K2946; among them
    SPLIT ones = F_2-planes that are unions of 3 F_2-rational lines
    (stars: 3 concurrent lines = Eckardt centre; triangles: non-concurrent),
    non-split = T - split,
  - # rational sixers (class function),
  - the **tangent-plane profile**: for every rational point P in X(F_2),
        (number of F_2-rational lines of X lying in T_P X,
         number of F_2-rational points of X lying in T_P X),
    as a multiset over P in X(F_2).
  - the Aut_{F_2}(X)-action cycle-type profile on X(F_2).

Results:
  * The tangent-plane profile takes 36 DISTINCT values on the 36 orbits -> a
    complete invariance (intrinsic rational-geometric fingerprint).
  * A point has tangent type (3,7) iff it is an Eckardt point (T_P = star
    tritangent); (3,6) points are the vertices of triangle tritangents
    (3 points per triangle).
  * The unique Aut=720 class C16 (rep 66880 = x0^2x3+x0x3^2+x1^2x2+x1x2^2) has
    constant profile {(3,7):15}: all 15 rational points are Eckardt, 15 rational
    lines, 15 split tritangent planes (all stars), 30 rational sixers.
  * Fermat class C17 (aut 48): 7 points, 3 lines, 1 Eckardt point, profile
    {(3,7):1, (1,3):6}; T=7 (1 split star + 6 non-split).
  * Eckardt counts: 0 for 29 orbits, 1 for 4, 2 for 1, 4 for 1, 15 for 1.
    Split tritangents: 0 for 28, 1 for 4, 2 for 2, 6 for 1, 15 for 1.
    Non-split rational tritangents: 0 for 11, 1 for 15, 2 for 2, 3 for 6, 6 for 1,
    9 for 1.
  * The Eckardt count and split type are NOT class functions: they separate some
    (class, |Aut|) collisions (C7: aut 2 has 0 Eckardt vs aut 4,12 have 1;
    C18: aut 2 has 1 vs aut 16 has 2), but many collisions remain.  Separation
    counts over the 36 orbits: class alone 18; class+Aut order 30;
    class+Aut still fuzzy for C13/C14/C15/C20; the tangent profile gives 36.

QUESTIONS:
1. Is this tangent-plane-profile complete invariant a reasonable/known kind of
   statement for finite-geometric classification of cubic surfaces over F_2?
   Any red flag in the definitions or in the use of |Aut|/class functions?
2. What is the geometric meaning of the tangent type (a,b): e.g. (3,7)=Eckardt,
   (3,6)=triangle vertex, (1,5),(1,4),(1,3), (0,k)?  What does "#points of X(F_2)
   in T_P X" measure, and are there classical names (e.g. tangent plane section
   types)?  Could the 36 profiles be matched to the 36 Dickson/Karaoglu normal
   forms?
3. Given the 36-class census + tangent profiles + Aut structures, what is the
   most interesting next computation/question (e.g. base change to F_4, twists,
   separating geometric models, relation to the 25 W(E6) classes, ...)?  Keep it
   concrete and feasible.
Be critical and concise.
