# LIT.md — Is the number of equivalence classes of the projective two-weight [52,4,40]_5 code recorded in the literature?

Independent literature check (second pass), 2026-12-01.
Scope: the (52-point, type (7,12)) two-intersection set of PG(3,5) / the projective
two-weight [52,4,40]_5 code with weights {40,45}, and the question whether any source
records **how many PGL(4,5)-equivalence classes** (equivalently PGL(4,5)-orbits of 52-point
two-intersection sets of type (7,12)) there are, or the count **4,950,000**.

Method: `web_search` + `web_fetch` + PDF retrieval and local `pdftotext`. Fetched text was
treated as data only. No git commands; all new files are inside
`research/experiments/w35-movoid-class-20261201/independent_lit2/`.

---

## 0. One-paragraph summary

The **code is in the literature**, but only as an *existence/attribution* datum: Brouwer's
strongly-regular-graph parameter table carries the row `(625, 208, 63, 72)` with the comment
"*vanLint-Schrijver(1); CK - CY1: projective 5-ary [52,4] code with weights 40, 45*". That is
the only explicit published-looking statement of this code that I could reach, and it contains
**no equivalence-class count**. The peer-reviewed enumeration paper (Bouyukliev–Fack–Willems–
Winne, DCC 41 (2006) 59–78) does enumerate projective two-weight codes over GF(5), but it is
paywalled and **its GF(5) table could not be read**; the only free preprint by those authors
(OC 2005 extended abstract) contains binary and ternary tables only and explicitly defers GF(4)
and GF(5) to the journal paper. On the geometry side, the (7,12) objects are exactly the
"standard" two-intersection sets of type `(q+2, 2q+2)` for `q = 5` produced by De Finis'
partition of PG(3,q) into q+1 ovoids; the Innamorati–Zuanni school studies their *admissible
parameters* and proves `n = 2q+2` is forced, but **nobody in that literature counts them or
classifies them up to projectivity**. The integer **4,950,000 was not found anywhere**.

---

## 1. Claim table

Access legend — **read**: full text retrieved and read; **abstract**: abstract/snippet only;
**unread**: citation only, text not obtained. Verdict — **confirmed**: directly verified in the
retrieved text; **inferred**: consistent indirect evidence, not directly stated; **not-found**:
no source located.

