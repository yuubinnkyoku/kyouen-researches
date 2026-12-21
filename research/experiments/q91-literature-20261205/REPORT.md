# Q9.1 literature and verification report

Date: 2026-12-05. Lane: literature / verification only (no repo edits, no git state changes).
Scope: W(3,q) and its dual Q(4,q) for odd q, and m-ovoids / m-covers / hemisystems.
Method: primary sources read as full text where an open copy exists (author PDFs, arXiv);
Crossref + arXiv API + Semantic Scholar citation graph for citation and venue data; web search
for leads. Everything below is marked **[V]** = I read the statement in the source text,
**[S]** = secondary (quoted inside another paper, or abstract only), **[D]** = my own deduction
(not stated in any source I read).

---

## 0. One citation correction that matters for the whole task

**"Q9.1" is not in a paper by Ball, Lavrauw and Penttila.** The paper that has a Section 9
"Open problems and conjectures" containing **Question 9.1** is:

> **J. Bamberg, M. Law, T. Penttila**, *Tight sets and m-ovoids of generalised quadrangles*,
> **Combinatorica 29(1) (2009) 1–17**, DOI 10.1007/s00493-009-2179-x.

**[V]** I downloaded the author's open-access PDF
(`http://cage.ugent.be/~bamberg/Research_files/Tight%20sets%20and%20m-ovoids%20of%20finite%20generalised%20quadrangles.pdf`),
converted it with `pdftotext`, and read Section 9 verbatim. Page range 1–17 and the DOI are
confirmed against Crossref. Confidence: **high**.

**[V]** There is no joint Ball–Lavrauw–Penttila paper: Crossref author searches return only
Ball–Lavrauw, Ball–Blokhuis–Lavrauw and Ball–Ebert–Lavrauw. No paper of Ball's poses this
question. Confidence: **high** that the attribution in the task prompt is a slip (probably a
blend of "Bamberg–Law–Penttila" and "Ball"). The rest of this report therefore writes **BLT** =
Bamberg–Law–Penttila. (The repo already calls it BLT in `knowledge/items/K1519`, `K1655`,
`experiments/w37-k53-20261202/independent_lit_m3/NOTES.md`.)

Also corrected here: the companion paper is **J. Bamberg, S. Kelly, M. Law, T. Penttila**,
*Tight sets and m-ovoids of finite polar spaces*, **JCTA 114(7) (2007) 1293–1314** — a different
paper, not a reprint.

Verbatim, BLT §9 (p. 10–11 of the OA PDF):

> "In this paper, we have constructed m-ovoids for W(3,q), q odd for all possible even integers m,
> but for odd m, the situation is unclear. The dual of a hemisystem of lines of Q(4,5) is a
> 3-ovoid of W(3,5), which we constructed in Section 6. **We conjecture that 3-ovoids of W(3,q)
> do not exist in larger characteristic.**
>
> **Question 9.1.** Is there a 3-ovoid of W(3,q) for q an odd prime power greater than 5?"

> "**Question 9.3.** (a) For what values of m do m-ovoids of W(3,q) exist? (b) For what values of m
> do m-ovoids of Q(4,q) exist?"

So the *conjecture* (non-existence for q > 5) is in print, and Q9.1 is the question attached to it.

---

## (a) One-line answers

1. **Q9.1 is open.** **[V]** as of 2026-12-05 I find no construction of a 3-ovoid of W(3,q) for any
   q > 5 and no non-existence proof for any q > 5. The only in-print statements are BLT's
   conjecture and Q9.1; every modern non-existence machine (De Beule–Mannaert–Smaldore, EJC 2024;
   Bamberg–Bishnoi–Ihringer–Ravi, arXiv:2406.03043) provably does not reach rank 2 / W(3,q).
   Confidence: **high** for "no such paper was found"; the absence claim is search-based, not a
   theorem (see §(d)).

2. **BLT contains no table of m-ovoids of W(3,q).** **[V]** The only table in the paper is
   **Table 1, "m-ovoids of Q(4,q)"**. For W(3,q) the results are in the running text: all even m
   exist (Thm 5.1 / Cor 5.2), m = (q+1)/2 exists (Thm 6.1), there is no 1-ovoid (q odd), and m = 3
   exists at q = 5. **For q = 7 and q = 9 the paper says nothing explicit about m = 3**; the only
   q = 7 / q = 9 rows in print are in the **Q(4,q)** table. Confidence: **high**.

3. **Q(4,7):** known m = {1,3,4,5,7}, unknown m = {2,6}. **Q(4,9):** known m =
   {1,3,4,5,6,7,9}, unknown m = {2,8} (BLT Table 1) **[V]**. **Yes — a 5-ovoid of Q(4,9) is known**:
   5 = (q+1)/2 is exactly the hemisystem value, m = 5 is listed as known at q = 9 by BLT (from the
   all-odd-q (q+1)/2-ovoid of Q(4,q)), and it is re-constructed explicitly by Feng–Momihara–Xiang,
   JCTA 140 (2016) 97–111, Thm 5 **[V]**. Confidence: **high**.

4. **There is no congruence "if and only if" theorem for hemisystems of Q(4,q).** Hemisystems (=
   (q+1)/2-ovoids) of Q(4,q) exist for **every odd prime power q** **[S]**: Cossidente–Penttila
   (JLMS 2005) produce a (q+1)/2-ovoid of Q⁻(5,q) for all odd q, and intersecting with a hyperplane
   gives one of Q(4,q) (BLT §3, verbatim); independently Lansdown–Niemeyer, JCTA 175 (2020) 105280,
   Thm 1.1 constructs hemisystems of Q(2d,q) for all d ≥ 2 and all odd q. Congruence conditions
   (q ≡ 1 vs 3 mod 4) appear only inside *specific* constructions and in existence problems for
   hemisystems *with a prescribed automorphism group* — never as a restriction on existence.
   At q = 9 the hemisystem is an m = 5 ovoid (exists); at q = 7 it is an m = 4 ovoid (exists).
   Confidence: **high** for q = 9 and q = 7; **medium-high** for "no congruence theorem exists"
   (it is an absence claim, but the mechanism "all odd q" is verified twice over).

