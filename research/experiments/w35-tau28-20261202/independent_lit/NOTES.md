# Independent literature check: tau(W(3,q)) — minimum blocking set / point cover of the point-line design

Scope: is tau(W(3,q)) recorded for any q? Is a size q^2+q-1 (double pencil) construction recorded?
Status of ovoid/spread/self-duality facts and of counts for W(3,5).
Compiled 2026-12-02. All quotes are verbatim from the source named. No PDFs saved (text only).

---

## A. The one paper that matters: Klein–Metsch 2005

- **A. Klein, K. Metsch, "New results on covers and partial spreads of polar spaces", Innovations in Incidence
  Geometry 1 (2005) 19–34. DOI 10.2140/iig.2005.1.19.**
  Landing page (abstract, authors, pagination): https://msp.org/iig/2005/1-1/p02.xhtml
  Full text (read via text extraction of the publisher PDF):
  https://msp.org/iig/2005/1-1/iig-v1-n1-p02-s.pdf
  Section 6 is titled "Blocking sets of W(3,q)" — i.e. **exactly our problem is the subject of a peer-reviewed
  paper**, which fixes the vocabulary and the state of the art.

What it establishes (verbatim, §6 "Blocking sets of W(3,q)"):

1. *Trivial bound and ovoids.*
   > "Clearly, a blocking set has at least q2 + 1 points with equality iff it is an ovoid, that is, if it meets
   > every symplectic line in a unique point. If q is odd, then W(3,q) does not have an ovoid …"
   So: **tau(W(3,q)) >= q^2+1 always; equality iff ovoid; for odd q equality is impossible.** Hence for odd q,
   tau >= q^2+2, and our general conjecture q^2+q-1 has the right shape (strictly above the ovoid value).

