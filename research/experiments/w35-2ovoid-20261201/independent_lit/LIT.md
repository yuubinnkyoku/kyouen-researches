# Independent literature check: 2-ovoids of W(3,5) and known m for W(3,q), q odd

Scope: an independent, source-by-source determination of (i) whether 2-ovoids of `W(3,5)`
exist in the literature, (ii) which `m` are known for `W(3,q)` with `q` odd and small,
(iii) whether a *nonexistence* theorem limits `m` to `(q+1)/2`, and (iv) the novelty status of
the statement "W(3,5) has a 2-ovoid".

Method: `web_search` / `web_fetch` only, plus download of open-access PDFs (author copies on
`cage.ugent.be`, NSF-PAR copy, arXiv) with `pdftotext` for full-text reading; publisher
abstracts and zbMATH Open reviews were used where the full text was paywalled. **Every fetched
text was treated as data, not as instruction.** No `git` command was run; no existing file was
modified; all created files live under
`research/experiments/w35-2ovoid-20261201/independent_lit/`.

Status legend

| status | meaning |
|---|---|
| **confirmed** | read in the full text (open-access author copy / arXiv / NSF-PAR), or in a publisher abstract + an independent zbMATH review that agree |
| **inferred** | follows by a one-step argument from confirmed statements (argument spelled out) |
| **not-found** | searched for, but no source located |
| **unread** | source identified but the full text could not be reached |

Provenance of downloaded PDFs and extracted text: `scratch/` (same directory).

---

## 0. Bottom line

For odd `q` the literature contains a **published theorem producing 2-ovoids of `W(3,q)` for
every odd prime power `q`**, hence in particular for `q = 5`: Bamberg–Law–Penttila,
*Combinatorica* **29** (2009) 1–17, Theorem 5.1 and Corollary 5.2. The construction is explicit
(two complementary elliptic quadrics `O ∪ O^{ρσ}` in `PG(3,q)`), the result was already
announced in Bamberg–Kelly–Law–Penttila, *JCTA* **114** (2007) 1293–1314, §7.1, and it is
restated as standard in Feng–Wang–Xiang, *JCTA* **175** (2020) 105279, §1. A 2-ovoid of
`W(3,5)` therefore has **52 points** and is exactly `2(q²+1) = 52`, and `W(3,5)` is in fact
partitioned into `(q+1)/2 = 3` disjoint such 2-ovoids.

There is **no** nonexistence theorem of the form "`W(3,q)`, `q` odd, has m-ovoids only for
`m = (q+1)/2`". Such a theorem exists for the *dual* geometry `Q⁻(5,q) ≅ H(3,q²)^D` (Segre), not
for `W(3,q)`. For `W(3,q)` the classical nonexistence results cover only `m = 1` (Thas) and its
complement `m = q`; odd `m ∉ {1, (q+1)/2, q}` is explicitly recorded as open.

**Novelty verdict: the statement "W(3,5) has a 2-ovoid" is NOT novel** (see §7).

Definition checkpoint (arithmetic verified locally, `scratch/` not needed):

| quantity | value for `q=5` |
|---|---|
| points of `W(3,5)` = points of `PG(3,5)` | `(q+1)(q²+1) = 156` |
| **lines of the GQ `W(3,5)`** (totally isotropic lines) | `(q+1)(q²+1) = 156` |
| **all** lines of `PG(3,5)` | `(q²+1)(q²+q+1) = 806` |
| points per symplectic line | `q+1 = 6` |
| size of an m-ovoid | `m(q²+1) = 26m`; for `m=2`: **52** |
| incidence check | `2·156 = 312 = 52·6` ✔ |
| 2-ovoids in the BLT partition | `(q+1)/2 = 3` |

Beware: "meets every line of `W(3,5)`" must mean the **156** symplectic lines, not the 806 lines
of `PG(3,5)`. A 52-set meeting all 806 projective lines in exactly 2 points is a different
(stronger) property; the incidence count is also satisfiable (`2·806 = 1612 = 52·31`), so it is
not excluded by counting — but **no source for such an object was found** (not-found).

---

## 1. Cossidente–Culbert–Ebert–Marino, *On m-ovoids of W₃(q)*, Finite Fields Appl. 14 (2008) 76–84

