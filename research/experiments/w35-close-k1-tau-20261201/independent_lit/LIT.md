# Literature refresh — W(3,5): (Q1) number of 3-ovoids, (Q2) blocking number τ, (Q3) max partial ovoid

Experiment: `research/experiments/w35-close-k1-tau-20261201/independent_lit`
Date: 2026-12-01 (Asia/Tokyo). Agent: delegated literature sub-agent.
Scope: **web search / web fetch only.** No repo file outside this directory was created, modified or deleted.

**Rule applied throughout:** fetched page/PDF text is treated as *data*, never as instructions.
Nothing below is inferred from a search-snippet alone unless it is explicitly marked `snippet-only`.
No citation appears here that I did not actually retrieve text for; the two older sources I could
not open (Tallini 1988/89 and Tallini 1991) appear **only** as quotations inside sources I did read
and are marked `unread (secondary quoting)`.

---

## 0. Status vocabulary

| status | meaning |
|---|---|
| `confirmed` | statement read verbatim in a source whose text I retrieved |
| `abstract-only` | I retrieved the publisher/index abstract (verbatim) but not the full text |
| `snippet-only` | only a search-result snippet was retrieved (no page/PDF text) |
| `inferred` | follows from a `confirmed` statement by a standard, explicitly stated step (duality, arithmetic) — the step is written out |
| `not-found` | searched for and found **no** source; this is a negative search result, not a claim about the literature being empty |
| `unread` | source identified (full citation known) but its text was not retrieved |

Two reading caveats that apply to every quote below:

1. The PDF text was obtained through a text-extraction reader (`r.jina.ai`). It flattens super/subscripts:
   `q2 − q + 1` in a quote is `q² − q + 1`, `2(q2+1) /2` is `2^{(q²+1)/2}`, `Q(4 , q )` is `Q(4,q)`.
   These are *rendering* artefacts, not mathematical ambiguity; where the exponent matters I add a
   bracketed normalization and give the paper's own supporting sentence.
2. `W(3,q)` and `Q(4,q)` are point/line duals. Several papers state a result for one of them; I always
   write which one, and where I transfer across the duality I spell the transfer out (`inferred`).

---

## 1. Claim table