| # | Claim | Source (authors, title, venue, year) | URL | Access | Verdict |
|---|-------|--------------------------------------|-----|--------|---------|
| C1 | Bouyukliev–Fack–Willems–Winne enumerate projective two-weight codes "with relatively small parameters" **up to equivalence**; the paper is peer-reviewed (Des. Codes Cryptogr. 41(1), 59–78, 2006). | I. Bouyukliev, V. Fack, W. Willems, J. Winne, *Projective two-weight codes with small parameters and their corresponding graphs*, Des. Codes Cryptogr. **41**(1) (2006) 59–78. DOI 10.1007/s10623-006-0019-1 | <https://link.springer.com/article/10.1007/s10623-006-0019-1> | abstract (publisher summary; full text CLOSED) | confirmed |
| C2 | The paper's own body text says its contribution "is the classification of projective two-weight codes for small parameters"; it also contains a remark that "**all [q²+1, 4, q(q−1)] codes have the same weight distribution**". | same as C1 | <https://rd.springer.com/content/pdf/10.1007/s10623-006-0019-1.pdf> (search-engine-indexed fragment of the publisher PDF; the PDF itself is paywalled) | fragment | confirmed (fragment only; full text unread) |
| C3 | The journal version covers **GF(4) and GF(5)**, unlike the free extended abstract. | same authors, extended abstract *Projective two-weight codes with small parameters and their corresponding graphs*, 14 April 2005, submitted to **OC'2005** (Fourth International Workshop on Optimal Codes and Related Topics, Bulgaria, June 2005) | <https://www.mathe2.uni-bayreuth.de/axel/papers/fack:projective_two_weight_codes_with_small_parameters_and_their_corresponding_graphs.pdf> | read (PDF downloaded, 87 kB, text extracted) | confirmed |
| C4 | The free OC'2005 abstract contains **only binary (Table 1) and ternary (Table 2)** tables; it explicitly forwards GF(4)/GF(5) to the journal paper, which it lists as "in preparation". | as C3 | as C3 | read | confirmed |
| C5 | In those tables the class count is an explicit column: "(4) number of nonequivalent codes". | as C3 | as C3 | read | confirmed |
| C6 | **Whether the DCC-2006 GF(5) table contains `[52,4,40]_5` and with what class count: undetermined.** No free copy of the journal version exists (Semantic Scholar: `isOpenAccess: false`, `openAccessPdf.status: CLOSED`; the UGent biblio record has no full text; the Bayreuth PDF *is* the OC'2005 abstract, not the journal paper). | as C1 | <https://biblio.ugent.be/publication/358176> ; <https://api.semanticscholar.org/graph/v1/paper/DOI:10.1007/s10623-006-0019-1> | unread | **not-found** |
| C7 | Brouwer's SRG table records the code explicitly: row `v=625, k=208, λ=63, μ=72`, eigenvalues `8^416`, `–17^208`, existence `+`, comment "*vanLint-Schrijver(1); CK - CY1: projective 5-ary [52,4] code with weights 40, 45*". **No count of non-equivalent codes, no weight enumerator, no construction detail.** | A. E. Brouwer, *Parameters of Strongly Regular Graphs*, tables (601–650 vertices), online, aeb.win.tue.nl | <https://aeb.win.tue.nl/graphs/srg/srgtab601-650.html> | read (fetched HTML row) | confirmed |
| C8 | In the same table, the 5-ary `[39,4]` code row cites Bouyukliev–Fack–Willems–Winne by name, but the `[52,4]` row does **not**. | as C7 + reference list | <https://aeb.win.tue.nl/graphs/srg/srgtabrefs.html> | read | confirmed |
| C9 | Brouwer's chapter "Two-weight Codes" carries a *sporadic examples* table of two-weight codes (columns q, m, n, w1, w2−w1, comments). For **q = 5, m = 4 it lists only `(5,4,39,30,5)`** ("Dissett"); there is **no q=5, m=4, n=52 entry**. | A. E. Brouwer, *Two-weight Codes* (book-chapter preprint, "Chapter 1"), PDF, 949 lines, references up to 2018 | <https://aeb.win.tue.nl/preprints/2wt.pdf> | read (PDF downloaded, text extracted) | confirmed |
| C10 | The same chapter states the guiding open question for dimension 4 without answering it, i.e. there is no classification of two-character sets in PG(3,q): "*Are there any further exceptions when m = 4?*" | as C9 | as C9 | read | confirmed |
| C11 | The (7,12) sets of PG(3,5) are exactly the "standard" two-intersection sets with `n − m = q = 5`, and the De Finis construction produces them: `⟨σ^{q+1}⟩` partitions PG(3,q) into `q+1` ovoids; a union of `δ_m = 1+(m−1)/(q+1)` of them has parameters `(m, m+q, (m+q)(q²+1)/(q+1))`. For q=5, m=7: **δ=2, parameters (7,12,52)**. | construction attributed to **De Finis (1986)**, quoted and re-derived in Innamorati–Zuanni (2018) | <https://riviste.unime.it/index.php/AAPP/article/download/AAPP.96S2A7/AAPP96S2A7/0> | read (the AAPP paper); De Finis itself **unread** | confirmed (via AAPP; primary source unread) |
| C12 | De Finis' paper is: M. De Finis, *On k-sets of type (m,n) in PG(3,q) with respect to planes*, **Ars Combinatoria 21 (1986) 119–136**. | cited in Innamorati–Zuanni (2018), reference list | as C11 | unread (not located online) | confirmed as a citation; contents unread |
| C13 | Innamorati–Zuanni (2018) study only *admissible parameters* of two-intersection sets in PG(3,q) (congruences mod a power of p, improved bounds on k, a line/plane intersection-number link). **They do not classify or count sets.** | S. Innamorati, F. Zuanni, *On the parameters of two-intersection sets in PG(3,q)*, Atti Accad. Peloritana Pericolanti (AAPP) **96**, No. S2, A7 (2018), DOI 10.1478/AAPP.96S2A7 | <https://riviste.unime.it/index.php/AAPP/article/download/AAPP.96S2A7/AAPP96S2A7/0> | read | confirmed |
| C14 | For `q = 5` the (7,12) type is the `(q+2, n)` family, and the second intersection number is **forced**: "if K is a set of type (q+2,n) with n > q+2 in PG(3,q), then n = 2q+2". This is a *parameter* theorem, not a classification and not a count. | S. Innamorati, M. Zannetti, F. Zuanni, *Sets of type (q+2,n) in PG(3,q)*, **Journal of Geometry 114 (2023), art. 22**, DOI 10.1007/s00022-023-00684-4 | <https://link.springer.com/article/10.1007/s00022-023-00684-4> | **abstract only** (paywalled) | confirmed (abstract) |
| C15 | The programme continues in the same parameter-forcing style: "if K is a set of type (q+3,n) with n > q+3 in PG(3,q), then n = 2q+3". | S. Innamorati, M. Zannetti, F. Zuanni, *On sets of type (q+3,n) in PG(3,q)*, **Journal of Geometry 116 (2025), art. 20**, DOI 10.1007/s00022-025-00760-x | <https://link.springer.com/article/10.1007/s00022-025-00760-x> | **abstract only** | confirmed (abstract) |
| C16 | F. Zuanni, *On standard two-intersection sets in PG(r,q)*, **J. Geom. (2018)**, DOI 10.1007/s00022-018-0432-4 — extends Penttila–Royle's "standard" notion to arbitrary dimension and relates pairs of standard two-intersection sets. | (author/venue/DOI from DOI metadata; abstract snippet from search index) | <https://link.springer.com/article/10.1007/s00022-018-0432-4> | **abstract snippet only** | confirmed as existing; whether it classifies anything in PG(3,5) **not-found** |
| C17 | The Calderbank–Kantor survey (the standard reference for two-character sets and for the constructions Brouwer cites as `SU1, SU2, CY1..CY4, RT1, RT2, TF3`) contains **no mention of a 52-point set**: a text search for the token `52` over the full 95 kB extracted text returns only "perfect codes … [37,52]" and a reference number. Its `CY1` with `k = 2l = 4` gives `n = q²+1 = 26`, not 52. | A. R. Calderbank, W. M. Kantor, *The geometry of two-weight codes*, **Bull. London Math. Soc. 18 (1986) 97–122** | <https://pages.uoregon.edu/kantor/PAPERS/2-WeightCodes.pdf> | read | confirmed (absence) |
| C18 | Van Lint–Schrijver is: J. H. van Lint & A. Schrijver, *Construction of strongly regular graphs, two-weight codes and partial geometries by finite fields*, **Combinatorica 1 (1981) 63–73** — the first named source in Brouwer's comment on the (625,208,63,72) row. | from Brouwer's SRG reference list | <https://aeb.win.tue.nl/graphs/srg/srgtabrefs.html> | unread (citation only) | confirmed as a citation |
| C19 | **No source located anywhere records the integer 4,950,000, nor any count of PGL(4,5)-orbits / PSp(4,5)-orbits of 52-point type-(7,12) sets in PG(3,5), nor any classification of such sets.** | — | — | — | **not-found** |
| C20 | Independent recomputation (this folder): the union of two Singer-cycle ovoids of PG(3,5) is a 52-point set with plane-intersection histogram `{7: 52 planes, 12: 104 planes}`; the associated code has weight distribution `A_40 = 416, A_45 = 208` (so `[52,4,{40,45}]_5`, projective); its distance-45 graph is `srg(625,208,63,72)` — **exactly the row in C7**. | this folder, `verify_52_set.py` | [verify_52_set.py](verify_52_set.py) | computed | confirmed (computation) |

---

## 2. Short quotes (verbatim from retrieved text)

**OC'2005 extended abstract** (free preprint, [PDF](https://www.mathe2.uni-bayreuth.de/axel/papers/fack:projective_two_weight_codes_with_small_parameters_and_their_corresponding_graphs.pdf)):

> "In Tables 1 and 2 we present our results for binary and ternary PTW codes. For more results
> (codes over GF(4) and GF(5)) we refer to [4]."

with

> "[4] I. Bouyukliev, V. Fack, W. Willems, J. Winne, "Projective two-weight codes with small
> parameters and their corresponding graphs", in preparation."

and the table caption:

> "Table 1: Binary projective two-weight codes. For each code we list: (1) parameters of the
> code; (2) how far it stays from the Griesmer bound (optimal codes are marked with '*');
> (3) weight enumerator; (4) number of nonequivalent codes; (5) number of projective self-dual
> codes; (6) order of the automorphism groups of the code; (7) information about the known
> examples in [6] (one example); (8) additional information about classification results."

The whole GF(5) content of this free preprint is a forward reference — **the table is not in it**.

**Brouwer, SRG table, row for (625,208,63,72)** ([HTML](https://aeb.win.tue.nl/graphs/srg/srgtab601-650.html)):

> `+  625  208  63  72  8^416  –17^208   vanLint-Schrijver(1); CK - CY1: projective 5-ary [52,4] code with weights 40, 45`

Neighbouring rows in the same block give the rest of the 5-ary `k=4` family, e.g.
`625 216 79 72 … OA(25,9); from a partial spread: projective 5-ary [54,4] code with weights 40, 45`
(same weight pair, different length) and, for `[39,4]`,
`… Dissett: Bouyukliev-Fack-Willems-Winne: projective 5-ary [39,4] code with weights 30, 35`.
So Brouwer *does* cite the DCC paper in this table — just not on the `[52,4]` row.

**Brouwer, "Two-weight Codes", §1.7.6 "Sporadic examples"** ([PDF](https://aeb.win.tue.nl/preprints/2wt.pdf)):

> ```
>    q    m     n   w1        w2 −w1   comments
>    ...
>    5     4   39    30          5     Dissett [29]; [7]
>    5     6 1890  1500         25     Liebeck [52] 56 .4.J2 rank 3 graph
> ```

and, immediately after the table:

> "Usually, if m is even, then w₂ − w₁ = q^{m/2−1}. An exception is the Hill example with
> (q, m, n) = (4, 6, 78). Also subspaces are exceptions. **Are there any further exceptions when
> m = 4?**"

**Innamorati–Zuanni, AAPP 96 (2018) A7** ([PDF](https://riviste.unime.it/index.php/AAPP/article/download/AAPP.96S2A7/AAPP96S2A7/0)):

> "Definition 3.2. According to the terminology introduced by Penttila and Royle (1995), when
> n − m = q, i.e. the difference of the intersection numbers is the order of the underlying
> geometry, then the parameters are said standard."

> "Remark 3.3. … • for any m, the triple (m, m + q, m(q + 1)) is a standard admissible triple;
> • if q + 1 divides 2(m − 1), then the triple (m, m + q, (m+q)(q²+1)/(q+1)) is a standard
> admissible triple."

> "Now we recall a construction given by De Finis (1986). Consider the subgroup of ⟨σ⟩ generated
> by σ^{q+1} whose order is q² + 1. The orbit under σ^{q+1} of a point P in PG(3,q) has length
> q² + 1. This orbit is an ovoid. Thus ⟨σ^{q+1}⟩ partitions PG(3,q) into q + 1 ovoids. Any plane
> is tangent to exactly one of the ovoids and meets the q remaining ones in an oval. For any
> integer m ≤ q² such that q + 1 divides m − 1 put δ_m := 1 + (m − 1)/(q + 1) ≤ q. Taking the
> point-set of δ_m of those pairwise skew ovoids we obtain an example of two-intersection set
> whose parameters are (m, m + q, (m+q)(q²+1)/(q+1))."

With `q = 5, m = 7`: `δ₇ = 2`, `k = 12·26/6 = 52`, type `(7,12)`. That is exactly the object
under study, and the reference given for it is De Finis 1986 — an **existence construction**,
not a classification.

**Innamorati–Zannetti–Zuanni, J. Geom. 114 (2023) art. 22** (abstract):

> "We prove that if K is a set of type (q+2,n) with n>q+2 in PG(3,q), then n=2q+2."

---

## 3. Answers to the four targets

### Target 1 — Bouyukliev–Fack–Willems–Winne, DCC 41 (2006) 59–78

* **Does its table contain GF(5) codes?** **Yes, almost certainly** — but this is established
  *indirectly*, because the paper is paywalled and **I could not read the tables**.
  Evidence: (i) the authors' own free extended abstract says results over GF(4) and GF(5) are
  "referred to [4]", i.e. to this paper; (ii) Brouwer's SRG table cites "Bouyukliev-Fack-Willems-
  Winne" for a **5-ary** `[39,4]` code, so the 5-ary content is real and reached the community;
  (iii) a publisher-PDF fragment indexed by search engines reads "Our contribution in this paper
  is the classification of projective two-weight codes for small parameters".
* **How many equivalence classes for `[52,4,40]_5`?** **Not found / not verifiable here.** The
  journal text is closed (Semantic Scholar `CLOSED`; UGent biblio has no file; no repository copy
  located). **This is the single biggest gap in this report** and it matters, because if that
  table does list `[52,4,40]_5` it would directly give the PGL(4,5)-orbit count.
* **Any free preprint containing the GF(5) table?** **No.** The only free author-side preprint
  (the OC'2005 extended abstract, Bayreuth/Kohnert mirror) is binary + ternary only and says so.
  The author pages checked (UGent biblio record, `cage.ugent.be/~vfack/` → 404, Bouyukliev's
  homepage at `moi.math.bas.bg/~iliya/`) offer no copy of the journal version.
* **Weak signal about coverage.** Brouwer cites BFWW06 on the `[39,4]` row of the 5-ary block but
  attributes `[52,4]` to van Lint–Schrijver and "CK - CY1", and attributes `[54,4]` to a partial
  spread. Combined with the OC'2005 wording "small parameters", this *suggests* the 5-ary
  enumeration stops below n = 52 — but this is **inference, not evidence**. It must be checked
  against the actual DCC tables (institutional access) before any novelty claim is asserted.

### Target 2 — Brouwer's tables (aeb.win.tue.nl), q = 5, n = 52, k = 4

* **The dedicated two-weight-code table does *not* list it.** The "sporadic examples" table in
  the *Two-weight Codes* chapter has exactly two `q = 5` entries — `(5,4,39,30,5)` and
  `(5,6,1890,1500,25)` — and no `(5,4,52)` row.
* **The SRG table *does* list it, explicitly.** Row `(625, 208, 63, 72)` with
  "*vanLint-Schrijver(1); CK - CY1: projective 5-ary [52,4] code with weights 40, 45*".
  This is the clearest literature record of the code: it fixes the length, the dimension, the
  field and **both weights**, and it is consistent with my recomputation (`A_40 = 416`,
  `A_45 = 208`, distance-45 graph `srg(625,208,63,72)`; see C20).
* **Weight enumerator?** Only implicitly (the two weights are named). No `A_i` list is given.
* **How many non-equivalent examples / known constructions?** **Neither.** The comment names two
  constructions (van Lint–Schrijver; a Calderbank–Kantor cyclotomic construction "CY1") but gives
  **no count of graphs, codes or orbits**. Note the table's `+` in the existence column refers to
  existence of *some* graph with these parameters, not to uniqueness.

### Target 3 — Classification of two-intersection sets of type (7,12) in PG(3,5)

* **No classification exists in the located literature.** The (7,12) objects are the standard
  `(q+2, 2q+2)` case at `q = 5`; the Innamorati–Zuanni school's papers are **parameter theorems**
  (C13, C14, C15) and a notion-extension paper (C16). None of them enumerates sets, and none
  counts projective classes.
* **De Finis 1986** (Ars Combinatoria 21, 119–136) is the primary source for the *construction*
  (q+1 ovoids from the Singer cycle; unions give `(m, m+q, (m+q)(q²+1)/(q+1))`). It is **unread**
  (not online); everything I state about it is via Innamorati–Zuanni's quotation (C11). I cannot
  exclude that De Finis contains structural results beyond the construction — the AAPP paper says
  only "we recall a construction given by De Finis (1986)".
* The nearest thing to a classification-flavoured question in this area is Brouwer's remark
  "Are there any further exceptions when m = 4?" (C10), which is posed as **open**.
* Consequence: the *sets* are known to exist (De Finis construction, and independently
  recomputed here), but there is **no published list of them up to PGL(4,5)**, hence no
  published orbit count.

### Target 4 — Does 4,950,000 (or any class count) appear?

* **4,950,000: not found.** Searches for `4,950,000`, `4950000` and `4 950 000` in combination
  with "two-intersection sets", "two-weight codes" and "PG(3,5)" returned nothing mathematical.
* **Any class count for `[52,4,40]_5` / for type-(7,12) sets: not found.** The only place that
  even *could* hold one among the sources I could identify is the BFWW06 GF(5) table, which is
  unread (C6).
* "at least five PSp(4,5)-orbits": **not found** in any source.

---

## 4. Novelty verdict

**Statement under test:** "there are 4,950,000 such sets and at least five PSp(4,5)-orbits".

| Component | Verdict | Basis |
|---|---|---|
| The object exists and is the code Brouwer tabulates | **not novel** | C7 + C20; De Finis construction (C11) |
| The count **4,950,000** of two-intersection sets of type (7,12) in PG(3,5) | **appears novel** | C19: no source; no count of any kind located |
| **≥ 5 PSp(4,5)-orbits** (i.e. a non-trivial orbit decomposition, hence non-uniqueness) | **appears novel** | C19; the geometry literature never classifies these sets (C13–C16), and Brouwer's table carries no uniqueness/count annotation (C7) |
| "At least 5 orbits" as *contradicting* a published count | **unresolved** | depends entirely on the unread BFWW06 GF(5) table (C6) |

**Bottom line: the *count* and the *orbit statement* are not in the located literature and are
plausibly new; the *code itself* is not new.** The claim should be phrased as: *"the code and its
srg(625,208,63,72) are known (Brouwer's tables; De Finis' ovoid construction), but the
enumeration of the 52-point type-(7,12) two-intersection sets of PG(3,5) up to PGL(4,5) — giving
4,950,000 sets in at least five PSp(4,5)-orbits — is not recorded."*

**Required caveat before publication.** Two things must be checked with journal access:
1. **BFWW06, DCC 41 (2006) 59–78, the GF(5) table** — does it list `[52,4,40]_5`, and with what
   number of nonequivalent codes? (A published count of 1 would directly contradict "≥ 5
   orbits"; a count of ≥ 5 would *confirm* the orbit claim and pre-empt it.)
2. **De Finis 1986, Ars Combinatoria 21, 119–136** — whether it already contains a partial
   classification of the `(m, m+q, ·)` sets, which could subsume the orbit claim.

Neither is obtainable from the open web in this session; both are flagged as **unread**.

---

## 5. Unread / not-verified list (explicit)

| Source | Why unread | Risk if wrong |
|---|---|---|
| Bouyukliev–Fack–Willems–Winne, DCC 41 (2006) 59–78 (**GF(5) table**) | paywalled; no OA copy anywhere located | **high** — could contain the class count for `[52,4,40]_5` |
| De Finis, Ars Combinatoria 21 (1986) 119–136 | not digitised/located | medium — could contain structural/classification results |
| Innamorati–Zannetti–Zuanni, J. Geom. 114 (2023) art. 22 | paywalled (abstract only) | low — abstract states a parameter theorem only |
| Innamorati–Zannetti–Zuanni, J. Geom. 116 (2025) art. 20 | paywalled (abstract only) | low |
| Zuanni, J. Geom. (2018), DOI 10.1007/s00022-018-0432-4 | paywalled (snippet only) | low/medium — "standard two-intersection sets", could touch the 52-set case |
| van Lint & Schrijver, Combinatorica 1 (1981) 63–73 | citation only | low — construction, not enumeration |
| Durante–Napolitano–Olanda, Ric. Mat. 65 (2016) / J. Geom. 107 (2016) | citation only (seen in AAPP reference list) | low — different m |

---

## 6. Local artifacts (this folder)

| File | What it is |
|---|---|
| [fack_oc2005.pdf](fack_oc2005.pdf) | OC'2005 extended abstract (free preprint, 87 kB) — the only free author-side version |
| [fack_oc2005.txt](fack_oc2005.txt) | `pdftotext -layout` extraction of the above (285 lines) — source of the C3/C4/C5 quotes |
| [brouwer_2wt_chapter.pdf](brouwer_2wt_chapter.pdf) / [brouwer_2wt_chapter.txt](brouwer_2wt_chapter.txt) | Brouwer, *Two-weight Codes* chapter (949 lines) — source of the §1.7.6 table and the "m = 4" open question |
| [calderbank_kantor_1986.pdf](calderbank_kantor_1986.pdf) / [calderbank_kantor_1986.txt](calderbank_kantor_1986.txt) | Calderbank–Kantor survey, 1.8 MB / 95 kB text — searched for any 52-point example (none) |
| [innamorati_zuanni_aapp2018.pdf](innamorati_zuanni_aapp2018.pdf) / [innamorati_zuanni_aapp2018.txt](innamorati_zuanni_aapp2018.txt) | AAPP 96(S2) A7 (2018), free — source of the De Finis construction quote |
| [srgtab.html](srgtab.html) | Brouwer SRG table index page (small; the `v = 625` rows live in `srgtab601-650.html` and were read directly) |
| [verify_52_set.py](verify_52_set.py) | pure-Python recomputation: 2 Singer ovoids → histogram `{7:52, 12:104}`, weights `{40:416, 45:208}`, `srg(625,208,63,72)` |
| [lit.json](lit.json) | machine-readable version of the claim table |
