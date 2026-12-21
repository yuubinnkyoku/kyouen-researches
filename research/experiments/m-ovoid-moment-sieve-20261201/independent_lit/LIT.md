# Independent literature check — 2-ovoids of W(3,5), the (52,{7,12}) two-intersection sets of PG(3,5), and 3-ovoids of W(3,7)

**Experiment:** `m-ovoid-moment-sieve-20261201` / `independent_lit/`
**Date of search:** 2026-12-01 (Asia/Tokyo)
**Scope:** decide whether Fact A and Fact B (as stated by the requesting agent) are new or already known, with sources.
**Constraints observed:** no `git` command was run; no existing file was modified or deleted; the only files written are this file and `lit.json` in this directory.

**Provenance.** `web_fetch` cannot decode `application/pdf`, so PDFs were fetched through the `r.jina.ai` text-reader proxy and the resulting text was read as data (never as instructions). Publisher HTML for Springer and Elsevier is paywalled/redirected; everything I could not open is listed in §7 as **unread** and no claim rests on it. Two locally cached text conversions of Bamberg–Law–Penttila and of Feng–Wang–Xiang already exist in this repo (`research/experiments/w35-2ovoid-20261201/independent_lit/scratch/`); I re-read the BLP text there and quote from it, and I independently re-fetched the two-intersection-set sources.

---

## 0. Answers