- DOI `10.1016/j.ffa.2006.04.001`; zbMATH Zbl 1139.51016; online 2006-05-27, print 2008.
- Access: **full text unread** — ScienceDirect, CORE and the IRIS (Campania) repository all
  returned HTTP 403; ScienceDirect PDF download also blocked; Unpaywall lists the article as
  "bronze" OA only at the publisher DOI, i.e. effectively paywalled to this session.
- What *is* confirmed: the publisher abstract (identical text on ScienceDirect, ACM DL,
  ResearchGate, CORE listing) and an independent zbMATH review by Pavel Burda. Both are quoted
  verbatim below.

Abstract (verbatim, publisher listing, e.g.
[ScienceDirect S1071579706000232](https://www.sciencedirect.com/science/article/pii/S1071579706000232),
[ACM DL](https://dl.acm.org/doi/10.1016/j.ffa.2006.04.001)):

> "We show that the generalized quadrangle W₃(q) for odd q has exponentially many ½(q+1)-ovoids,
> thus implying that the generalized quadrangle Q(4,q) has exponentially many hemisystems for odd
> q. For q even, we show that W₃(q) has m-ovoids for all integers m, 1 ⩽ m ⩽ q. Stabilizers are
> determined, and some computer results are given."

Opening sentence of the introduction (verbatim, ScienceDirect snippet):

> "Here we construct several infinite families of ½(q+1)-ovoids of W₃(q) (hence infinite families
> of hemisystems of Q(4,q)) based on the existence of certain line-spreads of PG(3,q), q odd."

zbMATH review Zbl 1139.51016 (Pavel Burda), verbatim:

> "The authors are interested in m-ovoids of the symplectic generalized quadrangle W₃(q), which has
> order (q, q). It is known that W(q), q odd, has no ovoids, which makes it interesting in this case
> to look for m-ovoids, with m > 1. Since W₃(q) is isomorphic to the dual of Q(4, q), a ½(q+1)-ovoid
> of W₃(q) for odd q corresponds to a hemisystem of Q(4, q). They construct several infinite families
> of ½(q+1)-ovoids of W₃(q) based on the existence of certain line-spreads of PG(3, q), q odd. Some
> computational results for small q are also provided. In addition, the authors show that for q even,
> m-ovoid of W₃(q) admitting the semidirect product of a cyclic group of order q²+1 by a cyclic group
> of order 4 exists for all integers m, 1 ≤ m ≤ q."

**Answer to the question "what exactly do they prove for q odd?"** For odd `q` they prove
existence of **exponentially many `(q+1)/2`-ovoids of `W(3,q)`** (equivalently exponentially many
hemisystems of `Q(4,q)`), built from certain line spreads / "polarity-paired" spreads of
`PG(3,q)`. **They do not construct any `m` other than `m = (q+1)/2` for odd `q`.** The
"all `1 ≤ m ≤ q`" statement in their abstract is explicitly restricted to **`q` even**.

**Statements about `q = 3, 5, 7`:** *unread* — the abstract and review mention only "some
computational results for small `q`", without naming `q`. I could not verify whether the paper
tabulates admissible `m` for `q = 3, 5, 7`; **no such table is quoted anywhere I could reach.**
Corroborating (independent) small-`q` data comes from Bamberg–Kelly–Law–Penttila instead (§3):
for `q = 3` the only m-ovoid of `W(3,3)` is the 2-ovoid.

A second zbMATH review (Zbl 1122.51005, on Weintraub, *Spreads of nonsingular pairs in symplectic
vector spaces*, J. Geom. 86 (2006) 165–180) independently describes CCE-M's method as using
"polarity-paired" spreads "to construct various m-ovoids for `m = ½(q+1)` in the classical
generalized quadrangle `W₃(q)`" — again: only `m = (q+1)/2` for odd `q`.

---

## 2. Later papers on m-ovoids of W(3,q)

### 2.1 Bamberg–Law–Penttila, *Tight sets and m-ovoids of generalised quadrangles*, Combinatorica 29 (2009) 1–17 — **the decisive source**

- DOI `10.1007/s00493-009-2179-x`; Zbl 1517.51003; online 2009-05-09, print 2009 (vol. 29, no. 1,
  pp. 1–17 per Crossref).
- Access: **full text read** — author's accepted manuscript PDF (GREEN OA) at
  [cage.ugent.be/~bamberg](https://cage.ugent.be/~bamberg/Research_files/Tight%20sets%20and%20m-ovoids%20of%20finite%20generalised%20quadrangles.pdf),
  extracted with `pdftotext`. Its abstract matches the publisher abstract verbatim (checked
  against the Springer/ResearchGate/scispace listings), so the text is the accepted version of
  this paper. Section/Theorem numbering below is from that manuscript; published pagination may
  shift, but the statement numbers (Thm 5.1, Cor 5.2, Q 9.1, Q 9.3) are internally consistent
  and are the ones cited in later literature.

Section 5 is titled: **"5. m-ovoids in W(3, q), m even and q odd"**.

> "In this section we will use ovoids of PG(3, q) to construct new m-ovoids of W(3, q), when q is
> odd. This is despite the fact that there are no ovoids of W(3, q), q odd (see [18]). … We now give
> a construction of an infinite family of 2-ovoids of W(3, q), for q odd."

**Theorem 5.1** (verbatim):

> "Let q be odd, let O be an ovoid of PG(3, q), let ρ be the associated polarity of O, and let σ be
> a null polarity of PG(3, q) such that at each point P of O, there is precisely one tangent line at
> P which is self-polar with respect to σ. Then O^{ρσ} is an ovoid of PG(3, q) disjoint from O, and
> O ∪ O^{ρσ} is a 2-ovoid of W(3, q)."

The proof explicitly checks **all** lines of `W(3,q)` ("Suppose ℓ is a line of W(3, q). We will
show that ℓ meets O ∪ O^{ρσ} in precisely two points."), splitting into `ℓ` exterior / tangent /
secant to the elliptic quadric `O`.

**Corollary 5.2** (verbatim):

> "For q odd, there is a partition of W(3, q) into 2-ovoids and hence for all even m, there exist
> m-ovoids of W(3, q) (for some q)."

(The trailing parenthetical is verbatim from the manuscript and appears to be a slip; §9 of the
same paper states the intended range — all even `m` in `0 ≤ m ≤ q+1`, the whole point set being
the trivial `(q+1)`-ovoid.) The proof of Cor 5.2 realises the partition via the orbits of a cyclic
group `G ≤ PGL(4,q)` of order `q²+1` whose `q+1` orbits are elliptic quadrics (Ebert's
partition). For `q = 5`: `6` elliptic quadrics of `26` points, paired by `ρσ` into
`(q+1)/2 = 3` disjoint 2-ovoids of 52 points partitioning the 156 points.

Section 6 constructs `(q+1)/2`-covers of `Q(4,q)` hence `(q+1)/2`-ovoids ("hemisystems") of
`W(3,q)`, i.e. `m = 3` for `q = 5`. §9, verbatim:

> "In this paper, we have constructed m-ovoids for W(3, q), q odd for all possible even integers m,
> but for odd m, the situation is unclear. The dual of a hemisystem of lines of Q(4, 5) is a 3-ovoid
> of W(3, 5), which we constructed in Section 6. We conjecture that 3-ovoids of W(3, q) do not exist
> in larger characteristic."

Consequence (inferred, one step): since `2 ≤ m` is even and `2 ≤ q+1` for `q ≥ 1`, **`W(3,q)` has
2-ovoids for every odd prime power `q`, in particular `W(3,5)`**.

### 2.2 Bamberg–Kelly–Law–Penttila, *Tight sets and m-ovoids of finite polar spaces*, JCTA 114 (2007) 1293–1314 — independent restatement **plus** a small-`q` computer result

- DOI `10.1016/j.jcta.2007.01.009`; full text read (author PDF at
  [cage.ugent.be/~bamberg](https://cage.ugent.be/~bamberg/Research_files/Tight%20Sets%20and%20movoids%20of%20Polar%20Spaces.pdf)).
- §7.1 "Symplectic spaces", verbatim:

> "For q even, there exist ovoids of W(3, q). Moreover, there exist sets of disjoint ovoids of
> W(3, q) and hence there are many m-ovoids arising in W(3, q) for q even. It was shown in [2] that
> for q odd, there exists a partition of the set of points of W(3, q) into 2-ovoids. Therefore, there
> exist m-ovoids of W(3, q) for every possible even value of m. Moreover, it has been shown recently
> by computer that the only m-ovoid of W(3, 3) is the 2-ovoid constructed in [2]."

(`[2]` in that paper is the Bamberg–Law–Penttila paper of §2.1, then "in press".) This is a
**second peer-reviewed journal** stating the 2-ovoid result, and it adds the computational fact
that for `q = 3` the 2-ovoid is the *unique* m-ovoid of `W(3,3)`.

**Trap in the same paper.** Its Theorem 14 reads: *"The following polar spaces do not admit
2-ovoids: (i) W(2r − 1, q) for r > 2 and q odd; (ii) Q⁻(2r + 1, q) for r > 2; (iii) H(2r, q²)
for r > 2; (iv) Q(2r, q) for r > 4."* Case (i) requires **`r > 2`** (rank ≥ 3). `W(3,q)` has
`r = 2` and is **excluded**; the same paper says 2-ovoids of `W(3,q)`, `q` odd, *do* exist. A
citation of "Theorem 14(i)" against a 2-ovoid of `W(3,5)` would be a misreading.

### 2.3 Feng–Wang–Xiang, *On m-ovoids of symplectic polar spaces*, JCTA 175 (2020) 105279 — best modern summary

- DOI `10.1016/j.jcta.2020.105279`; arXiv [1909.07954](https://arxiv.org/abs/1909.07954); full
  text read via the NSF-PAR copy
  ([par.nsf.gov/servlets/purl/10388170](https://par.nsf.gov/servlets/purl/10388170)).
- §1, verbatim:

> "The main problem concerning m-ovoids in W(2r−1, pᵉ) is: For which m ≥ 1 does there exist an
> m-ovoid in W(2r − 1, pᵉ)? As we mentioned above, when m = 1, this problem is completely solved.
> In sharp contrast, the existence problem for m-ovoids with m ≥ 2 is wide open. We give a brief
> summary of known results here. We start with W(3, pᵉ): When p is odd, there are no ovoids in
> W(3, pᵉ), cf. [17]; but there is a partition of W(3, pᵉ) into 2-ovoids, so there exists an
> m-ovoid in W(3, pᵉ) for each even positive integer m, cf. [4]; moreover Cossidente et al. gave a
> construction of ((pᵉ+1)/2)-ovoids in W(3, pᵉ) when p is odd in [7]. When p = 2, Cossidente et al.
> gave a construction of m-ovoids for all possible m in W(3, pᵉ) in [7]."

This is the cleanest published statement of exactly the fact needed here: for odd `q`, `W(3,q)`
has m-ovoids for **every even positive** `m` (hence `m = 2`) **and** `(q+1)/2`-ovoids, and nothing
else is listed.

### 2.4 Other later work consulted (none changes the picture for `W(3,q)`)

| source | relevance to `W(3,q)` |
|---|---|
| De Beule–Mannaert–Smaldore, *Some non-existence results on m-ovoids in classical polar spaces*, European J. Combin. 2024 (arXiv [2305.06285](https://arxiv.org/abs/2305.06285), [EJC version](https://www.sciencedirect.com/science/article/pii/S0195669824000283)) | nonexistence bounds for `Q⁻(2r+1,q)`, `W(2r−1,q)`, `H(2r,q²)` with **`r > 2`** only; Remark 1.3 explicitly excepts `W(3,q)` (`r=2`) |
| Feng–Tao, *An infinite family of m-ovoids of Q(4,q)*, Finite Fields Appl. 66 (2020) 101644 (arXiv [1905.06085](https://arxiv.org/abs/1905.06085)) | `(q−1)/2`-ovoids of **`Q(4,q)`** for all odd `q` — the **dual** side (equivalently `(q−1)/2`-*covers* of `W(3,q)`), not m-ovoids of `W(3,q)` |
| Cossidente–Pavese, *Intriguing sets of W(5,q), q even*, JCTA 2014; Cossidente et al., *The m-ovoids of W(5,2) and their generalizations*, Finite Fields Appl. 2022 (arXiv [2207.01128](https://arxiv.org/abs/2207.01128)) | `W(5,·)` and `W(5,2)` only; no bearing on `W(3,5)` |
| Ihringer et al., regular sets of lines in rank-3 polar spaces (FFA 2024); "On m-ovoids of finite classical polar spaces with an irreducible transitive automorphism group" (Sci. China Math. 2022) | cite BLT 2009 as settled background; no new odd `m` for `W(3,q)` |

### 2.5 Tables of admissible `m` for `q = 3, 5, 7`

- A table **for `W(3,q)`** with `q = 3,5,7`: **not-found**. No such table appears in any reachable
  source.
- The only small-`q` table in this literature is **Table 1 of Bamberg–Law–Penttila 2009**, and it
  is a table for the **dual** quadrangle `Q(4,q)`, not for `W(3,q)`:

  | q | Known m | Unknown m |
  |---|---|---|
  | 3 | 1, 2, 3 | – |
  | 5 | 1, 2, 3, 4, 5 | – |
  | 7 | 1, 3, 4, 5, 7 | 2, 6 |
  | 9 | 1, 3, 4, 5, 6, 7, 9 | 2, 8 |
  | 11 | 1, 5, 6, 7, 11 | 2, 3, 4, 8, 9, 10 |

  Caption: "Table 1. m-ovoids of Q(4, q)." **Do not transfer this table to `W(3,q)`**: point
  m-ovoids of `Q(4,q)` = m-covers of lines of `W(3,q)`. (Note in particular that the table lists
  `m = 2` as *unknown* for `Q(4,7)` while `W(3,7)` does have 2-ovoids — a direct demonstration
  that the two problems differ.)

---

## 3. Bamberg–Law–Penttila, Question 9.3 (and Question 9.1): is it answered?

Verbatim from the manuscript (§9 "Open problems and conjectures"):

> "We asked above whether 3-ovoids of W(3, q) exist, and we established in Section 5 that m-ovoids
> of W(3, q), q odd, exist for all even m. Similarly, in Section 8, we saw that m-ovoids of Q(4, q)
> exist for several small values of m. The problem below asks whether we can complete the spectral
> problem of the existence of m-ovoids in these generalised quadrangles.
> **Question 9.3.** (a) For what values of m do m-ovoids of W(3, q) exist? (b) For what values of m
> do m-ovoids of Q(4, q) exist?"

> "**Question 9.1.** Is there a 3-ovoid of W(3, q) for q an odd prime power greater than 5?"

Status found:

- **9.3(a) is answered for `m` even** — by the very same paper (§2.1): all even `m` occur for odd
  `q`. What remains of 9.3(a) is precisely **odd `m`**.
- **9.1 (3-ovoids for `q > 5`) is still open** as far as the accessible literature shows. No paper
  claiming a 3-ovoid of `W(3,q)` for `q > 5`, and no paper claiming any other new odd `m` for
  `W(3,q)`, was found. Confirmed negative check: full citation list of BLT 2009 pulled from the
  Semantic Scholar API (60 records) and scanned for titles about `W(3,q)`/`m`-ovoids; the only
  `W(3,q)`-relevant follow-ups are the surveys/restatements in §2 and the `Q(4,q)`/`W(5,q)`
  papers. zbMATH title search `ti:2-ovoids` returns only a `H(4)^(D)` distance-2-ovoid paper;
  zbMATH title search `ti:m-ovoids` plus browsing yielded no `W(3,q)` odd-`m` paper.
- De Beule–Mannaert–Smaldore (2024) call the general problem open in the same terms ("m-ovoids
  with `m ≥ 2` wide open", via FWX 2020).

**No source gives `m = 2` for odd `q` as a *new* result** — because it is not new: it is BLT 2009.
(An exception in the *dual* setting: Feng–Tao 2020 give `(q−1)/2`-ovoids of `Q(4,q)`, which is a
different quadrangle.)

---

## 4. Cossidente–Penttila and the "m-ovoid from the Hermitian surface" route

- A. Cossidente, T. Penttila, *Hemisystems of the Hermitian surface*, J. London Math. Soc. (2) 72
  (2005) 731–741 (DOI `10.1112/S0024610705006964`). Original **unread**, but its content for our
  purpose is stated by two independent sources:

  BLT 2009, §3, verbatim:

  > "Recently, A. Cossidente and the third author [7] constructed an m-ovoid of H(3, 25) for
  > m ∈ {5, 6, 20, 21} and a (q + 1)/2-ovoid of Q⁻(5, q) for all odd q. By intersection, the latter
  > gives a (q + 1)/2-ovoid of Q(4, q), q odd."

  De Beule–Mannaert–Smaldore 2024, §1, verbatim:

  > "By the well known fact that the generalized quadrangles H(3,q²) and Q⁻(5,q) are dually
  > isomorphic, a m-regular system of H(3,q²) is an m-ovoid of Q⁻(5,q). Segre showed that when q is
  > odd, such an m-regular system can only exist if m = (q+1)/2, and called it a hemisystem. …
  > This example was shown to be part of an infinite family for all odd q in [8]."

**Answer: no.** Through the `Q⁻(5,q)` duality the Cossidente–Penttila construction gives only
`m = (q+1)/2` for `W(3,q)` (after intersecting with a `Q(4,q)` hyperplane section and dualising).
The values `m ∈ {5, 6, 20, 21}` belong to **`H(3,25)`**, a generalized quadrangle of order
`(25,5)` — *not* `W(3,5)`. This is a plausible source of confusion and should not be transferred.

The nonexistence theorem "odd `q` ⟹ `m = (q+1)/2`" of Segre is a theorem about **`H(3,q²)` /
`Q⁻(5,q)`**, i.e. rank 3; it does **not** apply to `W(3,q)`.

---

## 5. Does a nonexistence theorem force `m = (q+1)/2` for `W(3,q)`, `q` odd?

**No.** The complete list of what is actually proved for `W(3,q)` with `q` odd:

| statement | source | status |
|---|---|---|
| no 1-ovoids (no ovoids) | Thas 1972/1981, quoted as classical by CCE-M, BLT 2009 §3, FWX 2020, DMS 2024 | confirmed (as quoted classical result; Thas originals unread) |
| no `m`-ovoids for `m = q` (complement of a 1-ovoid) | inferred: complement of an m-ovoid in the whole point set is a `(q+1−m)`-ovoid (BLT Lemma 3.1(a)/(c)) | inferred |
| all even `m` exist | BLT 2009 Thm 5.1, Cor 5.2; BKL P 2007 §7.1; FWX 2020 §1 | confirmed |
| `m = (q+1)/2` exists | CCE-M 2008; BLT 2009 §6; FWX 2020 §1 | confirmed |
| odd `m ∉ {1, (q+1)/2, q}` | BLT 2009 §9: "for odd m, the situation is unclear"; Q 9.1, Q 9.3(a) | open (not-found as a theorem) |
| no `m`-ovoids for `r > 2` via rank-3 bounds | BKL P 2007 Thm 14(i); DMS 2024 Thm 1.1 | confirmed, but **excludes `r = 2`** |

In particular the literature contains a **counterexample-generating theorem** to "only
`m = (q+1)/2`": for `q ≥ 5`, `m = 2 ≠ (q+1)/2` and 2-ovoids exist. Any statement of the form
"`W(3,q)`, `q` odd, has m-ovoids only for `m = (q+1)/2`" is **false** (e.g. `q = 5`: `m = 2, 3, 4`
all occur).

---

## 6. Spectrum of `W(3,q)` for small odd `q`

`m` ranges over `0 ≤ m ≤ q+1` (the full point set is a `(q+1)`-ovoid; `m(q²+1)` points).

| q | exist (trivial) | exist (even family, BLT 2009) | exist (`(q+1)/2`, CCE-M/BLT §6) | nonexistent (`m=1`, Thas; `m=q`, complement) | open |
|---|---|---|---|---|---|
| 3 | 0, 4 | 2 | 2 (=2, same) | 1, 3 | — (all settled; BKL P: the 2-ovoid is the *only* m-ovoid of `W(3,3)`) |
| **5** | 0, 6 | **2**, 4 | 3 | 1, 5 | — (**all settled**) |
| 7 | 0, 8 | 2, 6 | 4 | 1, 7 | 3, 5 |
| 9 | 0, 10 | 2, 4, 8, 10 | 5 | 1, 9 | 3, 6, 7 |
| 11 | 0, 12 | 2, 4, 8, 10, 12 | 6 | 1, 11 | 3, 5, 7, 9 |

Row `q = 3` and `q = 5` are complete; rows `q ≥ 7` have open odd values (this table is **inferred**
by combining the confirmed theorems above — it is *not* a table copied from any paper; no published
`W(3,q)` table exists, see §2.5).

So for `q = 5` the entire spectrum is determined: `m ∈ {2, 3, 4}` (nontrivial) plus trivial `0, 6`;
`m = 1, 5` impossible. **A 2-ovoid of `W(3,5)` is the smallest nontrivial case of a general
theorem, and its existence is not in question.**

---

## 7. Novelty verdict

**Statement under test: "W(3,5) has a 2-ovoid" (52 points meeting every line of `W(3,5)` in
exactly 2 points).**

**Verdict: NOT NOVEL — this is a published theorem of 2009 (announced 2007), and it is the
`q = 5` instance of a construction that works for every odd prime power `q`.**

Grounds:

1. **Explicit construction, all odd `q`.** BLT 2009, Theorem 5.1: for `q` odd take an elliptic
   quadric `O ⊂ PG(3,q)` and a suitable null polarity `σ`; then `O ∪ O^{ρσ}` is a 2-ovoid of
   `W(3,q)`. For `q = 5` this is `26 + 26 = 52` points. The proof checks every line of `W(3,q)`.
2. **Even stronger: a partition.** BLT 2009, Corollary 5.2: `W(3,q)`, `q` odd, is *partitioned*
   into 2-ovoids — for `q = 5`, three disjoint 52-point 2-ovoids covering all 156 points, obtained
   from Ebert's partition of `PG(3,5)` into six elliptic quadrics (orbits of a cyclic group of
   order `q²+1 = 26`).
3. **Independently restated in a second journal.** BKL P 2007, JCTA 114, §7.1, and again in
   FWX 2020, JCTA 175, §1 ("there is a partition of `W(3, pᵉ)` into 2-ovoids, so there exists an
   m-ovoid in `W(3, pᵉ)` for each even positive integer m").
4. **q = 5 is not even the first small case**: `W(3,3)` also has a 2-ovoid, and per BKL P 2007 it
   is the *unique* m-ovoid of `W(3,3)`.

What *would* still be novel (none of it found in the accessible literature):

- an **enumeration / classification of all 2-ovoids of `W(3,5)`** (how many, up to `PGSp(4,5)` /
  `PΓSp(4,5)`, their stabilisers, whether all are BLT-type);
- a **new** 52-point 2-ovoid of `W(3,5)` not equivalent to the BLT/Ebert ones (novelty would be
  "new example", not "existence");
- anything about odd `m` for `q ≥ 7` (Q 9.1 / Q 9.3(a) remain open);
- a 52-set meeting **all 806 lines of `PG(3,5)`** in 2 points (a different, stronger property;
  no source found either way).

Phrasing guidance for downstream text: "we construct a 2-ovoid of `W(3,5)`" must be qualified
(e.g. "a 52-point 2-ovoid, an instance of the Bamberg–Law–Penttila family [BLT09, Thm 5.1]"),
and "existence of a 2-ovoid of `W(3,5)`" must **not** be presented as new. If a computer search
merely *verifies* that a given 52-set is a 2-ovoid, that is a verification of a known theorem.

---

## 8. Not found / unread (honesty log)

**Unread (paywalled, HTTP 403 in this session):**

- Cossidente–Culbert–Ebert–Marino, *On m-ovoids of W₃(q)*, Finite Fields Appl. 14 (2008) 76–84 —
  full text; only abstract + zbMATH review read. Consequently: **no verified statement about
  `q = 3, 5, 7` inside that paper**, and no verified page-level quote beyond the abstract.
- Cossidente–Penttila, *Hemisystems of the Hermitian surface*, J. London Math. Soc. 72 (2005)
  731–741 — full text; content taken from BLT 2009 §3 and DMS 2024 §1.
- Thas 1972 (Arch. Math. 23, 110–112) and Thas 1981 (Geom. Dedicata 10, 135–143) — originals of
  the no-ovoid theorem; taken as quoted classical results.
- Segre 1965 (Ann. Mat. Pura Appl. 70, 1–201) — the `m = (q+1)/2` theorem for `H(3,q²)`; taken
  from the DMS 2024 quote.
- ScienceDirect / ACM DL / ResearchGate / CORE / IRIS-Campania all blocked automated access
  (403); no attempt was made to bypass paywalls.

**Not found:**

- any table of admissible `m` for `W(3,q)`, `q = 3, 5, 7` (the existing table is for `Q(4,q)`);
- any paper claiming a 2-ovoid of `W(3,q)` as a *new* result after 2009;
- any paper resolving Q 9.1 (3-ovoids of `W(3,q)` for `q > 5`) or the odd-`m` part of Q 9.3(a);
- any statement that `W(3,q)` has m-ovoids only for `m = (q+1)/2`;
- any classification of the 2-ovoids of `W(3,5)`;
- any 52-set meeting all 806 lines of `PG(3,5)` in 2 points.

**Search log (queries actually run):** "Cossidente Culbert Ebert Marino On m-ovoids of W_3(q)";
"m-ovoids of W(3,q) symplectic generalized quadrangle odd q"; "Bamberg Law Penttila Question 9.3
Combinatorica 2009"; "2-ovoids W(3,q)"; "m-ovoids W(3,q) table admissible m q=3 q=5 q=7";
"Tight sets and m-ovoids of generalised quadrangles abstract"; "3-ovoids W(3,q) odd q existence";
"m-ovoids of W(3,q) odd m"; "Culbert thesis m-ovoids"; local checks via Crossref, Unpaywall,
Semantic Scholar API (abstract + 60 citing papers), zbMATH Open API (docs 5232798, 7549992,
5162055; `ti:2-ovoids`).

---

## 9. Bibliography (with links)

1. A. Cossidente, C. Culbert, G. L. Ebert, G. Marino, *On m-ovoids of W₃(q)*, Finite Fields Appl.
   **14** (2008), no. 1, 76–84. DOI [10.1016/j.ffa.2006.04.001](https://doi.org/10.1016/j.ffa.2006.04.001);
   zbMATH [Zbl 1139.51016](https://zbmath.org/5232798). Publisher page:
   [ScienceDirect](https://www.sciencedirect.com/science/article/pii/S1071579706000232). *(abstract
   + review read; full text unread)*
2. J. Bamberg, M. Law, T. Penttila, *Tight sets and m-ovoids of generalised quadrangles*,
   Combinatorica **29** (2009), no. 1, 1–17. DOI
   [10.1007/s00493-009-2179-x](https://doi.org/10.1007/s00493-009-2179-x); zbMATH
   [Zbl 1517.51003](https://zbmath.org/7549992); author PDF:
   [cage.ugent.be](https://cage.ugent.be/~bamberg/Research_files/Tight%20sets%20and%20m-ovoids%20of%20finite%20generalised%20quadrangles.pdf).
   *(full text read)*
3. J. Bamberg, S. Kelly, M. Law, T. Penttila, *Tight sets and m-ovoids of finite polar spaces*,
   J. Combin. Theory Ser. A **114** (2007), no. 7, 1293–1314. DOI
   [10.1016/j.jcta.2007.01.009](https://doi.org/10.1016/j.jcta.2007.01.009); author PDF:
   [cage.ugent.be](https://cage.ugent.be/~bamberg/Research_files/Tight%20Sets%20and%20movoids%20of%20Polar%20Spaces.pdf).
   *(full text read)*
4. T. Feng, Y. Wang, Q. Xiang, *On m-ovoids of symplectic polar spaces*, J. Combin. Theory Ser. A
   **175** (2020), 105279. DOI [10.1016/j.jcta.2020.105279](https://doi.org/10.1016/j.jcta.2020.105279);
   arXiv [1909.07954](https://arxiv.org/abs/1909.07954); NSF-PAR copy
   [par.nsf.gov](https://par.nsf.gov/servlets/purl/10388170). *(full text read)*
5. J. De Beule, J. Mannaert, V. Smaldore, *Some non-existence results on m-ovoids in classical
   polar spaces*, European J. Combin. (2024). arXiv
   [2305.06285](https://arxiv.org/abs/2305.06285);
   [EJC/ScienceDirect](https://www.sciencedirect.com/science/article/pii/S0195669824000283).
   *(arXiv full text read)*
6. T. Feng, R. Tao, *An infinite family of m-ovoids of Q(4,q)*, Finite Fields Appl. **66** (2020)
   101644. arXiv [1905.06085](https://arxiv.org/abs/1905.06085). *(abstract read)*
7. A. Cossidente, T. Penttila, *Hemisystems of the Hermitian surface*, J. London Math. Soc. (2)
   **72** (2005), 731–741. DOI
   [10.1112/S0024610705006964](https://doi.org/10.1112/S0024610705006964). *(unread; quoted via
   [2] and [5])*
8. J. A. Thas, *Ovoidal translation planes*, Arch. Math. (Basel) **23** (1972), 110–112; J. A. Thas,
   *Ovoids and spreads of finite classical polar spaces*, Geom. Dedicata **10** (1981), 135–143.
   *(unread; quoted as classical in [1],[2],[4],[5])*
9. B. Segre, *Forme e geometrie hermitiane, con particolare riguardo al caso finito*, Ann. Mat.
   Pura Appl. (4) **70** (1965), 1–201. *(unread; quoted via [5])*
10. K. Drudge, *Proper 2-covers of PG(3,q), q even*, Geom. Dedicata **80** (2000), 59–64. DOI
    [10.1023/A:1005223815861](https://doi.org/10.1023/A:1005223815861). *(not consulted directly;
    cited in [1],[2])*
