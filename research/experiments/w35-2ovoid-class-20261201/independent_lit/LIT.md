# Independent literature check: status of m-ovoids of W(3,q), with q = 5 and q = 7

**Experiment:** `w35-2ovoid-class-20261201` / `independent_lit/`
**Date of search:** 2026-12-01 (Asia/Tokyo)
**Scope:** resolve the *current* status of Bamberg–Law–Penttila Question 9.1 and Question 9.3(a), and find
whatever is known about m-ovoids of W(3,5) and W(3,7).
**Constraints observed:** no `git` command was run; no existing file was modified or deleted; the only files
written are this file and `lit.json` in this directory.

**Provenance note.** The harness cannot read `application/pdf`, and `link.springer.com`, `sciencedirect.com`,
`researchportal.vub.be`, `cris.vub.be` and `academia.edu` either block or paywall. PDFs were therefore converted
to text with the `r.jina.ai` reader proxy and the resulting text was read as data. Two independent access
routes were used where possible (author PDF + publisher landing page; arXiv HTML + ar5iv). Every paper that I
could not open is listed in §7 as **unread**; nothing below is quoted from a paper I did not actually read.

---

## 0. Executive summary

| Question | Verdict |
|---|---|
| **9.1** — is there a 3-ovoid of W(3,q) for q > 5? | **Still open.** No construction and no non-existence proof found for *any* q > 5, including q = 7. BLP state it as a question and explicitly **conjecture the answer is no**. |
| **9.3(a)** — for which m do m-ovoids of W(3,q) exist? | **Fully answered for q even** (all 0 ≤ m ≤ q+1). **For q odd, open** except: all even m, and m = (q+1)/2 when q ≡ 1 (mod 4). |
| **q = 7** | Known: m = 0, 2, 4, 6, 8. Impossible: m = 1, 7. **Open: m = 3 and m = 5** — and these two are *equivalent* (complements of each other). |
| **2-ovoids of W(3,5) classified?** | **No classification found.** Existence is settled (a partition of W(3,5) into three 2-ovoids is constructed in BLP), but I found no paper counting or classifying them. |
| **Novelty of "a 3-ovoid of W(3,7)"** | **High.** It would be the *first* 3-ovoid of W(3,q) for any q > 5, would refute the BLP conjecture at q = 7, and would give a 5-ovoid for free. No prior art found. |

Two traps that change the positioning, both documented below:

1. **BLP's famous "Table 1" is a table for Q(4,q), not for W(3,q)** (§3.2). For q odd, W(3,q) is the *dual* of
   Q(4,q), so an m-ovoid of W(3,q) corresponds to an m-**cover** of lines of Q(4,q), not to an m-ovoid of
   Q(4,q). BLP construct 3-ovoids of Q(4,7) and Q(4,9) in their Example 5; **these say nothing about W(3,7)**.
2. The modern non-existence machinery for m-ovoids **explicitly excludes rank 2**, i.e. excludes W(3,q)
   (§4). So the fact that no non-existence result is quoted for W(3,q) is not an oversight in the literature:
   the general tools provably do not reach it.

---

## 1. Definitions and the duality dictionary (needed to read the literature correctly)

Throughout, W(3,q) is the symplectic generalised quadrangle of order q: points and totally isotropic lines of
PG(3,q) w.r.t. a null polarity. It has (q²+1)(q+1) points and (q²+1)(q+1) lines; every line has q+1 points.

* An **m-ovoid** of W(3,q) is a point set meeting every line in exactly m points; it has **m(q²+1)** points.
* W(3,q) is **self-dual** only for q even. For **q odd**, the point/line dual of W(3,q) is **Q(4,q)**
  (BLP §1: "The point/line dual of W(3,q) is Q(4,q), the parabolic quadric of PG(4,q)").
* Hence, for q odd: **m-ovoid of W(3,q) ⟺ m-cover of lines of Q(4,q)**. BLP say this themselves:
  "The dual of a hemisystem of lines of Q(4,5) is a 3-ovoid of W(3,5)" and "an m-cover of a generalised
  quadrangle gives rise to an m-ovoid of the point/line dual generalised quadrangle".
  An *m-ovoid of Q(4,q)* (a point set) is a **different object** and does **not** transport to W(3,q).
