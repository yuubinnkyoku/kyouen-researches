# Literature status of 3-ovoids of W(3,q), and of odd-m m-ovoids (q > 5)

Session 2026-12-02. Scope: status of Q9.1 of Bamberg-Law-Penttila (BLT); whether any 2009-2025
paper constructs an odd-m m-ovoid of W(3,q) for q > 5 or proves non-existence for some q; what is
the largest m-ovoid known at q = 7; whether the number of 3-ovoids of W(3,5) is recorded.

Method: Google/Bing web_search; arXiv API (all:"m-ovoid", 18 hits, full list read);
Semantic Scholar citation graph of the BLT Combinatorica paper (52 citing works, titles read);
open-access author PDF of BLT downloaded to %TEMP% (NOT into the repo) and converted with
pdftotext, so the quotes below are from the actual text, not from abstracts.
No PDF/HTML stored in the repo; only this .md.

---

## 1. PRIMARY: Bamberg, Law, Penttila — the question, verbatim (and it IS a conjecture)

**J. Bamberg, M. Law, T. Penttila, "Tight sets and m-ovoids of generalised quadrangles",
Combinatorica 29(1) (2009) 1-17.** DOI 10.1007/s00493-009-2179-x.
Open-access author copy (Semantic Scholar GREEN OA):
http://cage.ugent.be/~bamberg/Research_files/Tight%20sets%20and%20m-ovoids%20of%20finite%20generalised%20quadrangles.pdf

> **CITATION CORRECTION.** The pages are **1-17**, not 633-647 (DBLP `journals/combinatorica/BambergLP09`;
> Smaldore's 2024 thesis bibliography gives "Combinatorica, 2009, 29(1), pp. 1-17"; a Wiley citing
> article gives "Combinatorica 29 (1) (2009), 1 - 17"). "633-647" matches no BLT paper; the
> companion polar-space paper is JCTA 114(7) (2007) 1293-1314. Do not print 633-647.

**Verbatim, Section 9 "Open problems and conjectures", p. 10-11** (this is the "Q9.1"):

> "In this paper, we have constructed m-ovoids for W(3, q), q odd for all possible even integers
> m, but for odd m, the situation is unclear. The dual of a hemisystem of lines of Q(4, 5) is a
> 3-ovoid of W(3, 5), which we constructed in Section 6. We conjecture that 3-ovoids of W(3, q)
> do not exist in larger characteristic.
>
> **Question 9.1.** Is there a 3-ovoid of W(3, q) for q an odd prime power greater than 5?"

> "**Question 9.3.** (a) For what values of m do m-ovoids of W(3, q) exist? (b) For what values of
> m do m-ovoids of Q(4, q) exist?"

