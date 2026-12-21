# m-ovoids of W(3,q) for q odd — literature status

**Experiment:** `research/experiments/w37-movoid-literature-20261204/`
**Date of search:** 2026-12-04 (UTC)
**Question addressed:** the repository's open question **Q9.1** — *does W(3,7) have a 3-ovoid?*
**Companion artifacts in this directory:** `two_char_singer.py` (a ~1 s sanity check, see §7),
`two_char_singer.out.json` (its output), `scratch/` (downloaded sources and text conversions).

---

## 0. Conventions, and how to read this note

* `W(3,q)` = rank-2 symplectic polar space = GQ of order `(q,q)`: `(q²+1)(q+1)` points, `(q²+1)(q+1)` lines,
  `q+1` points per line, `q+1` lines per point. Its **point/line dual is `Q(4,q)`** (parabolic quadric of `PG(4,q)`).
* An **m-ovoid** of a GQ of order `(s,t)` is a point set meeting every line in exactly `m` points;
  then `|S| = m(st+1)` (Thas 1989, Lemma 1, as quoted by Bamberg–Law–Penttila §3). For `GQ(q,q)`:
  **`|S| = m(q²+1)`**. For `q = 7`: `|W(3,7)| = 400`, and `m = 3` would mean **150 points**.
* Complement of an m-ovoid is a `(q+1−m)`-ovoid, so for `q = 7` the values `m` and `8−m` are the same question.
* **"Read"** below means: I obtained the text (author PDF, publisher PDF, or arXiv) and quote from it.
  Where I quote an author preprint I say so; journal volume/page data is from Crossref metadata, i.e. it describes
  the published version, not necessarily the file I read. Anything I did not read is listed in §8/§9 and
  **no claim rests on it**.
* **Pagination caveat.** Quotes are pinned to *section / theorem* numbers, not to page numbers, except where the
  journal page range is known from Crossref. The text conversions I worked from (author preprints) do not give
  reliable page boundaries, so I do not report preprint page numbers. This is deliberate: a quote located by
  "§5, Theorem 5.1" is checkable, a guess at "p. 6" is not.
* Duality dictionary (trap-avoidance; all four statements are used below):

| object | m-ovoid of it = | dual of it | in the dual, the same object is |
|---|---|---|---|
| `W(3,q)` | point set, `m` per totally isotropic line | `Q(4,q)` | an **m-cover of lines** of `Q(4,q)` |
| `Q(4,q)` | point set of the quadric, `m` per line of the quadric | `W(3,q)` | an **m-cover of lines** of `W(3,q)` |
| `H(3,q²)` (order `(q²,q)`) | point set, `m` per line | `Q⁻(5,q)` (order `(q,q²)`) | an **m-cover of lines** of `Q⁻(5,q)` |
| `Q⁻(5,q)` | point set, `m` per line | `H(3,q²)` | Segre's "m-regular system" of `H(3,q²)` |

  Consequently **m-ovoids of `W(3,q)` and m-ovoids of `Q(4,q)` are different objects**, even though the two
  GQs are dual: each is the *line cover* of the other. For `q` odd they are **not** the same object, because
  `W(3,q)` is **not** self-dual for odd `q` (see §5).

---

## 1. Which m-ovoids of W(3,q) are actually constructed for odd q?

### 1.1 Answer in one line

For `q` odd, the only `m` for which m-ovoids of `W(3,q)` are **published** are