2. *The "classical" bound, with attribution.*
   > "… in fact, it is known that a blocking set of W(3,q), q odd, has at least q2 + 1 + (1/3)(q − 1) points, see [5]."
   [5] = **J. Eisfeld, L. Storme, T. Szönyi, P. Sziklai, "Covers and blocking sets of classical generalized
   quadrangles", Discrete Math. 238 (2001) 35–51**, DOI 10.1016/S0012-365X(00)00418-0
   (record: https://dl.acm.org/doi/abs/10.1016/S0012-365X(00)00418-0 ; dblp vol. 238:
   https://dblp.org/db/journals/dm/dm238).
   => the "q^2+1+(q-1)/3" bound the question asks about is REAL and is due to Eisfeld–Storme–Szönyi–Sziklai.
   (I verified this only through KlM's exact quotation, not by reading Eisfeld et al. — see RISK list.)

3. *The sharpest published bound (Theorem 1.3).*
   > "Theorem 1.3. Let q be odd. Then a blocking set of W(3,q) contains at least
   > q2 − q − 3/2 + sqrt(8q^2 + 20q + 25)/2 points."
   and
   > "The bound in Theorem 1.3 is of size q2 + (sqrt(2) − 1) q, which is a significant improvement in comparison
   > with the bound of size q2 + (1/3) q proven in [5]."

   Numerically (my evaluation, integer ceiling):
   | q | Thm 1.3 value | ceil | q^2+q-1 (conjecture) |
   |---|---|---|---|
   | 3 | 10.765 | **11** | 11 |
   | 5 | 27.510 | **28** | 29 |
   | 7 | 52.302 | 53 | 55 |
   | 9 | 85.096 | 86 | 89 |
   **Consequence for us: for q=5 the literature already forces tau >= 28, so our computed {28,29} is exactly
   the two values the literature leaves open, and the conjecture q^2+q-1 = 29 sits one above the bound. For q=3
   the bound is exactly 11 = q^2+q-1, i.e. our tau(W(3,3))=11 is *tight against the best known lower bound*.**

4. **The q^2+q-1 construction IS ALREADY RECORDED — and it is essentially our double pencil.**
   Verbatim, same section:
   > "Note that W(3,q) has a blocking set with q2 + q points, since the points ≠ P in the tangent hyperplane P⊥
   > of a point P provide such a blocking set. If one replaces in this blocking set the q + 1 points on a
   > non-absolute line l of PG(3,q) with P ∉ l ⊆ P⊥ by the q points ≠ P of l⊥, a blocking set of size q2 + q − 1
   > is obtained. This example first appeared in [6] and is the smallest known blocking set for W(3,q)."
   [6] = **P. Govaerts, "Classifications of blocking set related structures in Galois geometries", PhD thesis,
   Ghent University, 2003** (supervisor L. Storme); open access:
   https://cage.ugent.be/geometry/Theses/60/govaerts.pdf ; record https://biblio.ugent.be/publication/521804
   (DOI 1854/260); thesis page https://cage.ugent.be/geometry/theses.php

   **=> The claim "there is a blocking set of W(3,q), q odd, of size q^2+q-1" is NOT new. It is Govaerts 2003,
   re-quoted by Klein–Metsch 2005 as the smallest known example.** What is (as far as found) new on our side is
   only (i) the *exactness* tau(W(3,3))=11 = q^2+q-1 and (ii) the computation tau(W(3,5)) ∈ {28,29} with 29
   attained, i.e. the *lower* bound side / exact values, and the description of the extremal set in "double
   pencil" normal form.

   Structural note: KlM's description (tangent plane P⊥ minus its apex P, then delete the q+1 points of a
   non-absolute line l ⊂ P⊥ not through P and add the q points of l⊥∖{P}) gives the same size but is not
   verbatim "two pencils at collinear points x,y". Whether it is *the same configuration* as our double pencil
   is a well-defined check: build KlM's set in PG(3,q) for q=3,5 and test isomorphism with our witness. This is
   the single most important local verification left (see RISK 1).

5. Govaerts' thesis contains **Figure 5.3 "The smallest blocking set on W3(3)"** and §5.5.1 "A small blocking set
   on W2n+1(q)" (table of contents, verified in the fetched text). So the thesis very likely already contains an
   11-point blocking set of W(3,3) (note 3^2+3-1 = 11), possibly together with a minimality argument. I could not
   read that chapter: the full-text extraction truncated before Chapter 5. **This is the top-priority follow-up
   read (pp. 98–101 of the thesis).**

---

## B. Answers to the four questions

### 1. Is tau(W(3,q)) recorded for any q?
- **No exact value of tau(W(3,q)) is stated anywhere I found** — not for q=2,3,4,5. The literature records only
  *bounds* (Eisfeld et al. 2001; Klein–Metsch 2005 Thm 1.3) and the *construction* of size q^2+q-1 (Govaerts 2003).
  KlM explicitly call q^2+q-1 "the smallest **known** blocking set", i.e. they do not claim it is optimal.
- Vocabulary warning: in this literature the object is called a **blocking set** of the polar space
  ("a set of points of W(3,q) that meets every symplectic line", KlM §6), not "transversal number" or
  "point cover". Searching "tau", "transversal number", "blocking number", "point cover" + "W(3,q)" returns
  nothing relevant; the productive terms are "blocking set" + "W(3,q)" / "classical generalized quadrangle".
- The bound is a bound for **all** blocking sets, minimal or not; KlM reduce to minimal ones internally
  ("From now on we also suppose that the blocking set B is minimal…"). So Thm 1.3 applies to tau directly.

### 2. Is the q^2+q-1 / "double pencil" construction recorded?
**Yes** — Govaerts 2003 (thesis), as quoted verbatim by Klein–Metsch 2005 §6 (see A.4). Published, citable,
predates us by 23 years. **Our contribution cannot be the construction itself.** Searches for "union of two
pencils" / "two pencils" + blocking set found nothing: the recorded description is phrased in terms of a tangent
plane, not pencils, which is presumably why keyword searches miss it.

### 3. Which structural facts are established?
- **(a) W(3,q) has ovoids iff q is even — established, and in the sources I read.**
  KlM §6: "W(3,q), q even, has an ovoid, which is a blocking set of size q^2+1" **and** "If q is odd, then
  W(3,q) does not have an ovoid". Both directions in one peer-reviewed paragraph. (Classically attributed to
  Thas; the standard citation is Payne–Thas, *Finite Generalized Quadrangles*, Pitman 1984 — I did **not** open
  the book, so cite KlM for the quotation and Payne–Thas only as the textbook reference.)