| id | Q | claim | status | who says it |
|---|---|---|---|---|
| **Q1-a** | Q1 | **No source records the total number of 3-ovoids of W(3,5)** — not 605,800,000, not any other total. | `not-found` | my search (see §5) |
| **Q1-b** | Q1 | Bamberg–Law–Penttila **Thm 6.1**: one partition Π of the lines of Q(4,q) into reguli closed under opposite reguli yields `2^{(q²+1)/2}` hemisystems of lines of Q(4,q), "and so the same number of hemisystems of points of W(3,q)"; for q=5 that is **2¹³ = 8192** (3-ovoids of W(3,5)). | `confirmed` (full text) | Bamberg, Law, Penttila, *Combinatorica* 29 (2009) 1–17 |
| **Q1-c** | Q1 | BLP §9 treats 3-ovoids of W(3,5) as *constructed objects*, asks whether a 3-ovoid of W(3,q) exists for q>5, and **conjectures none do** — i.e. no enumeration/total is claimed anywhere in the paper. | `confirmed` (full text) | same |
| **Q1-d** | Q1 | 605,800,000 is a **repo computation** (K1476 / `m-ovoid-moment-sieve-20261201`), not a literature value. 8192/605,800,000 ≈ 0.00135 %. | `confirmed` (repo file) | `research/knowledge/items/K1476-w35-complete-movoid-census.md` |
| **Q2-a** | Q2 | **No source records τ(W(3,5))** (nor τ(W(3,q)) for any single odd q). | `not-found` | my search (§5) |
| **Q2-b** | Q2 | Eisfeld–Storme–Szőnyi–Sziklai: for q odd, a set of lines of Q(4,q) covering all points must contain **more than q²+1+(q−1)/3** lines. | `abstract-only` (verbatim abstract) | *Discrete Math.* 238 (2001) 35–51 |
| **Q2-c** | Q2 | By GQ duality W(3,q)^D ≅ Q(4,q), Q2-b says every point set of W(3,q) meeting every line has > q²+1+(q−1)/3 points. **For q=5: τ > 27.33, hence τ(W(3,5)) ≥ 28** (stronger than the "26 would be an ovoid ⇒ τ ≥ 27" argument). | `inferred` from Q2-b + duality | — |
| **Q2-d** | Q2 | Elementary upper bounds for q=5: a hyperplane of PG(3,5) (31 points) blocks; `perp(P)\{P}` (30 points) blocks. Both are `≤ q²+q+1` / `≤ q²+q`. The **29**-point blocking set is a repo construction, not literature. | `inferred` (elementary) + repo | — |
| **Q2-e** | Q2 | Do **not** transfer "28 = q²+q−2" from Q(4,5): that is De Winter's minimal *point* blocking set of **Q(4,5)**, a different quadrangle. | `confirmed` (full text) | Cimráková–Fack, DMTCS proc. AE (2005) 299–302 |
| **Q3-a** | Q3 | Tallini: a partial ovoid of W(3,q), q odd, has size **at most q²−q+1**, and there is a **maximal** partial ovoid of size **2q+1**. For q=5: **11 ≤ max ≤ 21**. | `confirmed` as quoted by CBDPS (full text); Tallini original `unread` | Ceria–De Beule–Pavese–Smaldore, *J. Combin. Des.* 31 (2023) 5–22 |
| **Q3-b** | Q3 | Independent attribution of the same bound to a *different* Tallini paper, with a second proof by Klein–Metsch. | `confirmed` as quoted by DKMS (full text); both originals `unread` | De Beule–Klein–Metsch–Storme, *European J. Combin.* 29 (2008) 1280–1297 |
| **Q3-c** | Q3 | **No source records the exact maximum partial-ovoid size of W(3,5)**; in particular 21 is an *upper bound only* (no 21-point example found), and **18 is not in the literature** (it is the repo's witness). | `not-found` | my search (§5) |

Bottom line: **Q1 no, Q2 no (but τ ≥ 28 is recorded in general form), Q3 no (21 is only an upper bound, 18 is unpublished).**

---

## 2. Q1 — number of 3-ovoids of W(3,5)

### 2.1 The one recorded count-like statement: BLP Theorem 6.1

**Citation.** John Bamberg, Maska Law, Tim Penttila, *Tight sets and m-ovoids of generalised
quadrangles*, **Combinatorica 29 (2009), no. 1, 1–17**, DOI `10.1007/s00493-009-2179-x`
(Crossref-verified: vol. 29, issue 1, pages 1–17, published online 2009-05-09).
Text read: author-hosted PDF <https://cage.ugent.be/~bamberg/Research_files/Tight%20sets%20and%20m-ovoids%20of%20finite%20generalised%20quadrangles.pdf>
(12 pp., dated 2007 = the revised preprint of the Combinatorica paper), extracted 2026-12-01.
Journal landing page: <https://link.springer.com/article/10.1007/s00493-009-2179-x>.

**Quote (Theorem 6.1, verbatim as extracted; exponent normalized in brackets):**

> "Theorem 6.1 . Let Π be a partition of the lines of Q(4 , q ) into reguli, which is closed under the
> taking of opposite reguli. Then q is odd and 2(q2+1) /2 [ = 2^{(q²+1)/2} ] hemisystems of lines of
> Q(4 , q ) (and so the same number of hemisystems of points of W (3 , q )) arise, by taking one regulus
> from each of the regulus-opposite regulus pair in Π, and forming the union of these chosen reguli."

**Proof sentence that pins the exponent (verbatim):**

> "The number of reguli in Π is q2 + 1, and so the number of hemisystems of lines arising follows from
> the choice of one regulus from each of the (q2 + 1)/2 regulus-opposite regulus pairs in Π."

So for **q = 5**: (q²+1)/2 = **13** independent binary choices, hence **2¹³ = 8192** 3-ovoids of
W(3,5) *from one partition Π*, exactly as the repo's prior reading (K1476) states. Note this is a
*per-partition* count; the theorem says nothing about how many partitions exist, nor about the total.

**Why these are 3-ovoids of W(3,5).** Quoting the same paper's introduction:

> "In Section 5, we construct an infinite family of m-ovoids of W (3 , q ), q odd, for all even m. We
> then follow this construction in Section 6 with a construction of ( q + 1) /2-ovoids of W (3 , q ) for
> q odd. By duality, these m-ovoids are hemisystems (of lines) of Q(4 , q )."

For q = 5, (q+1)/2 = 3, and an m-ovoid of W(3,q) has m(q²+1) = 3·26 = **78** points (BLP §3: "the
size of an m-ovoid of a generalised quadrangle of order (s,t) is m(st+1)", citing Thas 1989).
Hence "hemisystem of points of W(3,5)" = "3-ovoid of W(3,5)". (The same paper's §9 says so in words —
next quote.)

### 2.2 BLP explicitly pose 3-ovoids of W(3,q) as an *open existence* question

**Quote (§9 "Open problems and conjectures", verbatim):**

> "In this paper, we have constructed m-ovoids for W (3 , q ), q odd for all possible even integers m,
> but for odd m, the situation is unclear. The dual of a hemisystem of lines of Q(4 , 5) is a 3-ovoid of
> W (3 , 5), which we constructed in Section 6. We conjecture that 3-ovoids of W (3 , q )do not exist in
> larger characteristic.
>
> Question 9.1 . Is there a 3-ovoid of W (3 , q ) for q an odd prime power greater than 5?"

Consequences for Q1: the only paper I found that constructs 3-ovoids of W(3,5) (a) constructs them by
the 8192-family, (b) believes 3-ovoids are *rare* (conjecturally only q=5), and (c) never states a
total. The BLP Table 1 lists, for Q(4,q) with q=5, "known m = 1,2,3,4,5 / unknown m = –", i.e. which
*m* occur, not how many sets.

**Related source checked, does NOT contain a count:** A. Cossidente, C. Culbert, G. L. Ebert, G. Marino,
*On m-ovoids of W₃(q)*, **Finite Fields Appl. 14 (2008) 76–84**, DOI `10.1016/j.ffa.2006.04.001`.
Abstract retrieved verbatim (`colab.ws/articles/10.1016%2Fj.ffa.2006.04.001`):

> "We show that the generalized quadrangle W 3 ( q ) for odd q has exponentially many ½(q+1)-ovoids,
> thus implying that the generalized quadrangle Q ( 4 , q ) has exponentially many hemisystems for odd
> q. For q even, we show that W 3 ( q ) has m-ovoids for all integers m, 1 ⩽ m ⩽ q. Stabilizers are
> determined, and some computer results are given."

Status `abstract-only`: the phrase "some computer results are given" means a count for q=5 *could* sit
in the body; I could not open the body (ScienceDirect: CAPTCHA; DOI redirect blocked by the reader
proxy). **Marked unread** for that specific possibility.

### 2.3 What is *not* recorded

* Searching for the literal totals (`"605,800,000"`, `"605800000"`) together with `ovoid`/`3-ovoids`
  returned no mathematics at all (only an industrial part number) — see §5.
* Searching for "number of 3-ovoids of W(3,5)" / "all hemisystems of Q(4,5)" produced construction
  papers (BLP 2009, Cossidente–Culbert–Ebert–Marino 2008, "An infinite family of m-ovoids of Q(4,q)",
  arXiv:1905.06085) but **no enumeration paper and no total**.
* Therefore Q1-a is a negative search result: **the total 605,800,000 is not recorded anywhere I can
  reach.** The number stands entirely on the repo's exhaustive computation (K1476: 78·N = 156·k ⇒
  N = 2k with 302,900,000 per point stabilised at a point).

---

## 3. Q2 — blocking number τ(W(3,5))

### 3.1 Definitions (so the numbers cannot slide between papers)

`Cimráková–Fack` (full text, DMTCS proc. AE (2005) 299–302, §1) give exactly the notion the task means:

> "A blocking set of S is a set B of points of S such that each line of S is incident with at least one
> point of B. A blocking set B is minimal when no proper subset of it is still a blocking set.
> Necessarily |B| ≥ st + 1, while equality holds if B is an ovoid."

Hence for W(3,5) = GQ(5,5): |points| = |lines| = 156, st+1 = 26, each point lies on q+1 = 6 lines, so
τ ≥ ⌈156/6⌉ = 26, and 26 would be an ovoid; there are no ovoids in W(3,q) for odd q ⇒ τ ≥ 27. That is
the argument in the task statement. The literature is stronger:

### 3.2 The recorded bound (this is the substantive find)

**Citation.** J. Eisfeld, L. Storme, T. Szőnyi, P. Sziklai, *Covers and blocking sets of classical
generalized quadrangles*, **Discrete Mathematics 238 (2001) 35–51**, DOI `10.1016/S0012-365X(00)00418-0`.
`abstract-only` — the publisher page is 403/CAPTCHA; the abstract was retrieved verbatim from two
independent indexes: Semantic Scholar (`api.semanticscholar.org/graph/v1/paper/706d0f634926b72c63747a88e727b246b6d0ed74`,
snippet) and CoLab (`colab.ws/articles/10.1016%2FS0012-365X(00)00418-0`, fuller).

**Quote (verbatim, CoLab rendering; `q 2` = q²):**

> "This article discusses two problems on classical generalized quadrangles. It is known that the
> generalized quadrangle Q (4, q ) arising from the parabolic quadric in PG(4, q ) has a spread if and
> only if q is even. Hence, for q odd, the problem arises of the cardinality of the smallest set of lines
> of Q (4, q ) covering all points of Q (4, q ). We show in this paper that this set of lines must
> contain more than q 2 +1+( q −1)/3 lines."

Second half of the same abstract (for orientation only; it is about q even minimal covers):

> "We also show that Q (4, q ), q even, does not contain minimal covers of sizes q 2 +1+ r when q ⩾32
> and 0< r ⩽ q ."

### 3.3 Transfer to W(3,5) (the `inferred` step, written out)

* W(3,q) is the point/line dual of Q(4,q) — verbatim, BLP §1: *"The point/line dual of W (3 , q ) is
  Q(4 , q ), the parabolic quadric of PG(4 , q )"*; DKMS §1 says the same and adds that they are
  self-dual iff q is even.
* Under the duality, points of W ↔ lines of Q and lines of W ↔ points of Q, incidence preserved.
  Therefore

  > B ⊆ points(W) meets every line of W  ⟺  B* := {p* : p ∈ B} ⊆ lines(Q) covers every point of Q,

  and |B| = |B*|.
* So "smallest set of lines of Q(4,q) covering all points" = "smallest blocking set of W(3,q)" = τ(W(3,q)).
* Apply the quoted inequality with q = 5: q²+1+(q−1)/3 = 25+1+4/3 = **27.333…**, and |B| is an integer, so
  **τ(W(3,5)) ≥ 28**.

This is the same bound the repo already cites at abstract level in `K1465` / `K1477`; what is new here
is the exact citation (authors, journal, volume, pages, DOI) and the verbatim abstract sentence. The
Eisfeld et al. **full text is unread** — in particular I could not verify whether the theorem carries
extra hypotheses (e.g. a lower bound on q) or whether the paper also *constructs* covers for q odd.

### 3.4 Upper bounds

| bound | value for q=5 | kind |
|---|---|---|
| hyperplane (plane) of PG(3,5): every line of PG(3,q) meets every plane ⇒ blocks | **31** = q²+q+1 | elementary, `inferred` |
| `perp(P) \ {P}` (polar plane minus its pole) | **30** = q²+q | elementary, `inferred`; recorded in repo K1465 |
| explicit 29-point blocking set | **29** | **repo construction, not literature** (`K1477`: "τ ≤ 29 は明示的な 29 点ブロッキング集合") |

So the current bracket is **28 ≤ τ(W(3,5)) ≤ 29** (or ≤ 30/31 if the 29-set is set aside). **The exact
value is not recorded anywhere I could find**: no paper states τ(W(3,5)), and no paper specialises the
Eisfeld bound to q=5.

### 3.5 Traps found while searching (do not use these as τ(W(3,5)))

1. **Q(4,5) ≠ W(3,5).** Cimráková–Fack (full text): *"S. De Winter [7] constructed a minimal blocking
   set B of size 28 = q²+q−2 of Q(4,5)"*, and their own search finds minimal blocking sets of size
   q²+q−2 for q = 5,7,9,11 **in Q(4,q)**. The coincidence "28" with the W(3,5) lower bound is pure
   numerology. (Q(4,q) and W(3,q) are not isomorphic for q odd.)
2. **"Blocking sets with respect to hyperbolic lines".** Sahoo–Sastry, *Binary codes of the symplectic
   generalized quadrangle of even order*, **Des. Codes Cryptogr. 79 (2016) 163–170**, DOI
   `10.1007/s10623-015-0040-3`, prove (abstract snippet, `snippet-only`): *"for q > 2, any blocking set
   of PG(3,q) with respect to the hyperbolic lines of W(q) contains at least q²+q+1 points and equality
   holds if and only if it is a hyperplane of PG(3,q)"*. This is a **different line system**, so it is
   not τ: it cannot be the system of GQ lines, because an ovoid of W(q) (q even, q²+1 < q²+q+1 points,
   meeting every GQ line exactly once) would then contradict the theorem. Note also that "hyperbolic
   line" already has a *third* meaning in this literature — BLP §4: *"a hyperbolic line is a set of
   points of the form {P,Q}^⊥⊥ for some pair of non-collinear points P and Q"* — so the term must not
   be guessed at. The Sahoo–Sastry definition itself is **unread** (abstract only); the item is listed
   purely as a warning.
3. **"Generator blocking sets".** De Beule–Hallez–Metsch–Storme, *Sets of generators blocking all
   generators in finite classical polar spaces*, arXiv:1202.4143 (JCTA): a generalisation of maximal
   partial spreads in rank ≥ 3 polar spaces; its W(3,q) remark is not about point blocking sets.
4. **`m`-ovoids are not partial ovoids.** A 3-ovoid of W(3,5) meets every line in 3 points; a partial
   ovoid meets every line in ≤ 1. Q1 and Q3 constrain different objects.

---

## 4. Q3 — maximum partial ovoid of W(3,5)

### 4.1 The recorded bound and the recorded construction

**Primary quoting source.** M. Ceria, J. De Beule, F. Pavese, V. Smaldore, *On large partial ovoids of
symplectic and Hermitian polar spaces*, **J. Combin. Des. 31 (2023), no. 1, 5–22**, DOI
`10.1002/jcd.21864`; preprint arXiv:2203.04553v1 (9 Mar 2022). Full text read (arXiv PDF via text
extraction). `confirmed` as a *quotation of Tallini*; the Tallini paper itself is `unread`.

**Quote (Introduction, verbatim):**

> "In [13] Tallini proved that a partial ovoid of W(3 , q ), q odd, has size at most q² − q + 1 and
> constructed a maximal partial ovoid of W(3 , q ) of size 2q + 1."

**Their reference [13] (verbatim from the bibliography):**

> "[13] G. Tallini, Fibrations through lines in a nonsingular quadric Q4,q of PG(4 , q ), Atti Accad.
> Peloritana Pericolanti. Cl. Sci. Fis. Mat. Natur. , 66 (1988), 127-146 (1989)."

**Their Table 1** puts, for "W(3,q), q odd": lower bound `2q+1` (for `q = p^{2h+1}` or `q = 3^h`) and
upper bound `q²−q+1`, both marked [13]. q = 5 = 5¹ is of the form p^{2h+1}, so for q=5 the table gives
**11 ≤ max partial ovoid of W(3,5) ≤ 21**.

The paper's *new* construction for W(3,q) — size (q^{3/2}+3q−q^{1/2}+3)/3 — is stated **only for q an
odd square, q ≢ 0 (mod 3)**, so it gives nothing for q=5 (smallest case q=25 → 66).

### 4.2 Independent attribution of the same upper bound

**Source.** J. De Beule, A. Klein, K. Metsch, L. Storme, *Partial ovoids and partial spreads in
symplectic and orthogonal polar spaces*, **European J. Combin. 29 (2008) 1280–1297**; author-hosted PDF
<https://cage.ugent.be/geometry/Files/167/DKMS1_final.pdf>, full text read. `confirmed` as quotation;
originals `unread`.

**Quote (§3, verbatim; `xn,q` = largest partial ovoid of W(2n+1,q)... here x₁ refers to W(3,q)):**

> "If q is odd, then it is known that x1 ≤ q2 − q + 1 [30] (for a different proof, see [21])."

**Their references [30] and [21] (verbatim):**

> "[30] G. Tallini, Blocking sets with respect to planes in PG(3 , q ) and maximal spreads of a
> nonsingular quadric in PG(4 , q ). Mitt. Math. Sem. Giessen , 201:141-147, 1991."
>
> "[21] A. Klein and K. Metsch, New results on covers and partial spreads of polar spaces. Innovations
> in Incidence Geom. , 1:19-34, 2005."

So the bound q²−q+1 for q odd has **two independent attributions to G. Tallini** (a 1988/89 Atti
Accad. Peloritana paper, and a 1991 Mitt. Math. Sem. Giessen paper) plus a second proof by
Klein–Metsch. I did not retrieve either Tallini paper: both are `unread`.

DKMS also record the 2q+1 example from a different line of work (§7, verbatim):

> "In [9], the following example of a maximal partial ovoid of W (3 , q ) was given. Consider a
> hyperbolic line ` and let P ∈ `. Consider in P ⊥ on every totally isotropic line `i, i = 1, . . . ,
> q + 1, through P exactly one point Pi 6 ∈ `⊥. Then the set ( ` \ { P }) ∪ { P1, . . . , P q+1 } is a
> maximal partial ovoid of size 2 q + 1 in W (3 , q )"

with [9] = Cimráková, De Winter, Fack, Storme, *On the smallest maximal partial ovoids and spreads of
the generalized quadrangles W(q) and Q(4,q)*, European J. Combin. (2007).

### 4.3 Answer to "18 or 21?"

* **21 is the recorded upper bound** (Tallini, via CBDPS/DKMS), for q=5: q²−q+1 = 21. It is **not**
  known to be attained: I found **no** 21-point partial ovoid of W(3,5) in any source, and CBDPS's
  Table 1 lists 21 in the *upper bound* column and 2q+1 = 11 in the *lower bound* column.
* **18 is not in the literature.** It is the repo's explicit witness (`ladder_bounds_check.py`,
  `independent_ladders234`, K1477: 18 points, line histogram {0:48, 1:108}). It is therefore a
  good unpublished lower bound, not a "known value".
* A *maximal* partial ovoid of size 2q+1 = 11 exists (Tallini; Cimráková et al.), and it is the only
  published lower bound for q=5 that I could verify. Whether anything between 11 and 21 is published for
  q=5 specifically is **not-found** (Cimráková's thesis 2006 and her searches are cited by DKMS as
  suggesting 2q+1 is the *second smallest* maximal partial ovoid — again about small, not large, examples).

---

## 5. Searches performed (and what failed)

Queries (web_search; each result set was opened and read, not just skimmed):

1. `Bamberg Law Penttila "Tight sets and m-ovoids" generalised quadrangles Combinatorica` → found the
   author PDF (used for Q1).
2. `"3-ovoids" W(3,q) symplectic generalized quadrangle m-ovoids` → BLP, Cossidente et al.
3. `number of 3-ovoids of W(3,5) enumeration` → nothing enumerative.
4. `"605,800,000" 3-ovoids W(3,5)` / `"605800000" ovoids` → **no relevant hit** (an industrial part
   number). This is the negative evidence for Q1-a.
5. `number of hemisystems of Q(4,5) enumeration` → construction papers only, no enumeration.
6. `blocking sets of symplectic generalized quadrangle W(3,5) blocking number` → Eisfeld et al.,
   researchgate/S2 mirrors.
7. `Eisfeld Storme Szonyi Sziklai blocking sets generalized quadrangles` → the same, plus Cimráková–Fack.
8. `"blocking number" generalized quadrangle tau minimum blocking set` → nothing on τ(W(3,5)).
9. `"blocking number" "W(3,q)" symplectic quadrangle cover lines minimum` → nothing.
10. `"minimum cover" "Q(4,5)" lines cover all points` → nothing (only generic algorithms).
11. `"partial ovoid" W(3,q) maximum size upper bound q^2-q+1` → arXiv:2203.04553 (used for Q3).
12. `De Beule Klein Metsch Storme "Partial ovoids and partial spreads"` → author PDF (used for Q3).
13. `maximum partial ovoid generalized quadrangle W(3,5) GQ(5,5)` → nothing specific.
14. `"partial ovoid" "W(3,5)" size largest known` → nothing specific; only Q(4,5) material.
15. `"blocking set" "W(3,5)" symplectic quadrangle` → nothing specific.

Dead ends / access failures (recorded for honesty):

| host | failure |
|---|---|
| `sciencedirect.com` (Eisfeld 2001; Cossidente et al. 2008) | HTTP 403 / CAPTCHA |
| `dl.acm.org`, `link.springer.com` (direct), `zbmath.org`, `ouci.dntb.gov.ua`, `academia.edu`, `researchgate.net`, `scispace.com` | 403 / Cloudflare / cross-origin redirect |
| `api.semanticscholar.org` | intermittent HTTP 429 (retried; used where it succeeded) |
| `doi.org` via the reader proxy | blocked (`AbuseAlleviationError`) |
| `web_fetch` on any `application/pdf` | unsupported content type — PDFs were read through the `r.jina.ai` text extractor instead |

---

## 6. Reading log (what "read" means per source)

| source | how read | read? |
|---|---|---|
| Bamberg–Law–Penttila, Combinatorica 29 (2009) 1–17 | author PDF → text extraction; bibliographic data via Crossref | **full text read** (preprint version, 12 pp.) |
| Eisfeld–Storme–Szőnyi–Sziklai, Discrete Math. 238 (2001) 35–51 | publisher abstract via two indexes | **abstract-only; full text unread** |
| Ceria–De Beule–Pavese–Smaldore, J. Combin. Des. 31 (2023) 5–22 | arXiv:2203.04553v1 PDF → text extraction | **full text read** (preprint) |
| De Beule–Klein–Metsch–Storme, European J. Combin. 29 (2008) 1280–1297 | author PDF → text extraction | **full text read** (preprint) |
| Cimráková–Fack, DMTCS proc. AE (2005) 299–302 | DMTCS PDF → text extraction | **full text read** |
| Cossidente–Culbert–Ebert–Marino, Finite Fields Appl. 14 (2008) 76–84 | index abstract only | **abstract-only; body unread** |
| Sahoo–Sastry, Des. Codes Cryptogr. 79 (2016) 163–170 | search snippet + S2 metadata | **snippet-only** |
| G. Tallini (1988/89 Atti Accad. Peloritana Pericolanti 66, 127–146) | quoted by CBDPS only | **unread** |
| G. Tallini (1991 Mitt. Math. Sem. Giessen 201, 141–147) | quoted by DKMS only | **unread** |
| Klein–Metsch, Innov. Incidence Geom. 1 (2005) 19–34 | cited by DKMS only | **unread** |
| Cimráková–De Winter–Fack–Storme, European J. Combin. (2007) | cited by DKMS only | **unread** |

---

## 7. What would change these answers

* **Q1**: an enumeration paper for m-ovoids of W(3,5) (nobody found), or the body of
  Cossidente–Culbert–Ebert–Marino 2008 (their "some computer results"). Until then the total
  605,800,000 is repo-only.
* **Q2**: the full text of Eisfeld et al. 2001 — to check (i) whether the bound carries hypotheses on q,
  (ii) whether it supplies a matching construction for q odd. Also any paper computing covers of
  Q(4,q) for small q (De Beule's 2004 thesis is the natural place; `unread`).
* **Q3**: a published table of largest partial ovoids of W(3,q) for small q (Cimráková's 2006 thesis,
  `unread`), or any explicit partial ovoid of W(3,5) with 19–21 points.