* **Complementarity** (BLP Lemma 3.1(a),(c)): the whole point set is a (q+1)-ovoid, so the complement of an
  m-ovoid in W(3,q) is a **(q+1−m)-ovoid**. Consequently
  * m-ovoids exist ⟺ (q+1−m)-ovoids exist;
  * for q = 7 the two open values m = 3 and m = 5 are *the same question*;
  * for q = 5, m = 3 is **self-complementary** (q+1 = 6).
* **Ovoids (m = 1)**: W(3,q) has ovoids **iff q is even** (Thas). Three independent statements:
  BLP §3 "It is well-known that there are no 1-ovoids of W(3,q) for q odd";
  De Beule–Mannaert–Smaldore, Remark 1.3, "it is well known that W(3,q) has ovoids if and only if q is even";
  Feng–Wang–Xiang §1, "W(3,p^e) has an ovoid if and only if p = 2".
  Hence for q odd **m = 1 and m = q are impossible** for every q.
* **Two-character-set dictionary** (BLP §4, immediately after Cor. 4.5), needed to verify a candidate
  computationally: "an m-ovoid of W(3,q) is a set of m(q²+1) points of PG(3,q) of type
  (m(q+1) − q, m(q+1)) with respect to planes". For m = 3 this is type **(2q+3, 3q+3)**; at q = 7 that is
  **(17, 24)** on 150 points — every plane of PG(3,7) must meet the candidate in 17 or 24 points.
* **mi-lemma** (BLP Theorem 4.3): an m-ovoid and an i-tight set of the same GQ meet in exactly **mi** points.
  A cheap filter for candidate sets: e.g. {P,Q}⊥ ∪ {P,Q}⊥⊥ is 2-tight (BLP Cor. 4.4), so it must be met in
  2m = 6 points when m = 3.

---

## 2. Primary source: Bamberg–Law–Penttila (2009)