- **(b) Spreads of W(3,q).** Not verified from a primary source within the time budget. What is solid:
  a spread of W(3,q) has q^2+1 lines (|S| = st+1 = q^2+1, KlM's dual statements use "spread (with q^2+1 lines)"
  for Q(4,q)); spreads of W(3,q) correspond under the W(3,q) ↔ Q(4,q) duality to ovoids of Q(4,q), and Q(4,q)
  has ovoids for all q — so W(3,q) has spreads for all q, odd q included. This is a two-line duality argument,
  not a quotation; treat as "standard, citation still owed". Govaerts' thesis has **Table 4.2 "Existence of
  spreads in finite classical polar spaces"** and **Table 5.2 "Existence of ovoids in finite classical polar
  spaces"** (verified in the ToC) — that is the table to cite/check.
- **(b') Number of spreads of W(3,5) = 300: NOT RECORDED in anything I found.** No table, paper or database with
  a count of spreads/ovoids/blocking sets of W(3,5) surfaced. See section C.
- **(c) Max partial ovoid of W(3,5) = 18: NOT RECORDED in anything I found.**
  What I can reconstruct with confidence: by the duality W(3,q) ↔ Q(4,q), a partial ovoid of W(3,q) is a partial
  spread of Q(4,q), and **Tallini's** theorem (G. Tallini, "Blocking sets with respect to planes in PG(3,q) and
  maximal spreads of a nonsingular quadric in PG(4,q)", Proc. First Int. Conf. on Blocking Sets, Giessen 1989,
  Giessen 1991, 141–147 — reference [7] of KlM) says a **maximal partial spread of Q(4,q)** is either a spread or
  has **at most q^2 − q + 1** lines. Dualised: **a maximal partial ovoid of W(3,q), q odd, has size <= q^2−q+1**
  (= 21 for q=5, since size q^2+1 would be an ovoid, impossible for odd q). **This is very likely the "21" in the
  "11..21" range quoted to us; 18 <= 21 is consistent with our computation.** I found **no** source for an "11"
  lower end, and I caution that "Tallini's bound 11..21" as stated to us may be a garbled version of
  (Tallini's q^2−q+1 upper bound) + (a smallest-maximal-partial-ovoid lower bound of a different paper, e.g.
  "On the smallest maximal partial ovoids and spreads of the generalized quadrangles W(q) and Q(4,q)",
  European J. Combin., https://www.sciencedirect.com/science/article/pii/S0195669806002162). **Do not cite
  "11..21" without locating the exact statement.**
- **(d) W(3,q) self-dual only for q even — established.** Dual of W(3,q) is Q(4,q) for every q; W(3,q) ≅ Q(4,q)
  iff q even. Secondary but explicit: Wikipedia, *Generalized quadrangle*: "The generalized quadrangle derived
  from Q(4,q) is always isomorphic with the dual of W(3,q), and they are both self-dual and thus isomorphic to
  each other if and only if q is even." (https://en.wikipedia.org/wiki/Generalized_quadrangle) — this is textbook
  Payne–Thas material; **the peer-reviewed statement I can quote directly is KlM's use of it**: "we use the
  representation of W(3,q) as the dual of Q(4,q)" (§6) — note KlM use that duality **for all q**, which is
  exactly (d). Good: (d) is safe to assert, with KlM §6 as the quotable source for "W(3,q) is the dual of Q(4,q)".

### 4. Recorded counts (spreads / ovoids / blocking sets) for W(3,5), and checkable tables
- Nothing found. No enumeration of the blocking sets, spreads or ovoids of W(3,5) appeared in any source
  reached. Brouwer's GQ pages / "Finite Generalized Quadrangles" (Payne–Thas) tables were **not** consulted
  (no accessible HTML; book not online) — so absence here is "not found", not "does not exist".
- Known-count candidates worth one more pass: De Finis 1986 (blocking sets in GQ — could not locate any record);
  Ball–Govaerts–Storme (ovoids/spreads of Q(4,q)); De Beule–Klein–Metsch–Storme, "Partial ovoids and partial
  spreads in symplectic and orthogonal polar spaces" (https://cage.ugent.be/geometry/Files/167/DKMS1_final.pdf,
  PDF; has an "overview of the status" table that is the natural place for a W(3,5) row).