5. **Ball–Govaerts–Storme**, *On ovoids of parabolic quadrics*, **Des. Codes Cryptogr. 38(1) (2006)
   131–145**, DOI 10.1007/s10623-005-5666-0 **[V]** (author's preprint, dated 12 Jan 2005):
   **Thm 1** (1 mod p), **Thm 3** (every hyperplane 1 mod q ⟹ elliptic quadric), **Cor 1**:
   "If q is prime, then every ovoid of Q(4,q) is an elliptic quadric", **Thm 8** (the stated dual):
   "Every spread of W₃(q), q prime, is a regular spread of PG(3,q)". Consequence **[D]**: any two
   ovoids of Q(4,p) are hyperplane sections, hence meet; dually **W(3,p) admits no two disjoint
   spreads** (max. size of a pairwise-disjoint family of spreads = 1), and no 2-cover of W(3,p)
   that splits as two spreads. Confidence: **high** for the quoted theorems; the disjoint-spread
   consequence is elementary but is *my* deduction, not a quoted theorem.

6. **Yes, a 3-ovoid of Q(4,7) is published, twice.** **[V]** BLT 2009, §8 Example 5 (orbit
   construction, group of order 96; "orbits … of lengths 6, 24, 24, 48, 48 is a 3-ovoid of
   Q(4,7)"); and, in closed form, Feng–Momihara–Xiang, JCTA 140 (2016) 97–111, §2 + **Thm 3**
   (an explicit (q−1)/2-ovoid of Q(4,q) for q ≡ 3 mod 4, which is m = 3 at q = 7). The FMX recipe
   is short enough to implement directly — see §Q6. Dually this is a **3-cover of W(3,7)**
   (150 lines, every point on exactly 3), **not** a 3-ovoid of W(3,7). Confidence: **high**.

---

## (b) Per-question detail

### Q1. Status of Q9.1

**Statement.** BLT 2009, Combinatorica 29(1) 1–17, §9, Question 9.1 **[V]**, quoted verbatim in §0
above. The associated conjecture is also BLT's, not the task prompt's: "we conjecture that
3-ovoids of W(3,q) do not exist in larger characteristic".

**What BLT themselves settle.**
* q = 5: a 3-ovoid of W(3,5) **exists**; it is the dual of a hemisystem of lines of Q(4,5), built in
  BLT §6 **[V]**. (So 3 = (q+1)/2 there, and the "odd m" case q = 5 is not a counterexample to
  anything structural — see Q2.)
* q = 3: degenerate. m = q, so a 3-ovoid would be the complement of a 1-ovoid (BLT Lemma 3.1(a)+(c)
  **[V]**), and W(3,q) has no ovoid for q odd (BLT §3, citing Payne–Thas and Thas 1972 **[V]**).
  Therefore q = 3 carries **no** evidence about q = 7. The repo already records this (K1519).
* q odd in general: all **even** m exist (Thm 5.1 + Cor 5.2 **[V]**), and m = (q+1)/2 exists
  (Thm 6.1 **[V]**). At q = 7 the only odd m left after complementation (m ↔ q+1−m) is m = 3.

**Post-2009 literature: nobody has settled it. Evidence (four independent sweeps, 2026-12-05).**

| sweep | what was checked | result |
|---|---|---|
| arXiv API | `all:"m-ovoid"` → 18 records, all titles/abstracts read | none is about odd m for W(3,q); see list below |
| arXiv API | `all:"3-ovoid"` → **1** record | Ceria–Pavese, *The m-ovoids of W(5,2)* (2207.01128) — W(5,2), not W(3,q) |
| arXiv API | `abs:ovoid AND abs:quadrangle`, newest first | nothing on 3-ovoids of W(3,q); newest hit 2606.13836 is about generalised ovoids in translation GQs |
| OpenAlex | `title_and_abstract.search:"3-ovoid"` | only *The m-ovoids of W(5,2) and their generalizations* (FFA 2022) and a PSU₃(q)-invariant Q⁺(7,q) paper |
| Semantic Scholar | 58 works citing BLT (DOI 10.1007/s00493-009-2179-x), titles read | no title on 3-ovoids of W(3,q) |
| targeted | full text of De Beule–Mannaert–Smaldore (EJC 2024), Bamberg–Bishnoi–Ihringer–Ravi (2024), Smaldore's thesis (arXiv:2409.11131, 164 pp.) | string "3-ovoid" occurs **0** times in all three |

**[V]** The nearest modern non-existence results, and why they miss W(3,q):

* **De Beule–Mannaert–Smaldore**, *Some non-existence results on m-ovoids in classical polar
  spaces*, **European J. Combin. 2024**, DOI 10.1016/j.ejc.2024.103943, arXiv:2305.06285.
  Thm 1.1 assumes **r ≥ 3** (Q⁻(2r+1,q), W(2r−1,q), H(2r,q)); Remark 1.3 spells the exclusion out:
  "The lower bound on m in Table 1 is always greater than 1, except in the case W(2r−1,q), r = 2 …
  it is well known that W(3,q) has ovoids if and only if q is even." So the machinery stops at
  rank ≥ 3 by design.
* **Bamberg–Bishnoi–Ihringer–Ravi**, arXiv:2406.03043, Cor 1.2: an m-ovoid does not exist if
  m·log_p(2r+2+p) < (r−1)/(p−1). At W(3,7): r = 2, p = 7 gives m < (1/6)/log₇(13) ≈ 0.127 —
  vacuous for m = 3.
* **Smaldore**, PhD thesis arXiv:2409.11131 (2024): the string "3-ovoid" does not occur; W(3,q)
  is not treated as an open case there.
* **Bamberg–Lansdown–Lee** (DCC 2018) and **De Bruyn–Vanhove** (EJC 2013) concern regular near
  polygons of higher rank, **Ihringer–Rodgers** (FFA 2023) rank-3 polar spaces — none is about
  rank-2 odd m.

**Outline of an argument, if one existed.** There is none to outline: no proof and no disproof.
What exists is the δ/defect reduction recorded in the repo (K1650, K1651, K1655) — the problem is
equivalent to the existence of a 0/1 solution of A x = 3·1 (400 equations in 400 unknowns), i.e. to
(S, Sᶜ) being an equitable 2-partition with quotient matrix
[[8(m−1), 8(q+1−m)], [8m, 8(q−m)]] = [[16,40],[24,32]] at q = 7, m = 3 **[D, in-repo]**.

**Verdict Q1.** *Open.* Confidence **high** on "open"; confidence **medium-high** on "nobody has
published anything since 2009", because it is an absence claim (see §(d)).

### Q2. "BLT's table of m-ovoids of W(3,q)"

**There is no such table.** **[V]** In the whole OA PDF of BLT there is exactly one table, and it is
labelled **"Table 1. m-ovoids of Q(4,q)"**. The abstract itself says the W(3,q) results are
"m-ovoids of W(3,q), q odd, for all even m" and "(q+1)/2-ovoids of W(3,q) for q odd" — i.e.
prose, not a table.

**Reproduction 1 — the table that does exist, verbatim (BLT 2009, §8, Table 1) [V].**

| q | Known m | Unknown m |
|---|---|---|
| 3 | 1, 2, 3 | – |
| 5 | 1, 2, 3, 4, 5 | – |
| 7 | 1, 3, 4, 5, 7 | 2, 6 |
| 9 | 1, 3, 4, 5, 6, 7, 9 | 2, 8 |
| 11 | 1, 5, 6, 7, 11 | 2, 3, 4, 8, 9, 10 |

The table is captioned for **Q(4,q)**. m = 1 and m = q are the ovoids/complements (always exist);
m = (q+1)/2 is the all-odd-q hemisystem value (4 at q = 7, 5 at q = 9); the sporadic entries come
from BLT Example 5. This table is reproduced identically (as "taken from [3]") in Feng–Tao,
FFA 63 (2020) 101644, Table 1 **[V]** — a useful independent confirmation that no later row was
added for q = 7, 9.

**Reproduction 2 — W(3,q) status, *reconstructed by me* from BLT's statements (NOT a table in any
source).** Labelled as reconstruction: this is my synthesis of BLT Thm 5.1/Cor 5.2 (§5), Thm 6.1
(§6), §3 (no 1-ovoids), §9 (m = 3 at q = 5) **[V]**, plus Lemma 3.1 for complementation **[V]**.
Rows: E = exists, N = does not exist, ? = not determined by BLT.

| q | m=1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3 (m ≤ q+1 = 4) | N | E | N | E (all of Ω) | | | | | | | | |
| 5 (m ≤ 6) | N | E | **E** | E | N | E (all of Ω) | | | | | | |
| 7 (m ≤ 8) | N | E | **?** | E | ? (= 3 by complement) | E | N | E (all of Ω) | | | | |
| 9 (m ≤ 10) | N | E | **?** | E | E | E | ? (= 3 by complement) | E | N | E (all of Ω) | | |
| 11 (m ≤ 12) | N | E | ? | E | ? | E | ? | E | ? | E | N | E (all of Ω) |

Notes and provenance for the cells that matter:
* "E" for even m, all odd q: BLT Thm 5.1 + Cor 5.2 **[V]** ("For q odd, there is a partition of
  W(3,q) into 2-ovoids and hence for all even m, there exist m-ovoids of W(3,q)"). The parenthetical
  "(for some q)" in the corollary is loose phrasing; the proof partitions W(3,q) into (q+1)/2
  two-ovoids, so unions of k parts give 2k-ovoids for 2 ≤ 2k ≤ q+1 for **every** odd q.
* "E" for m = (q+1)/2: BLT Thm 6.1 **[V]** (a construction of (q+1)/2-ovoids of W(3,q) for q odd,
  dual to hemisystems of lines of Q(4,q); 2^{(q²+1)/2} of them from a suitable regulus partition).
* "N" for m = 1: BLT §3 **[V]** ("It is well-known that there are no 1-ovoids of W(3,q) for q odd").
* "N" for m = q: complement of a 1-ovoid (Lemma 3.1(a),(c) **[V]**). Hence also N for m = q+1−1.
* "E (all of Ω)": Lemma 3.1(c) **[V]**, the point set is an (s+1)-ovoid; the empty set is a 0-ovoid.
* m = 3 at q = 5: BLT §9, verbatim **[V]**.
* At q = 11 the row follows the same rules: m = 6 = (q+1)/2 is the hemisystem value (exists),
  m = 2, 4, 8, 10 exist by the even-m family, m = 1, 11 do not exist, and m = 3, 5, 7, 9 are not
  determined by BLT.
* **m = 3 at q = 7 and q = 9: BLT states nothing.** They are covered only by the §9 conjecture
  ("3-ovoids of W(3,q) do not exist in larger characteristic") and by Q9.1.

**Answer to "what does it say for q = 7 and q = 9".** Nothing explicit, because there is no
W(3,q) table. The *implicit* content of BLT at q = 7 is: even m = 2,4,6 exist, m = 4 is also the
hemisystem value, m = 1,7 do not exist, **m = 3 and m = 5 are exactly the gap** (and they are
equivalent to each other by complementation), with non-existence conjectured. At q = 9 the same
with m = 2,4,6,8,10 existing, m = 5 (= (q+1)/2) existing, m = 1,9 not existing, and **m = 3 ↔ m = 7
the gap**. Confidence: **high** (direct reading), and the reconstruction is flagged as mine.

**Where the "q = 7 has a 3-ovoid" memory comes from — the trap.** **[V]** BLT §8 Example 5 contains
the sentence "The union of a particular choice of orbits on points of this subgroup of lengths
6, 24, 24, 48, 48 is a **3-ovoid of Q(4,7)**", and Table 1 lists m = 3 as known for q = 7. That is
the **dual** quadrangle. Q(4,q) is the point–line dual of W(3,q), so this is a **3-cover of lines of
W(3,7)**, not a 3-ovoid of points. The repo already flags this as a scope hazard (K1519 §"スコープの
警告", `independent_lit_m3/NOTES.md` §2).

### Q3. Q(4,q): which m are known at q = 7 and q = 9? Is a 5-ovoid of Q(4,9) known?

**Yes, a 5-ovoid of Q(4,9) is known.** **[V]** Confidence: **high**. Three independent reasons:
1. BLT Table 1 row q = 9 lists m = 5 among the **known** values.
2. BLT §8, after Example 5, states verbatim **[V]**: "Note that for Q(4,q), we have the existence
   for all q of 1-ovoids and their complement q-ovoids, and as mentioned in Section 3, we have the
   existence for all odd q of (q+1)/2-ovoids." At q = 9 that is m = 5.
3. An explicit, implementable construction at q ≡ 1 mod 4 is Feng–Momihara–Xiang, JCTA 140 (2016)
   97–111, **Thm 5** ("The above set M is a (q+1)/2-ovoid of Q(4,q)") **[V]**, which covers q = 9.

**The BLT rows, and what changed after 2009 [V]:**

| q | known m (BLT 2009) | unknown m (BLT 2009) | new m-values at this q, 2009→2026 |
|---|---|---|---|
| 7 | 1, 3, 4, 5, 7 | 2, 6 | none (FMX 2016 gives m = (q−1)/2 = 3 as an infinite family — already in the known set) |
| 9 | 1, 3, 4, 5, 6, 7, 9 | 2, 8 | none (Feng–Tao FFA 2020 gives m = (q−1)/2 = 4; FMX gives m = (q+1)/2 = 5 — both already known) |

The post-2009 work is **families, not new (q,m) cells at q = 7, 9**:
* **T. Feng, K. Momihara, Q. Xiang**, *A family of m-ovoids of parabolic quadrics*,
  **JCTA 140 (2016) 97–111**, DOI 10.1016/j.jcta.2016.01.002. Abstract **[V]**: "(q−1)/2-ovoids of
  Q(4,q) for q ≡ 3 (mod 4) … the first infinite family … Along the way, we also give a construction
  of (q+1)/2-ovoids in Q(4,q) for q ≡ 1 (mod 4)." At q = 7: m = 3.
* **T. Feng, R. Tao**, *An infinite family of m-ovoids of Q(4,q)*, **FFA 63 (2020) 101644**,
  DOI 10.1016/j.ffa.2020.101644. Abstract **[V]**: "(q−1)/2-ovoids of Q(4,q) for q ≡ 1 (mod 4) and
  q > 5. Together with [9] and [3], this establishes the existence of (q−1)/2-ovoids in Q(4,q) for
  each odd prime power q."
* The only genuinely new *m* values in the neighbourhood are at q = 11 (m = 5, BLT Example 5).

**m = 2 is still open for Q(4,7) and Q(4,9)** (BLT Table 1 "unknown"), and by complementation so is
m = 6 at q = 7 and m = 8 at q = 9. I found no later paper settling m = 2. Confidence: **medium-high**
(absence claim). The only even-q statement in this area is Drudge's 2-cover of W(3,q), q even, which
dualises to a 2-ovoid of Q(4,q) for q even (BLT §3 **[V]**) — irrelevant for q odd.

**Careful about the direction of duality** (the single most error-prone point in this whole area):

| object | dual | exists for q = 7? | exists for q = 9? |
|---|---|---|---|
| m-ovoid of **W(3,q)** (point set, each line m points) | m-cover of Q(4,q) | m = 2,4,6,8 only; **m = 3 open** | m = 2,4,5,6,8,10; **m = 3 open** |
| m-ovoid of **Q(4,q)** (point set) | m-cover of W(3,q) | m = 1,3,4,5,7 | m = 1,3,4,5,6,7,9 |
| **3-cover of W(3,q)** (= dual of 3-ovoid of Q(4,q)) | 3-ovoid of Q(4,q) | **YES** (150 lines) | **YES** (246 lines) |
| 3-cover of Q(4,q) (= dual of 3-ovoid of W(3,q)) | 3-ovoid of W(3,q) | **OPEN** | **OPEN** |

Sizes: W(3,7)/Q(4,7) have 400 points and 400 lines, 8 points per line, 8 lines per point; a
3-ovoid (either side) has 3·(q²+1) = 150 points; a 3-cover has 150 lines. Q(4,9) has 820 points,
820 lines, 10 points per line; a 3-ovoid has 246 points, a 5-ovoid 410 points.

### Q4. Hemisystems of Q(4,q)

**Definitions and the two meanings.** In a GQ of order (s,t), an m-cover is a set of lines with
every point on exactly m of them. A **hemisystem** is an (s+1)/2-cover (Segre's terminology, for
H(3,q²)); by duality the word is also used for an (s+1)/2-**ovoid** of the dual GQ. BLT §6 says
this explicitly **[V]**: "we will use the term hemisystem for both a (q+1)/2-cover and for a
(q+1)/2-ovoid, stating 'of lines' or 'of points' when the context is not clear". For Q(4,q) the
hemisystem value is m = (q+1)/2 for **both**, and t = q must be odd (Lansdown–Niemeyer §1 **[V]**:
"thus requiring that t is odd").

**Is there a congruence "iff" theorem?** **No.** I found no theorem of the form "Q(4,q) has a
hemisystem iff q ≡ a (mod b)" for existence. What is true instead:

* **Existence for every odd q (points version).** **[S]** Cossidente–Penttila, *Hemisystems on the
  Hermitian surface*, **J. London Math. Soc. (2) 72(3) (2005) 731–741**, DOI 10.1112/s0024610705006964
  construct an (q+1)/2-ovoid of Q⁻(5,q) for all odd q; BLT §3 **[V]** states: "By intersection, the
  latter gives a (q+1)/2-ovoid of Q(4,q), q odd." (I did **not** read Cossidente–Penttila itself —
  paywalled — only BLT's summary. Flagged in §(d).)
* **Existence for every odd q (independent, all ranks).** **[V]** **J. Lansdown, A. C. Niemeyer**,
  *A family of hemisystems on the parabolic quadrics*, **JCTA 175 (2020) 105280**,
  DOI 10.1016/j.jcta.2020.105280, **Thm 1.1**: "There exist 2ⁿ hemisystems of Q(2d,q) admitting
  Ω₃(q) ≅ PSL₂(q) for all odd prime powers q and all d ≥ 2, where n is the number of orbits of Ω₃(q)
  on the maximals." d = 2 is Q(4,q).
* **Existence for every odd q (lines version).** **[V]** BLT Thm 6.1: from a partition of the lines
  of Q(4,q) into reguli closed under opposite reguli, 2^{(q²+1)/2} hemisystems of lines of Q(4,q)
  arise (equivalently the same number of hemisystems of points of W(3,q)). BLT Examples 1–3 show such
  partitions exist at least when q ≡ 3 mod 4 (Thas flocks), when q ≡ 1 mod 4 (Thas/linear flocks),
  and for every odd q via a line exterior to Q — i.e. **all odd q**.
* **Where congruence conditions really live.** **[V]** (i) Inside constructions: BLT Example 2 needs
  q ≡ 3 mod 4, Example 3 needs q ≡ 1 mod 4 or a linear flock; FMX 2016 splits its two theorems the
  same way (Thm 3: q ≡ 3 mod 4, (q−1)/2; Thm 5: q ≡ 1 mod 4, (q+1)/2). (ii) In problems about
  hemisystems *with a prescribed group*, e.g. arXiv:1512.00962, Problem 6.1: "Does there exist a
  hemisystem invariant under a cyclic group of order q²−q+1 for each odd prime power q satisfying
  q ≡ 1 (mod 4) and q ≡ 0,2 (mod 3)?" That is the shape a congruence statement takes in this
  literature, and it is not an existence criterion for Q(4,q).

**What it gives at q = 9 and q = 7.**
* q = 9: hemisystem = 5-ovoid of Q(4,9) — **exists** (BLT Table 1; CP 2005 + BLT §3; FMX 2016 Thm 5).
  Confidence **high**.
* q = 7: (q+1)/2 = 4, so a hemisystem is a **4-ovoid** — **exists** (BLT Table 1 lists 4 as known at
  q = 7; it also follows from the even-m family and from Thm 6.1 with (q+1)/2 = 4). Note the
  arithmetic trap: **m = 4, not m = 3, is the hemisystem value at q = 7.** A "3-ovoid of Q(4,7)" is
  *not* a hemisystem; it is a separate sporadic/infinite-family object (FMX Thm 3, m = (q−1)/2).
  Confidence **high**.

### Q5. Ball–Govaerts–Storme

**Reference [V].** **S. Ball, P. Govaerts, L. Storme**, *On ovoids of parabolic quadrics*,
**Designs, Codes and Cryptography 38(1) (2006) 131–145**, DOI 10.1007/s10623-005-5666-0.
(Author order is Ball–**Govaerts**–Storme; the prompt's "Ball–Storme–Govaerts" is a slip. The
preprint on Ball's page is dated 12 January 2005 and is what I read; quotation below is from it.
The published abstract, read on Springer, states the same three results.)

**Exact statements [V].**
* **Theorem 1.** "Let O be an ovoid of Q(4,q), q = p^h, p prime. Every elliptic quadric Q⁻(3,q) on
  Q(4,q) intersects O in 1 mod p points." (The authors note this was proved for p = 2 by Bagchi and
  Narasimha Sastry and for all primes by Ball.)
* **Theorem 3.** "Let O be an ovoid of Q(4,q) and suppose that every hyperplane intersects O in
  1 mod q points, then O is an elliptic quadric."
* **Corollary 1.** "If q is prime, then every ovoid of Q(4,q) is an elliptic quadric."
* **Remark 2.1.** "This result was already known for q ∈ {2,3,5,7}." — so at q = 7 the corollary is
  not new, it is a re-proof; the new content is all primes p ≥ 11.
* **Remark 2.2.** lists the ovoids of Q(4,q) that are *not* elliptic quadrics: Kantor's (one for
  every odd non-prime q, one for q = 3^{2h+1} ≥ 27), Tits' (q even, not a square), Thas–Payne
  (q = 3^h ≥ 27), Penttila–Williams (q = 3⁵). This is exactly why the corollary cannot be extended
  past q prime.
* **Theorem 8 (the stated dual).** "Every spread of W₃(q), q prime, is a regular spread of PG(3,q)."
  Proof in the paper is one line: "Q(4,q) is the point-line dual of W₃(q)" **[V]**. The dictionary
  is: ovoid of Q(4,q) ↔ spread of W(3,q); elliptic quadric Q⁻(3,q) (a hyperplane section of Q(4,q))
  ↔ regular (Desarguesian) spread of PG(3,q).

**What it implies for pairwise disjoint spreads of W(3,p) — [D], my deduction, not a quoted
theorem.** Let p be prime and let S₁, S₂ be spreads of W(3,p), i.e. (by duality) ovoids O₁, O₂ of
Q(4,p). By Cor 1, O_i = Q ∩ H_i for hyperplanes H_i. Then
O₁ ∩ O₂ = Q ∩ H₁ ∩ H₂ = Q ∩ Π where Π ≅ PG(3,p) is a hyperplane of H₁, i.e. a hyperplane section of
the elliptic quadric O₁ — non-empty (a conic unless Π is tangent, in which case a point). Hence
**O₁ ∩ O₂ ≠ ∅, so S₁ ∩ S₂ ≠ ∅: W(3,p) has no two disjoint spreads.** Equivalently:
* the maximum size of a set of pairwise disjoint spreads of W(3,p) is **1**;
* there is no 2-cover of W(3,p) that splits as two spreads (i.e. no 2-ovoid of Q(4,p) that splits as
  two ovoids — although 2-ovoids of Q(4,p) *do* exist for p = 3, 5 per BLT Table 1, they are not of
  this form);
* any "spread-packing" construction of an m-cover with m ≥ 2 must use q not prime (or must not
  decompose into spreads at all).

I did **not** find this disjointness consequence stated anywhere; BGS state Theorem 8 but not this
corollary. Flagged in §(d). Confidence in the mathematics: **high**; confidence that it is the
"intended" reading of the question: **medium**.

**Relevance to the repo's W(3,7), m = 3 question: none.** BGS is about m = 1 (ovoids / spreads).
It says nothing about 3-covers or 3-ovoids, and 7 is not prime-adjacent in a way that matters here.

### Q6. Explicit 3-ovoid of Q(4,7) (= 3-cover of W(3,7))

Two published constructions. **(6a) is the citable one; (6b) is the implementable one.**

**(6a) BLT 2009, §8, Example 5 — orbit construction, computer-found [V].** Verbatim:

> "For q = 7, let Q⁻ be a 3-dimensional elliptic quadric embedded in Q(4,7) as a hyperplane section.
> Then the stabiliser in PGO(5,7) of Q⁻ has two conjugacy classes of subgroups of order 96 with
> orbits on the points of Q(4,7) of lengths {2, 6, 8, 24⁴, 48⁶}. These subgroups are isomorphic to
> C₂₄ ⋊ (C₂ × C₂), and exactly one of them has orbits on lines of Q(4,7) of lengths {16, 48², 96³}.
> The union of a particular choice of orbits on points of this subgroup of lengths 6, 24, 24, 48, 48
> is a 3-ovoid of Q(4,7)."

(2 + 6 + 8 + 4·24 + 6·48 = 400 ✓, and 6 + 24 + 24 + 48 + 48 = 150 = 3(q²+1) ✓. The line-orbit
lengths 16 + 2·48 + 3·96 = 400 ✓.) BLT do **not** say which orbits; "a particular choice" was found
by computer. Implementable, but you must search over choices inside the two classes of subgroups of
order 96.

**(6b) Feng–Momihara–Xiang, JCTA 140 (2016) 97–111, §2 and Thm 3 — closed form [V].** This is an
explicit (q−1)/2-ovoid of Q(4,q) for every q ≡ 3 mod 4, hence a 3-ovoid of Q(4,7). Recipe at q = 7:

Model. V = F_q × F_q × F_{q²} × F_q, with quadratic form
  f(x₁,x₂,y,z) = x₁x₂ + y^{q+1} − z²   (q ≡ 3 mod 4),
and Q(4,q) = {⟨(x₁,x₂,y,z)⟩ : f = 0, vector ≠ 0}. Polar form
  B((x₁,x₂,y,z),(x₁′,x₂′,y′,z′)) = x₁′x₂ + x₁x₂′ + y^q y′ + y′^q y − 2zz′.
Prescribed group. H = { T_{β,w} : (x₁,x₂,y,z) ↦ (x₁β, x₂β^{-1}, wy, w^{(q+1)/2}z) : β ∈ □_q,
w^{q+1} = 1, w ∈ F_{q²} }, cyclic of order (q²−1)/2; σ : (x₁,x₂,y,z) ↦ (x₁,x₂,−y^q,z);
τ : (x₁,x₂,y,z) ↦ (x₂,x₁,y,−z); A = ⟨H,σ,τ⟩, order 2(q²−1) = 96 at q = 7, ≅ C₂₄ ⋊ (C₂×C₂) —
the same group BLT found.
Data. Fix a ∈ F_q* with 1 + a² ∈ □_q, d ∈ F_q* with d² = a^{-2} + 1, and µ ∈ F_{q²} with µ^{q+1} = −1.
At q = 7: a = 1 works (1 + 1 = 2 = 3²), then d = 3.
The set (FMX eq. (2.1)):
  S = { ⟨(x₁,x₂,y,1)⟩ ∈ Q(4,q) : 1 + a²x₁x₂ ∈ □_q, x₁x₂y ≠ 0 },
  M = S ∪ O(1,0,1,1) ∪ O(1,1,µ,0) ∪ O(1,1,0,1) ∪ O(−1,1,ad,a),
where O(P) is the A-orbit of P. At q = 7: |S| = (q−5)(q²−1)/2 = 48 and the four orbits have
lengths 48, 24, 6, 24 — total **150**, i.e. exactly BLT's multiset {6, 24, 24, 48, 48}.
**Theorem 3 [V]:** "The above set M is a (q−1)/2-ovoid of Q(4,q)."

Implementation notes (all cheap at q = 7):
* Enumerate the 400 points of Q(4,7) from the model; enumerate the 400 lines (each is
  {λP + Q : λ ∈ F_q ∪ ∞} for isotropic P, Q with B(P,Q) = 0 — or use the standard parametrisation).
* You do **not** need a group library: compute the four orbits by applying the 96 elements of A (or
  just the generators, closed under composition) to the four representatives; the membership
  predicate for S is explicit.
* Verification is a 400×400 incidence count: every line must meet M in exactly 3.
* **To get the W(3,7)-side object**: dualise. A 3-ovoid of Q(4,7) is 150 points ↔ 150 lines of
  W(3,7) with each point on exactly 3 (a **3-cover**). Implement the duality as the standard
  correlation between Q(4,q) and W(3,q) (Klein correspondence / the point-line duality of the two
  GQ's).

**(6c) Which to cite.** Cite BLT Example 5 as the original construction and FMX Thm 3 as the
explicit infinite family that reproduces it at q = 7. Do **not** cite either as evidence about
3-ovoids of W(3,7).

**Prior computational art (for context, not for m-ovoids).** The closest computer-search
literature in this area is Cimráková–Fack, *Searching for maximal partial ovoids and spreads in
generalized quadrangles*, Bull. Belg. Math. Soc. Simon Stevin 12 (2005) 697–705, and *Clique
algorithms for finding substructures in generalized quadrangles*, J. Combin. Math. Combin. Comput.
63 (2007) 129–143 — both about **maximal partial ovoids/spreads**, not m-ovoids, and neither
settles anything at W(3,7) m = 3 **[S]**. I found **no** published exhaustive search for m-ovoids of
any W(3,q).

---

## (c) What is actually open

**Open 1 — Q9.1 itself (BLT 2009).** Does W(3,7) (or any W(3,q), q > 5 odd) have a 3-ovoid?
Equivalently, does Q(4,7) have a 3-**cover**? Equivalent by complementation: m = 3 at q = 7 is the
same question as m = 5 at q = 7 (and at q = 9, m = 3 ⟺ m = 7). No proof, no disproof, no published
construction, no published exhaustive search. **Completely untouched territory as far as I can see.**

**Open 2 — Q9.3(a): the full spectrum of m for W(3,q).** Only even m and m = (q+1)/2 are known;
whether anything else occurs is open for every q ≥ 7.

**Open 3 — Q9.3(b): the full spectrum for Q(4,q).** The BLT Table 1 holes are still holes:
m = 2 for q = 7, 9, 11 (hence m = 6 at q = 7, m = 8 at q = 9, m = 3, 4, 8, 9, 10 at q = 11).
No later paper fills any of these.

**Open 4 — no rank-2 non-existence machinery.** Every general lower bound on m for m-ovoids is
either vacuous at rank 2 (Bamberg–Bishnoi–Ihringer–Ravi) or explicitly excludes W(3,q)
(De Beule–Mannaert–Smaldore Remark 1.3). The only non-existence theorem for W(3,q) in print is the
classical m = 1 case. This is the structural reason Q9.1 is hard, and it is also why a computation
is not a waste of time: there is no theorem to contradict.

**Open 5 — nothing is recorded about counting.** No count of 3-ovoids of W(3,5) (the repo's
605,800,000 is, as far as I can find, unrecorded in the literature; equivalently no count of
hemisystems of lines of Q(4,5) exists in print). No classification of hemisystems of Q(4,q) for any
q ≥ 7. No count of 3-ovoids of Q(4,7) or Q(4,9). Confidence: **medium** (absence claim).

**Not open, contrary to a natural guess — record these as traps:**
* "Q(4,7) has no 3-ovoid" is **false**; it has one (BLT Ex. 5; FMX Thm 3).
* "3 = hemisystem value at q = 7" is **false**; (q+1)/2 = 4 at q = 7.
* "Q(4,7) has no hemisystem" is **false**; m = 4 exists.
* "5-ovoid of Q(4,9) unknown" is **false**; it is known.
* "q = 3 shows 3-ovoids fail for odd q" is **vacuous**; 3 = q there, so it is the complement of an
  ovoid.
* "odd m is the obstruction" is **false**; m = (q+1)/2 is odd exactly when q ≡ 1 mod 4 (q = 5, 9,
  13, …) and exists for all odd q.

**Explicitly: what would make a computational attack on W(3,7), m = 3 pointless.**
1. A published construction of a 3-ovoid of W(3,7) — **does not exist** (the published 3-object at
   q = 7 is on the Q(4,7) side, i.e. a 3-cover of W(3,7)).
2. A published non-existence proof for W(3,7) or for W(3,q) q > 5 — **does not exist**.
3. A general theorem covering rank 2 — **does not exist**; the two modern machines both state their
   exclusion of W(3,q) in print.
4. Therefore the attack is **not** pointless. The two real hazards are software, not literature:
   * **The transposition hazard is invisible here.** |points| = |lines| = 400 and the incidence
     matrix is 400 × 400, so solving A x = 3·1 and solving Aᵀ x = 3·1 are dimensionally identical.
     Aᵀ x = 3·1 is *satisfiable* — its solutions are the 3-covers of W(3,7), i.e. the duals of the
     published 3-ovoids of Q(4,7). Any solver that mixes up A and Aᵀ (or any enumeration over lines)
     will "succeed" and must not be reported as a 3-ovoid of W(3,7). Sanity test: verify that a
     reported solution has 150 points and that every **line** meets it in exactly 3 — and separately
     verify that the *dual* solution (150 lines, each point on 3) is the known object, so the two
     codes are demonstrably different.
   * **The complementation hazard.** m = 3 and m = 5 are equivalent at q = 7; a result stated for
     "m = 5" is the same theorem. Do not report both as independent.
5. One genuine "pointless" scenario: if the goal were to prove *existence* by search alone, the
   space is C(400,150) ≈ 10^117 with no published certificate; only an exhaustive/structured
   argument (or a SAT/ILP infeasibility proof over the tightened system) can settle it. But that is a
   statement about the method, not about the literature.

---

## (d) Claims I could not verify

Separated by severity.

**Verified by reading the source text (no caveat).** BLT §9 Q9.1 + conjecture + Q9.3; BLT Table 1
(all five rows); BLT Thm 5.1, Cor 5.2, Thm 6.1, Thm 4.3, Lemma 3.1, §3 (no 1-ovoids; the
Cossidente–Penttila (q+1)/2-ovoid of Q⁻(5,q) + "by intersection" step); BLT §8 Example 5 (all four
q = 5, 7, 9, 11 paragraphs); BGS Thm 1, Thm 3, Cor 1, Remark 2.1, Remark 2.2, Thm 8; FMX §2 model,
group A, eq. (2.1) and Thm 3 (plus Thm 5 statement); Feng–Tao abstract + their Table 1; FMX abstract;
Lansdown–Niemeyer Thm 1.1 + §1; De Beule–Mannaert–Smaldore Thm 1.1 + Remark 1.3 (full text);
Bamberg–Bishnoi–Ihringer–Ravi Thm 1.1 + Cor 1.2; Smaldore thesis (string "3-ovoid" absent).
Venues/pages/DOIs for BLT, BGS, CEM, FMX, Feng–Tao, Lansdown–Niemeyer, Cossidente–Penttila checked
against Crossref.

**Secondary / abstract only (statements not read in the primary text).**
* **[S] Cossidente–Penttila, JLMS 72(3) (2005) 731–741** — paywalled. I know their
  (q+1)/2-ovoid of Q⁻(5,q) only through BLT §3's summary. Confidence in the resulting claim about
  Q(4,q) hemisystems: **medium-high** (two independent confirmations: BLT Table 1 and Lansdown–
  Niemeyer Thm 1.1).
* **[S] Cossidente–Culbert–Ebert–Marino, FFA 14(1) (2008) 76–84** — paywalled. Abstract verified via
  the ACM TOC: "the generalized quadrangle W₃(q) for odd q has exponentially many ½(q+1)-ovoids, thus
  implying that the generalized quadrangle Q(4,q) has exponentially many hemisystems for odd q. For q
  even … W₃(q) has m-ovoids for all …". The widely-quoted sentence "each spread yields 2²⁵ 4-ovoids
  of W₃(7)" I could **not** verify — it appears only in a ScienceDirect snippet reproduced in the
  repo's own notes (`independent_lit_m3/NOTES.md` §3). Treat as **unverified**. (Also: the repo's
  earlier "FFA 14 (2008) 667–673" is wrong; the paper is **14(1) (2008) 76–84**.)
* **[S] Thas 1972 / Payne–Thas 1984** for "no ovoids of W(3,q) for q odd" — cited via BLT §3, not
  read.

**Numbers I derived, not quoted (do not cite as literature).**
* The reconstructed W(3,q) status table in §Q2 — mine, from BLT's prose. An independent source with
  such a table was **not found**; I looked at BLT, FMX, Feng–Tao, Ceria–Pavese (2207.01128),
  De Beule–Mannaert–Smaldore and Smaldore's thesis.
* The disjoint-spreads consequence of BGS Cor 1 (Q5) — elementary deduction, not in BGS.
* The arithmetic |S| = (q−5)(q²−1)/2 and the orbit multiset {6,24,24,48,48} at q = 7 — read off FMX's
  §2.1/2.2; I did not run the code.

**Absence claims (search-based; a real bound on their strength).**
* "Q9.1 is unsettled" — searches described in §Q1 dated **2026-12-05**: arXiv API (`m-ovoid`,
  `3-ovoid`, `hemisystem`, `ovoid AND quadrangle`), OpenAlex title+abstract, Semantic Scholar
  citation graph of BLT (58 citing works), Crossref bibliographic queries, web search. I cannot
  exclude: unpublished work, theses not on arXiv, papers that discuss 3-ovoids only in the body
  without the phrase in title/abstract, zbMATH/MathSciNet-only records (I did **not** query either
  database — no reliable API access from this session), or Chinese-language journals.
  Confidence: **medium-high**, not high.
* "m = 2 is still open for Q(4,7), Q(4,9)" — same caveat, **medium**.
* "No count of 3-ovoids of W(3,5) / hemisystems of lines of Q(4,5) is published" — **medium**.
* "No congruence iff theorem for hemisystems of Q(4,q)" — **medium-high**: I verified the
  all-odd-q existence twice, which makes a congruence *restriction* impossible; but a congruence-
  flavoured theorem about some special class may well exist that I did not find.

**One thing I would verify next if it mattered.** Whether the FMX 3-ovoid of Q(4,7) and the BLT
Example 5 3-ovoid are *the same* object up to PGO(5,7). The evidence is strong (same group order 96,
same ≅ C₂₄ ⋊ (C₂×C₂), same orbit-length multiset {6,24,24,48,48}, and FMX say their construction
"generalizes the examples in Example 5") but I did not check isomorphism.

---

## Appendix A — references cited, with confidence in the bibliographic data

| # | reference | why it is here | verified |
|---|---|---|---|
| R1 | **J. Bamberg, M. Law, T. Penttila**, *Tight sets and m-ovoids of generalised quadrangles*, Combinatorica **29(1) (2009) 1–17**, DOI 10.1007/s00493-009-2179-x | the paper that poses **Q9.1**; Thm 5.1/Cor 5.2 (even m), Thm 6.1 ((q+1)/2), Thm 4.3, Table 1 (Q(4,q)), Example 5 (3-ovoid of Q(4,7)) | full text (author OA PDF) + Crossref |
| R2 | **S. Ball, P. Govaerts, L. Storme**, *On ovoids of parabolic quadrics*, Des. Codes Cryptogr. **38(1) (2006) 131–145**, DOI 10.1007/s10623-005-5666-0 | Thm 1 (1 mod p), Cor 1 (q prime ⟹ elliptic quadric), Thm 8 (spreads of W₃(q) regular) | full text (author preprint) + Crossref + Springer abstract |
| R3 | **A. Cossidente, T. Penttila**, *Hemisystems on the Hermitian surface*, J. London Math. Soc. (2) **72(3) (2005) 731–741**, DOI 10.1112/s0024610705006964 | source of the all-odd-q (q+1)/2-ovoid of Q⁻(5,q) ⟹ of Q(4,q) | DOI/pages via Crossref; **content only via R1 §3** |
| R4 | **A. Cossidente, C. Culbert, G. L. Ebert, G. Marino**, *On m-ovoids of W₃(q)*, Finite Fields Appl. **14(1) (2008) 76–84**, DOI 10.1016/j.ffa.2006.04.001 | exponentially many (q+1)/2-ovoids of W₃(q); all m for q even | Crossref + ACM abstract; full text paywalled |
| R5 | **T. Feng, K. Momihara, Q. Xiang**, *A family of m-ovoids of parabolic quadrics*, JCTA **140 (2016) 97–111**, DOI 10.1016/j.jcta.2016.01.002 | **explicit** (q−1)/2-ovoids of Q(4,q), q ≡ 3 mod 4 → **3-ovoid of Q(4,7)**; (q+1)/2 for q ≡ 1 mod 4 | full text (arXiv:1509.00550) + Crossref |
| R6 | **T. Feng, R. Tao**, *An infinite family of m-ovoids of Q(4,q)*, Finite Fields Appl. **63 (2020) 101644**, DOI 10.1016/j.ffa.2020.101644 | (q−1)/2-ovoids for q ≡ 1 mod 4; completes all odd q | full text (arXiv:1905.06085) + Crossref |
| R7 | **J. Lansdown, A. C. Niemeyer**, *A family of hemisystems on the parabolic quadrics*, JCTA **175 (2020) 105280**, DOI 10.1016/j.jcta.2020.105280 | Thm 1.1: hemisystems of Q(2d,q) for all d ≥ 2, all odd q | full text (arXiv:1908.08886) + Crossref |
| R8 | **J. De Beule, J. Mannaert, V. Smaldore**, *Some non-existence results on m-ovoids in classical polar spaces*, European J. Combin. (2024), DOI 10.1016/j.ejc.2024.103943 | Thm 1.1 (r ≥ 3) + Remark 1.3: **explicitly excludes W(3,q)** | full text (arXiv:2305.06285) |
| R9 | **J. Bamberg, A. Bishnoi, F. Ihringer, S. Ravi**, *New bounds and constructions for large partial m-ovoids and related structures*, arXiv:2406.03043 | Cor 1.2 bound; vacuous at W(3,7) (m < 0.13) | full text |
| R10 | **V. Smaldore**, *On geometry and combinatorics of finite classical polar spaces*, PhD thesis, arXiv:2409.11131 (2024) | most recent survey-length treatment; "3-ovoid" absent | full text |
| R11 | **J. Bamberg, S. Kelly, M. Law, T. Penttila**, *Tight sets and m-ovoids of finite polar spaces*, JCTA **114(7) (2007) 1293–1314** | companion paper (do not confuse with R1) | bibliographic only |
| R12 | **M. Cimráková, V. Fack**, *Searching for maximal partial ovoids and spreads in generalized quadrangles*, Bull. Belg. Math. Soc. Simon Stevin **12 (2005) 697–705**; *Clique algorithms for finding substructures in generalized quadrangles*, J. Combin. Math. Combin. Comput. **63 (2007) 129–143** | closest prior computational art (partial ovoids/spreads, not m-ovoids) | bibliographic only |

## Appendix B — exact search queries run (2026-12-05)

* arXiv API: `all:"m-ovoid"` (18 records, all listed and read); `all:"3-ovoid"` (1 record);
  `all:hemisystem` (14); `all:"tight set"` (28, filtered); `abs:ovoid AND abs:quadrangle`
  (19, newest first).
* Semantic Scholar: `graph/v1/paper/DOI:10.1007/s00493-009-2179-x/citations` → 58 citing works.
* OpenAlex: `title_and_abstract.search:"3-ovoid"` → 25 records, only 2 finite-geometry.
* Crossref: bibliographic+author queries for every reference above; DOI lookups for R1–R7.
* Full texts fetched and `pdftotext`-ed for: BLT (author OA PDF), BGS (author preprint),
  FMX (arXiv:1509.00550v2), Feng–Tao (arXiv:1905.06085v2), Lansdown–Niemeyer (arXiv:1908.08886v1),
  De Beule–Mannaert–Smaldore (arXiv:2305.06285v2), Bamberg–Bishnoi–Ihringer–Ravi (arXiv:2406.03043),
  Smaldore thesis (arXiv:2409.11131v3), Hirschfeld–Thas survey (arXiv:2503.06243),
  Ceria–Pavese (arXiv:2207.01128v1).
* Nothing was written into the repository except this report; no git commands were run.
