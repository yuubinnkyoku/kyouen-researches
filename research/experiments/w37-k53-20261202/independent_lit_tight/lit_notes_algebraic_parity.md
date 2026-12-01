# Independent literature check: algebraic / parity side of m-ovoids of W(3,q)

Task: K1516 companion. Question: can the algebraic/parity side decide m=3, q=7 (i.e. forbid odd m)?
Session: 2026-12-02. Method: web_search / web_fetch only; no PDFs or HTML stored (fetch refused `application/pdf`).
Access limitation: Springer/ScienceDirect PDF and full text are paywalled (HTTP 403) in this session.
Everything below marked VERBATIM was copied from a fetched page or a search-result snippet of the
abstract page; everything marked INFERENCE is my own reasoning and must be re-checked before use.

---

## 0. Headline: the premise "odd m is the obstruction" is FALSE

VERBATIM (Combinatorica abstract, Bamberg–Law–Penttila 2009):
> "In particular, we construct m-ovoids of W(3, q), q odd, for all even m; we construct
> (q+1)/2-ovoids of W(3, q) for q odd; and we give a lower bound on m for m-ovoids of H(4, q^2)."

VERBATIM (Cossidente–Culbert–Ebert–Marino, FFA 2008 abstract):
> "We show that the generalized quadrangle W_3(q) for odd q has exponentially many
> 1/2(q+1)-ovoids, thus implying that the generalized quadrangle Q(4,q) has exponentially many
> hemisystems for odd q. For q even, we show that W_3(q) has m-ovoids for all integers m, 1 <= m <= q."

CONSEQUENCE (certain): for q = 1 mod 4, (q+1)/2 is ODD. So W(3,q) has m-ovoids with odd m > 1 for
infinitely many q, namely m = (q+1)/2:
  q=5 -> m=3, q=9 -> m=5, q=13 -> m=7, q=17 -> m=9, ...
So there is no "odd m" obstruction, and no theorem of the form "odd m > 1 impossible in W(3,q)".

