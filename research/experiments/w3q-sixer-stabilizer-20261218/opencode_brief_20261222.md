# Brief (2026-12-22): field of definition of Frobenius classes of cubic surfaces

We work over F_q (q = p^f, q != 3) with smooth cubic surfaces X in P^3. Facts we
established (all computational, in this repo):

- The Frobenius classes are the 25 conjugacy classes C of W(E6) (order 51840).
  A class C is determined by (t1,t2,t3,t4), where t_k = Tr(U^k | NS) and
  #X(F_{q^k}) = 1 + q^{2k} + q^k t_k.
- Exact finite-q distribution (Das, arXiv:2002.11183, Thm 1.1 / Table 1; checked
  against the arXiv ar5iv HTML):
      Pr[C](q) = |C| P_C(q) / (51840 q^4),   P_C(q) = q^4 + a_C q^3 + b_C q^2 + c_C q + d_C,
  for uniformly random smooth cubic forms.  (Sum check: sum_C |C| P_C(q) = 51840 q^4.)
- Density of class C is |C|/51840 * (1 + a_C/q + O(q^-2)); size-proportional is only
  the leading term.
- We measured census distributions at q = 2,3,4,5 (19 buckets by (t1,t2)), trace at
  q = 2..5,7,11,13,17,19,23, plus class-level tests at q=2 (25 classes), q=3,4,5.
  All consistent with the formula.
- All 25 classes have explicit witness cubics: F2 18, F3 4, F4 1 (Fermat), F5 1,
  F9 1.  (Witness table in output/witness_table.json.)
- S6 = stabiliser of a sixer: the 11 S6 classes are exactly the classes fixing at
  least one of the 72 sixers (K2945).  45 tritangent planes do not characterise S6
  (K2946).

Now look at P_C(q) at small q.  Zeros occur:
- q=2: 7 classes: C1 (identity, size 1), C2 (size 270, t=3), C3 (size 45, t=-1),
  C4 (size 540, t=3), C5 (size 3240, t=1), C9 (size 480, t=1), C10 (size 1440, t=-1).
- q=3: 3 classes: C1, C2, C3.
- q=5: 1 class: C1 only.
- q=4: none.  q >= 7: none (need to verify positivity for all q>=7).
- For C1: P_C1(q) = (q-2)(q-3)(q-5)^2.

Consequences we want to state:
(1) For q != 3 (prime power), a class C occurs over F_q  <=>  P_C(q) > 0.
(2) Therefore: q=2: 18 classes occur (7 missing); q=3: 22 occur (C1,C2,C3 missing);
    q=4: all 25 occur; q=5: 24 occur (C1 missing); q>=7: all 25 occur.
(3) Minimal field of definition per class: 18 classes at q=2; C4,C5,C9,C10 at q=3;
    C1,C2,C3 at q=4.
(4) A smooth cubic surface over F_q with all 27 lines rational (split cubic surface,
    i.e. class C1) exists iff q = 4 or q >= 7.  Via the sixer contraction this is
    equivalent to: a 6-arc in PG(2,q) not contained in a conic exists iff q=4 or q>=7.
    For q=5, every 6-arc is a conic (Segre: (q+1)-arcs in PG(2,q), q odd, are conics);
    for q=2,3 maximum arc size is < 6.  For q=4 a hyperoval (6-arc) is not a conic.
(5) Count: the number of projective smooth cubic forms with Frob class C is
    |PGL_4(F_q)| * (|C|/51840) * P_C(q).  For C1 this is
    |PGL_4(F_q)| * (q-2)(q-3)(q-5)^2 / 51840.

We are also finding explicit witnesses over the minimal fields: the C2 witness over
F_4 is the base change of the F_2 witness of C18 (order 4, trace 3: its square is C2),
and an F_4 witness for C3 is being searched (Pr = 45*2/(51840*256) = 6.78e-6).

QUESTIONS:
1. Is (1) a valid consequence of the exact formula?  Any subtlety (q=3 excluded;
   smoothness; "occurrence" meaning existence of a smooth cubic surface over F_q
   with that Frobenius class; not just of a form)?
2. Is the "split cubic exists iff q=4 or q>=7" statement correct?  Is the link to
   Segre's theorem on arcs right?  Anything wrong with q=4 / q=7,8,9?
3. What is a genuinely NEW research question or direction that this suggests beyond
   the distribution/existence results above?  Give 2-3 concrete, feasible ideas
   (within a few hours of computation), ranked by novelty x feasibility.
   Think about: 27 lines / sixers / tritangent planes, Galois actions, zeta
   functions, moduli of cubic surfaces, del Pezzo surfaces, finite geometry of arcs,
   other Frobenius-class invariants.  Be specific and critical.