---

## C. NOT RECORDED (as far as found)

- Exact tau(W(3,q)) for **any** q — including q=3, 4, 5. No table of "minimum blocking sets of small generalized
  quadrangles" was found.
- tau(W(3,3)) = 11 as a stated theorem (only the *example* is hinted at by Govaerts' Fig. 5.3, and 11 is exactly
  KlM's Thm 1.3 bound at q=3 — so "11" may exist in the thesis as a *lower* bound match, i.e. as exactness).
- tau(W(3,4)) = 17 = q^2+1: not stated as such anywhere found, but it is immediate from KlM's
  "blocking set of size q^2+1 ⟺ ovoid" + ovoids exist for even q. **So tau(W(3,4))=17 is a corollary of
  published results, not a new fact.**
- tau(W(3,5)) ∈ {28,29}, and "29 attained" — not recorded.
- The number of spreads of W(3,5) (= 300 per our computation) — not recorded in anything found.
- The maximum partial ovoid size of W(3,5) (= 18 per our computation) — not recorded in anything found.
- The "double pencil" normal form (two collinear centres x,y with (q−1)/2 and (q+1)/2 points on the pencils) —
  the *size* q^2+q−1 is recorded (Govaerts), this *normal form / classification* is not.

## D. RISK: our claim X may duplicate [ref]

- **RISK 1 (HIGH). "We construct a blocking set of W(3,q) of size q^2+q−1 (double pencil)."**
  Duplicates **Govaerts 2003 (PhD thesis, Ghent), §"A small blocking set on W_{2n+1}(q)" / Ch. 5**, as quoted
  verbatim by **Klein–Metsch 2005, IIG 1, §6**: "a blocking set of size q2 + q − 1 is obtained. This example
  first appeared in [6] and is the smallest known blocking set for W(3,q)." → Must be cited, not claimed.
  Action: (i) read Govaerts pp. 98–101; (ii) test whether KlM's tangent-plane description and our double pencil
  are the same set (isomorphism test in PG(3,q)); (iii) reframe our result as "the construction is Govaerts';
  what is new is exactness at q=3 and the q=5 computation".
- **RISK 2 (HIGH). "tau(W(3,q)) >= q^2+q-2 for odd q is a new lower bound."** Any bound below
  q^2+(√2−1)q is superseded by **Klein–Metsch 2005 Thm 1.3**; and any bound below q^2+1+(q−1)/3 by
  **Eisfeld–Storme–Szönyi–Sziklai 2001**. Our q=5 value 28 is *exactly* KlM's bound at q=5 — so if we present
  "tau(W(3,5)) >= 28" as a computation, it is **not new** (it is KlM 2005). New content must be "= 28 or 29" /
  "29 attained".
- **RISK 3 (MEDIUM). tau(W(3,4)) = 17.** Corollary of KlM's ovoid equivalence (q even ⇒ ovoid ⇒ blocking set of
  size q^2+1, and q^2+1 is the absolute lower bound). Present as a sanity check, not a discovery.
- **RISK 4 (MEDIUM). "Tallini's bound 11..21".** Not verified; Tallini's actual theorem (via duality) is the
  **upper** bound q^2−q+1 for *maximal* partial spreads of Q(4,q) / maximal partial ovoids of W(3,q). The "11"
  is unattributed. Do not put "Tallini" on a range we have not seen stated.
- **RISK 5 (LOW/MEDIUM). "q^2+q−1 is conjectured optimal."** As far as found, nobody has conjectured this in
  print; KlM only say "smallest known". So our conjecture appears to be genuinely new as a *conjecture* — which
  is the honest framing, and also means it cannot be attributed to anyone.

## F. FOLLOW-UP (second pass): the closest paper in existence, and a duality trap

### F.1 Cimráková–Fack 2005: the same question, asked for the DUAL quadrangle Q(4,q)

