# Independent literature search: TGQ / translation side and construction side for odd-m ovoids of W(3,q)

Date: 2026-12-02. Scope: (1) m-ovoids of translation generalised quadrangles and any
correspondence with objects of an associated translation plane; (2) Cossidente-Penttila /
Cossidente-Marino / subfield-unitary lines of work; (3) non-existence results for m-ovoids in
TGQ or W(3,q) in a range; (4) 2024-2026 status of BLP Question 9.1.

Target framing: **3-ovoid of W(3,7)**. NOTE: W(3,q) is a TGQ of order (q,q); its point-line
dual is Q(4,q), and an m-ovoid of Q(4,q) is an m-**cover** of W(3,q) (BLP Sec. 3/6). This
duality is the single most dangerous source of false claims; see F1.

Only .md/.txt notes were produced. No PDF/HTML stored in the repo. No git operations.

---

## F1. Bamberg-Law-Penttila (BLP), "Tight sets and m-ovoids of generalised quadrangles"

- Venue: Combinatorica 29(1) (2009) 1-17. Received 2004, revised 2006.
- URL: https://link.springer.com/article/10.1007/s00493-009-2179-x
- Free author PDF (12 pp., used for all quotes):
  https://cage.ugent.be/~bamberg/Research_files/Tight%20sets%20and%20m-ovoids%20of%20finite%20generalised%20quadrangles.pdf

Verbatim, Sec. 9 "Open problems and conjectures", p. 10-11:

> "In this paper, we have constructed m-ovoids for W(3,q), q odd for all possible even integers
> m, but for odd m, the situation is unclear. The dual of a hemisystem of lines of Q(4,5) is a
> 3-ovoid of W(3,5), which we constructed in Section 6. We conjecture that 3-ovoids of
> W(3,q) do not exist in larger characteristic."

> "Question 9.1. Is there a 3-ovoid of W(3,q) for q an odd prime power greater than 5?"

> "Question 9.3. (a) For what values of m do m-ovoids of W(3,q) exist? (b) For what values of m
> do m-ovoids of Q(4,q) exist?"

Verbatim, Corollary 5.2:

> "For q odd, there is a partition of W(3,q) into 2-ovoids and hence for all even m, there exist
> m-ovoids of W(3,q) (for some q)."

Verbatim, Sec. 3 (duality of m-ovoids and m-covers):

> "an m-cover of a generalised quadrangle gives rise to an m-ovoid of the point/line dual
> generalised quadrangle"

Verbatim, Sec. 4 (algebraic characterisation, = the "blind" route):

> "Note that an m-ovoid of W(3,q) is a set of m(q^2+1) points of PG(3,q) of type
> (m(q+1)-q, m(q+1)) with respect to planes."

Verbatim, Example 5 (the q=7 statement that matters most):

> "For q = 7, let Q^- be a 3-dimensional elliptic quadric embedded in Q(4,7) as a hyperplane
> section. Then the stabiliser in PGO(5,7) of Q^- has two conjugacy classes of subgroups of
> order 96 with orbits on the points of Q(4,7) of lengths {2, 6, 8, 24^4, 48^6}. These subgroups
> are isomorphic to C24 o (C2 x C2), and exactly one of them has orbits on lines of Q(4,7) of
> lengths {16, 48^2, 96^3}. The union of a particular choice of orbits on points of this subgroup
> of lengths 6, 24, 24, 48, 48 is a 3-ovoid of Q(4,7)."

Verbatim, Table 1 ("m-ovoids of Q(4,q)"), row q = 7:

> "7 | 1, 3, 4, 5, 7 | 2, 6"

(columns are "Known m" | "Unknown m"; note the table is mislabelled in the PDF header row but
the caption reads "Table 1. m-ovoids of Q(4,q)". 3 is KNOWN for Q(4,7).)

Bearing on "3-ovoid of W(3,7)":

1. Q9.1 is **exactly** our problem, stated verbatim, and is the primary thing our result would
   answer. Our contribution must be framed as an answer to Q9.1, never as a new question.
2. **Sharp warning.** A 3-ovoid of Q(4,7) *exists* (and hence a 3-**cover** of W(3,7): 150 lines
   with exactly 3 through each point, since |O| = 3(7^2+1) = 150). Any argument of the form
   "there is no 3-(something) in the order-7 quadrangle" is false; only the **point/ovoid** side
   of W(3,7) is open. If our writeup says anything like "no 3-ovoid exists in GQ(7)" it is wrong.
