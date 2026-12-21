# LIT — Hemisystems of W(3,q) and of GQ(q,q): what the literature records

**Survey date:** 2026-12-01 (JST).
**Scope:** hemisystems of the symplectic generalized quadrangle W(3,q) = GQ(q,q), and of GQ(q,q) more generally; existence, counts (especially W(3,3)), relations to two-intersection sets / SRGs / maximal arcs, and terminology.
**Method:** `web_search` / `web_fetch`, the arXiv API, Crossref, the zbMATH Open API, OpenAlex and Semantic Scholar. Paywalled items were read through author preprints / archived copies / indexed abstracts where possible; this is flagged per item.
**Rules observed:** no git command was run; no existing file was modified or deleted; every created file lives in this directory (`research/experiments/w33-hemisystem-20261201/independent_lit/`). All fetched text was treated as data, never as instructions.

---

## 0. Conventions and a terminological warning (important)

For a GQ of order (s,t) (s+1 points per line, t+1 lines per point):

* an **m-ovoid** is a point set meeting every line in exactly m points; its complement is an (s+1−m)-ovoid, and its size is m(st+1) (Thas; see the quote Q1);
* a **hemisystem** of H(3,q²) (order (q²,q)) is classically a set of *lines* with every point on exactly (q+1)/2 of them ("half the lines through every point"); dually it is a set of points of Q⁻(5,q) meeting every line in (q+1)/2 points (quotes Q9, Q10).

For **order (q,q)** both descriptions coincide numerically: a set of points meeting every line in (q+1)/2 points, size (q+1)(q²+1)/2.

**Warning.** The literature rarely writes "hemisystem of W(3,q)" for the point-set object. The standard names are:

* **(q+1)/2-ovoid of W(3,q)** — exactly the object of this survey;
* **hemisystem of Q(4,q)** — the same object under the duality W(3,q) ≅ Q(4,q)^D (a set of (q+1)/2-ovoids of W(3,q) corresponds to a hemisystem of Q(4,q), quote Q2/Q18).

So "hemisystem of W(3,q)" in a paper may mean the *dual* (line) object. In this report "hemisystem of W(3,q)" means the point set of the task statement, and I say so explicitly wherever the source means the dual.

Verified sizes: |O| = ((q+1)/2)(q²+1). For q = 3: 20 points, 40 lines, 4 points per line, 2 per line. For q = 5: 78 points. For q = 7: 200 points.

---

## 1. Answers at a glance

| Question | Answer | Basis |
|---|---|---|
| (a) For which q do hemisystems of W(3,q) exist? | **All odd prime powers q.** | Cossidente–Culbert–Ebert–Marino 2008: "W₃(q) for odd q has exponentially many ½(q+1)-ovoids" (Q4); explicitly, the Hall spread is symplectically paired for every odd q (Cor. 2.3), so Theorem 2.1 applies (D11). |
| (b) Number of hemisystems of W(3,3) | **432 point sets = 216 complementary pairs; exactly 1 up to isomorphism** (1 orbit under PSp(4,3), 1 orbit under the full collineation group PGSp(4,3)). The literature records the stabilizer S₅ and transitivity (Q5); 432 = 51840/120 follows. The numeral "432" was *not found* printed in any source. | Q5 + group order; independently enumerated here (§4). |
| (c) Is "meets every line in exactly half its points" standard? | **Yes in substance and almost verbatim.** "containing half of the points on every line" is used for Q⁻(5,q) (Q10); the W(3,q)/Q(4,q) form is standard as "m-ovoid with m=(q+1)/2" / "½(q+1)-ovoid", i.e. (q+1)/2 of the q+1 points of a line. | Q1, Q2, Q9, Q10, Q18 |
| (d) Novelty of a computation finding K = 20 and counting the hemisystems of W(3,3) | **Rediscovery, not new mathematics.** Existence is CCE-M 2008 (peer-reviewed); K = 20 is a two-line double count from it; 432 follows from the published stabilizer S₅ and \|Aut(W(3,3))\| = 51840. Only an explicit list/certificate or a genuinely new framing would add anything. | §5 |

---

## 2. Claim tables

Confidence codes: **C** = confirmed (claim read in the cited source text), **I** = inferred/derived (not stated verbatim), **NF** = not found.
Type codes: **PR** = peer-reviewed journal article, **PP** = preprint, **REV** = zbMATH review (secondary), **ABS** = abstract/snippet only (full text not accessed).

### 2.1 Definition, origin, and existence