- **M. Cimráková, V. Fack, "On minimal blocking sets of the generalized quadrangle Q(4,q)",**
  EuroComb 2005, DMTCS Proceedings **AE** (2005) 299–302.
  Record: https://dmtcs.episciences.org/en/articles/3466 · PDF: https://dmtcs.episciences.org/3466/pdf
  (Ghent, same group; 4 pages; read in full.)

Verbatim, §1–2:
> "A blocking set of S is a set B of points of S such that each line of S is incident with at least one point
> of B. … Necessarily |B| ≥ st + 1, while equality holds if B is an ovoid."
> "It is known that Q(4, q) always has an ovoid."
> "It is not known whether a minimal blocking set of size smaller than q2 + q (which is not an ovoid) exists in
> Q(4, q), q odd."
> "**S. De Winter [7] constructed a minimal blocking set B of size 28 = q2 + q − 2 of Q(4, 5).**"
> "Now the following question occurs: Are there any other generalized quadrangles Q(4, q) having a minimal
> blocking set of size q2 + q − 2?"
> "Using the heuristic strategies from Section 3 we obtain minimal blocking sets of size q2 + q − 2 (i.e. with
> excess r = q − 3) for q = 5, 7, 9, 11."

Their Table 1: Q(4,5) → 12 multiple lines, excess 2, 1 grid; Q(4,7) → 32, 4, 2; Q(4,11) → 96, 8, 4.
Also quoted there: **Theorem 2.2 (De Beule, Metsch)** "If q is an odd prime, then Q(4,q) does not have a minimal
blocking set of size q2 + 2" (Finite Fields Appl.); **Theorem 2.1 (Eisfeld et al.)** for q even:
"If q ≥ 32 and |B| ≤ q2 + 1 + √q, then B contains an ovoid of Q(4,q). If q = 4, 8, 16 and |B| ≤ q2 + 1 + (q+4)/6,
then B contains an ovoid of Q(4,q)." — and: "**No similar result is known for q odd.**"
De Winter's 28 is a private communication (ref. [7]), never published as a paper as far as this record shows.

### F.2 THE TRAP: a blocking set of Q(4,q) is a LINE COVER of W(3,q), not a blocking set

For odd q, W(3,q) and Q(4,q) are **dual but not isomorphic** (see A/B(d)). Duality swaps the roles:
a set of points meeting every line of S becomes, in S^D, a set of **lines** meeting every **point** — a *cover*.
Klein–Metsch state exactly this translation, §6:
> "First we use the representation of W(3,q) as the dual of Q(4,q). From Corollary 4.3, we know that for a
> **cover of Q(4,q)** with q2 + 1 + δ lines, the multiple covered points can be represented as the sum of δ
> lines. **Translating this to W(3,q)** proves the following." (Lemma 6.1 about the blocking set B of W(3,q))

Hence the two parameters are **different**:
- tau(W(3,q)) = min #points meeting every line = min **cover of Q(4,q)** by lines.
- tau(Q(4,q)) = min #points meeting every line = min **cover of W(3,q)** by lines = q^2+1 always (ovoids exist
  for every q, per Cimráková–Fack §2).
- De Winter's 28 is a *minimal* (not minimum) blocking set of **Q(4,5)**; its dual meaning is a minimal **cover
  of W(3,5) by 28 lines**. It says **nothing** about a 28-point blocking set of W(3,5).
**=> A 28-point blocking set of W(3,5) is still not recorded, and De Winter's 28 must not be cited as one.**
(Note the numerical near-coincidence 28 = q^2+q−2 vs our q^2+q−1 = 29 — these are different parameters that
happen to be adjacent; the Cimráková–Fack question is about the *second* smallest blocking size of Q(4,q),
which is a different spectrum problem because Q(4,q) attains the ovoid value q^2+1 and W(3,q) does not.)

### F.3 Exact statement/numbering of the Klein–Metsch bound, and the integer step