**J. Bamberg, M. Law, T. Penttila, "Tight sets and m-ovoids of generalised quadrangles",
Combinatorica 29 (2009), no. 1, 1–17.** DOI [10.1007/s00493-009-2179-x](https://doi.org/10.1007/s00493-009-2179-x).
Peer-reviewed journal article. Volume/pagination confirmed independently via
[Dialnet's table of contents of Combinatorica 29(1)](https://dialnet.unirioja.es/ejemplar/232209) ("págs. 1-17").

**What I actually read:** the authors' own PDF,
<https://cage.ugent.be/~bamberg/Research_files/Tight%20sets%20and%20m-ovoids%20of%20finite%20generalised%20quadrangles.pdf>
(PDF metadata "Published Time: Fri, 06 Apr 2007", 12 pages), converted to text. This is the **preprint**, not the
publisher's 17-page version; the question numbers (9.1, 9.2, 9.3) match the task's numbering, so the numbering
is stable at least across this version. The Springer landing page
(<https://link.springer.com/article/10.1007/s00493-009-2179-x>) could **not** be opened (cross-origin redirect to
`idp.springer.com`); only its search-index abstract was seen. → **full text of the preprint read; publisher's
version unread.**

### 2.1 Verbatim, §9 "Open problems and conjectures"

> "In this paper, we have constructed m-ovoids for W(3,q), q odd for all possible even integers m, but for odd m,
> the situation is unclear. The dual of a hemisystem of lines of Q(4,5) is a 3-ovoid of W(3,5), which we
> constructed in Section 6. **We conjecture that 3-ovoids of W(3,q) do not exist in larger characteristic.**"

> "**Question 9.1.** Is there a 3-ovoid of W(3,q) for q an odd prime power greater than 5?"

> "We asked above whether 3-ovoids of W(3,q) exist, and we established in Section 5 that m-ovoids of W(3,q), q odd,
> exist for all even m. […] **Question 9.3.** (a) For what values of m do m-ovoids of W(3,q) exist?
> (b) For what values of m do m-ovoids of Q(4,q) exist?"

### 2.2 What BLP prove for W(3,q)

| Result | Content | Note |
|---|---|---|
| Thm 5.1 | For q odd, O ∪ O^ρσ is a **2-ovoid** of W(3,q), where O is an elliptic quadric ovoid of PG(3,q) and σ an admissible null polarity | construction, not classification |
| Cor 5.2 | "For q odd, there is a partition of W(3,q) into 2-ovoids and hence for all even m, there exist m-ovoids of W(3,q)" | hence **every even m with 0 ≤ m ≤ q+1** exists |
| §6 (Thm 6.1) | **(q+1)/2-ovoids** of W(3,q) for q odd; a regulus partition Π yields "**2^((q²+1)/2)** hemisystems of lines of Q(4,q) (and so the same number of hemisystems of points of W(3,q))" | for q = 5 this gives 2¹³ = 8192 3-ovoids of W(3,5) *from one partition Π* |
| §3 | "It is well-known that there are no 1-ovoids of W(3,q) for q odd" | ⇒ m = 1, q impossible |
| Lemma 3.1 | subset/complement rules | ⇒ complement of m-ovoid is (q+1−m)-ovoid |
| Thm 4.3 | m-ovoid ∩ i-tight set = mi points | computational filter |
| §4 | m-ovoid of W(3,q) = two-character set of type (m(q+1)−q, m(q+1)) in PG(3,q) | computational filter |

So for **q odd**, the m-values established by BLP for W(3,q) are exactly: all even m, plus (q+1)/2.
No odd m other than (q+1)/2 is produced anywhere in the paper, and the paper says so explicitly
("for odd m, the situation is unclear").

---

## 3. Finding table

Legend for **Status**: *confirmed* = the claim is stated in a source I read at least in abstract/full text;
*inferred* = my own deduction from confirmed statements (the deduction is spelled out); *not-found* = I searched
and found no source. Legend for **Read**: *full* = full text read; *abstract* = abstract/intro only;
*unread* = could not open.

| # | Claim | Source | Link | Peer-reviewed | Read | Status |
|---|---|---|---|---|---|---|
| F1 | Q9.1 is stated as an open question, with the explicit conjecture that 3-ovoids of W(3,q) do not exist for q > 5 | Bamberg–Law–Penttila, *Tight sets and m-ovoids of generalised quadrangles*, Combinatorica 29 (2009) 1–17 | [author PDF](https://cage.ugent.be/~bamberg/Research_files/Tight%20sets%20and%20m-ovoids%20of%20finite%20generalised%20quadrangles.pdf) · [DOI](https://doi.org/10.1007/s00493-009-2179-x) | yes | full (preprint) | confirmed |
| F2 | A 3-ovoid of W(3,5) exists, as the dual of a hemisystem of lines of Q(4,5) | BLP §9 + §6 | as F1 | yes | full | confirmed |
| F3 | For q odd, m-ovoids of W(3,q) exist for every even m with 0 ≤ m ≤ q+1 | BLP Thm 5.1 + Cor 5.2 | as F1 | yes | full | confirmed |
| F4 | For q odd, (q+1)/2-ovoids of W(3,q) exist | BLP §6 | as F1 | yes | full | confirmed |
| F5 | One regulus partition of Q(4,q) yields 2^((q²+1)/2) hemisystems of Q(4,q) = (q+1)/2-ovoids of W(3,q); at q = 5, 8192 3-ovoids | BLP Thm 6.1 | as F1 | yes | full | confirmed |
| F6 | W(3,q) has no ovoids for q odd (hence no 1-ovoids and no q-ovoids) | BLP §3; De Beule–Mannaert–Smaldore Remark 1.3; Feng–Wang–Xiang §1 | [DBMS](https://arxiv.org/html/2305.06285v2) · [FWX](https://ar5iv.labs.arxiv.org/html/1909.07954) | yes | full (all three) | confirmed |
| F7 | Complement of an m-ovoid of W(3,q) is a (q+1−m)-ovoid | BLP Lemma 3.1(a),(c) | as F1 | yes | full | confirmed |
| F8 | For q even, W(3,q) has m-ovoids for **all** 1 ≤ m ≤ q; for q odd it has exponentially many (q+1)/2-ovoids | Cossidente–Culbert–Ebert–Marino, *On m-ovoids of W₃(q)*, Finite Fields Appl. (2008), DOI 10.1016/j.ffa.2006.04.001 | [DOI](https://doi.org/10.1016/j.ffa.2006.04.001) · [ScienceDirect](https://www.sciencedirect.com/science/article/pii/S1071579706000232) | yes | abstract | confirmed (abstract) |
| F9 | **No 3-ovoid of W(3,q) is constructed, and no non-existence proof is given, for any q > 5** — in particular not for q = 7 | (negative search result — see §5, §6) | — | — | — | **not-found** |
| F10 | As of 2019/2020 the survey in FWX still lists, for W(3,q) with q odd, only: no ovoids, a partition into 2-ovoids (hence all even m), and the (q+1)/2-ovoids of Cossidente et al. | Feng–Wang–Xiang, *On m-ovoids of symplectic polar spaces*, JCTA (2020), arXiv:1909.07954 | [ar5iv](https://ar5iv.labs.arxiv.org/html/1909.07954) | yes | full (intro) | confirmed |
| F11 | The general lower bounds on m for m-ovoids **exclude rank 2**: DBMS Theorem 1.1 requires r ≥ 3, and their Remark 1.3 singles out W(3,q) as the exception | De Beule–Mannaert–Smaldore, *Some non-existence results on m-ovoids in classical polar spaces*, European J. Combin. 118 (2024) 103943, arXiv:2305.06285 | [arXiv HTML](https://arxiv.org/html/2305.06285v2) · [DOI](https://doi.org/10.1016/j.ejc.2024.103943) | yes | full (intro) | confirmed |
| F12 | Same exclusion in the thesis version: bound for W(2r−1,q) is stated only "if r > 2" | Mannaert, PhD thesis, VUB (2025), Theorem 9.1.2(2) | [PDF](https://cris.vub.be/ws/portalfiles/portal/133307973/Jonathan_Mannaert_PhD_thesis.pdf) | thesis | partial (§1–3 front matter; Ch. 9 and App. B.3 unread) | confirmed |
| F13 | The Ramsey/rank bound of Bamberg–Bishnoi–Ihringer–Ravi is **vacuous for W(3,q)**: Cor. 1.2 needs m·log_p(2r+2+p) < (r−1)/(p−1); at r = 2 this reads m·log_p(6+p) < 1/(p−1), impossible for every m ≥ 1 and every prime p | Bamberg–Bishnoi–Ihringer–Ravi, arXiv:2406.03043v3 (2026) | [arXiv HTML](https://arxiv.org/html/2406.03043v3) | preprint | full (intro) | inferred (my substitution) |
| F14 | **BLP Table 1 is for Q(4,q), not W(3,q).** Its q = 7 row reads: known m = 1, 3, 4, 5, 7; unknown m = 2, 6 | BLP Table 1, §8 | as F1 | yes | full | confirmed |
| F15 | BLP construct a **3-ovoid of Q(4,7)** (union of orbits 6+24+24+48+48 = 150) and of **Q(4,9)** (41+41+41+41+82 = 246) | BLP Example 5 | as F1 | yes | full | confirmed |
| F16 | F15 does **not** give 3-ovoids of W(3,7) or W(3,9): for q odd the dual of an m-ovoid of W(3,q) is an m-*cover* of Q(4,q), a set of lines, not the point set of F15 | my deduction from BLP §1/§9 duality statements + F15 | as F1 | — | — | inferred |
| F17 | On W(3,7), A₇ has two point orbits of lengths 120 and 280; A₆ has orbits {40, 120³}, the 40-orbit being 5-tight (so it is *not* a 5-ovoid: a 5-ovoid of W(3,7) has 250 points) | BLP Example 4 | as F1 | yes | full | confirmed |
| F18 | A Magma search starting from the Hall spread of PG(3,7) found **4-ovoids** of W(3,7) with stabilisers of orders 1, 2, 3, 4, 6; for other symplectically paired spreads only orders 1, 2 | Cossidente–Culbert–Ebert–Marino (2008), computer results | [ScienceDirect](https://www.sciencedirect.com/science/article/pii/S1071579706000232) | yes | snippet only | inferred (search-result snippet; full text unread) |
| F19 | For q = 5 a construction of 2-ovoids of W(3,5) exists and one **partition of W(3,5) into three 2-ovoids** (52 points each) is produced | BLP Thm 5.1 + Cor 5.2 | as F1 | yes | full | confirmed |
| F20 | **No classification or count of the 2-ovoids of W(3,5) was found** in any paper I could reach | negative search result | — | — | — | **not-found** |
| F21 | m-ovoids of W(5,2) are classified: only m = 3, exactly three pairwise non-isomorphic examples | Ceria–Pavese, *The m-ovoids of W(5,2) and their generalizations*, Finite Fields Appl. 83 (2022) 102098, arXiv:2207.01128 | [ar5iv](https://ar5iv.labs.arxiv.org/html/2207.01128) · [DOI](https://doi.org/10.1016/j.ffa.2022.102098) | yes | full (intro) | confirmed |
| F22 | The m-ovoid spectrum of W(3,3) and of W(3,5) is **complete**: {0,2,4} and {0,2,3,4,6} respectively | my deduction from F3, F4, F6, F7 | — | — | — | inferred |

Notes on F22. For q = 3: q+1 = 4, so m ∈ {0,1,2,3,4}; m = 1, 3 impossible (F6, F7 since 4−3 = 1);
m = 2 = (q+1)/2 (F4); m = 4 is everything. For q = 5: q+1 = 6; m = 1, 5 impossible; m = 2, 4 even (F3);
m = 3 = (q+1)/2 (F4); m = 6 everything. **Hence W(3,5) is a case where existence is settled for every m; only
classification/counting remains open there** — which is exactly the gap this experiment addresses.

---

## 4. The m-spectrum of W(3,q) today

| q | parity | known m | impossible m | open m |
|---|---|---|---|---|
| 3 | odd | 0, 2, 4 | 1, 3 | — |
| 5 | odd | 0, 2, 3, 4, 6 | 1, 5 | — |
| **7** | odd | 0, 2, 4, 6, 8 | 1, 7 | **3, 5** (equivalent) |
| 9 | odd | 0, 2, 4, 5, 6, 8, 10 | 1, 9 | 3, 7 (equivalent) |
| 11 | odd | 0, 2, 4, 6, 8, 10, 12 | 1, 11 | 3, 5, 7, 9 |
| any q even | even | 0, 1, 2, …, q, q+1 (everything) | — | — |
| any q odd | odd | all even m ≤ q+1; and (q+1)/2 | 1, q | odd m with 1 < m < q, m ≠ (q+1)/2 |

Sources: even m and (q+1)/2 — BLP (F3, F4); q even complete — Cossidente–Culbert–Ebert–Marino (F8);
m = 1, q impossible — F6 + F7. "Open" means: no paper found in this search.

**Consequence for the experiment.** q = 7 is the *smallest* q for which Question 9.1 can have a positive answer
at all. Reason: a 3-ovoid of W(3,q) has complement a (q−2)-ovoid; for q = 3 this is m = 1, which is impossible;
q = 5 gives m = 3, self-complementary, and exists. So q = 7 is the first live case, and it is the *only* case
with just one independent unknown (3 ≡ 5 by complementation).

---

## 5. Searches performed (negative evidence for F9 and F20)

1. **arXiv API, `all:"m-ovoid"`** → 18 papers in total (2012–2026). None concerns 3-ovoids of W(3,q) or 2-ovoids of
   W(3,5). The list is the source of most entries in §6.
2. **arXiv API, `all:"3-ovoid"`** → **1** paper: Ceria–Pavese, W(5,2). No paper has "3-ovoid" and W(3,·) together.
3. **arXiv API, `abs:"W(3,q)"`** → 11 papers; **`abs:ovoid AND abs:symplectic`** → 18 papers. Nothing on the
   questions above. (Caveat: LaTeX forms such as `$\mathcal{W}(3,q)$` are missed by these abstract queries.)
4. **Semantic Scholar citation graph of BLP (2009)** — the *complete* citing list (~45 papers, from 2007 through
   2026) was retrieved and read at the level of title/abstract. **None** is about 3-ovoids of W(3,q) and **none**
   is about 2-ovoids of W(3,5). Titles include the expected neighbours (Cossidente–Pavese; Feng–Wang–Xiang;
   Feng–Li–Tao; De Beule–Mannaert–Smaldore; Bamberg–Bishnoi–Ihringer–Ravi; Ihringer–Rodgers; Ceria–Pavese;
   Gavrilyuk–Metsch–Pavese; Bamberg–Lansdown; De Bruyn–Vanhove/Vanhove).
5. **Semantic Scholar citation graph of Cossidente–Culbert–Ebert–Marino (2008)** — ~28 citing papers, same
   outcome.
6. **Web searches** on the literal strings `"Is there a 3-ovoid"`, `"3-ovoids of W(3,q)"`,
   `"3-ovoids of W(3,7)"`, `"no 3-ovoid"`, `"2-ovoids of W(3,5)"`, `"3-ovoid" "W(3,q)"`, plus author-targeted
   searches (Adriaensen, Denaud, Duyan, Van de Voorde, Yau, Mannaert, Cossidente, Pavese, Feng, Xiang, Ceria,
   De Beule, Smaldore) returned no paper on either question. `"3-ovoid"` on the web is dominated by unrelated
   uses ("degree-three ovoids", knot theory's W(3,q), radiology).
7. **Two structural "near misses" ruled out by reading, not by title:**
   * De Beule–Mannaert–Smaldore (EJC 2024) — non-existence only for r ≥ 3 (F11).
   * Bamberg–Bishnoi–Ihringer–Ravi (2026) — the uniform bound is vacuous at r = 2 (F13).
   Both were checked at the level of the actual theorem statement, because their abstracts ("uniform non-existence
   result of m-ovoids over all families of finite classical polar spaces") read as if they might settle q = 7.

---

## 6. Papers consulted, with exact bibliographic data

1. **J. Bamberg, M. Law, T. Penttila**, "Tight sets and m-ovoids of generalised quadrangles",
   *Combinatorica* **29** (2009), no. 1, 1–17. DOI [10.1007/s00493-009-2179-x](https://doi.org/10.1007/s00493-009-2179-x).
   Author PDF: <https://cage.ugent.be/~bamberg/Research_files/Tight%20sets%20and%20m-ovoids%20of%20finite%20generalised%20quadrangles.pdf>
   (read, preprint version, 12 pp.). Publisher page <https://link.springer.com/article/10.1007/s00493-009-2179-x> **unread** (redirect to idp).
   Also cited as *Tight sets and m-ovoids of finite polar spaces*, JCTA **115** (2008) — a **different** paper by
   Bamberg–Kelly–Law–Penttila; do not conflate (see §7).
2. **A. Cossidente, C. Culbert, G. L. Ebert, G. Marino**, "On m-ovoids of W₃(q)",
   *Finite Fields Appl.* (2008), DOI [10.1016/j.ffa.2006.04.001](https://doi.org/10.1016/j.ffa.2006.04.001).
   Abstract read ([ScienceDirect](https://www.sciencedirect.com/science/article/pii/S1071579706000232),
   [Academia.edu](https://www.academia.edu/118990733/On_m_ovoids_of_W3_q_)); **full text unread** (paywalled).
   Volume/pages not verified — I deliberately do not guess them.
3. **J. De Beule, J. Mannaert, V. Smaldore**, "Some non-existence results on m-ovoids in classical polar spaces",
   *European J. Combin.* **118** (2024) 103943. [arXiv:2305.06285](https://arxiv.org/abs/2305.06285) ·
   [HTML v2](https://arxiv.org/html/2305.06285v2) · DOI [10.1016/j.ejc.2024.103943](https://doi.org/10.1016/j.ejc.2024.103943) (read, intro + Thm 1.1 + Remark 1.3).
4. **J. Bamberg, A. Bishnoi, F. Ihringer, A. Ravi**, "New bounds and constructions for large partial m-ovoids and
   related structures", [arXiv:2406.03043v3](https://arxiv.org/abs/2406.03043) (v3 dated 07 Sep 2026) — preprint;
   [HTML](https://arxiv.org/html/2406.03043v3) (read, intro + Cor. 1.2).
5. **T. Feng, Y. Wang, Q. Xiang**, "On m-ovoids of symplectic polar spaces", *J. Combin. Theory Ser. A*
   **175** (2020) 105279, [arXiv:1909.07954](https://arxiv.org/abs/1909.07954),
   [ar5iv](https://ar5iv.labs.arxiv.org/html/1909.07954) (read, §1 survey — the single most useful
   "state of the art for W(3,q)" paragraph found).
6. **T. Feng, W. Li, R. Tao**, "On m-ovoids of finite classical polar spaces with an irreducible transitive
   automorphism group", [arXiv:2208.13023](https://arxiv.org/abs/2208.13023),
   [ar5iv](https://ar5iv.labs.arxiv.org/html/2208.13023) (read: abstract + §1–2; **main theorems 3.16–3.20 unread**).
   *Residual risk: this is the one paper in the list whose body could in principle contain a transitive 3-ovoid of
   W(3,q).* See §8.
7. **M. Ceria, F. Pavese**, "The m-ovoids of W(5,2) and their generalizations", *Finite Fields Appl.* **83** (2022)
   102098, [arXiv:2207.01128](https://arxiv.org/abs/2207.01128), [ar5iv](https://ar5iv.labs.arxiv.org/html/2207.01128)
   (read, intro).
8. **J. Mannaert**, PhD thesis, *Boolean functions with a geometric domain: a place where algebra and combinatorics
   meet*, Vrije Universiteit Brussel, 2 June 2025,
   [PDF](https://cris.vub.be/ws/portalfiles/portal/133307973/Jonathan_Mannaert_PhD_thesis.pdf) (read: front matter,
   New Results, Ch. 1–2 up to ~p. 44; **Ch. 9 and Appendix B.3 "Problems on m-ovoids" (p. 142) unread**).
9. **A. L. Gavrilyuk, K. Metsch, F. Pavese**, "A modular equality for m-ovoids of elliptic quadrics",
   [arXiv:2111.07350](https://arxiv.org/abs/2111.07350) — *abstract only*; concerns Q⁻(2r+1,q), not W(3,q).
10. **V. Smaldore**, PhD thesis, *On Geometry and Combinatorics of Finite Classical Polar Spaces*,
    [arXiv:2409.11131](https://arxiv.org/abs/2409.11131) — TOC read; **no chapter on m-ovoids of W(3,q)**
    (Part I = spreads/regular systems, Part II = graphs). Body unread; low expected relevance.

---

## 7. Papers I could **not** open (marked unread; no claim rests on them)

| Paper | Why | What might be inside |
|---|---|---|
| Springer HTML/PDF of BLP (Combinatorica 29, 1–17) | redirect to `idp.springer.com`; PDF content-type unsupported | published pagination; possibly renumbered questions |
| Cossidente–Culbert–Ebert–Marino (FFA 2008), full text | Elsevier paywall; academia.edu requires login | their Magma data on W(3,7) 4-ovoids, possibly counts of m-ovoids for q = 5 |
| Feng–Li–Tao (arXiv:2208.13023), Theorems 3.16–3.20 and §7 | fetch truncated; ar5iv page too long | classification of *transitive* m-ovoids — could conceivably contain a transitive 3-ovoid of W(3,q) |
| Mannaert thesis, Ch. 9 + App. B.3 "Problems on m-ovoids" (p. 142) | PDF text conversion truncated at ~p. 44 | a 2025 list of open m-ovoid problems; would be the ideal "still open in 2025" citation |
| Smaldore thesis, body | truncated | low expected relevance (no m-ovoid-of-W(3,q) chapter in TOC) |
| *Tight sets and m-ovoids of finite polar spaces* (Bamberg, Kelly, Law, Penttila, JCTA 115 (2008)) | not fetched | higher-rank analogue; not needed here |

---

## 8. "What would be new"

### 8.1 A 3-ovoid of W(3,7)

I found **no prior art of any kind**: no construction, no non-existence proof, no computer search reported, for
3-ovoids of W(3,q) with q > 5 — and Q(4,7)'s 3-ovoid (BLP Example 5) is a different object (F16). If a 150-point
set O ⊂ PG(3,7) is exhibited that meets every line of W(3,7) in exactly 3 points, then:

* it is the **first 3-ovoid of W(3,q) for any q > 5**, i.e. a positive answer to Question 9.1 at q = 7;
* it **refutes the conjecture** stated in the same section of BLP ("we conjecture that 3-ovoids of W(3,q) do not
  exist in larger characteristic");
* its complement is a 5-ovoid of W(3,7) (F7), so one construction settles two of the four previously open cells
  in the q = 7 row of §4;
* it gives, for free, a two-character set of type (17,24) in PG(3,7) (BLP §4), hence a two-weight code and a
  strongly regular graph — there is a large literature on two-character sets in PG(3,q), and no paper I found
  lists type (17,24) with 150 points in PG(3,7) as an m-ovoid of W(3,7);
* conversely, a *non-existence* proof for q = 7 is also new: it would be the first proven case of the conjecture,
  and it cannot come from the existing general bounds (F11, F13), which all stop at rank ≥ 3.

Positioning sentence that is safe to use: *"Question 9.1 of Bamberg–Law–Penttila (Combinatorica 29 (2009) 1–17)
asks whether a 3-ovoid of W(3,q) exists for q > 5 and conjectures that none does; to our knowledge it has
remained open, and we settle it for q = 7."*

Minimum verification a referee will ask for, all of which is cheap given the dictionary in §1:
(i) |O| = 150; (ii) every plane of PG(3,7) meets O in 17 or 24 points (two-character set);
(iii) every line of W(3,7) meets O in exactly 3 points; (iv) O meets every 2-tight set in 6 points (mi-lemma).

### 8.2 A classification of the 2-ovoids of W(3,5)

Existence is *not* new: BLP construct 2-ovoids of W(3,5) and in fact a partition of the 156 points into three
52-point 2-ovoids (F19). What I could not find anywhere is

* a **count** of the 2-ovoids of W(3,5), or of their orbits under PΓSp(4,5);
* a **classification** (e.g. "every 2-ovoid of W(3,5) is O ∪ O^ρσ for an elliptic quadric ovoid O"), or a
  counterexample to that guess;
* any statement about the number of m-ovoids of W(3,5) at all, for any m, beyond the *family* counts in BLP
  Theorem 6.1 (2¹³ 3-ovoids from one regulus partition).

So a complete enumeration of the 2-ovoids of W(3,5), with orbit sizes under the full automorphism group and an
isomorphism test against the BLP/Ebert family, would be **new as far as this search reaches**, and is a
self-contained, checkable result. It should be phrased as "we are not aware of a published classification"
rather than "no classification exists" — the residual risk is the unread items in §7, and the possibility of a
result buried in a paper whose title does not advertise it.

A useful cross-check available for free: 2-ovoids of W(3,5) = 2-*covers* of Q(4,5) (i.e. 52 lines of Q(4,5) with
exactly 2 through each point) by the duality in §1, and a 2-ovoid of W(3,5) is a two-character set of type
(7,12) in PG(3,5) (BLP §4). Any enumeration should be invariant under all three descriptions.

### 8.3 What is *not* new (avoid claiming it)

* The existence of m-ovoids of W(3,5) for m = 2, 3 (and 4, 6 by complementation) — BLP, F3/F4.
* 3-ovoids of Q(4,7) and Q(4,9) — BLP Example 5; these are point sets of a *different* GQ (F16).
* "m-ovoids of W(3,q) exist for all even m" — BLP Cor. 5.2.
* "3-ovoids of Q(4,q) exist" does **not** imply "3-ovoids of W(3,q) exist"; the literature does not license
  that inference, and this is the single most likely error in positioning this project.

---

## 9. Honest limitations

1. The BLP text read is the **preprint**, not the Combinatorica typesetting. Statements are quoted verbatim from
   that version; the published version might differ in wording (not, I expect, in content).
2. My no-answer verdict for Q9.1 is a **search** verdict, not a proof of absence. Coverage: arXiv (abstract
   fields only — LaTeX-heavy abstracts can escape), Semantic Scholar citation closures of the two key papers
   (up to 2026), and general web search. A result published in a journal with poor indexing and never posted to
   arXiv could have been missed. The unread items in §7 are the concrete residual risk, chiefly
   Feng–Li–Tao's main theorems and Mannaert's Appendix B.3.
3. I did not verify volume/page numbers that I could not see; where I omitted them (Cossidente–Culbert–Ebert–
   Marino) that is deliberate.
4. The `2^13` figure for 3-ovoids of W(3,5) is a *family* count from BLP Theorem 6.1 for one regulus partition,
   not a total count; no total count exists in the literature I could reach.