So: **the non-existence for q > 5 is explicitly CONJECTURED in print** ("We conjecture that
3-ovoids of W(3,q) do not exist in larger characteristic"), and Q9.1 is the associated question.
Note the conjecture is stated for "larger characteristic", i.e. it does not exclude q = 5.

**The even-m theorem, verbatim (Theorem 5.1, p. 7):**

> "Theorem 5.1. Let q be odd, let O be an ovoid of PG(3, q), let rho be the associated polarity
> of O, and let sigma be a null polarity of PG(3, q) such that at each point P of O, there is
> precisely one tangent line at P which is self-polar with respect to sigma. Then O^{rho sigma}
> is an ovoid of PG(3, q) disjoint from O, and O union O^{rho sigma} is a 2-ovoid of W(3, q)."

**Verbatim (Corollary 5.2, p. 8):**

> "Corollary 5.2. For q odd, there is a partition of W(3, q) into 2-ovoids and hence for all even
> m, there exist m-ovoids of W(3, q) (for some q)."

Reading: the parenthetical "(for some q)" is sloppy phrasing; the proof partitions W(3,q) into
(q+1)/2 two-ovoids, so unions of k parts are 2k-ovoids for 2 <= 2k <= q+1, for every odd q.
**Consequence at q = 7: m = 2, 4, 6 exist; m = 8 is the whole point set (trivial).**

**Verbatim, Section 3 (p. 4), on the m = 1 and m = q cases:**

> "It is well-known that there are no 1-ovoids of W(3, q) for q odd (see [14] or [19])."

**Existence of a 3-ovoid at q = 5 is recorded in print** in the same Section 9 passage above
("The dual of a hemisystem of lines of Q(4, 5) is a 3-ovoid of W(3, 5), which we constructed in
Section 6"). Section 6 = Theorem 6.1, the regulus-partition construction of hemisystems of Q(4,q)
(and hence (q+1)/2-ovoids of W(3,q)) for all odd q.

### 1b. Structural remark that matters for our q = 3 claim

At q = 3, m = 3 = q, and the complement of an m-ovoid is a (q+1-m)-ovoid
(BLT/JCTA Prop. 2.4: "the complement of an m-ovoid ... is an m'-ovoid with m' = theta_{r-1} - m",
here m' = q+1-m). So a 3-ovoid of W(3,3) would be the complement of a 1-ovoid, and
**W(3,3) has no 3-ovoid for the trivial reason that it has no ovoid**. Likewise m = q fails for
every odd q. Hence **q = 3 is a degenerate case and carries no evidence for q = 7**; for q >= 5,
m = 3 is a genuine "middle" value not excluded by complementation.

Likewise the only odd m ever obtained from the hemisystem construction is m = (q+1)/2, which is
odd iff q = 1 mod 4: q = 5 gives m = 3 (= the BLT 3-ovoid), q = 9 gives m = 5, q = 13 gives 7,
... At q = 7, (q+1)/2 = 4 is even. **At q = 7 the entire odd-m question collapses to m = 3
(equivalently m = 5 by complementation; m = 7 is an ovoid, impossible for q odd).**

---

## 2. Q(4,q) is NOT W(3,q) — the one place a 3-ovoid at q = 7 IS recorded

BLT Section 8, Example 5, and **Table 1 "m-ovoids of Q(4, q)"**, verbatim rows:

> "q   Known m   Unknown m
>  3   1, 2, 3        -
>  5   1, 2, 3, 4, 5  -
>  7   1, 3, 4, 5, 7  2, 6
>  9   1, 3, 4, 5, 6, 7, 9  2, 8
>  11  1, 5, 6, 7, 11  2, 3, 4, 8, 9, 10"

> "For q = 7, let Q- be a 3-dimensional elliptic quadric embedded in Q(4, 7) as a hyperplane
> section. ... The union of a particular choice of orbits on points of this subgroup of lengths
> 6, 24, 24, 48, 48 is a **3-ovoid of Q(4, 7)**."

**RISK / do not conflate:** Q(4,q) is the *dual* of W(3,q). A 3-ovoid of Q(4,7) exists (150 points),
and also a 3-ovoid of Q(4,9). These dualise to 3-*covers of lines* of W(3,7), not to 3-ovoids of
W(3,7). Any citation of "3-ovoids exist at q = 7" must be checked for which quadrangle.

---

## 3. Cossidente-Culbert-Ebert-Marino: even q all m; odd q only (q+1)/2; a count at q = 7 for m = 4

**AUTHOR CORRECTION (from BLT's own bibliography, ref. [6]):** the FFA paper "On m-ovoids of W(3,q)"
is by **A. Cossidente, C. Culbert, G. L. Ebert, G. Marino** — *not* Cossidente-Penttila. BLT's ref [7]
is a different paper, Cossidente & Penttila, "Hemisystems of the Hermitian surface" (then submitted
to J. London Math. Soc.), which gives the (q+1)/2-ovoids of Q^-(5,q) for all odd q.
DBLP key for the FFA paper is `journals/ffa/CossidenteCEM08`.

**A. Cossidente, C. Culbert, G. L. Ebert, G. Marino, "On m-ovoids of W_3(q)",
Finite Fields Appl. 14 (2008) 667-673** (doi 10.1016/j.ffa.2006.04.001;
ScienceDirect S1071579706000232 - paywalled, abstract snippets only, so the quotes below are
publisher/aggregator snippets, flagged as such).

Abstract (verbatim, ScienceDirect/ACM DL):
> "Here we construct several infinite families of 1/2(q+1)-ovoids of W_3(q) (hence infinite
> families of hemisystems of Q(4,q)) based on the existence of certain line-spreads of PG(3,q),
> q odd."

Full-text snippet (ScienceDirect, verbatim):
> "These symplectically-paired spreads are mutually inequivalent, and each spread yields 2^25
> 4-ovoids of W_3(7)."

And (aggregator summary of the paper):
> "For q even, we show that W_3(q) has m-ovoids for all integers m, 1 <= m <= q."

So at q = 7 the only *count* in print that I found is for m = 4 (2^25 per spread). **No count for
m = 3 at any q, and no odd m at q > 5.**

---

## 4. 2009-2025: does anyone settle Q9.1? (evidence of absence, four independent sweeps)

(a) **arXiv API, `all:"m-ovoid"`, 18 results, all titles/abstracts read** (query run 2026-12-02):
Smaldore thesis 2409.11131; Bamberg-Bishnoi-Ihringer-Ravi 2406.03043; De Boeck-D'haeseleer-Rodgers
2310.14739; Pavese-Zou 2309.06821; Adriaensen-De Beule-Grimaldi-Mannaert 2307.03542;
De Beule-Mannaert-Smaldore 2305.06285; Feng-Li-Tao 2208.13023; Ceria-Pavese 2207.01128;
Gavrilyuk-Metsch-Pavese 2111.07350; Bamberg-Lansdown 2107.05207; Feng-Wang-Xiang 1909.07954;
Feng-Tao 1905.06085; Momihara-Wang-Xiang 1809.03007; Momihara-Xiang 1706.05460;
Bamberg-Lansdown-Lee 1612.07187; Cossidente-Pavese 1610.00570; Feng-Momihara-Xiang 1509.00550;
Bamberg 1206.5615 (withdrawn). **None is about W(3,q) with odd m; none mentions 3-ovoids of W(3,q).**

(b) **Semantic Scholar citation graph of BLT (52 citing works, 2009-2027)**: closest items are
De Bruyn-Vanhove (EJC 2013) "Inequalities for regular near polygons, with applications to m-ovoids";
Bamberg-Lansdown-Lee (DCC 2018) "On m-ovoids of regular near polygons"; Ihringer-Rodgers (FFA 2025)
"Regular sets of lines in rank 3 polar spaces"; De Boeck-D'haeseleer-Rodgers (JCTA 2025). None of the
titles is about 3-ovoids of W(3,q).

(c) **De Beule-Mannaert-Smaldore, "Some non-existence results on m-ovoids in classical polar
spaces", European J. Combin. (2024), doi 10.1016/j.ejc.2024.103943, arXiv:2305.06285** — the most
substantial recent non-existence paper. **It explicitly excludes W(3,q).** Verbatim Theorem 1.1:

> "Let q > 2 and r >= 3. Suppose that O is an m-ovoid in one of the following polar spaces,
> Q^-(2r+1,q) (e=2), W(2r-1,q) (e=1) or H(2r,q) (q square, e=3/2). If (a) r >= 4, or, (b)
> e in {1, 3/2} and (r,q,e) != (3,3,1). Then [lower bound on m]."

Verbatim Remark 1.3 (the exclusion, spelled out):
> "The lower bound on m in Table 1 is always greater than 1, except in the case W(2r-1,q), r=2.
> Indeed, [3, Theorem 13] reproduced the non-existence of 1-ovoids in the polar spaces P'_{r,e}
> (except for W(3,q)) from [18]. However, it is well known that W(3,q) has ovoids if and only if
> q is even."

=> the entire modern non-existence machinery (SRG / two-character-set / weighted-m-ovoid) is
rank >= 3 and provably does **not** reach W(3,q). Nothing there about m = 3 at q = 7.

(d) **Smaldore, PhD thesis, arXiv:2409.11131 (2024, 164 pp.)** — the most recent comprehensive
polar-space thesis. Full text grepped: **zero occurrences of the string "3-ovoid"**. Its m-ovoid
chapter treats regular systems and hemisystems, not odd-m m-ovoids of W(3,q).

(e) **Bamberg-Bishnoi-Ihringer-Ravi, "New bounds and constructions for large partial m-ovoids and
related structures", arXiv:2406.03043 (2024/2026)** — p-rank/Ramsey bounds giving "a uniform
non-existence result of m-ovoids over all families of finite classical polar spaces". These are
asymptotic in the rank (and aimed at the binary symplectic space W(2r-1,2)); I found no statement
about rank 2 / W(3,q) at m = 3. Doesn't bear on q = 7, q = 9.

**Conclusion for §4: as far as found, Q9.1 is still OPEN in 2026.** No construction of a 3-ovoid of
W(3,q) for any q > 5, and no non-existence proof for any q > 5. The only odd-m m-ovoids of W(3,q)
in print for q > 5 are the hemisystem values m = (q+1)/2 (BLT Thm 6.1; Cossidente-Culbert-Ebert-Marino), i.e. m = 5 at q = 9,
m = 7 at q = 13, etc. — never m = 3.

---

## 5. Answers to the four questions

1. **Is non-existence for q > 5 conjectured in print?** YES, verbatim: "We conjecture that
   3-ovoids of W(3, q) do not exist in larger characteristic", followed by Question 9.1. No paper
   2009-2025 found that settles it either way. Our q=7 and q=9 negative searches are consistent
   with the conjecture but do not appear to be duplicated by any published search.
2. **Largest m-ovoid known at q = 7.** m = 6 (300 of the 400 points), from Cor. 5.2 (union of three
   of the four 2-ovoids of a partition). Settled: m = 1, 7 do not exist (no ovoids for q odd);
   m = 2, 4, 6 exist (BLT; m = 4 also Cossidente-Culbert-Ebert-Marino, 2^25 per symplectically-paired spread);
   m = 5 is equivalent to m = 3 by complementation; **m = 3 is exactly the open case**.
   So "largest known" = 6, and it is *not* the interesting number.
3. **Is 605,800,000 recorded?** NOT FOUND anywhere. BLT record only the *existence* of a 3-ovoid of
   W(3,5) (dual of a hemisystem of lines of Q(4,5)); Cossidente-Culbert-Ebert-Marino record counts only for m = 4 at q = 7 (2^25 per spread). No enumeration of 3-ovoids of W(3,5), and no enumeration of
   hemisystems of lines of Q(4,5), was located.
4. **Recent work bearing on m = 3 at q = 7:** none. The De Beule-Mannaert-Smaldore (EJC 2024)
   non-existence bounds stop at rank >= 3 and name W(3,q) as the explicit exception; Bamberg-
   Lansdown-Lee (DCC 2018) and De Bruyn-Vanhove (EJC 2013) concern regular near polygons of higher
   rank; Bamberg-Lansdown (2022) and Ihringer-Rodgers (2025) concern designs/Cameron-Liebler sets;
   Ceria-Pavese (FFA 2022) is the only recent *computer classification* of m-ovoids in a small
   symplectic space, and it is W(5,2) ("W(5,2) has m-ovoids if and only if m = 3 and ... exactly
   three pairwise non-isomorphic examples"), not W(3,q). No computational non-existence result for
   3-ovoids of any small GQ was found.

---

## NOT RECORDED (as far as found)

- NOT RECORDED: any construction of a 3-ovoid of W(3,q) for q > 5 (in particular q = 7, 9), in any
  source 2009-2026.
- NOT RECORDED: any proof that 3-ovoids of W(3,q) do not exist for any q > 5. The only in-print
  statement is BLT's *conjecture* plus Question 9.1.
- NOT RECORDED: the number 605,800,000, or any count of 3-ovoids of W(3,5); equivalently, no count
  of hemisystems of lines of Q(4,5).
- NOT RECORDED: any computational search for 3-ovoids of W(3,7) or W(3,9) (published). BLT's
  computer examples are for Q(4,q) (dual GQ) and for intriguing sets of W(3,7) of other kinds.
- NOT RECORDED: any table of "known m-ovoids of W(3,q)" analogous to BLT's Table 1 for Q(4,q).
  Table 1 exists **only for Q(4,q)**; nothing similar for W(3,q) was found in any source.
- NOT RECORDED: m = 3 at q = 3 in print either way; BLT's m = q remark plus the no-ovoid theorem
  gives non-existence immediately, so a census is not the natural citation for it.

## RISK: our claim X may duplicate [ref]

- RISK: "3-ovoids of W(3,q) do not exist for q > 5 is an open problem" may duplicate
  **Bamberg-Law-Penttila, Combinatorica 29(1) (2009) 1-17, Section 9 + Question 9.1** — they state
  the conjecture and the question, so we must *cite*, not re-pose it as our own observation.
- RISK: our q = 3 non-existence claim may duplicate the trivial complement argument
  (m = q  <=>  complement is a 1-ovoid, none for q odd), which is immediate from BLT/JCTA
  Proposition 2.4 + the classical no-ovoid theorem. Cite it as a remark, not as a computation.
- RISK: our "no 3-ovoid at q = 7, 9" (exhaustive negative search) may duplicate **nothing found** —
  but a *negative* search is not a proof; do not phrase it as resolving Q9.1. It is consistent with
  BLT's conjecture and with the (verified) fact that all known non-existence machinery stops at
  rank >= 3.
- RISK: 605,800,000 might duplicate an unpublished/ungathered count; the equivalence to "number of
  hemisystems of lines of Q(4,5)" is the phrasing under which such a count would most likely be
  recorded. If we publish the number, state the equivalence and that no prior count was found.
- RISK: citing "Combinatorica 29 (2009) 633-647" is wrong (pages 1-17); and citing BLT's
  Theorem 5.1/Cor 5.2 without the Section 9 conjecture would misrepresent the paper as merely
  constructive.
- RISK: attributing the FFA paper "On m-ovoids of W_3(q)" to Cossidente-Penttila. The authors are
  **Cossidente, Culbert, Ebert, Marino** (FFA 14 (2008) 667-673). Cossidente-Penttila is a
  different paper (hemisystems of the Hermitian surface).
- NOTE (not a risk): the 3-ovoid of W(3,5) needs no external citation. It is BLT's own
  Theorem 6.1 evaluated at q = 5, where (q+1)/2 = 3, i.e. a hemisystem of W(3,5) *is* a 3-ovoid.
- RISK: confusing Q(4,7) with W(3,7). BLT actually *construct* a 3-ovoid of Q(4,7) (Table 1 lists
  m = 3 as known for q = 7). A careless reader/citation could read this as "3-ovoids exist at q = 7".

## Sources (URLs)

- BLT Combinatorica 2009, author OA PDF:
  http://cage.ugent.be/~bamberg/Research_files/Tight%20sets%20and%20m-ovoids%20of%20finite%20generalised%20quadrangles.pdf
- BLT publisher record: https://link.springer.com/article/10.1007/s00493-009-2179-x
- BLT JCTA 2007 companion: https://www.sciencedirect.com/science/article/pii/S0097316507000209
- Cossidente-Culbert-Ebert-Marino, On m-ovoids of W_3(q):
  https://www.sciencedirect.com/science/article/pii/S1071579706000232
  https://dl.acm.org/doi/10.1016/j.ffa.2006.04.001
- De Beule-Mannaert-Smaldore, EJC 2024: https://arxiv.org/abs/2305.06285
  (HTML: https://ar5iv.labs.arxiv.org/html/2305.06285 ; https://doi.org/10.1016/j.ejc.2024.103943)
- Smaldore PhD thesis 2024: https://arxiv.org/abs/2409.11131
- Bamberg-Bishnoi-Ihringer-Ravi: https://arxiv.org/abs/2406.03043
- Ceria-Pavese, The m-ovoids of W(5,2): https://arxiv.org/abs/2207.01128
- Adriaensen-De Beule-Grimaldi-Mannaert: https://arxiv.org/abs/2307.03542
- Gavrilyuk-Metsch-Pavese (modular equality, elliptic quadrics): https://arxiv.org/abs/2111.07350
- Kelly, Constructions of intriguing sets ... field reduction: doi 10.1007/s10623-007-9046-9
- De Bruyn-Vanhove, EJC 2013: doi 10.1016/j.ejc.2012.09.007
- Bamberg-Lansdown-Lee, DCC 2018: https://arxiv.org/abs/1612.07187