Numbering as printed: **Theorem 1.3** (Introduction), proved at the end of §6 via **Theorem 6.2**.
Verbatim (Theorem 1.3):
> "Theorem 1.3. Let q be odd. Then a blocking set of W(3,q) contains at least
> q2 − q − 32 + √(8q2 + 20q + 25)/2 points."
OCR caveat: the printed "−32" is the fraction **3/2** (the same expression appears in §6 as "− 5/2 − q +
√(25 + 20q + 8q2)/2" in Theorem 6.2, consistent only with 3/2). So the bound is
**q^2 − q − 3/2 + (1/2)√(8q^2+20q+25)**.
KlM state it as a real-valued inequality, **not** with an explicit ceiling; the integer conclusion
|B| ≥ ceil(q^2 − q − 3/2 + √(8q^2+20q+25)/2) is ours (q=3 → 11, q=5 → 28, q=7 → 53, q=9 → 86).
More general weighted form, **Theorem 6.2**: for w: points → Z with w(P) ≤ 1 and Σ_{P∈l} w(P) = 1 for every
symplectic line l, "Σ_{P, w(P)<0} −w(p) ≥ −5/2 − q + √(25 + 20q + 8q²)/2".

### F.4 Later improvements (2005–2025) of the odd-q lower bound for W(3,q)?

**None found.** I searched Klein–Metsch citations, the De Beule / Metsch / Storme / Sziklai line, arXiv
(export.arxiv.org API: `all:"blocking sets" AND all:"polar spaces"` → 3 hits, none about this bound), and the
2005 EuroComb paper, which itself says of the even-q ovoid-forcing result: "No similar result is known for
q odd." The 2005–2012 work in this area moved to **Q(4,q)** and to *generator* blocking sets
(De Beule–Hallez–Metsch–Storme, arXiv:1202.4143), not to the W(3,q) point-blocking number.
**As far as found, Klein–Metsch 2005 Thm 1.3 is still the best published lower bound for tau(W(3,q)), q odd.**
(I cannot certify absence — only that no improvement surfaced in ~10 targeted searches.)

### F.5 Explicit answer to "is tau(W(3,5)) or a 28-point blocking set mentioned anywhere?"

No. Searches for "blocking set" + "W(3,5)" / "Q(4,5)"; "\"Q(4,5)\" blocking set smallest exact number";
"28 points"; "tau(W(3,5))" produce only the Cimráková–Fack / De Winter *minimal* blocking set of **Q(4,5)** of
size 28 (F.1) — a different parameter (F.2). No source states tau(W(3,5)), and none states a 28-point blocking
set of W(3,5). Note also that **tau(W(3,5)) ≥ 28 is already published** (Klein–Metsch, F.3), so only
"28 is impossible / 29 is attained" can be new.

### F.6 Status of the parent's four sub-questions after this pass

- Govaerts thesis pp. 98–101 (§5.5.1, Fig. 5.3 "The smallest blocking set on W3(3)"): **NOT READ.** The
  text-extraction of the 187-page PDF truncates in Chapter 3 (~p. 42 of 187); the Chapter-5 text is not in the
  extraction (verified: the spill file is 100 247 chars, 1498 lines, and contains only ToC references to
  §5.5/Fig. 5.3). Needs a local PDF text extraction (e.g. download to a temp dir outside the repo and run
  pdftotext/pypdf on pp. 98–101) — **cannot be done through web_fetch, which rejects application/pdf.**
  So (a),(b),(c) of that request remain open, with the indirect evidence already noted in A.5.
- KlM Thm 1.3 exact statement/numbering: **done** (F.3).
- Later improvements: **none found** (F.4).
- tau(W(3,5)) / 28-point set of W(3,5) recorded: **no** (F.5).

## E. Method / provenance notes

- Publisher PDFs were read as extracted text through a text-extraction proxy (r.jina.ai) because the fetch tool
  rejects `application/pdf`; no PDF or HTML file was stored in the repo, only this note. Quotations above were
  copied from that extracted text; OCR artefacts in the original (e.g. "q2 + 13 q") were disambiguated by the
  surrounding algebra (it is (1/3)q: KlM compare "q^2 + (√2−1)q" against "q^2 + (1/3)q" and [5] is quoted
  elsewhere as q^2+1+(q−1)/3).
- zbMATH is behind a Cloudflare challenge (HTTP 403) and was not usable.
