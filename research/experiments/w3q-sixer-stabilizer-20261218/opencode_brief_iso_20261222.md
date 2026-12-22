# Brief (2026-12-22, round 2): isomorphism classes of smooth cubic surfaces over F_2

We have the exact distribution of Frobenius classes of smooth cubic surfaces over
F_q: Pr[C](q) = |C| P_C(q) / (51840 q^4), C = 25 conjugacy classes of W(E6),
P_C from Das (arXiv:2002.11183, Table 1).  Verified against censuses at q=2..5, etc.

New computation this round (q=2).  All 2^20 = 1,048,575 nonzero cubic forms over F_2
were enumerated (20 coefficients in a fixed monomial order).  For each form:
  * compute #X(F_2), #X(F_4), #X(F_8), #X(F_16) and the trace vector
    t_k = (#X(F_{2^k}) - 1 - 2^{2k})/2^k;
  * if (t1,t2,t3,t4) is not one of the 25 class keys -> not smooth;
  * CAUTION: matching a class key is NOT sufficient: 515,895 forms match a key but
    only 322,560 are smooth (K2912: #smooth = |GL4(F2)|*2^4 = 322,560).
    193,335 key-matching forms were singular: their four partial derivatives have a
    common zero over F_2 (192,375) or F_8 (960); none over F_4 or F_16.  So a form
    is smooth iff it matches a key and has no common projective zero of the
    partials over F_2, F_4, F_8, F_16.  (Smooth forms have no singular point in any
    extension, and #smooth = 322,560 = size of this set.)
  * The 322,560 smooth forms' per-class counts equal (7/18)|C|P_C(2) exactly.

Then GL_4(F_2) = PGL_4(F_2) (order 20160) acts on the 20-dim space of cubic forms
by x -> M x; orbits = F_2-isomorphism classes of cubic surfaces.  Result:

  * 36 isomorphism classes.
  * Aut orders: 1(x9), 2(x10), 4(x4), 5(x1), 6(x2), 12(x2), 16(x1), 18(x2),
    24(x2), 48(x2), 720(x1).
  * per-class #iso: C6:1, C7:3, C8:2, C11:1, C12:1, C13:4, C14:2, C15:2, C16:1,
    C17:1, C18:2, C19:1, C20:6, C21:1, C22:2, C23:2, C24:2, C25:2; C1-C5,C9,C10:0.
  * mass formula: sum_{orbits in C} 1/|Aut| = |C|P_C(2)/51840 holds for all 25
    classes; total mass = 16 = 2^4.
  * independent checks: (a) direct stabilizer count |Stab(rep)| = 20160/orbit_size
    for all 36 reps; (b) Burnside: (1/20160) sum_g #(smooth forms fixed by g) = 36
    (fixed smooth forms total 725,760), computed from fixed subspaces of all 20160
    group elements; (c) Burnside over ALL forms gives 142 orbits (36 smooth
    + 106 singular).

QUESTIONS:
1. Is "36 isomorphism classes of smooth cubic surfaces over F_2" plausible /
   known?  Have you seen a published count (e.g. tables of cubic surfaces over
   small fields, Loughran-Trepalin, Betten, ...)?  Any obvious red flag?
2. Are there pitfalls in identifying GL_4(F_2)-orbits of forms with isomorphism
   classes of smooth cubic surfaces (e.g. is every isomorphism induced by PGL_4)?
   Does "Aut" here (stabilizer in PGL_4(F_2)) equal the full F_2-automorphism
   group of the surface?
3. The largest automorphism group is 720, for the unique orbit in class C16
   (order 2, trace t=5, 15 F_2-points, cycle type on 27 lines 2^6 1^15).
   Can you guess/structure what group it is (S6? something else)?  More
   generally: what is a sensible next computation or question from this
   isomorphism-class census?
Be concrete, critical, and concise.