> **`m ∈ {0} ∪ {2, 4, 6, …, q+1} ∪ {(q+1)/2}**, where `m = 0` is the empty set and `m = q+1` the whole point set.

The even family is **two constructions deep** (2-ovoids glued along a partition; §1.2), and the `(q+1)/2` family is
**real and published twice independently** (§1.3). Note the arithmetic point that matters for Q9.1:

> `(q+1)/2` is **odd exactly when `q ≡ 1 (mod 4)`**. For `q ≡ 3 (mod 4)` — in particular **q = 7**, where
> `(q+1)/2 = 4` — the `(q+1)/2` family is *already contained in the even family* and contributes **no odd m**.

So at `q = 7` the literature spectrum is exactly `{0, 2, 4, 6, 8}`, and `m = 3` (equivalently `m = 5`) is covered by
**no published construction**. `m = 1` and `m = 7` are excluded because `W(3,q)` has no ovoids for odd `q` (§1.4).

### 1.2 The even family: 2-ovoids, a partition, and hence all even m

**Source A: J. Bamberg, M. Law, T. Penttila, *Tight sets and m-ovoids of generalised quadrangles*,
Combinatorica **29** (2009) 1–17, DOI `10.1007/s00493-009-2179-x`.** [read: author preprint, 12 pp.]

Abstract (verbatim):

> "In the classical generalised quadrangles, we construct new m-ovoids and tight sets. In particular, we
> construct m-ovoids of W(3,q), q odd, for all even m; we construct (q+1)/2-ovoids of W(3,q) for q odd; and we
> give a lower bound on m for m-ovoids of H(4,q²)."

**Theorem 5.1** (verbatim, §5):

> "Let q be odd, let O be an ovoid of PG(3,q), let ρ be the associated polarity of O, and let σ be a null
> polarity of PG(3,q) such that at each point P of O, there is precisely one tangent line at P which is self-polar
> with respect to σ. Then Oρσ is an ovoid of PG(3,q) disjoint from O, and O ∪ Oρσ is a 2-ovoid of W(3,q)."

**Corollary 5.2** (verbatim, §5, immediately after Thm. 5.1) — this is also the answer to Question 4 of the task:

> "For q odd, there is a partition of W(3,q) into 2-ovoids and hence for all even m, there exist m-ovoids of
> W(3,q) (for some q)."

The proof's mechanism (verbatim, in the proof of Cor. 5.2):

> "Then C induces a cyclic subgroup G of PGL(4,q) of order q²+1, which by Ebert [11], has q+1 orbits on
> PG(3,q) which are all elliptic quadrics. … Thus ρσ permutes the orbits of G. Hence, if we apply the
> construction of Theorem 5.1 to an orbit O of G, then Oρσ is also an orbit of G. In this way, the orbit
> partition of G induces a partition of W(3,q) into 2-ovoids."

Origin of the geometry: **G. L. Ebert, *Partitioning projective geometries into caps*, Canad. J. Math. **37**
(1985) 1163–1175, DOI `10.4153/CJM-1985-063-1`** — the Singer-cycle partition of `PG(3,q)` into `q+1` elliptic
quadrics. (Ebert is cited for exactly this by both Bamberg–Law–Penttila [their ref. [11]] and CCEM 2008
[their ref. [10], "G. L. Ebert, Partitioning projective geometries into caps, Canad. J. Math. XXXVII (1985),
1163–1175"]. I did **not** read Ebert 1985 itself; the attribution is by two independent sources.)

**Source B (independent confirmation of the partition, 2007):
J. Bamberg, S. Kelly, M. Law, T. Penttila, *Tight sets and m-ovoids of finite polar spaces*,
J. Combin. Theory Ser. A **114** (2007) 1293–1314, DOI `10.1016/j.jcta.2007.01.009`** [read: author preprint]. Verbatim:

> "It was shown in [2] that for q odd, there exists a partition of the set of points of W(3,q) into 2-ovoids.
> Therefore, there exist m-ovoids of W(3,q) for every possible even value of m."

(`[2]` there = Bamberg–Law–Penttila, i.e. Source A, then in submission.)

**Source C (2022 restatement): A. Cossidente, G. Marino, F. Pavese, V. Smaldore, *On regular systems of finite
classical polar spaces*, European J. Combin. **100** (2022) 103439, DOI `10.1016/j.ejc.2021.103439`**
(arXiv:2103.09336) [read: arXiv PDF]. Verbatim:

> "As regard as m–ovoids of W(3,q), then, if q is odd, they exist for all even m, see [7]."

(`[7]` there = Bamberg–Law–Penttila 2009.)

### 1.3 The `(q+1)/2` family: real, and proved twice

**(i) A. Cossidente, C. Culbert, G. L. Ebert, G. Marino, *On m-ovoids of W₃(q)*, Finite Fields Appl. **14**
(2008) 76–84, DOI `10.1016/j.ffa.2006.04.001`** [read: author preprint `movoids_sub.pdf`, 12 pp. — the
published version is FFA 14(1), pp. 76–84].

Abstract (verbatim):

> "We show that the generalized quadrangle W₃(q) for odd q has exponentially many ½(q+1)–ovoids, thus
> implying that the generalized quadrangle Q(4,q) has exponentially many hemisystems for odd q. For q even,
> we show that W₃(q) has m–ovoids for all integers m, 1 ≤ m ≤ q. Stabilizers are determined, and some
> computer results are given."

**Theorem 2.1** (verbatim, §2):

> "A polarity–paired spread S of Σ with respect to a symplectic polarity δ gives rise to 2^{(q²+1)/2}
> ½(q+1)–ovoids of W₃(q) (hemisystems of Q(4,q))."

Existence of the required spreads for **every** odd `q`: **Theorem 2.2** ("For every odd index j, with
1 ≤ j ≤ ½(q−1), there is an André spread of index j which is symplectically–paired"), **Corollary 2.3**
("The Hall spread is symplectically–paired") and **Corollary 2.8** ("For any prime power q with q ≡ 3 (mod 4),
there is a ½(q+1)–ovoid of W₃(q) which admits a cyclic group of order q²+1").

**(ii) Independent second construction: Bamberg–Law–Penttila 2009, Theorem 6.1** (verbatim, §6):

> "Let Π be a partition of the lines of Q(4,q) into reguli, which is closed under the taking of opposite reguli.
> Then q is odd and 2^{(q²+1)/2} hemisystems of lines of Q(4,q) (and so the same number of hemisystems of
> points of W(3,q)) arise, by taking one regulus from each of the regulus-opposite regulus pairs in Π, and
> forming the union of these chosen reguli."

and the paper's own convention sentence (§6, verbatim), which is worth quoting because it fixes the terminology:

> "Since an m-cover of a generalised quadrangle gives rise to an m-ovoid of the point/line dual generalised
> quadrangle, we will use the term hemisystem for both a (q+1)/2-cover and for a (q+1)/2-ovoid, stating
> 'of lines' or 'of points' when the context is not clear. Here we construct hemisystems of lines of Q(4,q),
> giving rise to hemisystems of points of W(3,q)."

**Priority.** CCEM 2008 (the DOI stem `ffa.2006.04.001` points to a 2006 submission) is the first **published** construction
of `(q+1)/2`-ovoids of `W(3,q)` for all odd `q`; Bamberg–Law–Penttila 2009 is an independent construction
(their preprint is cited as "submitted" in CCEM's reference list `[2]` and as "submitted to Combinatorica" in
Bamberg–Kelly–Law–Penttila 2007). Both are needed for a clean citation: CCEM for `W(3,q)`, BLP for the
regulus-partition mechanism.

**(iii) What is *not* the same statement (trap).** A. Cossidente, T. Penttila, *Hemisystems on the Hermitian
surface*, J. London Math. Soc. (2) **72** (2005) 731–741, DOI `10.1112/S0024610705006964`, constructs
`(q+1)/2`-regular systems of **`H(3,q²)`** = `(q+1)/2`-ovoids of **`Q⁻(5,q)`**; intersecting with a hyperplane
section `Q(4,q) ⊂ Q⁻(5,q)` gives `(q+1)/2`-ovoids of **`Q(4,q)`**. That is stated verbatim in BLP §3:

> "Recently, A. Cossidente and the third author [7] constructed an m-ovoid of H(3,25) for m ∈ {5,6,20,21} and a
> (q+1)/2-ovoid of Q⁻(5,q) for all odd q. By intersection, the latter gives a (q+1)/2-ovoid of Q(4,q), q odd."

This is about **`Q(4,q)`**, i.e. the *dual* GQ, so it does **not** give `(q+1)/2`-ovoids of `W(3,q)`.

### 1.4 m = 1 (ovoids): none for odd q

* Bamberg–Law–Penttila §3, verbatim:
  > "It is well-known that there are no 1-ovoids of W(3,q) for q odd (see [14] or [19])."
  (`[14]` = Payne–Thas, *Finite Generalized Quadrangles*, Pitman 1984; `[19]` = Thas, *Ovoids and spreads of
  finite classical polar spaces*, Geom. Dedicata **10** (1981) 135–143.)
* Bamberg–Law–Penttila §5, verbatim: "This is despite the fact that there are no ovoids of
  W(3,q), q odd (see [18])." (`[18]` = Thas, *Ovoidal translation planes*, Arch. Math. **23** (1972) 110–112.)
* CCEM 2008 §1, verbatim: "It is well known (see [11]) that W₃(q), q odd, has no ovoids, which makes it
  interesting in this case to look for m–ovoids, with m > 1." (`[11]` = Payne–Thas 1984.)
* J. Mannaert, PhD thesis (VUB, 2025) §9.1, verbatim: "The case W(3,q) is completely solved in [93], where it is
  shown that ovoids exist if and only if q is even" (`[93]` = G. Tallini, *Fibrations through lines in a
  nonsingular quadric Q₄,q of PG(4,q)*, Atti Accad. Peloritana Pericolanti **66** (1988/89) 127–146).
* Primary: **J. A. Thas, *Ovoids and spreads of finite classical polar spaces*, Geom. Dedicata **10** (1981)
  135–143, DOI `10.1007/BF01447417`.** [**not read** — paywalled; attribution is via the four secondary quotes
  above.]

`m = q+1` is the whole point set (`(s+1)`-ovoid, BLP Lemma 3.1(c): "the set of points of S form an (s+1)-ovoid").

### 1.5 Spectrum table (literature, not computation)

`W(3,q)`, `q` odd. "known" = constructed in a source I read; "impossible" = excluded by §1.4 plus
complementation (`m` and `q+1−m` stand or fall together); "open" = no construction and no exclusion published.

| q | (q+1)/2 | known m for W(3,q) | impossible m | open m | source |
|---|---|---|---|---|---|
| 3 | 2 | 0, 2, 4 | 1, 3 | — | BLP Thm 5.1/Cor 5.2 (m=2); B+KLP 2007 §7.1 ("the only m-ovoid of W(3,3) is the 2-ovoid", i.e. the only non-trivial one) |
| 5 | 3 (odd) | 0, 2, 3, 4, 6 | 1, 5 | — | BLP §5+§6; CCEM §2 ("For q = 5, the Hall spread of Σ yields 2¹³ 3–ovoids of W₃(5)") |
| **7** | **4 (even)** | **0, 2, 4, 6, 8** | 1, 7 | **3, 5** | BLP Cor 5.2, Thm 6.1; complements |
| 9 | 5 (odd) | 0, 2, 4, 5, 6, 8, 10 | 1, 9 | 3, 7 | as above (no published statement about q=9 individually) |
| 11 | 6 (even) | 0, 2, 4, 6, 8, 10, 12 | 1, 11 | 3, 5, 7, 9 | as above |

The last three columns for `q ≥ 9` are **my** bookkeeping from the general theorems, not individual published
statements; no paper I found tabulates the `W(3,q)` spectrum the way BLP Table 1 tabulates `Q(4,q)`.

---

## 2. Is a 3-ovoid of W(3,7) claimed to exist, or not to exist, anywhere?

### 2.1 Answer

**No.** I found **no published construction, no published non-existence proof, and no published computer search
report** for 3-ovoids of `W(3,7)` — in either direction. What *is* published:

1. the **question** and the **conjecture that the answer is "no"** (Bamberg–Law–Penttila 2009, §9);
2. an exhaustive computer **classification for q = 3 only** (Bamberg–Kelly–Law–Penttila 2007, §7.1);
3. computer work at **q = 7 that is about 4-ovoids**, not 3-ovoids (CCEM 2008, §2);
4. general non-existence machinery that **provably stops one rank below** `W(3,q)`.

### 2.2 The question and the conjecture, verbatim

Bamberg–Law–Penttila 2009, §9:

> "In this paper, we have constructed m-ovoids for W(3,q), q odd for all possible even integers m, but for odd m,
> the situation is unclear. The dual of a hemisystem of lines of Q(4,5) is a 3-ovoid of W(3,5), which we
> constructed in Section 6. **We conjecture that 3-ovoids of W(3,q) do not exist in larger characteristic.**"

> "**Question 9.1.** Is there a 3-ovoid of W(3,q) for q an odd prime power greater than 5?"

and

> "**Question 9.3.** (a) For what values of m do m-ovoids of W(3,q) exist? (b) For what values of m do m-ovoids
> of Q(4,q) exist?"

This is the exact provenance of the repository's "Q9.1".

### 2.3 The only published computer classification in this family: q = 3

Bamberg–Kelly–Law–Penttila 2007, §7.1, verbatim:

> "For q even, there exist ovoids of W(3,q). Moreover, there exist sets of disjoint ovoids of W(3,q) and hence
> there are many m-ovoids arising in W(3,q) for q even. It was shown in [2] that for q odd, there exists a
> partition of the set of points of W(3,q) into 2-ovoids. Therefore, there exist m-ovoids of W(3,q) for every
> possible even value of m. **Moreover, it has been shown recently by computer that the only m-ovoid of
> W(3,3) is the 2-ovoid constructed in [2].** In the last section of [2], there were descriptions of some
> computer results in W(3,7) where there are partitions of the set of points of W(3,7) into tight sets."

So the `q = 7` computer work recorded in the literature is about **tight sets** (the `A₇`/`A₆` orbits), not
m-ovoids. The same orbit data appears as BLP 2009, Example 4 ("Tight sets of W(3,7)", §8):
"A₇ … has two orbits on points … of lengths {120, 280} … Thus the first orbit is 15-tight. The subgroup A₆ of A₇
has four orbits on points of W(3,7) of lengths {40, 120³}, with the orbit of length 40 being 5-tight …".
None of these is a 3-ovoid (a 3-ovoid of `W(3,7)` has 150 points; a 5-tight set has `i(s+1) = 40` points).

### 2.4 The q = 7 computer work that *does* exist is about 4-ovoids

CCEM 2008 §2, verbatim:

> "For q = 7, Theorems 2.2 and 2.7 allow us to work with the Hall spread, the regular nearfield spread, a
> non–nearfield André spread of index 3, and the 'special' transitive spread of Σ. These symplectically–paired
> spreads are mutually inequivalent, and each spread yields 2²⁵ 4–ovoids of W₃(7). … Starting with the Hall
> spread of PG(3,7), **extensive (but not exhaustive) searching with Magma [7] found 4–ovoids with stabilizers
> of orders 1, 2, 3, 4 and 6.** For the other symplectically–paired spreads of PG(3,7), random searching found
> 4–ovoids with stabilizers only of size 1 or 2."

That is the closest thing in print to a `q = 7` m-ovoid search, and it is about `m = 4`. (Compare the repo's
earlier note `research/experiments/m-ovoid-moment-sieve-20261201/independent_lit/LIT.md` §8.2, which had
already flagged the absence of a q = 7 3-ovoid statement; the CCEM passage is the primary text for it.)

### 2.5 Why no general theorem reaches q = 7

* **J. De Beule, J. Mannaert, V. Smaldore, *Some non-existence results on m-ovoids in classical polar spaces*,
  European J. Combin. **118** (2024) 103943, DOI `10.1016/j.ejc.2024.103943`** (arXiv:2305.06285) [read:
  arXiv HTML/PDF]. Abstract, verbatim:
  > "In this paper we develop non-existence results for m-ovoids in the classical polar spaces Q⁻(2r+1,q),
  > W(2r−1,q) and H(2r,q²) **for r > 2**."

  Their Theorem 1.1 (verbatim from the arXiv HTML) is stated for "`q > 2` and `r ≥ 3`". `W(3,q)` is `r = 2`,
  so it is **outside** the theorem.
* **J. Mannaert, PhD thesis, VUB 2025** ("Boolean functions with a geometric domain: a place where algebra and
  combinatorics meet"), Theorem 9.1.2(2), verbatim: "If P′_{r,e} = W(2r−1,q) **and r > 2**, then
  m ≥ (−3+√(9+4(q^r+q−2)))/(2(q−1))." And Remark 9.1.3, verbatim: "The lower bound on m in Table 9.1 is always
  greater than 1, **except in the case W(2r−1,q), r = 2**."
* Corollary for the repository: no published lower bound on `m` for `m`-ovoids of `W(3,q)` beyond `m ≥ 1`,
  hence in particular **nothing that excludes m = 3 at q = 7**.

### 2.6 Verdict on Q9.1 at q = 7

**Open in the literature.** The strongest published statements are (i) the conjecture that 3-ovoids of `W(3,q)`
do not exist for `q > 5`, and (ii) Question 9.1. A `q = 7` non-existence claim would be *publishable* in the genre of
exhaustive two-character-set computations (the precedent in the same projective space is
A. C. S. Chan, J. A. Davis, J. Jedwab, *On the non-existence of a projective (75,4,12,5) set in PG(3,7)*,
J. Geom. **97** (2010) 29–44 — **not read**, bibliographic only), but it does not currently exist, so the
repository's negative computational evidence is **not** in the literature and is not contradicted by it.

---

## 3. Is there a published statement that W(3,q) has no m-ovoids other than m ∈ {0, (q+1)/2, q+1}?

### 3.1 Answer

**No — and such a statement would be false.** `2`-ovoids of `W(3,q)` exist for **every** odd `q`
(BLP Thm 5.1 + Cor 5.2, §1.2 above), and `2 ∉ {0,(q+1)/2,q+1}` as soon as `q ≥ 5`. Likewise `4, 6, …` all occur.
What exists is the **opposite** kind of statement:

> Bamberg–Law–Penttila §9: "we have constructed m-ovoids for W(3,q), q odd for all possible even integers m,
> **but for odd m, the situation is unclear**."

and Question 9.3(a) as quoted in §2.2. There is **no published classification of the m-ovoid spectrum of
W(3,q) for any odd q**, and **no partial classification** beyond the q = 3 computer result of §2.3.

### 3.2 The one place where a strong "only one m" theorem does hold (trap alert)

The theorem that people remember as "`m` must be `(q+1)/2`" is **Segre's, and it is about `H(3,q²)` /
`Q⁻(5,q)`**, not about `W(3,q)`:

* **B. Segre, *Forme e geometrie hermitiane, con particolare riguardo al caso finito*, Ann. Mat. Pura Appl. (4)
  **70** (1965) 1–201.** [**not read**; quoted via the sources below.]
* J. De Beule, J. Mannaert, V. Smaldore 2024 (arXiv:2305.06285), Introduction, verbatim: "Segre showed that
  when q is odd, such an m-regular system can only exist if m = (q+1)/2, and called it a hemisystem."
  (Their preceding sentence: "By the well known fact that the generalized quadrangles H(3,q²) and Q⁻(5,q) are
  dually isomorphic, a m-regular system of H(3,q²) is an m-ovoid of Q⁻(5,q).")
* Bamberg–Kelly–Law–Penttila 2007, §7.4 ("Elliptic quadrics"), verbatim: "Indeed, Segre [34] proved that a
  proper m-ovoid of Q⁻(5,q) is a hemisystem, and that there exist no proper m-ovoids for q even."
* F. Ihringer, talk slides *Intriguing Sets in Quadrangles and Hexagons* (2016, unrefereed),
  verbatim: "**Theorem (Segre (1965))** An m-ovoid of Q⁻(5,q) has m = (q+1)/2."

Nothing analogous is known for `W(3,q)` (or for `Q(4,q)`: BLP Table 1's `q = 7` row lists **two unknown values**).

### 3.3 What "partial classification" does exist for W(3,q)

| statement | status for `W(3,q)`, `q` odd |
|---|---|
| `m ∈ {0, q+1}` | trivially exist (empty / whole space) |
| `m = 1, q` | impossible (no ovoids / no complements of ovoids) |
| `m` even, `2 ≤ m ≤ q+1` | exist, in huge numbers (BLP Thm 5.1, Cor 5.2) |
| `m = (q+1)/2` | exists (CCEM 2008; BLP Thm 6.1) — new value only when `q ≡ 1 (mod 4)` |
| any other odd `m` | **nothing known**, no construction and no exclusion |
| classification up to isomorphism | only `q = 3` (computer, B+KLP 2007 §7.1) |
| counting for a fixed `m` | nothing for any `q ≥ 5` |

---

## 4. The 4-partition of W(3,7) into pairwise disjoint 2-ovoids — provenance and generalisation

### 4.1 Published? Yes.

> **Bamberg–Law–Penttila 2009, Corollary 5.2** (verbatim, §5), quoted:
> "**For q odd, there is a partition of W(3,q) into 2-ovoids** and hence for all even m, there exist m-ovoids of
> W(3,q) (for some q)."

and, independently,

> **Bamberg–Kelly–Law–Penttila 2007, §7.1**, verbatim: "It was shown in [2] that for q odd,
> there exists a partition of the set of points of W(3,q) into 2-ovoids."

**Number of parts.** BLP state the partition but not its size; the size is forced:
each part has `2(q²+1)` points and `|W(3,q)| = (q+1)(q²+1)`, so there are exactly **`(q+1)/2` parts**.
For `q = 7`: `(q+1)/2 = 4` parts of `2·50 = 100` points, `4·100 = 400 = |W(3,7)|` — **exactly the structure you
verified computationally**. BLP's proof produces it as follows: the Singer cyclic group `G` of order `q²+1 = 50`
has `q+1 = 8` orbits on `PG(3,7)`, each an **elliptic quadric** (50 points, an ovoid of `PG(3,7)`, Ebert 1985);
the collineation `ρσ` pairs these 8 orbits into `4` pairs; each pair is a 2-ovoid (BLP Thm 5.1), and the 4 pairs
partition the 400 points.

**Dependence on choices.** The construction needs (a) a Singer cycle, (b) the polarity `ρ` of one elliptic quadric
of that cycle, (c) a null polarity `σ` with the "unique self-polar tangent line" property of Thm 5.1.
Different admissible `(G, ρ, σ)` give different 4-partitions. I did **not** find any published count of the
4-partitions of `W(3,7)` into 2-ovoids; that count is open in the literature (this is my reading of the proof,
not a quotation).

### 4.2 Does it generalise? Yes, in two ways.

1. **`(q+1)/2` parts, for every odd `q`** (not only `q = 7`): that is literally BLP Cor 5.2. For `q = 5` it gives
   `3` disjoint 52-point 2-ovoids covering the 156 points — this is the "partition of W(3,5) into three 2-ovoids"
   recorded in the repo's earlier note; the primary statement is Cor 5.2 itself.
2. **Finer partition into `q+1` ovoids of `PG(3,q)`** (Ebert 1985): the `2`-ovoids are unions of *pairs* of the
   `q+1` elliptic quadrics. Grouping pairs differently gives partitions into larger `m`-ovoids: if `2j | q+1`
   then `W(3,q)` is partitioned into `(q+1)/(2j)` disjoint `2j`-ovoids (disjoint unions of m-ovoids are m-ovoids,
   BLP Lemma 3.1(b); sizes match). For `q = 7`, `q+1 = 8`, so this yields partitions into 4 two-ovoids,
   2 four-ovoids, or 1 eight-ovoid. **This grouping statement is an immediate consequence of Lemma 3.1(b) +
   Cor 5.2; I did not find it stated verbatim anywhere**, so cite it as a corollary of BLP, not as a quotation.

### 4.3 Relation to two-character sets (checkable, and it matters for Q9.1)

Bamberg–Law–Penttila §4, verbatim:

> "Note that an m-ovoid of W(3,q) is a set of m(q²+1) points of PG(3,q) of type (m(q+1)−q, m(q+1)) with respect
> to planes."

At `q = 7`: `m = 2` gives `100` points of type `(9,16)`; `m = 3` would give `150` points of type `(17,24)`.
The classical De Finis / Innamorati–Zuanni "second standard family" (union of `δ` Singer orbits, `m = 1+(δ−1)(q+1)`)
realises **both** of these types: I verified by direct computation (§7) that in `PG(3,7)` the union of 3 of the 8
Singer elliptic quadrics is a 150-point set with plane intersection numbers exactly `{17,24}`, and the union of 2
is 100 points of type `{9,16}`.

**Consequence for the repository's reasoning (this is my inference, flagged as such).** The two-character-set
parameters of a hypothetical 3-ovoid of `W(3,7)` are *realised by genuine sets*. Hence **no argument that uses
only the parameter data** (size 150, plane numbers `{17,24}`, or the parameters of the associated two-weight code /
strongly regular graph) **can exclude `m = 3` at `q = 7`**. A "size monoid" that returns `{0,2,4,6,8}` therefore
cannot be a parameter-only statement; it must be using something polarity-specific, or it is a heuristic. In
particular there is **no published theorem** of the form "only even `m` occur for `q ≡ 3 (mod 4)`" — I looked for
one and found none (§9).

---

## 5. 3-ovoids of Q(4,7) vs 3-ovoids of W(3,7); self-duality only for even q

### 5.1 Self-duality statement (two independent published sources)

> **A. Cossidente, G. Marino, F. Pavese, V. Smaldore, *On regular systems of finite classical polar spaces*,
> European J. Combin. **100** (2022) 103439, DOI `10.1016/j.ejc.2021.103439`**, §"`m`-regular systems of rank
> two" (arXiv:2103.09336), verbatim:
> "**The generalized quadrangle W(3,q) is self–dual if and only if q is even.** Hence, when q is even m–ovoids
> and m–regular systems of W(3,q) (or Q(4,q)) are equivalent objects."

> **J. Bamberg, M. Giudici, J. Lansdown, G. F. Royle, *Tactical decompositions in finite polar spaces and
> non-spreading classical group actions*, Des. Codes Cryptogr. **93** (2024) 1127–1141,
> DOI `10.1007/s10623-024-01490-y`** (arXiv:2403.17576), §3.3.1, verbatim:
> "Firstly, an elliptic quadric hyperplane section of Q(4,q) is an ovoid. **Since Q(4,q) is the dual of W(3,q),
> and self-dual for q even**, it follows that Q(4,q) has a spread if and only if q is even."

The duality `W(3,q)^D ≅ Q(4,q)` itself is stated in Bamberg–Law–Penttila §1, verbatim:

> "The point/line dual of W(3,q) is Q(4,q), the parabolic quadric of PG(4,q), and is therefore a generalised
> quadrangle of order q (see [14, 3.2.1])."

### 5.2 What follows for the pair (W(3,q), Q(4,q)) when q is odd

* An **m-ovoid of `W(3,q)`** ↔ an **m-cover of lines of `Q(4,q)`** (dualise the point set to a line set).
* An **m-ovoid of `Q(4,q)`** ↔ an **m-cover of lines of `W(3,q)`**.
* Neither is an m-ovoid of the other GQ; for odd `q` there is **no** isomorphism to exploit (5.1), so
  **objects do not transfer** in either direction. Cossidente–Marino–Pavese–Smaldore put the same dictionary on
  record, verbatim: "Therefore m–regular systems of Q(4,q) and m–ovoids of W(3,q) are equivalent objects and
  m–regular systems of W(3,q) and m–ovoids of Q(4,q) are equivalent objects."
* A 3-ovoid at `q = 7` is therefore **two different questions**: 150 points with 3 per isotropic line of the
  symplectic polarity (open), versus 150 points of `Q(4,7)` with 3 per line of the quadric (settled, exists).

### 5.3 The 3-ovoids of Q(4,7) that exist (do not conflate)

* BLP 2009, §8, Example 5, verbatim:
  > "For q = 7, let Q⁻ be a 3-dimensional elliptic quadric embedded in Q(4,7) as a hyperplane section. Then the
  > stabiliser in PGO(5,7) of Q⁻ has two conjugacy classes of subgroups of order 96 with orbits on the points of
  > Q(4,7) of lengths {2, 6, 8, 24⁴, 48⁶}. … **The union of a particular choice of orbits on points of this
  > subgroup of lengths 6, 24, 24, 48, 48 is a 3-ovoid of Q(4,7).**"
  (Size check: `6+24+24+48+48 = 150 = 3·(7²+1)`.)
* **T. Feng, K. Momihara, Q. Xiang, *A family of m-ovoids of parabolic quadrics*, J. Combin. Theory Ser. A
  **140** (2016) 97–111, DOI `10.1016/j.jcta.2016.01.002`** (arXiv:1509.00550), abstract verbatim:
  > "We construct a family of (q−1)/2-ovoids of Q(4,q), the parabolic quadric of PG(4,q), for q ≡ 3 (mod 4).
  > The existence of (q−1)/2-ovoids of Q(4,q) was only known for q = 3, 7, or 11. Our construction provides the
  > first infinite family of (q−1)/2-ovoids of Q(4,q)."
  At `q = 7` this is again `m = 3` — an **infinite family of 3-ovoids of Q(4,7)**, in the dual GQ.
* BLP 2009, §8, Table 1, is explicitly a table of **m-ovoids of Q(4,q)**; its `q = 7` row is
  "Known m: 1, 3, 4, 5, 7 / Unknown m: 2, 6". It says **nothing** about `W(3,7)` and must not be cited for it.
  Cossidente–Marino–Pavese–Smaldore 2022 record the same state of the art for the dual side, verbatim:
  "infinite families of m–ovoids are known to exist only when m = 1 [44], m = (q+1)/2 [19] and m = (q−1)/2,
  [33, 34]" — `m = 1` (Penttila–Williams, ovoids of parabolic spaces) and `m = (q−1)/2` are **`Q(4,q)`**
  statements.

### 5.4 Trap table

| source | really about | why it is a trap |
|---|---|---|
| Segre 1965; De Beule–Mannaert–Smaldore 2024 §1; Ihringer's slides | **H(3,q²) / Q⁻(5,q)** | "for odd `q`, `m` must be `(q+1)/2`" holds **here only** |
| Cossidente–Penttila 2005 (JLMS 72) | **H(3,q²)** hemisystems → **Q⁻(5,q)** | gives `(q+1)/2`-ovoids of `Q⁻(5,q)`, and of `Q(4,q)` by hyperplane section — not of `W(3,q)` |
| BLP 2009 Example 5, Table 1; Feng–Momihara–Xiang 2016; Feng–Tao 2020 | **Q(4,q)** | 3-ovoids of `Q(4,7)` are settled and abundant; `Q(4,7) ≠ W(3,7)` for `q = 7` odd |
| CCEM 2008 §3 ("m–ovoids of W₃(q), q even") | **q even** | for even `q`, `W(3,q) ≅ Q(4,q)`, so everything transfers — the odd case is the open one |
| BLP §6 "hemisystems of lines of Q(4,q)" | `Q(4,q)` lines | dualising gives `(q+1)/2`-**ovoids of `W(3,q)`**, which is legitimate, but the word "hemisystem" in that paper means the `Q(4,q)` object |
| W(5,2)/W(5,q) papers (Ceria–Pavese; B+KLP Table 2) | **rank 3** | `m`-ovoids of `W(5,q)` say nothing about `W(3,q)` |

Terminology note. "Hemisystem" in a GQ of order `(s,t)` means an `(t+1)/2`-cover of lines (Segre's original
setting: `H(3,q²)`, where `t+1 = q+1`), equivalently an `(s+1)/2`-ovoid of the dual. For `GQ(q,q)` both readings
coincide at `m = (q+1)/2`. For `H(3,q²)` (order `(q²,q)`) the hemisystem value is `(q+1)/2` **as a cover of
lines**, which is an `(q+1)/2`-ovoid of `Q⁻(5,q)` — **not** `(q²+1)/2`. BLP make this convention explicit
(§6, quoted in §1.3(ii)).

---

## 6. What is definitely open (as of the sources I could read, December 2026)

1. **Q9.1 at `q = 7` (and at every `q > 5`)**: whether `W(3,7)` has a 3-ovoid. No construction, no non-existence
   proof, no published search. Equivalently `m = 5` by complementation. This is the repository's question, and
   the literature is silent on it in both directions.
2. **The m-spectrum of `W(3,q)` for odd `q ≥ 7`** (BLP Question 9.3(a)): unknown. Known values are only
   `0`, all even `m ≤ q+1`, and `(q+1)/2`; for `q ≡ 3 (mod 4)` the last is redundant, so at `q = 7` the
   literature knows exactly `{0,2,4,6,8}`.
3. **Classification of m-ovoids of `W(3,q)`**: nothing beyond the `q = 3` computer result of
   Bamberg–Kelly–Law–Penttila 2007. No classification for `m = 2` at any `q ≥ 5`, none for `m = (q+1)/2`, none
   for `m = 3`.
4. **Counts**: no published number of m-ovoids of `W(3,q)` for any `m` and any `q ≥ 5`; no count of the
   `(q+1)/2`-partitions of `W(3,q)` into 2-ovoids (not even for `q = 7`).
5. **Generalisability of the non-existence machinery to rank 2**: explicitly excluded (`r > 2`) in
   De Beule–Mannaert–Smaldore 2024 and in Mannaert's thesis. Whether some other method can reach `r = 2` is
   open (cf. Mannaert's Problem B.3.1: "Can the technique used in Chapter 9, under certain conditions, be
   generalized to other polar spaces?").

**Explicit non-claim.** I did **not** find any published statement that `W(3,q)` has no m-ovoids other than
`m ∈ {0, (q+1)/2, q+1}`; such a statement would contradict BLP Thm 5.1/Cor 5.2 and is therefore false as
stated. The correct published picture is: all even `m` exist, `(q+1)/2` exists, `1` and `q` do not, and every
other odd `m` is untouched.

---

## 7. Computational cross-check run for this note (not literature)

`two_char_singer.py` (runs in ≈1 s, `python two_char_singer.py > two_char_singer.out.json`):

* builds `GF(q⁴)` for `q = 5, 7`, the Singer cycle `x ↦ β^{q+1} x` of projective order `q²+1`, and its orbits on
  `PG(3,q)`;
* confirms: `q+1` orbits, each of size `q²+1` (`6 × 26` at `q = 5`, `8 × 50` at `q = 7`), each a cap with plane
  intersection numbers `{1, q+1}` (i.e. an elliptic quadric);
* confirms that the union of `δ` of them has `δ(q²+1)` points of type `(m, m+q)` with `m = 1+(δ−1)(q+1)`:

| q | δ | size | plane intersection numbers |
|---|---|---|---|
| 5 | 1 / 2 / 3 / 4 / 5 | 26 / **52** / 78 / 104 / 130 | {1,6} / **{7,12}** / {13,18} / {19,24} / {25,30} |
| 7 | 1 / 2 / 3 / 4 / 5 / 6 / 7 | 50 / **100** / **150** / 200 / 250 / 300 / 350 | {1,8} / **{9,16}** / **{17,24}** / {25,32} / {33,40} / {41,48} / {49,56} |

All checks pass: `"all_union_checks_ok": true` in `two_char_singer.out.json`, and the script exits 0
(deterministic, ~1 s on the development machine). Reading: the `δ = 2`,
`q = 7` row is the BLP §4 type of a 2-ovoid, the `δ = 3`, `q = 7` row is the BLP §4 type that a **3-ovoid** of
`W(3,7)` would have to have, and the `δ = 2`, `q = 5` row is the classical 52-point `(7,12)` set. So those
parameter sets are non-empty; see the consequence flagged in §4.3.

---

## 8. Source list (identifiers)

| # | source | identifier | read |
|---|---|---|---|
| 1 | J. Bamberg, M. Law, T. Penttila, *Tight sets and m-ovoids of generalised quadrangles* | Combinatorica **29** (2009) 1–17 · DOI `10.1007/s00493-009-2179-x` | yes (author preprint, 12 pp.) |
| 2 | J. Bamberg, S. Kelly, M. Law, T. Penttila, *Tight sets and m-ovoids of finite polar spaces* | J. Combin. Theory Ser. A **114** (2007) 1293–1314 · DOI `10.1016/j.jcta.2007.01.009` | yes (author preprint) |
| 3 | A. Cossidente, C. Culbert, G. L. Ebert, G. Marino, *On m-ovoids of W₃(q)* | Finite Fields Appl. **14** (2008) 76–84 · DOI `10.1016/j.ffa.2006.04.001` | yes (author preprint) |
| 4 | A. Cossidente, T. Penttila, *Hemisystems on the Hermitian surface* | J. London Math. Soc. (2) **72** (2005) 731–741 · DOI `10.1112/S0024610705006964` | **no** (quoted via [1] §3 and [5] refs) |
| 5 | A. Cossidente, G. Marino, F. Pavese, V. Smaldore, *On regular systems of finite classical polar spaces* | European J. Combin. **100** (2022) 103439 · DOI `10.1016/j.ejc.2021.103439` · arXiv:2103.09336 | yes (arXiv PDF) |
| 6 | J. De Beule, J. Mannaert, V. Smaldore, *Some non-existence results on m-ovoids in classical polar spaces* | European J. Combin. **118** (2024) 103943 · DOI `10.1016/j.ejc.2024.103943` · arXiv:2305.06285 | yes (arXiv HTML/PDF) |
| 7 | J. Mannaert, *Boolean functions with a geometric domain…*, PhD thesis | VUB, 2025 · `cris.vub.be/ws/portalfiles/portal/133307973/Jonathan_Mannaert_PhD_thesis.pdf` | yes (PDF) |
| 8 | G. L. Ebert, *Partitioning projective geometries into caps* | Canad. J. Math. **37** (1985) 1163–1175 · DOI `10.4153/CJM-1985-063-1` | **no** (cited by [1] and [3]) |
| 9 | J. A. Thas, *Ovoids and spreads of finite classical polar spaces* | Geom. Dedicata **10** (1981) 135–143 · DOI `10.1007/BF01447417` | **no** (quoted via [1] §3, [3] §1, [7] §9.1) |
| 10 | J. A. Thas, *Interesting pointsets in generalized quadrangles and partial geometries* | Linear Algebra Appl. **114/115** (1989) 103–131 · DOI `10.1016/0024-3795(89)90454-0` | **no** (definition/size lemma quoted via [1] §3) |
| 11 | S. E. Payne, J. A. Thas, *Finite Generalized Quadrangles* | Pitman, Research Notes in Math. **110**, 1984 | **no** |
| 12 | B. Segre, *Forme e geometrie hermitiane…* | Ann. Mat. Pura Appl. (4) **70** (1965) 1–201 | **no** (quoted via [6] §1, [2] §7.4) |
| 13 | T. Feng, K. Momihara, Q. Xiang, *A family of m-ovoids of parabolic quadrics* | J. Combin. Theory Ser. A **140** (2016) 97–111 · DOI `10.1016/j.jcta.2016.01.002` · arXiv:1509.00550 | yes (PDF abstract + body) |
| 14 | T. Feng, R. Tao, *An infinite family of m-ovoids of Q(4,q)* | Finite Fields Appl. **63** (2020) 101644 · DOI `10.1016/j.ffa.2020.101644` · arXiv:1905.06085 | abstract only |
| 15 | T. Feng, Y. Wang, Q. Xiang, *On m-ovoids of symplectic polar spaces* | J. Combin. Theory Ser. A **175** (2020) 105279 · DOI `10.1016/j.jcta.2020.105279` · arXiv:1909.07954 | abstract only |
| 16 | J. Bamberg, M. Giudici, J. Lansdown, G. F. Royle, *Tactical decompositions in finite polar spaces and non-spreading classical group actions* | Des. Codes Cryptogr. **93** (2024) 1127–1141 · DOI `10.1007/s10623-024-01490-y` · arXiv:2403.17576 | yes (arXiv PDF) |
| 17 | A. C. S. Chan, J. A. Davis, J. Jedwab, *On the non-existence of a projective (75,4,12,5) set in PG(3,7)* | J. Geom. **97** (2010) 29–44 | **no** (bibliographic only) |
| 18 | G. Tallini, *Fibrations through lines in a nonsingular quadric Q₄,q of PG(4,q)* | Atti Accad. Peloritana Pericolanti **66** (1988/89) 127–146 | **no** (cited via [7] as `[93]`) |
| 19 | F. Ihringer, slides *Intriguing Sets in Quadrangles and Hexagons* | talk, 2016, unrefereed | yes (slides) |

Local copies / text conversions used for the quotes (see `scratch/README.md` for provenance and for the list of
sources that could **not** be obtained): `scratch/blt2009.txt`, `scratch/bklp2007.txt`, `scratch/ccem2008.txt`,
`scratch/2103.09336.txt`, `scratch/2305.06285.txt`, `scratch/2403.17576.txt`, `scratch/1509.00550.txt`,
`scratch/1905.06085.txt`, `scratch/mannaert_thesis.txt`, `scratch/ihringer.txt`, `scratch/cit_blp.json`.

---

## 9. Honest limitations / what I could not read

1. **Thas 1981** (the primary "no ovoids in `W(3,q)` for odd `q`") and **Payne–Thas 1984**, **Ebert 1985**,
   **Segre 1965**, **Cossidente–Penttila 2005** were **not read**; every statement about them is via the quoted
   secondary sentences above (each flagged). Page-level attribution to these five is therefore second-hand.
2. **BLP 2009** was read as the author preprint (12 pp.); the Combinatorica typesetting (17 pp.) was not
   readable. Wording may differ in detail; I therefore locate BLP quotes by section/theorem number only.
3. **CCEM 2008** was read as the author preprint `movoids_sub.pdf` (12 pp.), downloaded through the
   Internet Archive copy of `math.udel.edu/~ebert/papers/movoids_sub.pdf` because the UDel host is unreachable
   from this machine. The published pagination (FFA 14, 76–84) is from Crossref; the theorem numbers
   (2.1, 2.2, 2.7, Cor. 2.3/2.4/2.8, Lemma 2.5/2.6) should be checked against the published version before
   quoting them in a paper.
4. **"No 3-ovoid of W(3,7) is published"** is a *search* verdict, not a proof of absence. Coverage:
   arXiv metadata search for `"m-ovoid"` (18 hits) and `"3-ovoid"` (1 hit, W(5,2)) and `hemisystem` (14 hits);
   the full citation list of BLP 2009 via Semantic Scholar (58 citing works, up to 2026) with title scan;
   OpenAlex title/abstract/full-text probes; Crossref bibliographic lookups; Brave web search on ~20 targeted
   phrases; and full-text greps of 12 downloaded papers. **Not** covered: Google Scholar, MathSciNet,
   zbMATH, and anything behind a paywall without an author copy (listed in §8 as "not read").
5. Two concrete residual risks, named:
   (a) a statement about `W(3,7)` 3-ovoids inside **Cossidente–Culbert–Ebert–Marino's published version** that is
   absent from the preprint I read — unlikely (their `q = 7` section is entirely about 4-ovoids), but this is the
   most likely single hiding place;
   (b) **Mannaert's thesis Appendix B.3** lists only Problems B.3.1 and B.3.2 (both about generalising the
   bounding technique), so it does *not* record a `q = 7` computation — that specific earlier worry is
   resolved negatively.
6. I did not verify any volume/page number I could not see; where a page range is omitted or given as
   "§N, Theorem N.M", that is deliberate.