3. Complement duality: by Lemma 3.1(c) the whole point set of W(3,q) is a (q+1)-ovoid. At q = 7
   this is an 8-ovoid, so the complement of a 3-ovoid of W(3,7) is a **5-ovoid**. "3-ovoid at
   q=7" and "5-ovoid at q=7" are equivalent statements; known m for W(3,7) is
   m in {0,2,4,6,8} plus m = 4 = (q+1)/2; genuinely unknown: 3, 5, 7; 1 is impossible (Thas:
   no ovoids of W(3,q) for q odd). So m=3 at q=7 is the *smallest* open case, and it is not
   the only odd one.
4. BLP explicitly conjecture **non-existence** for all q > 5. If we prove non-existence at q=7
   only, we are confirming the first open instance of a conjecture, not contradicting anyone.

## F2. Cossidente-Culbert-Ebert-Marino (CCEM), "On m-ovoids of W_3(q)"

- Venue: Finite Fields and Their Applications 14 (2008) 76-84. DOI 10.1016/j.ffa.2006.04.001.
- URL: https://www.sciencedirect.com/science/article/pii/S1071579706000232
- Author copy (abstract/first page/FAQ used for quotes): https://www.academia.edu/118990733/On_m_ovoids_of_W3_q_
- Note: BLP's own reference list cites this as "submitted to Combinatorica" (ref. [6]), so the
  two papers are the same generation of work.

Verbatim, abstract:

> "We show that the generalized quadrangle W3(q) for odd q has exponentially many
> (1/2)(q+1)-ovoids, thus implying that the generalized quadrangle Q(4,q) has exponentially many
> hemisystems for odd q. For q even, we show that W3(q) has m-ovoids for all integers m,
> 1 <= m <= q. Stabilizers are determined, and some computer results are given."

Verbatim, introduction (p. 1):

> "Here we construct several infinite families of (1/2)(q+1)-ovoids of W3(q) (hence infinite
> families of hemisystems of Q(4,q)) based on the existence of certain line-spreads of PG(3,q),
> q odd."