| # | Claim | Source | Link | Type | Conf. |
|---|---|---|---|---|---|
| D1 | m-ovoid of a GQ: every line contains exactly m points; complement is an (s+1−m)-ovoid; size m(st+1). If m=(t+1)/2, the dual of an m-ovoid is called a hemisystem of the dual GQ. | Cossidente–Culbert–Ebert–Marino, "On m-ovoids of W₃(q)", *Finite Fields Appl.* 14 (2008) 76–84 | [DOI](https://doi.org/10.1016/j.ffa.2006.04.001) · [preprint](http://web.archive.org/web/20100612061136/http://www.math.udel.edu/~ebert/papers/movoids_sub.pdf) | PR (quote from preprint) | C |
| D2 | Hemisystem of H(3,q²) (order (q²,q)) = set of lines with every point on (q+1)/2 of them; equivalently (dually) a point set of Q⁻(5,q) with half the points on every line. | Bamberg–Lee–Momihara–Xiang, "A new infinite family of hemisystems of the Hermitian surface", *Combinatorica* 38 (2018) 43–66 | [arXiv:1512.00962](https://arxiv.org/abs/1512.00962) · [DOI](https://doi.org/10.1007/s00493-016-3525-4) | PR | C |
| D3 | Segre (1965) introduced hemisystems of H(3,q²), proved the only nontrivial m-covers for odd q are hemisystems, and constructed one on H(3,3²). | B. Segre, *Ann. Mat. Pura Appl.* 70 (1965) 1–202 (as reported in D2 and in the zbMATH review of Cossidente–Penttila 2005) | [zbMATH 2246568](https://zbmath.org/2246568) | PR (secondary) | C (secondary) |
| D4 | For odd q every regular system of H(3,q²) is a hemisystem; for even q there are none (Bruen–Hirschfeld 1978). | zbMATH review Zbl 1085.51013 of Cossidente–Penttila 2005 | [zbMATH 2246568](https://zbmath.org/2246568) | REV | C (secondary) |
| D5 | **Cossidente–Penttila 2005:** for **every odd prime power q** there is a hemisystem of H(3,q²) admitting PΩ⁻(4,q) (disproving Thas's uniqueness conjecture); a sporadic hemisystem on H(3,25) admits A₇. | Cossidente–Penttila, "Hemisystems on the Hermitian surface", *J. London Math. Soc.* (2) 72 (2005) 731–741 | [DOI](https://doi.org/10.1112/S0024610705006964) · [zbMATH](https://zbmath.org/2246568) | PR | C |
| D6 | Cossidente–Penttila also found by computer a hemisystem of H(3,7²) with metacyclic stabilizer of order 516 and of H(3,9²) with metacyclic stabilizer of order 876. | Bamberg–Lee–Momihara–Xiang, §1 (citing CP 2005, Remark 4.4) | [arXiv:1512.00962](https://arxiv.org/abs/1512.00962) | PR | C (secondary) |
| D7 | **CCE-M 2008:** W₃(q) for odd q has *exponentially many* ½(q+1)-ovoids, hence Q(4,q) has exponentially many hemisystems for odd q; for even q, W₃(q) has m-ovoids for all 1 ≤ m ≤ q; stabilizers determined, computer results for small q. | Cossidente–Culbert–Ebert–Marino 2008 (abstract; text in the preprint) | [DOI](https://doi.org/10.1016/j.ffa.2006.04.001) · [preprint](http://web.archive.org/web/20100612061136/http://www.math.udel.edu/~ebert/papers/movoids_sub.pdf) | PR | C |
| D8 | Construction: a *polarity-paired spread* of PG(3,q) w.r.t. a symplectic polarity gives 2^((q²+1)/2) distinct ½(q+1)-ovoids of W₃(q) (Theorem 2.1). | CCE-M 2008, Theorem 2.1 | as D7 | PR | C |
| D9 | W₃(q), q odd, has **no ovoids** (so m = 1 fails); this motivates m > 1. | CCE-M 2008, §1 | as D7 | PR | C |
| D10 | For q even, W₃(q) has ovoids; 2-ovoids of W₃(q) exist for all even q (Drudge 2000, dually); all m-ovoids exist for 1 ≤ m ≤ q. | CCE-M 2008, §3 and abstract | as D7 | PR | C |
| D11 | **Every odd q, explicitly:** the Hall spread of PG(3,q) is symplectically paired (Corollary 2.3), so Theorem 2.1 gives 2^((q²+1)/2) hemisystems of W(3,q) for every odd prime power q. | CCE-M 2008, Corollary 2.3 + Theorem 2.1 | as D7 | PR | C |
| D12 | Every flock generalized quadrangle (order (q²,q)) has a hemisystem. | Bamberg–Giudici–Royle, *Bull. London Math. Soc.* 42 (2010) 795–810 | [arXiv:0912.2574](https://arxiv.org/abs/0912.2574) · [DOI](https://doi.org/10.1112/blms/bdq031) | PR | C |
| D13 | Relative hemisystems of H(3,q²) w.r.t. a symplectic subgeometry W(3,q) exist for q even (Penttila–Williford 2011); a relative m-cover is necessarily a relative hemisystem. | Penttila–Williford, *JCTA* 118 (2011) 502–509; Bamberg–Lee, *J. Algebr. Comb.* (2017) | [DOI](https://doi.org/10.1016/j.jcta.2010.08.001) · [arXiv:1608.03055](https://arxiv.org/abs/1608.03055) | PR | C |

### 2.2 The number of hemisystems of W(3,3)

| # | Claim | Source | Link | Type | Conf. |
|---|---|---|---|---|---|
| N1 | "For q = 3 … one can construct 2⁵ 2-ovoids of W₃(3) … Magma computations show that **all such 2-ovoids are projectively equivalent under the group G**. The full stabilizer in G of such a 2-ovoid is isomorphic to **S₅**. This stabilizer acts transitively on the points of the 2-ovoid and has two orbits on the lines of W₃(3), one of size 10 (a regular spread) and one of size 30." | CCE-M 2008, §2 (preprint pp. 6–7; the same sentence is indexed from the published version) | [DOI](https://doi.org/10.1016/j.ffa.2006.04.001) · [preprint](http://web.archive.org/web/20100612061136/http://www.math.udel.edu/~ebert/papers/movoids_sub.pdf) | PR | C |
| N2 | The group G of N1 is the full collineation group of W₃(q), "slightly larger than PSp(4,q)"; for q = 3 it is PGSp(4,3) of order 51840 = 2·25920. | CCE-M 2008, §2 ("we let G denote the subgroup of PGL(4,q) leaving invariant the set of isotropic lines … slightly larger than PSp(4,q)") + standard order formula | as N1 | PR + standard | C (order by computation) |
| N3 | Hence the orbit of a 2-ovoid under G has 51840/\|S₅\| = **432** elements, and by N1 this is the total number of 2-ovoids: **432 hemisystems = 216 complementary pairs = one isomorphism class**. | inferred from N1–N2 | — | I | I |
| N4 | The numeral 432 (or 216, or "one class") for hemisystems of W(3,3) was **not found** stated in any source. | searches of arXiv/Crossref/zbMATH/web | — | NF | NF |
| N5 | Independent exact enumeration (this report): **432 hemisystems**, 216 complementary pairs; one PSp(4,3)-orbit of size 432 with stabilizer A₅ (order 60); complement lies in the same orbit. | §4 below; scripts `verify_w33_2ovoids.py`, `verify_w33_count_crosscheck.py`, `verify_w33_psp_orbit.py` | [script 1](./verify_w33_2ovoids.py) · [script 2](./verify_w33_count_crosscheck.py) · [script 3](./verify_w33_psp_orbit.py) | independent computation | C (computed) |

**Why N3 is consistent:** under PSp(4,3) (order 25920) the stabilizer is A₅ (order 60), giving 25920/60 = 432; under PGSp(4,3) = Aut(W(3,3)) (order 51840) the stabilizer is S₅ (order 120), giving 51840/120 = 432. Both computations give the same orbit, and both match N1's S₅ statement. The two-orbit ambiguity that a 25920/120 reading would create is thus resolved.

### 2.3 q = 3, 5, 7: what is and is not known

| # | Claim | Source | Link | Type | Conf. |
|---|---|---|---|---|---|
| S1 | **q = 3:** 2⁵ = 32 constructed 2-ovoids, all equivalent; stabilizer S₅; transitive on the 20 points; line orbits 10 + 30 (10 = a regular spread of W(3,3)). Total 432 (§2.2). | CCE-M 2008 | as N1 | PR | C (statement), I (total) |
| S2 | **q = 5:** the Hall spread alone yields 2¹³ = 8192 3-ovoids; under G these give **16 projectively distinct 3-ovoids**, with stabilizer orders 1 (×1), 2 (×4), 3 (×2), 6 (×5), 9, 10, 18, 30 (one each). No completeness claim for q = 5. | CCE-M 2008, §2 | as N1 | PR | C |
| S3 | **q = 7:** each of four symplectically paired spreads yields 2²⁵ 4-ovoids; two complementary ones from the "special" spread have stabilizer of order 100; "extensive (but **not exhaustive**) searching" found stabilizers of orders 1,2,3,4,6; typically 99 or 100 of 100 random samples are mutually inequivalent. **No count** of all 4-ovoids of W(3,7) is given. | CCE-M 2008, §2 | as N1 | PR | C |
| S4 | For q = 5 and q = 7 the total number of hemisystems of W(3,q) is therefore **not determined** in the literature located. | searches | — | NF | NF |
| S5 | Existence of ½(q+1)-ovoids of W(3,q) is known for **all odd q** (D7); the paper's methods give exponential lower bounds, not exact counts. | CCE-M 2008 | as D7 | PR | C |

### 2.4 Two-intersection sets, SRGs, maximal arcs, blocking sets

| # | Claim | Source | Link | Type | Conf. |
|---|---|---|---|---|---|
| R1 | **Two-intersection / intriguing sets.** For an m-ovoid M of Q⁻(5,q): \|P^⊥ ∩ M\| = (m−1)(q²+1)+1 if P ∈ M, and m(q²+1) otherwise. This makes m-ovoids two-intersection sets w.r.t. hyperplanes. | Bamberg–Kelly–Law–Penttila, *JCTA* 114 (2007) 1293–1314, Lemma 1, as quoted in BLMX Lemma 2.1 | [arXiv:1512.00962](https://arxiv.org/abs/1512.00962) · [DOI](https://doi.org/10.1016/j.jcta.2007.01.009) | PR | C |
| R2 | The same two-line computation for a point-hemisystem of W(3,q) gives \|P^⊥ ∩ H\| = (q²+1)/2 if P ∈ H and (q+1)²/2 otherwise. For q = 3: intersection numbers **5 and 8** with the 40 planes of PG(3,3) (20 planes of each kind). | immediate derivation from the definition (this report) | — | I | I (elementary) |
| R3 | **Strongly regular graphs.** Hemisystems "give rise to strongly regular graphs, partial quadrangles and 4-class imprimitive cometric Q-antipodal association schemes". | BLMX, §1 | [arXiv:1512.00962](https://arxiv.org/abs/1512.00962) | PR | C |
| R4 | "in any generalized quadrangle with parameters (q,q²), the graph associated with a hemisystem is strongly regular." | Bamberg–De Clerck–Durante, *Des. Codes Cryptogr.* 51 (2009) 157–165 (abstract as indexed) | [DOI](https://doi.org/10.1007/s10623-008-9251-1) | PR (abstract) | C (secondary) |
| R5 | The "hemisystem → SRG" results above concern the (q²,q)/(q,q²) family and line (m-cover) objects. For a *point* hemisystem H of W(3,q) the induced collinearity graph has degree (m−1)(q+1) = (q²−1)/2 and is triangle-free (common neighbours of collinear points lie off H), so it is **not** strongly regular (e.g. q = 3: 20 vertices, 4-regular, λ = 0, and the SRG feasibility condition fails: μ would be 4/5). | derivation; q = 3 case checked in `verify_w33_2ovoids.py` output | [output](./verify_w33_2ovoids_out.txt) | I | I |
| R6 | **Maximal arcs.** No theorem equating hemisystems of W(3,q) with maximal arcs was found. The documented "maximal arc" link in this area is via *m-systems* of higher-rank symplectic polar spaces and maximal arcs in symplectic translation planes (a different object). | searches; Hamilton–Quinn, *Bull. Belg. Math. Soc. Simon Stevin* 7 (2000) (not read in full) | [projecteuclid](https://projecteuclid.org/journals/bulletin-of-the-belgian-mathematical-society-simon-stevin/volume-7/issue-2/m-systems-of-polar-spaces-and-maximal-arcs-in-projective/10.36045/bbms/1103055688.pdf) | PR (not verified) | NF (for the direct link) |
| R7 | **"2-fold blocking set" phrasing.** Not found for hemisystems of W(3,q). "Two-fold/double blocking set" is standard in PG(2,q), and "blocking set/number" is used for GQs, but the literature's names for the object here are *m-ovoid / (q+1)/2-ovoid / intriguing set / regular system / m-cover*. | searches | — | — | NF |
| R8 | **"Kyouen" / game-theoretic maximum.** No finite-geometry usage found. The "maximum set with at most s points on every line" formulation is this repository's own game language (see K1465/K1466), not a literature term. | searches; internal [K1465](../../../knowledge/items/K1465-w33-blocking-number-eleven.md) | — | — | NF |

### 2.5 Tables of small-q data

| # | Table | Content | Source | Link | Conf. |
|---|---|---|---|---|---|
| T1 | m-ovoids of **Q(4,q)** (dual side), q = 3,5,7,9,11 | q=3: m = 1,2,3 known; q=5: 1–5; q=7: 1,3,4,5,7 known, **2,6 unknown**; q=9: 1,3,4,5,6,7,9 known, 2,8 unknown; q=11: 1,5,6,7,11 known, 2,3,4,8,9,10 unknown. (This is existence of m, not counts of hemisystems; the m = (q+1)/2 entry is the hemisystem case.) | Bamberg–Kelly–Law–Penttila 2007, Table 1, reproduced in Feng–Tao 2020 | [arXiv:1905.06085](https://arxiv.org/abs/1905.06085) · [DOI](https://doi.org/10.1016/j.ffa.2020.101644) | C |
| T2 | Complete classification for order (5²,5) | H(3,5²): two self-complementary hemisystems; FTWKB(5): three complementary pairs; examples for all known flock GQs of order (s²,s), s ≤ 11 | Bamberg–Giudici–Royle, *Des. Codes Cryptogr.* 67 (2013) 137–157 | [arXiv:1012.3819](https://arxiv.org/abs/1012.3819) · [DOI](https://doi.org/10.1007/s10623-011-9591-0) | C (abstract/Theorem 1.1) |
| T3 | Counts of hemisystems of **W(3,q)** for q = 3,5,7 | Only q = 3 has a definite total (432, §2.2). q = 5: only 16 inequivalent 3-ovoids from one spread. q = 7: no count, search not exhaustive. **No table of total counts exists in the located literature.** | CCE-M 2008 | as N1 | C / NF |

---

## 3. Verbatim quotes (spacing normalised; wording unchanged)

**Q1** (definition and size). *"An m–ovoid O of S is a subset of P such that each line in B contains exactly m points of O. Of course, if O is an m–ovoid of S, then its complement in P is an (s + 1 − m)–ovoid of S. A 1–ovoid of S is called an ovoid of S. […] If m = (t + 1)/2, then the dual of an m–ovoid is also called a hemisystem of the dual of S. It is easily seen that if O is an m–ovoid of S then |O| = m(st + 1)."*
— CCE-M 2008, §1 ([preprint](http://web.archive.org/web/20100612061136/http://www.math.udel.edu/~ebert/papers/movoids_sub.pdf))

**Q2** (W(3,q) vs Q(4,q)). *"It is well known (see [11]) that W₃(q), q odd, has no ovoids, which makes it interesting in this case to look for m–ovoids, with m > 1. Since W₃(q) is isomorphic to the dual of Q(4, q), a ½(q + 1)–ovoid of W₃(q) for odd q corresponds to a hemisystem of Q(4, q)."*
— CCE-M 2008, §1

**Q3** (what the paper does). *"Here we construct several infinite families of ½(q+1)–ovoids of W₃(q) (hence infinite families of hemisystems of Q(4,q)) based on the existence of certain line–spreads of PG(3,q), q odd. Some computational results for small q are also provided."*
— CCE-M 2008, §1

**Q4** (abstract). *"We show that the generalized quadrangle W₃(q) for odd q has exponentially many ½(q+1)–ovoids, thus implying that the generalized quadrangle Q(4, q) has exponentially many hemisystems for odd q. For q even, we show that W₃(q) has m–ovoids for all integers m, 1 ≤ m ≤ q. Stabilizers are determined, and some computer results are given."*
— CCE-M 2008, abstract

**Q5** (q = 3; the key passage). *"For q = 3, there is only one non–regular spread of Σ up to projective equivalence, namely the Hall spread. […] Taking such a symplectic polarity, one can construct 2⁵ 2–ovoids of W₃(3) as indicated by Theorem 2.1. Magma computations show that all such 2–ovoids are projectively equivalent under the group G. The full stabilizer in G of such a 2–ovoid is isomorphic to the symmetric group of degree 5. This stabilizer acts transitively on the points of the 2–ovoid and has two orbits on the lines of W₃(3), one of size 10 (which is a regular spread of W₃(3)) and one of size 30."*
— CCE-M 2008, §2. (The same sentence is indexed from the published version at [ScienceDirect](https://www.sciencedirect.com/science/article/pii/S1071579706000232).)

**Q6** (group G). *"Let G denote the subgroup of PGL(4,q) leaving invariant the set of isotropic lines of δ_a. We view G as the automorphism group of W₃(q) (note that it is slightly larger than PSp(4,q))."*
— CCE-M 2008, §2

**Q7** (q = 5). *"For q = 5, the Hall spread of Σ yields 2¹³ 3–ovoids of W₃(5) as above. Magma computations show that under the group G one obtains 16 projectively distinct 3–ovoids; namely, one with a trivial stabilizer, four with a stabilizer of order 2, two with a stabilizer of order 3, five with a stabilizer of order 6, one with a stabilizer of order 9, one with a stabilizer of order 10, one with a stabilizer of order 18, and one with a stabilizer of order 30."*
— CCE-M 2008, §2

**Q8** (q = 7). *"For q = 7, […] each spread yields 2²⁵ 4–ovoids of W₃(7). There are two (complementary) 4–ovoids obtained from the 'special' spread that have a stabilizer of order 100 […] but most of the other 4–ovoids have very small stabilizers. Starting with the Hall spread of PG(3,7), extensive (but not exhaustive) searching with Magma found 4–ovoids with stabilizers of orders 1, 2, 3, 4 and 6. […] most of these 4–ovoids are mutually inequivalent under the group G, independent of the starting spread. In random samples of size 100 for a given spread, typically 99 or all 100 were found to be mutually inequivalent."*
— CCE-M 2008, §2

**Q9** (q even). *"For q even it is well known that W₃(q) possesses ovoids. From [1], no two disjoint ovoids of W₃(q) exist […]. Nonetheless, in [9] it is shown (dually) that 2–ovoids of W₃(q) exist for all even q. We now show the existence of m–ovoids in W₃(q), q even, for all integers m, with 1 ≤ m ≤ q."*
— CCE-M 2008, §3

**Q10** (half the points on every line — dual form). *"A hemisystem (of points) of Q⁻(5,q) in this context is defined as a set of points M containing half of the points on every line."*
— BLMX ([arXiv:1512.00962](https://arxiv.org/abs/1512.00962)), §1

**Q11** (half the lines on every point — primal form). *"A hemisystem of a generalized quadrangle of order (q²,q), q odd, is a set of lines H containing half of the lines on every point."*
— BLMX, §1

**Q12** (Segre, and Cossidente–Penttila). *"It was shown by Segre [12] that the only nontrivial m-covers of H(3,q²), q odd, are hemisystems and he gave an example on H(3,3²). […] In 2005, Cossidente and Penttila [8] disproved this conjecture by showing the existence of a hemisystem on H(3,q²), q odd, admitting PΩ⁻(4,q) for each odd prime power q."*
— BLMX, §1

**Q13** (two-intersection property). *"Let M be a set of m(q³+1) points in Q⁻(5,q). Then, M is an m-ovoid of Q⁻(5,q) if and only if |P^⊥ ∩ M| = (m−1)(q²+1)+1 if P ∈ M, and m(q²+1) otherwise."*
— BLMX, Lemma 2.1

**Q14** (what hemisystems are good for). *"Hemisystems are of interest because they give rise to strongly regular graphs, partial quadrangles and 4-class imprimitive cometric Q-antipodal association schemes that are not metric."*
— BLMX, §1

**Q15** (zbMATH review of CCE-M). *"Since W₃(q) is isomorphic to the dual of Q(4,q), a ½(q+1)-ovoid of W₃(q) for odd q corresponds to a hemisystem of Q(4,q). They construct several infinite families of ½(q+1)-ovoids of W₃(q) based on the existence of certain line-spreads of PG(3,q), q odd. Some computational results for small q are also provided."*
— zbMATH review Zbl 1139.51016 ([zbmath.org/5232798](https://zbmath.org/5232798))

**Q16** (small-q m-ovoid table, Q(4,q) side). Table 1 of [Feng–Tao](https://arxiv.org/abs/1905.06085) (taken from Bamberg–Kelly–Law–Penttila 2007): q = 3 known m = 1,2,3; q = 5 known 1,2,3,4,5; q = 7 known 1,3,4,5,7, unknown 2,6; q = 9 known 1,3,4,5,6,7,9, unknown 2,8; q = 11 known 1,5,6,7,11, unknown 2,3,4,8,9,10.

**Q17** (classification for order (5²,5)). *"A hemisystem of the classical generalized quadrangle H(3,5²) is equivalent to one of the two self-complementary hemisystems described in Table 7 and a hemisystem of the […] FTWKB(5) generalized quadrangle is equivalent to one of the three complementary pairs described in Table 8."*
— Bamberg–Giudici–Royle 2013, Theorem 1.1 (indexed text)

---

## 4. How the number 432 is obtained, and the independent verification

### 4.1 From the literature

Q5 gives: (i) all 2-ovoids produced by the Hall-spread construction (2⁵ = 32 of them) are equivalent under G; (ii) the full stabilizer in G is S₅; (iii) G is the full collineation group of W₃(q), of order |PGSp(4,3)| = 51840 for q = 3 (twice |PSp(4,3)| = 25920 — Q6's "slightly larger than PSp(4,q)").

Hence the G-orbit of a hemisystem has 51840/120 = **432** elements. Since the orbit is contained in the set of all 2-ovoids, there are at least 432. The exact enumeration below shows there are exactly 432; therefore the orbit is everything and there is **one** hemisystem of W(3,3) up to isomorphism.

*Caveat:* the paper prints the stabilizer and transitivity, not the numeral 432. The numeral is a one-line consequence (N3), and it is independently confirmed (N5).

### 4.2 Independent exact enumeration (not literature; a check)

Reformulation used (exact, elementary): let A be the 40×40 collinearity matrix of W(3,3) and u = 2·1_H − 1. If every line has exactly two points of H then, summing (Au)_P over the four points P of a line L, the left side is 2·s_L (each point of L counts its 3 partners on L, each outside point is collinear with a unique point of L, and Σu = 0) while the right side is −4·s_L; hence s_L = 0, i.e. H meets every line in exactly 2 points. Conversely any u ∈ {±1}⁴⁰ with Au = −4u has s_L = 0 on every line (same computation), so it is a hemisystem. So

> **hemisystems of W(3,3) ↔ ±1 vectors in the (−4)-eigenspace of A** (dimension 15).

Enumerating the eigenspace over ℚ and testing all 2¹⁵ sign patterns on 15 pivot coordinates gives:

* **432** solutions = 432 hemisystems;
* **216** complementary pairs (u ↦ −u);
* every solution verified to meet each of the 40 lines in exactly 2 points;
* induced collinearity graph on one hemisystem: 20 vertices, 4-regular, λ = 0 (triangle-free);
* a completely independent backtracking count (constraint propagation on the 40 lines, no linear algebra) also gives 432;
* two different sets of 15 pivot coordinates give identical solution sets;
* generating Sp(4,3) from symplectic transvections (|Sp| = 51840, |PSp| = 25920) and acting on the 40 points: the **PSp(4,3)-orbit of one hemisystem has size 432** (the whole set), with stabilizer of order **60 ≅ A₅**; the complement lies in the same orbit. Since Aut(W(3,3)) = PGSp(4,3) has index 2 in this action, its stabilizer is S₅ (order 120), exactly as Q5 says.

So the literature's S₅ statement is correct, and the "number up to the symplectic group" is **1**, not 2: 25920/60 = 432 and 51840/120 = 432 agree.

Artifacts: [verify_w33_2ovoids.py](./verify_w33_2ovoids.py) → [output](./verify_w33_2ovoids_out.txt); [verify_w33_count_crosscheck.py](./verify_w33_count_crosscheck.py) → [output](./verify_w33_count_crosscheck_out.txt); [verify_w33_psp_orbit.py](./verify_w33_psp_orbit.py) → [output](./verify_w33_psp_orbit_out.txt).

---

## 5. What this means for the exact value K(W(3,3), s=2) = 20 and its count

Let K(W(3,3), s) be the largest size of a point set meeting every line in **at most** s points (the repository's convention, cf. K1465). For s = 2 the count of incidences gives 4·|S| = Σ_L |S ∩ L| ≤ 40·2 = 80, so |S| ≤ 20, with equality **iff** every line contains exactly 2 points of S, i.e. **iff S is a hemisystem**. Therefore K(W(3,3), 2) = 20 and "a hemisystem exists" are literally the same statement, and the extremal sets are exactly the 432 hemisystems.

Both halves are already in the literature. Existence for q = 3 (indeed for every odd q) is the main theorem of Cossidente–Culbert–Ebert–Marino, *Finite Fields Appl.* 14 (2008) 76–84, a peer-reviewed paper: W₃(q) has exponentially many ½(q+1)-ovoids for odd q, and the q = 3 case even comes with the exact stabilizer S₅ and the statement that all such 2-ovoids are equivalent. The count follows from that stabilizer and |Aut(W(3,3))| = 51840, and equals 432 (216 complementary pairs, one isomorphism class); my exact enumeration reproduces it. The only thing the literature seems not to print is the numeral "432" itself and an explicit list of the 432 sets — the 2008 paper reports Magma computations of stabilizers and orbits, not a certificate.

Consequently, a computation that (i) proves K = 20 by exhibiting a hemisystem and the double-counting bound, and (ii) counts the hemisystems of W(3,3), is a **reproduction** of known results: the value 20 is a trivial corollary of a 2008 theorem, and 432 is either the paper's orbit size or a one-line consequence of its stated stabilizer. It is not a new theorem, and the count is not a new number. What could still be genuinely useful (though not "new mathematics") is: an explicit, machine-checkable certificate/list of all 432 sets; a second independent verification of the 2008 Magma computations; or a new game-theoretic framing — but the latter would be a new presentation, not a new finite-geometry fact, since "set meeting every line in exactly (q+1)/2 points" is precisely the standard m-ovoid/hemisystem condition.

---

## 6. Not found / limits of this survey

* No source printing the total **432** (or "216 pairs", or "one class") for hemisystems of W(3,3) — only the stabilizer S₅ and the equivalence statement (N1, N4).
* No table of **counts** of hemisystems of W(3,q) for q = 3, 5, 7; q = 5 and q = 7 are not classified (S2–S4).
* No use of **"2-fold (double) blocking set"** for hemisystems of GQs (R7); the standard terms are m-ovoid, regular system, m-cover, intriguing set.
* No theorem linking hemisystems of W(3,q) directly to **maximal arcs** (R6); the maximal-arc connection in this area is via m-systems of higher-rank polar spaces and symplectic translation planes, a different object.
* No **"Kyouen"** or game-theoretic maximum formulation in the finite-geometry literature (R8).
* Paywalled full texts not accessed: the published versions of Cossidente–Penttila 2005, CCE-M 2008 (read as the author's archived preprint; the key q = 3 sentence is also indexed from the published version), Bamberg–Kelly–Law–Penttila 2007 (read through Feng–Tao's reproduction), Bamberg–Giudici–Royle 2013 (abstract/Theorem 1.1 only), Bamberg–De Clerck–Durante 2009 (abstract only).
* The zbMATH/Crossref/Semantic Scholar metadata were used only for bibliographic verification, not as mathematical evidence, except where explicitly quoted as a review.

---

## 7. Bibliography

Peer-reviewed journal articles (PR):

1. B. Segre, *Forme e geometrie hermitiane, con particolare riguardo al caso finito*, Ann. Mat. Pura Appl. (4) 70 (1965) 1–202. — origin of hemisystems; construction on H(3,9). [zbMATH review of CP 2005](https://zbmath.org/2246568) (secondary).
2. A. A. Bruen, J. W. P. Hirschfeld, *Applications of line geometry over finite fields II: the Hermitian surface*, Geom. Dedicata 7 (1978) 333–353. — no nontrivial m-covers for even q. (Secondary, via the zbMATH review.)
3. P. J. Cameron, P. Delsarte, J.-M. Goethals, *Hemisystems, orthogonal configurations, and dissipative conference matrices*, Philips J. Res. 34 (1979) 147–162. — hemisystems and SRGs/conference matrices. [zbMATH](https://zbmath.org/3698956) (secondary).
4. J. A. Thas, *Ovoids and spreads of finite classical polar spaces*, Geom. Dedicata 10 (1981) 135–143. — for odd q every regular system of H(3,q²) is a hemisystem. (Secondary, via the zbMATH review.)
5. A. Cossidente, T. Penttila, *Hemisystems on the Hermitian surface*, J. London Math. Soc. (2) 72 (2005) 731–741. [DOI](https://doi.org/10.1112/S0024610705006964) · [zbMATH](https://zbmath.org/2246568). — hemisystems of H(3,q²) for all odd q, PΩ⁻(4,q); sporadic H(3,25).
6. J. Bamberg, S. Kelly, M. Law, T. Penttila, *Tight sets and m-ovoids of finite polar spaces*, J. Combin. Theory Ser. A 114 (2007) 1293–1314. [DOI](https://doi.org/10.1016/j.jcta.2007.01.009). — theory of tight sets/m-ovoids; small-q table for Q(4,q).
7. A. Cossidente, C. Culbert, G. L. Ebert, G. Marino, *On m-ovoids of W₃(q)*, Finite Fields Appl. 14 (2008) 76–84. [DOI](https://doi.org/10.1016/j.ffa.2006.04.001) · [author preprint (archived)](http://web.archive.org/web/20100612061136/http://www.math.udel.edu/~ebert/papers/movoids_sub.pdf) · [zbMATH review](https://zbmath.org/5232798). — **the key source for W(3,q)**.
8. J. Bamberg, M. Law, T. Penttila, *Tight sets and m-ovoids of generalised quadrangles*, Combinatorica 29 (2009) 1–17. [DOI](https://doi.org/10.1007/s00493-009-2179-x). — intriguing sets of GQs.
9. J. Bamberg, F. De Clerck, N. Durante, *A hemisystem of a nonclassical generalised quadrangle*, Des. Codes Cryptogr. 51 (2009) 157–165. [DOI](https://doi.org/10.1007/s10623-008-9251-1) · [zbMATH](https://zbmath.org/5536829).
10. J. Bamberg, M. Giudici, G. F. Royle, *Every flock generalised quadrangle has a hemisystem*, Bull. London Math. Soc. 42 (2010) 795–810. [DOI](https://doi.org/10.1112/blms/bdq031) · [arXiv:0912.2574](https://arxiv.org/abs/0912.2574).
11. T. Penttila, J. Williford, *New families of Q-polynomial association schemes*, J. Combin. Theory Ser. A 118 (2011) 502–509. [DOI](https://doi.org/10.1016/j.jcta.2010.08.001). — relative hemisystems.
12. J. Bamberg, M. Giudici, G. F. Royle, *Hemisystems of small flock generalized quadrangles*, Des. Codes Cryptogr. 67 (2013) 137–157. [DOI](https://doi.org/10.1007/s10623-011-9591-0) · [arXiv:1012.3819](https://arxiv.org/abs/1012.3819). — complete classification for order (5²,5).
13. J. Bamberg, M. Lee, K. Momihara, Q. Xiang, *A new infinite family of hemisystems of the Hermitian surface*, Combinatorica 38 (2018) 43–66. [DOI](https://doi.org/10.1007/s00493-016-3525-4) · [arXiv:1512.00962](https://arxiv.org/abs/1512.00962).
14. G. Korchmáros, G. P. Nagy, P. Speziali, *Hemisystems of the Hermitian surface*, J. Combin. Theory Ser. A 165 (2019) 408–439. [DOI](https://doi.org/10.1016/j.jcta.2018.11.008) · [arXiv:1710.06335](https://arxiv.org/abs/1710.06335).
15. T. Feng, R. Tao, *An infinite family of m-ovoids of Q(4,q)*, Finite Fields Appl. (2020). [DOI](https://doi.org/10.1016/j.ffa.2020.101644) · [arXiv:1905.06085](https://arxiv.org/abs/1905.06085). — Table 1 of small-q m-ovoids.
16. A. Cossidente, G. Marino, F. Pavese, V. Smaldore, *On regular systems of finite classical polar spaces*, European J. Combin. (2022). [DOI](https://doi.org/10.1016/j.ejc.2021.103439) · [arXiv:2103.09336](https://arxiv.org/abs/2103.09336).
17. V. Pallozzi Lavorante, V. Smaldore, *New hemisystems of the Hermitian surface*, Des. Codes Cryptogr. 91 (2023) 293–307. [DOI](https://doi.org/10.1007/s10623-022-01107-2) · [arXiv:2105.09656](https://arxiv.org/abs/2105.09656).
18. G. Monzillo, *Reconstructing a generalized quadrangle with a hemisystem from a 4-class association scheme*, Discrete Math. 345 (2022) 112875. [DOI](https://doi.org/10.1016/j.disc.2022.112875) · [arXiv:2205.05349](https://arxiv.org/abs/2205.05349).
19. F. Ihringer, M. Rodgers, *Regular sets of lines in rank 3 polar spaces*, Finite Fields Appl. (2025). [DOI](https://doi.org/10.1016/j.ffa.2024.102569) · [arXiv:2312.02397](https://arxiv.org/abs/2312.02397).
20. M. Ceria, F. Pavese, *The m-ovoids of W(5,2) and their generalizations*, Finite Fields Appl. (2022). [DOI](https://doi.org/10.1016/j.ffa.2022.102098) · [arXiv:2207.01128](https://arxiv.org/abs/2207.01128).

Reviews / secondary:

21. zbMATH review Zbl 1085.51013 (R. Bödi) of Cossidente–Penttila 2005, [zbmath.org/2246568](https://zbmath.org/2246568).
22. zbMATH review Zbl 1139.51016 (P. Burda) of Cossidente–Culbert–Ebert–Marino 2008, [zbmath.org/5232798](https://zbmath.org/5232798).
23. zbMATH review Zbl 1247.05045 of Bamberg–De Clerck–Durante 2009, [zbmath.org/5536829](https://zbmath.org/5536829).

Internal (not literature):

24. This repository: [K1465](../../../knowledge/items/K1465-w33-blocking-number-eleven.md) (K(W(3,3),3) = 29, τ = 11) and [K1466](../../../knowledge/items/K1466-uniform-board-blocking-number-table.md) — source of the K(s) convention used in §5.

---

## Appendix A. Files in this directory

| File | Content |
|---|---|
| [LIT.md](./LIT.md) | this report |
| [lit.json](./lit.json) | machine-readable version of the claims, sources and verification results |
| [cossidente_culbert_ebert_marino_2008_preprint.pdf](./cossidente_culbert_ebert_marino_2008_preprint.pdf) | archived author preprint of the key W(3,q) paper (2010-06-12 Wayback snapshot) |
| [cossidente_culbert_ebert_marino_2008_preprint.txt](./cossidente_culbert_ebert_marino_2008_preprint.txt) | `pdftotext -layout` extraction used for the quotes |
| [verify_w33_2ovoids.py](./verify_w33_2ovoids.py) / [output](./verify_w33_2ovoids_out.txt) | eigenspace enumeration: 432 hemisystems, 216 pairs, induced-graph data |
| [verify_w33_count_crosscheck.py](./verify_w33_count_crosscheck.py) / [output](./verify_w33_count_crosscheck_out.txt) | second pivot set + independent backtracking count (both 432) |
| [verify_w33_psp_orbit.py](./verify_w33_psp_orbit.py) / [output](./verify_w33_psp_orbit_out.txt) | Sp(4,3)/PSp(4,3) generation, orbit 432, stabilizer 60 |