| Question | Answer |
|---|---|
| **(a)** Are the (52,{7,12}) two-intersection sets of PG(3,5) classified or counted in the literature? | **No classification and no count found.** What *is* in the literature: the parameter triple (7,12,52) is a **standard admissible triple** with an explicit classical construction (De Finis' Singer-cycle ovoids, δ=2), it is the q=5 case of the characterised family "type (q+2,n) ⟹ n = 2q+2", and every 2-ovoid of W(3,5) *is* such a set by BLP §4. Nobody I could reach enumerates or classifies the sets themselves. |
| **(b)** Does any enumeration of m=2 / m=3 ovoids of W(3,5) exist? | **No.** Existence is settled and two independent *exponential families* are published (BLP Thm 6.1: 2¹³ 3-ovoids **from one** regulus partition; Cossidente–Culbert–Ebert–Marino 2008: exponentially many 3-ovoids from line spreads). No total count, no orbit list, no classification for m = 2 or m = 3. |
| **(c)** Novelty | **Fact A: partly new.** The "equivalently, two-intersection sets of size 52 with plane numbers {7,12}" reformulation is **not new** (it is a 2009 theorem at m=2,q=5, and the parameters are a characterised classical family). The **count 4,950,000**, the **≥5 non-isomorphic classes** and the **5 PSp(4,5)-orbits** are **not in the literature I could reach** → new, with one concrete residual risk (§7, Fack–Bouykliev–Willems–Winne). **Fact B: new.** No computational or theoretical (non-)existence statement about 3-ovoids of W(3,7) was found; BLP explicitly conjecture non-existence and pose it as Question 9.1. |

**Two corrections the requesting agent should apply before publishing.**

1. **"20-point sets" is arithmetically impossible.** W(3,5) has (q²+1)(q+1) = 156 points and 156 lines, 6 points per line; every point is on exactly 6 lines. A set meeting each of the 156 lines in exactly 2 points has 2·156/6 = **52** points, i.e. m(q²+1) = 2·26 = 52 — which is the number used in the second half of Fact A and the number BLP's theorem gives. A 20-point set would need 312/20 = 15.6 lines per point. Either the sieve objects are not 2-ovoids of W(3,5) as defined, or "20" is a slip.
2. **"Equivalently" is only one direction in print.** BLP prove *m-ovoid ⟹ two-character set of type (m(q+1)−q, m(q+1))*; they do not state the converse (see §2). The converse is plausible but should be proved or checked, not asserted.

Consistency checks I ran (my arithmetic, not literature):

* planes of PG(3,5): 156; each point on 31 planes. If plane intersections are 7 and 12 with 52 points, then 7a + 12(156−a) = 52·31 = 1612 gives a = 52 planes with 7 points and 104 with 12 — integral, no contradiction.
* via Brouwer's parameter formulas (§2.3): the associated projective two-weight code would be a **[52, 4, 40]₅** code with weights 40, 45 and weight enumerator 1 + 208X⁴⁰ + 416X⁴⁵, and the associated strongly regular graph **SRG(625, 208, 63, 72)** with eigenvalues 8²⁰⁸ and (−17)⁴¹⁶ (1+208+416 = 625 ✓, λ = μ+r+s = 72+8−17 = 63 ✓).
* |PSp(4,5)| = |Sp(4,5)|/2 = 9 360 000/2 = **4 680 000**; q = 5 is prime so PΓSp(4,5) = PSp(4,5). A total of 4 950 000 therefore cannot be a single orbit — consistent with "≥5 orbits", and worth stating explicitly as a sanity fact.

---

## 1. Notation, and why the duality dictionary matters

Throughout, W(3,q) is the symplectic generalised quadrangle of order q: points and totally isotropic lines of PG(3,q) for a null polarity; it has (q²+1)(q+1) points and lines, q+1 points per line. An **m-ovoid** meets every line in exactly m points and therefore has **m(q²+1)** points.

For **q odd** the point/line dual of W(3,q) is **Q(4,q)** (BLP §1: "The point/line dual of W(3,q) is Q(4,q), the parabolic quadric of PG(4,q)"). Consequences used below:

* m-ovoid of W(3,q) ⟺ m-*cover of lines* of Q(4,q). An m-ovoid **of Q(4,q)** (a point set of the quadric) is a *different* object and does not transport to W(3,q).
* BLP Table 1 and BLP Example 5 are about **Q(4,q)**, not W(3,q). In particular the 3-ovoids of Q(4,7) and Q(4,9) in Example 5 say nothing about W(3,7).
* Complement of an m-ovoid is a (q+1−m)-ovoid (BLP Lemma 3.1), so for q=7 the two unknown values m=3 and m=5 are the same question, and for q=5 m=3 is self-complementary.

---

## 2. Fact A, part 1: is "2-ovoid of W(3,5) = 52-point set of type (7,12)" new?

**No.** It is a special case of a theorem in Bamberg–Law–Penttila (2009), §4, immediately after Corollary 4.5:

> "Note that an m-ovoid of W(3,q) is a set of m(q²+1) points of PG(3,q) of type (m(q+1)−q, m(q+1)) with respect to planes."

At m = 2, q = 5 this reads: 52 points, type (12−5, 12) = **(7,12)**. So the two-character-set description of 2-ovoids of W(3,5) has been in print since 2009 (the preprint is dated 2007). What BLP do **not** state is the converse (every 52-point set of type (7,12) in PG(3,5) is a 2-ovoid for the relevant polarity). That converse is the one place where Fact A's "equivalently" needs a proof.

### 2.1 The parameter triple (7,12,52) is a *classical, characterised* case

Three independent strands show the parameters are not exotic:

1. **Innamorati–Zuanni (2018)** develop the parameter theory of two-intersection sets in PG(3,q) and record the standard families explicitly:

   > "By equation (2) it is immediate to see that … for any m, the triple (m, m+q, m(q+1)) is a standard admissible triple; … if q+1 divides 2(m−1), then the triple (m, m+q, (m+q)(q²+1)/(q+1)) is a standard admissible triple."

   With q = 5, m = 7: q+1 = 6 divides 2·6 = 12 ✓, and k = 12·26/6 = **52**. ("Standard" = n−m = q, the terminology of Penttila–Royle 1995.) The same paper gives the construction, due to De Finis (1986): the subgroup of order q²+1 of a Singer cycle partitions PG(3,q) into q+1 ovoids of size q²+1; a plane is tangent to exactly one of them and meets each of the others in an oval. Taking δ_m = 1 + (m−1)/(q+1) of them gives a set of type (m, m+q, (m+q)(q²+1)/(q+1)). At q = 5, m = 7: **δ = 2**, so the union of **two Singer ovoids** is a 52-point (7,12) set.
2. **Innamorati–Zannetti–Zuanni (2023, J. Geom.)** characterise exactly this intersection-number pattern:

   > "We prove that if K is a set of type (q+2, n) with n > q+2 in PG(3,q), then n = 2q+2."

   At q = 5: type (7,n) forces n = 12. This is the third of a series — Durante–Napolitano–Olanda prove (q,n) ⟹ n = 2q and (q+1,n) ⟹ n = 2q+1 (the latter reproved in Innamorati–Zuanni 2018, Cor. 8.5). So "size 52 with plane numbers {7,12}" is the q = 5 member of a **characterised family of two-intersection sets**, and its existence is not in question.
3. **The coding side is the same object.** By Delsarte/Calderbank–Kantor, a 52-point set of type (7,12) in PG(3,5) is exactly a projective two-weight **[52,4,40]₅** code with weights 40, 45 (Brouwer's chapter gives the dictionary and the parameter formulas; I recomputed the code and SRG parameters in §0). So a count of such point sets up to PΓL(4,5) is the same as a count of such codes up to equivalence.

**Consequence for positioning.** "They are two-intersection sets of size 52 with plane intersection numbers {7,12}" must **not** be presented as a new observation, and the existence of such sets must not be presented as new. The new content of Fact A has to be the **enumeration** (4,950,000) and the **orbit/isomorphism classification** (≥5 classes, 5 PSp(4,5)-orbits).

### 2.2 Is that enumeration in the literature?

I found **no** classification or count of (52,{7,12}) sets in PG(3,5), and none of 2-ovoids of W(3,5). The nearest published things are parameter theory (above), a general non-existence result for two-character sets inside parabolic quadrics (De Bruyn), and a non-existence computation for a *different* parameter set in PG(3,7) (Chan–Davis–Jedwab). See the table in §5 and the residual risk in §7.

---

## 3. Fact A, part 2: what counts of m-ovoids of W(3,5) actually exist

Two independent exponential families are published. **Neither is a total count.**

**Bamberg–Law–Penttila (2009), Theorem 6.1** — a family count from *one* regulus partition:

> "Let Π be a partition of the lines of Q(4,q) into reguli, which is closed under the taking of opposite reguli. Then q is odd and 2^{(q²+1)/2} hemisystems of lines of Q(4,q) (and so the same number of hemisystems of points of W(3,q)) arise, by taking one regulus from each of the regulus-opposite regulus pairs in Π."

At q = 5: 2^{(25+1)/2} = **2¹³ = 8192**, from one partition Π with q²+1 = 26 reguli, i.e. 13 regulus/opposite-regulus pairs. The paper does not count the partitions Π, and does not claim 8192 is the total; so "the number of 3-ovoids of W(3,5) is 8192" would be a misreading. (**Total count: not found.**)

**Cossidente–Culbert–Ebert–Marino (2008)** — a second, earlier family, and computer work:

> "We show that the generalized quadrangle W₃(q) for odd q has exponentially many ½(q+1)-ovoids, thus implying that the generalized quadrangle Q(4,q) has exponentially many hemisystems for odd q. For q even, we show that W₃(q) has m-ovoids for all integers m, 1 ≤ m ≤ q. Stabilizers are determined, and some computer results are given."

> "Here we construct several infinite families of ½(q+1)-ovoids of W₃(q) (hence infinite families of hemisystems of Q(4,q)) based on the existence of certain line-spreads of PG(3,q), q odd."

(Abstract-level only: Elsevier full text is paywalled — **unread**, §7. The two quoted sentences are from the publisher/ACM abstract text as returned by search, not from a read body.) At q = 5 this is again m = 3. Their "some computer results" concern small q, and the one piece of their computational work that is cited in the literature concerns **4-ovoids of W(3,7)** with stabilisers of orders 1,2,3,4,6 — that is m = 4, not m = 3.

**What is absent.** No paper I could reach states the number of 2-ovoids of W(3,5), the number of 3-ovoids of W(3,5), their orbits under PSp(4,5) (or PΓSp), or a classification of either. BLP themselves write in §9:

> "In this paper, we have constructed m-ovoids for W(3,q), q odd for all possible even integers m, but for odd m, the situation is unclear."

The spectrum of W(3,5) is completely settled at the *existence* level (m ∈ {0,2,3,4,6} exist; m = 1,5 impossible because W(3,q) has no ovoids for q odd), so **W(3,5) is precisely a case where existence is closed and classification is open** — that framing is supported by BLP §3, §5, §6 and by Question 9.3(a):

> "Question 9.3. (a) For what values of m do m-ovoids of W(3,q) exist?"

---

## 4. Fact B: 3-ovoids of W(3,7)

**Status in print.** BLP §9 states the conjecture and the question:

> "The dual of a hemisystem of lines of Q(4,5) is a 3-ovoid of W(3,5), which we constructed in Section 6. We conjecture that 3-ovoids of W(3,q) do not exist in larger characteristic."
> "Question 9.1. Is there a 3-ovoid of W(3,q) for q an odd prime power greater than 5?"

So the *question* is recorded; a *computational (non-)existence statement for q = 7* is not. Specifically:

* **BLP Table 1 is a table for Q(4,q)**, with rows q = 3,5,7,9,11. Its q = 7 row reads "Known m: 1, 3, 4, 5, 7; Unknown m: 2, 6" — that is m-ovoids of **Q(4,7)**, a different GQ. It must not be cited as a statement about W(3,7).
* **BLP Example 5** constructs a 3-ovoid of **Q(4,7)** ("the union of a particular choice of orbits on points of this subgroup of lengths 6, 24, 24, 48, 48 is a 3-ovoid of Q(4, 7)") and of Q(4,9). For q odd these are point sets of Q(4,7), i.e. 3-*covers of lines* of the dual GQ; they do not give 3-ovoids of W(3,7).
* **BLP Example 4 (Tight sets of W(3,7))** gives orbit data on W(3,7) (A₇ orbits {120, 280}; A₆ orbits {40, 120³}, the 40-orbit being 5-tight), but nothing about 3-ovoids.

**Modern non-existence machinery does not reach W(3,q).** Mannaert's thesis (2025), Theorem 9.1.2, states the bound for W(2r−1,q) only "if r > 2"; at r = 2 (i.e. W(3,q)) there is no bound. This is the structural reason why the q = 7 case is genuinely open rather than an oversight.

**What I did not find (negative result).** No paper, preprint, thesis or dataset reporting a computer search for 3-ovoids of W(3,7), no non-existence proof, and no statement of the near-miss phenomenon in Fact B (a single point p with exactly the 8 lines through p wrong). Note that 8 = q+1 is the correct number of lines through a point of W(3,7), so the reported near-miss shape is internally consistent.

**Genre check.** Exhaustive non-existence computations for two-character sets in PG(3,7) do get published — e.g. Chan–Davis–Jedwab, "On the non-existence of a projective (75,4,12,5) set in PG(3,7)", J. Geom. 97 (2010) 29–44 (I have this only as a bibliographic reference from De Bruyn's note — **unread**). This matters for framing: such a statement is publishable, but only as a **proof**; a tabu search that finds nothing is a search report, not a non-existence theorem.

---

## 5. Finding table

Legend — **Status:** *confirmed* = stated in a source I read (at least abstract); *inferred* = my own deduction, spelled out; *not-found* = searched, nothing found. **Read:** *full* / *abstract* / *unread*.

| # | Claim | Source (authors, title, venue, year) | Link | Peer-reviewed | Read | Status |
|---|---|---|---|---|---|---|
| A1 | Every m-ovoid of W(3,q) is a set of m(q²+1) points of PG(3,q) of type (m(q+1)−q, m(q+1)) w.r.t. planes; at m=2, q=5 this is 52 points of type (7,12) | J. Bamberg, M. Law, T. Penttila, *Tight sets and m-ovoids of generalised quadrangles*, Combinatorica **29** (2009) 1–17, §4 | [author PDF](https://cage.ugent.be/~bamberg/Research_files/Tight%20sets%20and%20m-ovoids%20of%20finite%20generalised%20quadrangles.pdf) · [DOI](https://doi.org/10.1007/s00493-009-2179-x) | yes | full (preprint) | **confirmed** |
| A2 | The converse (52-point set of type (7,12) ⟹ 2-ovoid) is **not** stated in BLP | — | as A1 | — | — | **not-found** (proof obligation) |
| A3 | (7,12,52) is a **standard** admissible triple (n−m = q = 5); it is the second standard family, admissible whenever q+1 \| 2(m−1) | S. Innamorati, F. Zuanni, *On the parameters of two-intersection sets in PG(3,q)*, Atti Accad. Peloritana Pericol. **96**(S2) A7 (2018), Remark 3.3, §3 | [article](https://riviste.unime.it/index.php/AAPP/en/article/view/AAPP.96S2A7) · [DOI](https://doi.org/10.1478/AAPP.96S2A7) | yes (conference-proceedings supplement, CC-BY) | full | **confirmed** |
| A4 | Explicit construction of a 52-point (7,12) set in PG(3,5): union of δ = 2 Singer ovoids (orbits of σ^{q+1}); due to De Finis (1986) | Innamorati–Zuanni 2018 §3 (attributing M. De Finis, *On k-sets of type (m,n) in PG(3,q) with respect to planes*, Ars Combin. **21** (1986) 119–136) | as A3 · De Finis: no DOI found | yes / De Finis unread | full (secondary) | **confirmed** (as reported by IZ); primary source **unread** |
| A5 | Type (q+2,n) in PG(3,q) with n > q+2 forces n = 2q+2 (so (7,12) at q=5 is a characterised pattern) | S. Innamorati, M. Zannetti, F. Zuanni, *Sets of type (q+2,n) in PG(3,q)*, J. Geom. **114** (2023) art. 22 | [DOI](https://doi.org/10.1007/s00022-023-00684-4) | yes | abstract (PDF body paywalled) | **confirmed** (abstract) |
| A6 | Companion characterisations: (q,n) ⟹ n=2q; (q+1,n) ⟹ n=2q+1 | N. Durante, V. Napolitano, D. Olanda, *Sets of type (q,n) in PG(3,q)*, Ric. Mat. **65** (2016) 65–70; *Sets of type (q+1,n) in PG(3,q)*, J. Geom. **107** (2016) 9–18 | [DOI](https://doi.org/10.1007/s11587-015-0252-x) · [DOI](https://doi.org/10.1007/s00022-015-0271-5) | yes | not read (cited via A3, A5) | **confirmed** (secondary) |
| A7 | A 52-point (7,12) set is equivalent to a projective two-weight [52,4,40]₅ code with weights 40,45, and to SRG(625,208,63,72) | A. E. Brouwer, *Two-weight codes* (Chapter 1), §1.3.2–1.3.4 | [PDF](https://aeb.win.tue.nl/preprints/2wt.pdf) | book chapter / preprint | full | **confirmed** (dictionary); the [52,4] instantiation is **inferred** (my arithmetic) |
| A8 | 2-ovoids of W(3,5) exist, and there is a partition of W(3,5) into three 2-ovoids (52 points each) | BLP 2009, Thm 5.1 + Cor 5.2 | as A1 | yes | full | **confirmed** |
| A9 | One regulus partition Π of Q(4,q) yields 2^{(q²+1)/2} hemisystems = (q+1)/2-ovoids of W(3,q); at q=5, **2¹³ = 8192 3-ovoids from one Π** (not a total count) | BLP 2009, Thm 6.1 | as A1 | yes | full | **confirmed** |
| A10 | W(3,q) for odd q has **exponentially many** ½(q+1)-ovoids, via several infinite families from line spreads; stabilisers determined; "some computer results" | A. Cossidente, C. Culbert, G. L. Ebert, G. Marino, *On m-ovoids of W₃(q)*, Finite Fields Appl. (2008) | [DOI](https://doi.org/10.1016/j.ffa.2006.04.001) · [ScienceDirect](https://www.sciencedirect.com/science/article/pii/S1071579706000232) | yes | abstract only | **confirmed** (abstract) |
| A11 | **Total** number of 3-ovoids of W(3,5), or count/orbit classification of 2-ovoids of W(3,5): not published in anything I could reach | — (negative search, §6) | — | — | — | **not-found** |
| A12 | The m-spectrum of W(3,5) is complete: m ∈ {0,2,3,4,6}; m=1,5 impossible (no ovoids of W(3,q) for q odd) | BLP 2009 §3 + Thm 5.1 + §6, with complementation (Lemma 3.1) | as A1 | yes | full | **inferred** (my deduction; the three ingredients are confirmed) |
| B1 | 3-ovoids of W(3,q) are conjectured **not** to exist for q > 5, and their existence for q > 5 is Question 9.1 | BLP 2009, §9 | as A1 | yes | full | **confirmed** |
| B2 | BLP's Table 1 is a table of m-ovoids of **Q(4,q)**; its q=7 row is "known 1,3,4,5,7 / unknown 2,6" and says nothing about W(3,7) | BLP 2009, §8 Table 1 | as A1 | yes | full | **confirmed** |
| B3 | 3-ovoids of **Q(4,7)** and Q(4,9) exist (orbit unions 6+24+24+48+48 = 150 and 41+41+41+41+82 = 246) — different GQ from W(3,7) | BLP 2009, Example 5 | as A1 | yes | full | **confirmed** |
| B4 | Orbit data on W(3,7): A₇ orbits {120, 280}; A₆ orbits {40, 120³}, the 40-orbit 5-tight (not a 5-ovoid: a 5-ovoid has 250 points) | BLP 2009, Example 4 | as A1 | yes | full | **confirmed** |
| B5 | General m-ovoid lower bounds **exclude rank 2**: for W(2r−1,q) the bound is stated only for r > 2 | J. Mannaert, PhD thesis, VUB (2025), Thm 9.1.2(2) | [PDF](https://cris.vub.be/ws/portalfiles/portal/133307973/Jonathan_Mannaert_PhD_thesis.pdf) | thesis (examined) | full abstract + Thm 9.1.2 list (body truncated) | **confirmed** |
| B6 | **No** computational or theoretical (non-)existence statement for 3-ovoids of W(3,7) is recorded anywhere I could reach | — (negative search, §6) | — | — | — | **not-found** |
| B7 | Exhaustive non-existence for two-character sets in PG(3,7) is a published genre: no projective (75,4,12,5) set in PG(3,7) | A. C. S. Chan, J. A. Davis, J. Jedwab, *On the non-existence of a projective (75,4,12,5) set in PG(3,7)*, J. Geom. **97** (2010) 29–44 | cited in [De Bruyn's note](https://cage.ugent.be/geometry/Files/412/nonexistence.pdf), ref. [8] | yes | reference only | **unread** (bibliographic only) |
| A13 | Two-character sets inside a nonsingular parabolic quadric Q(2n,q) in PG(2n,q) are only subspaces — so the "obvious" quadric-subset route to 2-character sets is closed | B. De Bruyn, *Two-character sets as subsets of parabolic quadrics* (note, Ghent) | [PDF](https://cage.ugent.be/geometry/Files/412/nonexistence.pdf) | note (peer-review status not verified) | full | **confirmed** (context only) |

---

## 6. Searches performed (basis for the negative results)

1. `"two-intersection sets" "PG(3,q)" classification`, `"two-character sets" PG(3,q) type (q+2,2q+2)`, `two-character sets 52 points PG(3,5)` → parameter theory only (A3–A7); no enumeration.
2. Author-targeted: De Beule, Durante, Heden, Storme, Sziklai, Zuanni, Innamorati, Napolitano, Olanda → the PG(3,q) two-intersection literature exists (parameter constraints, characterisations of the (q,n), (q+1,n), (q+2,n) cases) but contains **no** classification for q ≤ 5 and **no** counts for our parameters.
3. `"m-ovoids of W(3,5)"`, `"2-ovoids" "W(3,5)" enumer`, `"3-ovoids of W(3,5)" number` → nothing; hits are about W₃(q) in general (CCEM 2008) or about W(5,2) (Ceria–Pavese).
4. `"3-ovoid" "W(3,7)"`, `"Is there a 3-ovoid" W(3,q)`, `tabu search ovoid generalised quadrangle` → no result on 3-ovoids of W(3,7); tabu-search hits are general heuristics or unrelated structures.
5. `hemisystems Q(4,5)` enumeration / `number of hemisystems` → construction families only (e.g. a family of hemisystems on parabolic quadrics), no census for Q(4,5).
6. `Bouyukliev Fack Willems Winne` two-weight codes over GF(5) → found the OC'2005 proceedings version (binary/ternary tables only, GF(4)/GF(5) deferred to the DCC 2006 paper) and the DCC 2006 landing page (paywalled). **This is the one place where a count of [52,4]₅ two-weight codes — hence of 52-point (7,12) sets up to PΓL(4,5) equivalence — could plausibly be recorded.**
7. `Mannaert thesis` (2025) → rank-2 exclusion confirmed (B5); Appendix B.3 "Problems on m-ovoids" (p. 142) is beyond the truncated conversion → **unread**.
8. Local re-read of the BLP text cached in this repo (`scratch/blt2009.txt`) to quote §4, Thm 6.1, §8 Table 1, Example 4, Example 5, §9 verbatim.

---

## 7. Papers I could **not** read (no claim rests on them)

| Paper | Why | What could change a verdict |
|---|---|---|
| **Bouyukliev, Fack, Willems, Winne**, *Projective two-weight codes with small parameters and their corresponding graphs*, Des. Codes Cryptogr. **41** (2006) 59–78, [DOI](https://doi.org/10.1007/s10623-006-0019-1) | Springer paywall; only abstract read ("enumerated up to equivalence"); the GF(5) tables are in this version, not in the OC'2005 preprint | **Highest risk for Fact A.** If their table contains [52,4] with weights 40,45 over F₅, then the number of inequivalent such codes (= PΓL(4,5)-orbits of 52-point (7,12) sets) is published, and Fact A's "≥5 classes / 5 orbits" would be a refinement of a known count rather than new. Must be checked before claiming priority. |
| Cossidente–Culbert–Ebert–Marino (2008) full text | Elsevier paywall; only the abstract is visible | their "computer results" and stabiliser list could contain counts for q = 5 (2-ovoids) or a search statement for q = 7 |
| Innamorati–Zannetti–Zuanni (2023) body | paywall; abstract only | whether they also *construct* or *count* the (q+2,2q+2) sets |
| De Finis (1986), Ars Combin. **21** 119–136 | not online | the original statement of the Singer-ovoid construction and any small-q enumeration |
| Chan–Davis–Jedwab (2010) | not fetched (bibliographic only) | method/precedent for exhaustive two-character-set searches in PG(3,7) |
| Mannaert thesis, Appendix B.3 (p. 142) | PDF conversion truncated | a 2025 list of open m-ovoid problems — ideal "still open in 2025" citation |
| Feng–Li–Tao, arXiv:2208.13023, main theorems | not re-fetched this round (flagged in the sibling note in this repo) | could in principle contain a transitive 3-ovoid of W(3,q) |
| Ceria–Pavese, W(5,2) | abstract only | unrelated parameters |

---

## 8. Novelty verdicts

### 8.1 Fact A

**Split verdict — this is the important nuance.**

*Not new (do not claim):*
* "2-ovoids of W(3,5) are two-intersection sets of size 52 with plane numbers {7,12}" — this is BLP (2009) §4 at m=2, q=5 (A1). The word "equivalently" should be replaced by a citation plus a proof of the converse.
* "Such sets exist" — classical: De Finis 1986 via two Singer ovoids (A3, A4); also BLP Thm 5.1/Cor 5.2 (A8).
* "The parameters (7,12,52) are admissible" — A3, and the pattern is characterised (A5, A6).
* "The m-ovoid problem for W(3,5) is settled for existence but open for classification" — this framing is essentially BLP's own (A12, §3), so it is a correct *positioning*, not a result.

*New (as far as this search reaches):*
* the **count 4,950,000**;
* the **≥5 non-isomorphic classes** (induced-collinearity-graph invariants);
* the **5 PSp(4,5)-orbits**;
* any statement at all about the *number* of 2-ovoids of W(3,5) or of 3-ovoids of W(3,5) (A11).

*Conditions before submitting:* (i) fix the "20-point" error (§0) and state |O| = m(q²+1) = 52; (ii) prove the type ⟹ m-ovoid direction or drop "equivalently"; (iii) check the Fack–Bouykliev–Willems–Winne GF(5) table (§7) for [52,4,40]₅; (iv) phrase as "we are not aware of a published enumeration" rather than "no enumeration exists". Cross-check available for free: the enumeration must be invariant under all three descriptions (2-ovoid of W(3,5) / 52-line 2-cover of Q(4,5) / [52,4,40]₅ two-weight code), and 4 950 000 with 5 orbits is arithmetically consistent with |PSp(4,5)| = 4 680 000 (no orbit can exceed the group order).

### 8.2 Fact B

**New.** No construction, no non-existence proof and **no reported computer search** for 3-ovoids of W(3,7) exists in anything I could reach (B6), while the question and the conjecture that the answer is "no" are explicitly on record in BLP §9 (B1), and the general non-existence machinery provably stops at rank ≥ 3 (B5). The near-miss structure reported in Fact B (a unique point p whose 8 lines are exactly the wrong ones) has no prior art I could find.

*Caveats that a referee will raise:*
1. **A tabu search is not a proof.** 272 seeds / 851M steps with no solution is a search report. It does not settle Question 9.1 at q = 7. It must be described as "no 3-ovoid found", not "no 3-ovoid exists" — unless the search is exhaustive over a certified complete space (it is not, by construction of tabu search).
2. If the "single bad point p, exactly the 8 lines through p wrong" pattern is offered as a *structural* result, it needs a proof or exhaustive verification, not a sample of near-misses.
3. Do **not** cite BLP Table 1's q = 7 row (B2) or BLP Example 5's 3-ovoid of Q(4,7) (B3) as evidence either way about W(3,7). This is the single most likely referee objection to any claim in this area.
4. If instead an exhaustive search is run and completed, the resulting non-existence statement for q = 7 would be publishable in the genre of B7 (and would be the first proven case of BLP's conjecture).

---

## 9. Honest limitations

1. Every quote attributed to BLP is from the **preprint** on Bamberg's site (12 pp.) as converted to text; the Combinatorica typesetting (17 pp.) was not readable. Wording may differ; content should not.
2. My "no count exists" verdicts are **search** verdicts, not proofs of absence. Coverage: Crossref/publisher landing pages, arXiv-adjacent HTML, author PDFs, Semantic-Scholar-style web search, and full-text reads where a PDF was open. Journal-only results with poor indexing can be missed.
3. Two-item residual risk is concrete and named in §7: the GF(5) tables of Fack et al. (2006) for Fact A, and Mannaert's Appendix B.3 for the "still open in 2025" status of both facts.
4. I did not verify volume/page numbers I could not see (Cossidente–Culbert–Ebert–Marino; De Finis; Chan–Davis–Jedwab); where I omit pages that is deliberate.
5. My arithmetic (§0, A7) is mine, not a citation; it is flagged as *inferred* in the table.