Verbatim (author's own summary of the method and the q=5 computation):

> "a polarity-paired spread with respect to a symplectic polarity produces 2^((q^2+1)/2)
> m-ovoids of W3(q)"

> "For q = 5, the study finds 2^13 3-ovoids of W3(5), with diverse stabilizer orders"

Bearing on "3-ovoid of W(3,7)":

1. The odd-m values this line of work produces are exactly m = (q+1)/2 and nothing else. At q=5
   that is m=3, which is *why* 3-ovoids exist at q=5 at all; at q=7 the same construction gives
   m=4. It is structurally incapable of producing m=3 at q=7. **No construction in the
   literature produces an odd m other than (q+1)/2.**
2. Numerical cross-check for our own count: the polarity-paired-spread subfamily alone gives
   2^13 = 8192 of the 3-ovoids of W(3,5). Our computed 605,800,000 is a strict superset count
   of *all* 3-ovoids of W(3,5). Consistent, no conflict.
3. For q even, "all 1 <= m <= q" is available - but q=7 is odd, so this gives nothing.

## F3. Cossidente-Penttila, "Hemisystems on the Hermitian surface"

- Venue: J. London Math. Soc. (2) 72 (2005) 731-741. DOI 10.1112/S0024610705006964.
- URL: https://londmathsoc.onlinelibrary.wiley.com/doi/abs/10.1112/S0024610705006964

Verbatim, abstract:

> "The natural geometric setting of quadrics commuting with a Hermitian surface of PG(3,q^2),
> q odd, is adopted and a hemisystem on the Hermitian surface H(3,q^2) admitting the group
> POmega^-(4,q) is constructed."

Bearing: **the parent's title "Cossidente-Penttila hemisystems of W(3,q)" does not exist.**
Cossidente-Penttila is about H(3,q^2) (relative hemisystems), a different quadrangle of order
(q^2,q). It yields no m-ovoid of W(3,q) and no odd m. Do not cite it as a W(3,q) result.

## F4. Bamberg-Giudici-Royle, "Every flock generalised quadrangle has a hemisystem"

- Venue: Bull. London Math. Soc. 42 (2010) 969-978. DOI 10.1112/blms/bdq031. arXiv:0912.2574.
- URL: https://londmathsoc.onlinelibrary.wiley.com/doi/abs/10.1112/blms/bdq031

Verbatim, abstract:

> "We prove that every flock generalised quadrangle contains a hemisystem, and we provide a
> construction method which unifies our results with the examples of Cossidente and Penttila in
> the classical case."

Bearing: flock GQs have order (q^2,q), not (q,q); the value produced is again (q+1)/2. No m=3
statement. Relevant only as the "unified spread/regulus" method already exploited by BLP Sec. 6.

## F5. Thas, "Generalized quadrangles and flocks of cones" - the actual TGQ <-> translation plane link

- Venue: European J. Combin. 8 (1987) 441-452.
- URL: https://www.sciencedirect.com/science/article/pii/S0195669887800513

Verbatim:

> "A flock of the quadratic cone K of PG(3,q) is a partition of K but its vertex into disjoint
> conics. If the planes of the q conics of such a flock all contain a common line, then the
> flock is called linear. With any flock there corresponds a translation plane which is
> Desarguesian iff the flock is linear."

Bearing: this **is** the TGQ/translation-plane correspondence the task hypothesised. It is a
correspondence at the level of *whole geometries* (flock <-> translation plane of order q^2),
not a structure-preserving dictionary that carries m-ovoids to blocking sets / unitals / arcs.
No m-ovoid statement, no m=3 construction or obstruction. See F8 for the answer to task item 1.

## F6. Bamberg-Glasby-Swartz, "AS-configurations and skew-translation generalised quadrangles"

- Venue: J. Algebra 421 (2015) 311-330. arXiv:1405.5063.
- URL: https://arxiv.org/abs/1405.5063 ; https://www.sciencedirect.com/science/article/pii/S0021869314004773

Verbatim, abstract:

> "The only known skew-translation generalised quadrangles (STGQ) having order (q,q), with q
> even, are translation generalised quadrangles. Equivalently, the only known groups G of order
> q^3, q even, admitting an Ahrens-Szekeres (AS-)configuration are elementary abelian. In this
> paper we prove results in the theory of STGQ giving (i) new structural information for a group
> G admitting an AS-configuration, (ii) a classification of the STGQ of order (8,8), and (iii) a
> classification of the STGQ of order (q,q) for odd q (using work of Ghinelli and Yoshiara)."

Verbatim, publisher's summary sentence:

> "The fact that we have not discovered a non-classical skew translation generalised quadrangle
> of order (q,q) might be a by-product of a conjecture: the skew-translation generalised
> quadrangle arising from an AS-configuration is classical if and only if the associated spread
> yields a Desarguesian translation plane."

Bearing: this is the precise home of the "order (q,q) + elation group of order q^3 + associated
spread/translation plane" picture, i.e. exactly the Heisenberg/translation setting. It is a
classification-of-geometry paper with **no m-ovoid content**. Consequence for us: for odd q the
STGQ of order (q,q) are classified, so W(3,q) is not one member of an uncontrolled family at
the geometry level - but that classification does not constrain point subsets, and gives no
handle on m=3.

## F7. Monzillo-Penttila-Siciliano, TGQ of small order (2024)

- Venue: Designs, Codes and Cryptography (2024). DOI 10.1007/s10623-024-01385-y. arXiv:2402.19211.
- URL: https://arxiv.org/abs/2402.19211

Verbatim, abstract:

> "We provide classification results for translation generalized quadrangles of order less or
> equal to 64, and hence, for all incidence geometries related to them. The results consist of
> the classification of all pseudo-ovals in PG(3n-1,2), for n=3,4, and that of the pseudo-ovals
> in PG(3n-1,q), for n=5,6, such that one of the associated projective planes is Desarguesian."

Bearing: order <= 64 includes order 7, so the TGQ side at q=7 is fully classified as a
*geometry*. The paper does **not** enumerate sub-point-sets, so it does not resolve Q9.1 at q=7.
It is the natural citation if we need "the TGQ of order (7,7) is unique/known".

## F8. ANSWER TO TASK ITEM 1: is there a known m-ovoid <-> translation-plane-object correspondence?

**No such correspondence was found.** What the literature actually contains:

(a) Whole-geometry correspondences: flock <-> translation plane of order q^2 (F5); Klein
    correspondence: ovoid of PG(3,q) <-> spread of PG(3,q) <-> translation plane of order q^2
    with kernel containing F_q.
(b) Within-GQ duality: m-ovoid of T <-> m-cover of the point-line dual T^D (BLP Sec. 3/6).
    For W(3,q) the dual is Q(4,q) - this is the only "transport" of m-ovoids that exists, and it
    does not go through a translation plane.
(c) Algebraic translation: m-ovoid of W(3,q) = set of m(q^2+1) points of PG(3,q) of type
    (m(q+1)-q, m(q+1)) w.r.t. planes (BLP Sec. 4) = two-weight code (Calderbank-Kantor). This is
    a *point-set in PG(3,q)* characterisation, i.e. the same algebraic route already declared
    blind (our K1516/K1520/K1521).
(d) Line-side analogue: Cameron-Liebler line classes of PG(3,q) with parameter x give x-tight
    sets of Q(4,q) (BLP Cor. 4.11) - tight, not m-ovoid.

So the hypothesised route "m-ovoids of TGQ <-> blocking sets / unitals / arcs of the associated
translation plane" **does not exist in the literature**. There is no construction and no
obstruction for m=3 at q=7 to be imported from the translation-plane side. Task item 1 is a
negative result, and it is worth recording as such (it closes a route rather than opening one).

## F9. ANSWER TO TASK ITEM 3: non-existence results for m-ovoids in a range

Everything found, exhaustively for this search:

- BLP Thm 7.1: "Any m-ovoid of H(4,q^2) has m > sqrt(q)." (different quadrangle)
- Classical: no 1-ovoids of W(3,q) for q odd (Thas 1981/1982; BLP Sec. 3).
- Bamberg, "On m-ovoids of dual twisted triality hexagons" (arXiv:1206.5615): **WITHDRAWN by
  the author** ("This paper has been withdrawn by the author due to a crucial error"). It had
  claimed "a dual twisted triality hexagon has no m-ovoids for every possible (nontrivial) value
  of m, except for the isolated case where s=3 and m=2." Do NOT cite.
- Bamberg-Bishnoi-Ihringer-Ravi, "New bounds and constructions for large partial m-ovoids and
  related structures", arXiv:2406.03043 (v3, 2026-09-07):
  > "We use p-rank bounds on partial ovoids and the classical bounds on Ramsey numbers to obtain
  > upper bounds on the size of partial m-ovoids in finite classical polar spaces. These bounds
  > imply a uniform non-existence result of m-ovoids over all families of finite classical polar
  > spaces."
  This is the only 2024-2026 non-existence machinery in the area. It targets **large** partial
  m-ovoids (title: "large partial m-ovoids"), i.e. non-existence above a q-dependent threshold
  m. Because BLP Sec. 5 gives m-ovoids of W(3,q) for **every even m and every odd q**, no such
  uniform bound can exclude m=3 at q=7 (it would contradict known existence at m=4,6,...).
  Verdict: does **not** bear on m=3. Still the single most plausible existing technique that
  could yield a genuinely new obstruction, so it deserves an explicit numerical check at
  (m,q)=(3,7) - but expect it to be vacuous there.

- **"no m-ovoids for 2 < m < (q+1)/2"**: NOT FOUND. No such theorem, conjecture, or remark
  exists in anything located. The only related statement is BLP's conjecture that 3-ovoids do
  not exist for q > 5, which is about a single value, not a range.

## F10. ANSWER TO TASK ITEM 4: 2024-2026 status of BLP Q9.1

**Open.** As far as this search can establish (2026-12-02):

- No paper reports a 3-ovoid of W(3,q) for any q > 5, computationally or otherwise.
- No paper reports a proof that 3-ovoids of W(3,q) do not exist for q > 5.
- No erratum, survey, or problem-list entry recording a resolution of Q9.1 was found.
- Bamberg's arXiv listing (fetched 2026-12-01, "modified 2026-12-01") contains no post-2009 paper
  on m-ovoids of W(3,q) other than arXiv:2406.03043 (partial-m-ovoid bounds, F9). The nearest
  recent items are Kealley-Bamberg on special sets of H(3,q^2) (arXiv:2607.08135) and
  Adriaensen-Bamberg-Williford on nearly generalised polygons (arXiv:2611.17855) - neither
  touches Q9.1.
- The problem lists that do circulate (BLP Sec. 9 itself; Question 9.3) still carry it as open.

Caveat on search coverage: paywalled full texts of the 2008 CCEM paper and of Kelly's field
reduction paper could only be read at abstract level; a statement about odd m buried in either
would have been missed. See "NOT RECORDED".

## F11. Kelly, "Constructions of intriguing sets of polar spaces from field reduction and derivation"

- Venue: Des. Codes Cryptogr. 43 (2007) 1-8. DOI 10.1007/s10623-007-9046-9.
- URL: https://link.springer.com/article/10.1007/s10623-007-9046-9

Verbatim, abstract:

> "The first part of this paper deals with a method of constructing intriguing sets of one polar
> space from those of another via field reduction. In the second part of this paper, we
> generalise an ovoid derivation of Payne and Thas to a derivation of intriguing sets."

Bearing: this is the "subfield" route named in task item 2. Field reduction between W(3,q) and
W(3,q^2)-type spaces does transport intriguing sets, but the parameter m is rescaled by a
q-dependent factor along the way, so it is not immediate that an odd m can be manufactured.
Full text is paywalled and was NOT read; see "NOT RECORDED". This is the one construction-side
lead that was not closed out.

---

## NOT RECORDED (as far as found)

- No correspondence between m-ovoids of a TGQ and blocking sets / unitals / arcs of an
  associated translation plane. Task item 1 is negative.
- No construction producing an odd m other than (q+1)/2 for W(3,q), q odd, in any q.
- No non-existence theorem for m-ovoids of W(3,q) for any m in any range.
- No statement of the form "no m-ovoids for 2 < m < (q+1)/2".
- No 3-ovoid of W(3,q) for q > 5 reported anywhere, and no proof of non-existence for q > 5.
- **Full text of CCEM 2008 (FFA 14, 76-84) and Kelly 2007 (DCC 43, 1-8) not read** (paywalled;
  abstract + first page + author FAQ only). Any odd-m remark buried there is missed.
- Full text of Bamberg-Kelly-Law-Penttila, "Tight sets and m-ovoids of finite polar spaces",
  JCTA 114 (2007) 1344-1356, not read (only its abstract surfaced). URL:
  https://www.sciencedirect.com/science/article/pii/S0097316507000209 and free PDF
  https://cage.ugent.be/~bamberg/Research_files/Tight%20Sets%20and%20movoids%20of%20Polar%20Spaces.pdf
  This is the highest-value unread item: it is the rank->2 companion of BLP and carries the
  field-reduction constructions.
- The 2026 arXiv paper "Generalized affine spaces, generalized ovoids and generalized
  quadrangles" (arXiv:2606.13836, https://arxiv.org/pdf/2606.13836) surfaced once as "motivated
  by some interesting problems on translation generalized quadrangles" and was not examined.
  Possible source of a new TGQ-side obstruction; unverified.

## RISK: our claim may duplicate

1. **RISK (highest): BLP 2009 Question 9.1 itself.** The question "Is there a 3-ovoid of W(3,q)
   for q an odd prime power greater than 5?" is stated verbatim in Bamberg-Law-Penttila,
   Combinatorica 29 (2009) 1-17, Sec. 9. Our result is therefore an *answer to a stated open
   problem*, not a new question. The writeup must say so, cite Q9.1, and cite BLP's conjecture
   ("We conjecture that 3-ovoids of W(3,q) do not exist in larger characteristic"). Claiming the
   question as new would be a duplicate.
2. **RISK: BLP Table 1 / Example 5 (3-ovoid of Q(4,7)).** A 3-ovoid of Q(4,7) is published
   (BLP 2009, Example 5, orbits 6+24+24+48+48 of a C24 o (C2xC2) subgroup of PGO(5,7)). Since
   Q(4,7) is the point-line dual of W(3,7), **W(3,7) has a published 3-cover**. If any part of
   our work is phrased as "3-(x) does not exist in GQ(7,7)" or as "the first 3-object at q=7",
   it duplicates/contradicts this. Our claim must be scoped to **point sets (ovoids)** of
   W(3,7), never to the dual.
3. **RISK: our 605,800,000 count at q=5 partly duplicates CCEM 2008**, which already reports
   2^13 = 8192 3-ovoids of W(3,5) from polarity-paired spreads. Our count should be presented as
   the complete enumeration containing that family, not as the first construction.
4. **RISK: CCEM 2008 abstract already announces "for q even, W(3,q) has m-ovoids for all
   integers m, 1 <= m <= q"** and BLP announces "q odd, all even m". If our paper states the
   even-m existence as a contribution, it duplicates both.
5. **No duplication risk found** for: the blind-route results K1516/K1520/K1521 (no such
   statement in the literature), and for a proof of non-existence of 3-ovoids of W(3,q) at any
   q > 5 (nothing found).