RE-READING OF OUR OWN q=5 RESULT (important): at q=5, m=3 = (q+1)/2. Hence our 605,800,000
3-ovoids of W(3,5) are exactly the hemisystems of W(3,5), whose EXISTENCE (indeed "exponentially
many") is Cossidente–Culbert–Ebert–Marino 2008. Our novelty at q=5 can only be the exact count and
the completeness of the classification, not existence.
For q=7: (q+1)/2 = 4 (even, covered by BLP "all even m"), so m=3 is neither even nor (q+1)/2.
INFERENCE: the only conjecture shape compatible with all known constructions is
  "m-ovoids of W(3,q) exist only for m even, m=1 (q even only), or m=(q+1)/2"
which allows 3-ovoids at q=5 (3=(q+1)/2) and forbids m=3 at q=7 (4=(q+1)/2), m=3 at q=9 (5), etc.
This matches the parent's framing exactly. I could NOT read BLP Q9.1 to confirm it is stated this way
(see §6).

---

## 1. THAS: no ovoid in W(3,q) for odd q — reference found, argument NOT verified

Original reference (as cited by Ceria–Pavese as [16]):
  J. A. Thas, "Ovoids and spreads of finite classical polar spaces",
  Geom. Dedicata 10 (1981) 135–143. doi:10.1007/BF01447417
  https://link.springer.com/article/10.1007/BF01447417

VERBATIM (Ceria–Pavese, arXiv:2207.01128, §1):
> "The case m=1 was studied by J. Thas who proved that W(2n+1,q) has a 1-ovoid if and only if
> n=1 and q is even [16]."

VERBATIM (De Beule–Mannaert–Smaldore, arXiv:2305.06285v2, Remark 1.3):
> "However, it is well known that W(3,q) has ovoids if and only if q is even, see e.g. [17]."

VERBATIM (Wikipedia, "Ovoid (polar space)", symplectic section):
> "An ovoid of W_{2n-1}(q) ... would contain q^n+1 points. However it only has an ovoid if and only
> n=2 and q is even."

STATUS OF THE ARGUMENT: not obtained. The 1981 paper is paywalled; the fetch of the Ghent/Bamberg PDF
copy of the BLP papers returned `unsupported content type "application/pdf"`, and ScienceDirect
returned HTTP 403. I therefore cannot quote the parity step. What I can state rigorously (derived, not
quoted) is only the standard first step, and it is NOT parity-sensitive:
  - rank 2 => generators are lines, so an ovoid meets every line in exactly 1 point, |O| = q^2+1;
  - for P in O, O ∩ P^perp = {P}: if Q in O ∩ P^perp then PQ is totally isotropic, so the line PQ
    carries two points of O, contradicting "exactly one".
  - q odd => |O| = q^2+1 is even, q even => |O| is odd: a parity difference in the SIZE, but no
    immediate contradiction from it.
INFERENCE: the parity-sensitivity in Thas's theorem is a duality/spread phenomenon rather than a mod-2
count: for q even W(3,q) ≅ Q(4,q) and the classical (parabolic-section) ovoid exists; for q odd the
ovoid/spread duality of W(3,q) degenerates (W(3,q) has spreads for odd q but no ovoids). DO NOT put
this inference into a K item as "Thas's argument" without the primary text: the honest statement is
"Thas 1981, statement verified through three independent secondary sources; argument not verified".
Extension to m-ovoids: no source found that extends Thas's argument to m>1; the m>1 statements in the
literature are the different (spectral, p-rank, modular) techniques of §2–§3, all of which are vacuous
or inapplicable at rank 2 (§2, §3).

---

## 2. TIGHT SETS: the BLP structure theory, and why it does not bite at rank 2

BLP, "Tight sets and m-ovoids of generalised quadrangles", Combinatorica 29(1) (2009) 1–17.
  https://link.springer.com/article/10.1007/s00493-009-2179-x  (also dl.acm.org/doi/abs/10.1007/s00493-009-2179-x)

VERBATIM (abstract):
> "The concept of a tight set of points of a generalised quadrangle was introduced by S. E. Payne in
> 1987, and that of an m-ovoid of a generalised quadrangle was introduced by J. A. Thas in 1989, and
> we unify these two concepts by defining intriguing sets of points. We prove that every intriguing set
> of points in a generalised quadrangle is an m-ovoid or a tight set, and we state an intersection
> result concerning these objects."

BLP, "Tight sets and m-ovoids of finite polar spaces", JCTA 114 (2007) 1293–1314.
  https://www.sciencedirect.com/science/article/pii/S0097316507000209

VERBATIM (ScienceDirect abstract/snippet):
> "Moreover, it was shown that an m-ovoid and an i-tight set of a common generalised quadrangle
> intersect in mi points."

VERBATIM (same abstract, on the rank-2 → higher-rank step):
> "These results yielded new proofs of old results, and in this paper, we study the natural analogue of
> intriguing sets in finite polar spaces of higher rank."

BEARING ON "3-ovoid of W(3,7)": the only usable-looking lever is the intersection theorem
|O ∩ T| = m·i for an m-ovoid O and an i-tight set T. It is an *identity*, not an inequality, so it can
forbid m only if one exhibits a tight set T with |T| < m·i, or an integrality/parity clash in some
i-tight set. I found NO paper that turns this identity into a non-existence result for odd m in
W(3,q): every published use of it is either a construction or a rank >= 3 bound (§3). Also note the
identity is linear in m, hence — like the LP/rank system of K1516 — it is satisfied by the "ghost"
design for every (q,m); INFERENCE: it cannot be the missing argument, consistent with K1516.

---

## 3. 2024–2026 NON-EXISTENCE MACHINERY IS EXPLICITLY VACUOUS AT RANK 2

(a) De Beule–Mannaert–Smaldore, "Some non-existence results on m-ovoids in classical polar spaces",
    European J. Combin. (2024); arXiv:2305.06285v2. https://arxiv.org/abs/2305.06285

VERBATIM (Theorem 1.1, hypothesis):
> "Let q>2 and r>=3. Suppose that O is an m-ovoid in one of the following polar spaces,
> Q^-(2r+1,q) (e=2), W(2r-1,q) (e=1) or H(2r,q) (q square, e=3/2)."

VERBATIM (Remark 1.3, the rank-2 exception, verbatim):
> "The lower bound on m in Table 1 is always greater than 1, except in the case W(2r-1,q), r=2.
> Indeed, [3, Theorem 13] reproduced the non-existence of 1-ovoids in the polar spaces P'_{r,e}
> (except for W(3,q)) ... However, it is well known that W(3,q) has ovoids if and only if q is even"

BEARING: the entire 2024 non-existence package is stated for r >= 3 and its authors single out
W(3,q) (r=2) as the case where their own bound degenerates to the trivial m >= 1. This is a literature
confirmation of the K1516 situation: rank 2 symplectic is exactly the uncovered case, by the authors'
own admission.

(b) Bamberg–Bishnoi–Ihringer–Ravi, "New bounds and constructions for large partial m-ovoids and related
    structures", arXiv:2406.03043v3 (v3 dated 2026-09-07). https://arxiv.org/abs/2406.03043

VERBATIM (Corollary 1.2):
> "An m-ovoid in a finite classical polar space of rank r over a finite field of characteristic p does
> not exist if  m log_p(2r+2+p) < (r-1)/(p-1)."

VERBATIM (Theorem 1.3):
> "Let r >= (1+log_p(7))p+1 for p >= 5, or let r >= 6 for p=2,3. Then a polar space of rank r over a
> field of characteristic p does not possess a 2-ovoid."

CHECK AT OUR TARGET (my computation, from the verbatim formula):
  W(3,7): r=2, p=7 -> m·log_7(13) < (2-1)/(7-1) = 1/6, i.e. m < 0.126. Empty for all m >= 1.
  W(3,3): r=2, p=3 -> m·log_3(10) < 1/2, i.e. m < 0.23. Empty.
  Theorem 1.3 at p=7 needs r >= 15. So no 2-ovoid result touches r=2.
BEARING: the strongest current p-rank/Ramsey obstruction gives nothing at rank 2. Together with (a):
there is no published non-existence theorem for m-ovoids of W(3,q) at all, for any m, other than Thas
m=1 odd q. This is a clean, quotable statement for the K item's "state of the art" section.

---

## 4. PRECEDENTS: parity/modular obstructions DO exist at rank 2 — in other polar spaces

(a) SEGRE, m-regular systems of H(3,q^2) (the dual of Q^-(5,q), both rank 2).
VERBATIM (De Beule–Mannaert–Smaldore, §1):
> "Segre showed that when q is odd, such an m-regular system can only exist if m=(q+1)/2, and called
> it a hemisystem. Moreover, he constructed an example for q=3, which gives rise by duality to a
> 2-ovoid of Q^-(5,3)."

BEARING: this is precisely the shape of theorem we would want for W(3,q), and it exists for H(3,q^2)
(Segre 1965), rank 2, and it is *exactly* m=(q+1)/2 — i.e. the same value BLP/CCEM realise in W(3,q).
It is the strongest evidence that "m is forced" is possible in rank 2, and simultaneously evidence that
the W(3,q) case is genuinely harder: Segre's proof uses the Hermitian geometry (unital), with no known
symplectic analogue.

(b) GAVRILYUK–METSCH–PAVESE, "A modular equality for m-ovoids of elliptic quadrics", arXiv:2111.07350.
VERBATIM (abstract):
> "In the case when P is an elliptic quadric Q^-(2r+1,q) of rank r ... we prove that an m-ovoid exists
> only if m satisfies a certain modular equality, which depends on q and r. This condition rules out
> many of the possible values of m."

BEARING: r=2 gives Q^-(5,q), a rank-2 space, so a genuine modular (= arithmetic/parity) obstruction at
rank 2 is available — but for the elliptic quadric, not for W(3,q). A modular equality for W(3,q) is
NOT RECORDED. The natural next experiment (INFERENCE, cheap): derive the analogous congruence for
W(3,q) from the two intersection numbers |X ∩ P^perp| in {m q - 1, m q, ...} plus p-rank of the
incidence matrix, and test it against m=3, q=7. Note this is exactly the "rank" family that K1516
already shows to be satisfiable in general, so a congruence must come from integrality of an
*integer* count (e.g. of an eigenvalue multiplicity), not from solvability of the linear system.

(c) Odd-m m-ovoids in other rank-2 spaces (they exist, so no general rank-2 obstruction):
 - Feng–Momihara–Xiang, "A family of m-ovoids of parabolic quadrics", arXiv:1509.00550.
   VERBATIM: "We construct a family of (q-1)/2-ovoids of Q(4,q) ... for q ≡ 3 (mod 4). ... we also give
   a construction of (q+1)/2-ovoids in Q(4,q) for q ≡ 1 (mod 4)."
   -> Q(4,13) has 7-ovoids, Q(4,9) has 5-ovoids: ODD m>1 in a rank-2 polar space.
 - Feng–Tao, "An infinite family of m-ovoids of Q(4,q)", arXiv:1905.06085: (q-1)/2-ovoids of Q(4,q) for
   q ≡ 1 mod 4, q>5.
BEARING: any proof of "no odd m in rank 2" is dead on arrival; the theorem we want must be specific to
the symplectic form and, by §0, must target m ∉ {even} ∪ {(q+1)/2}.

---

## 5. TWO-LEVEL / EIGENSPACE / DELSARTE: written down? Only in general form, and it stops at rank >= 3

The algebraic characterisation is stated in general terms (DMS, §1, describing BLP's framework):
VERBATIM:
> "In [1], the algebraic characterization of an m-ovoid as a characteristic vector orthogonal to one of
> the non-trivial eigenspaces of the collinearity graph of the polar space is exploited. Also the
> connection with so-called tight sets is studied in this context."

So: "m-ovoid = design in an eigenspace" (= characteristic vector orthogonal to the non-trivial
eigenspaces) is standard and quotable, but I found NO paper that writes out the two-level structure of
m-ovoids of W(3,q) inside the -(q+1)-eigenspace specifically, and no non-existence result derived from
it at rank 2. NOT RECORDED.

The technique that *does* use vanishing Krein parameters / two-level sets is Bamberg–Lansdown,
"Implications of vanishing Krein parameters on Delsarte designs, with applications in finite geometry",
arXiv:2107.05207. VERBATIM (abstract):
> "we show for the first time that nontrivial m-ovoids of generalised octagons of order (s, s^2) do not
> exist. We give short proofs of similar results for (i) partial geometries with certain order
> conditions; (ii) thick generalised quadrangles of order (s,s^2); (iii) the dual polar spaces
> DQ(2d,q), DW(2d-1,q) and DH(2d-1,q^2), for d >= 3"

and Bamberg–Lansdown–Lee, "On m-ovoids of regular near polygons", arXiv:1612.07187. VERBATIM:
> "We generalise the work of Segre (1965), Cameron-Goethals-Seidel (1978), and Vanhove (2011) by
> showing that nontrivial m-ovoids of the dual polar spaces DQ(2d,q), DW(2d-1,q) and DH(2d-1,q^2)
> (d>=3) are hemisystems."

BEARING: every "m is forced to be (q+1)/2" theorem in this family needs either order (s,s^2) (which
W(3,q), order (q,q), is not) or d >= 3. W(3,q) is the excluded parameter set in all of them. This is
the sharpest available explanation of WHY no two-level proof exists for W(3,q): the vanishing-Krein
input is unavailable, not merely unexploited.

---

## 6. NOT RECORDED (as far as found)

1. The verbatim text of BLP Q9.1. No arXiv version of the Combinatorica 2009 paper appears in an arXiv
   search for "m-ovoids" (18 hits, none is it); Springer/ScienceDirect full text is 403 in this
   session; scispace/cage.ugent PDF copies are PDFs, which the fetch tool refuses. The conjecture shape
   in §0 is INFERENCE from the three verified constructions, not a quotation. The parent should confirm
   Q9.1 verbatim before any K item asserts "BLP conjecture X".
2. Thas 1981's actual parity step (§1). Statement verified 3x; argument not read.
3. Any explicit two-level / -(q+1)-eigenspace characterisation of m-ovoids of W(3,q), and any
   non-existence result derived from it (§5).
4. Any modular/congruence obstruction for W(3,q) analogous to Gavrilyuk–Metsch–Pavese for Q^-(2r+1,q).
   This looks like the most promising unexplored algebraic slot, and it is rank-2-viable in principle.
5. Any published count of hemisystems (=(q+1)/2-ovoids) of W(3,5), hence no confirmation that our
   605,800,000 is new. Searches for "hemisystems of W(3,5)" / "Q(4,5)" enumeration returned nothing.
6. Any attempt (successful or failed) to extend Thas's ovoid argument to m-ovoids of W(3,q).

## 7. RISK: our claim may duplicate

- RISK 1 (HIGH, existence at q=5): 3-ovoids of W(3,5) are hemisystems of W(3,5), and their existence in
  abundance is Cossidente–Culbert–Ebert–Marino, "On m-ovoids of W_3(q)", Finite Fields Appl. 14 (2008)
  76–84, doi:10.1016/j.ffa.2006.04.001 ("exponentially many"). We must present 605,800,000 strictly as
  an enumeration/completeness result, never as existence. Also BLP 2009 already constructs
  (q+1)/2-ovoids of W(3,q) for all odd q, which subsumes m=3 at q=5.
- RISK 2 (MEDIUM): "no m-ovoid of W(3,q) for q odd, m odd" is FALSE as a general statement (§0); if any
  of our notes phrases the conjecture that way, it is refuted by BLP/CCEM with q=9, m=5. The correct
  conjecture must exclude m=(q+1)/2.
- RISK 3 (MEDIUM): Ceria–Pavese, "The m-ovoids of W(5,2)", arXiv:2207.01128 — "It turns out that
  W(5,2) has m-ovoids if and only if m=3 and that there are exactly three pairwise non-isomorphic
  examples." A computer-classification-of-m-ovoids result with a uniqueness flavour; our write-up must
  make clear it is a different space (W(5,2), rank 3, q=2) and that they classify up to isomorphism,
  not count.
- RISK 4 (LOW): De Beule–Mannaert–Smaldore 2024 and Bamberg–Bishnoi–Ihringer–Ravi 2024/2026 are the
  natural "we already knew no rank>=3 m-ovoids" citations; if we claim "no general non-existence
  technique exists", we must scope it to rank 2 / W(3,q).

## 8. Sources (all accessed 2026-12-02)

- BLP, Combinatorica 29(1) (2009) 1–17: https://link.springer.com/article/10.1007/s00493-009-2179-x
- BLP, JCTA 114 (2007) 1293–1314: https://www.sciencedirect.com/science/article/pii/S0097316507000209
- Thas, Geom. Dedicata 10 (1981) 135–143: https://link.springer.com/article/10.1007/BF01447417
- Cossidente–Culbert–Ebert–Marino, FFA 14 (2008) 76–84: https://dl.acm.org/doi/10.1016/j.ffa.2006.04.001
- Ceria–Pavese, arXiv:2207.01128: https://arxiv.org/abs/2207.01128
- De Beule–Mannaert–Smaldore, EJC 2024, arXiv:2305.06285: https://arxiv.org/abs/2305.06285
- Bamberg–Bishnoi–Ihringer–Ravi, arXiv:2406.03043: https://arxiv.org/abs/2406.03043
- Gavrilyuk–Metsch–Pavese, arXiv:2111.07350: https://arxiv.org/abs/2111.07350
- Bamberg–Lansdown, arXiv:2107.05207: https://arxiv.org/abs/2107.05207
- Bamberg–Lansdown–Lee, arXiv:1612.07187: https://arxiv.org/abs/1612.07187
- Feng–Momihara–Xiang, arXiv:1509.00550: https://arxiv.org/abs/1509.00550
- Feng–Tao, arXiv:1905.06085: https://arxiv.org/abs/1905.06085
- Wikipedia, Ovoid (polar space): https://en.wikipedia.org/wiki/Ovoid_(polar_space)
