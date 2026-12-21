# Independent literature check: tau(W(3,q)) and the q^2+q-1 construction

Scope: is tau(W(3,q)) = min #points meeting every line of W(3,q) recorded for q = 7, for q = 5,
for q = 3; is the construction q^2+q-1 known; is the general question posed as a conjecture;
what is known about equality cases. Searched 2026-12-02, ~25 min budget.

Method note: PDFs were downloaded to a scratch dir **outside the repo** and converted with
`pdftotext`; only these .md notes are written into the repo. Quotes below are from the
extracted text of the primary sources (math symbols in the PDF->text conversion are sometimes
mangled; where that matters it is flagged).

---

## 0. Structural fact that governs everything (duality)

Govaerts, PhD thesis (Ghent 2003), Chapter 1:

> "2. W3(q) is isomorphic to Q(4,q)^D.
>  3. W3(q) is isomorphic to W3(q)^D if and only if q is even."

De Beule, PhD thesis (Ghent), §2:

> "(i) The GQ Q(4,q) is isomorphic to the dual of W(3,q). ...
>  (iii) The GQ Q(4,q) (and hence W(3,q)) is self-dual if and only if q is even."

Consequence (this is the single most important trap in this literature):

* a **blocking set of W(3,q)** (points meeting every line) is, under duality, a **cover of
  Q(4,q)** (lines covering every point) -- and conversely;
* a **blocking set of Q(4,q)** is, under duality, a **cover of W(3,q)** -- it is *not* a
  blocking set of W(3,q).

So results about blocking sets of Q(4,q) (Cimráková-Fack, De Winter, De Beule et al.) do **not**
transfer to tau(W(3,q)) for odd q. They transfer to *covers* of W(3,q). Govaerts' thesis makes
this explicit by proving the q=3 result twice, once in each language:

> "This theorem can be dualised, see Theorem 5.5.1." (after Theorem 4.7.6, a theorem about
> covers of Q(4,3))

---

## 1. Is tau(W(3,7)) (or "the smallest blocking set of W(3,7)") recorded anywhere?

**No.** Nothing found for W(3,7); no value 53, 54 or 55 for W(3,7) is recorded in anything I
could reach. What *does* exist for q=7 is about the *other* GQ(3,7), Q(4,7):

Cimráková & Fack, "On minimal blocking sets of the generalized quadrangle Q(4,q)",
DMTCS Proceedings vol. AE (EuroComb '05), 299-302, 2005. DOI 10.46298/dmtcs.3466
https://inria.hal.science/hal-01184455 , https://dmtcs.episciences.org/en/articles/3466

> "Using the heuristic strategies from Section 3 we obtain minimal blocking sets of size
> q^2 + q - 2 (i.e. with excess r = q - 3) for q = 5, 7, 9, 11. Hence, for small values of q,
> minimal blocking sets (which are not ovoids) of size smaller than q^2 + q do exist."

> "Lemma 4.1 There is no minimal blocking set B of size q^2 + 3 on Q(4,7)."

(so q=7: existence of a *minimal* blocking set of size 54 = q^2+q-2 in Q(4,7), and
non-existence of a *minimal* one of size 52 = q^2+3 in Q(4,7).)

And the abstract states the standing open problem for Q(4,q):

> "It is not known whether a minimal blocking set of size smaller than q^2 + q (which is not an
> ovoid) exists in Q(4,q), q odd."

**Explicitly Q(4,q)-only**: the string "W(3" does not occur in the Cimráková-Fack paper at all
(checked by full-text grep). Their "28 = q^2+q-2" is due to De Winter and lives in Q(4,5):

> "S. De Winter [7] constructed a minimal blocking set B of size 28 = q^2 + q - 2 of Q(4,5).
>  Now the following question occurs: Are there any other generalized quadrangles Q(4,q) having
>  a minimal blocking set of size q^2 + q - 2?"

So: the numbers 54 (Q(4,7)) and 28 (Q(4,5)) that float around in this area are **blocking sets of
Q(4,q)**, i.e. dually **covers of W(3,q)**, not point-blocking sets of W(3,q). For W(3,q) they
give nothing.

For even q the answer is trivial: W(3,q) has ovoids, tau = q^2+1 (Klein-Metsch, below).

---

## 2. Is "tau(W(3,q)) = q^2+q-1 for odd q" stated as a conjecture/question?

**Not as a conjecture.** The strongest statements found are "smallest known" and "open whether
the bound is sharp". Primary quotes:

Klein & Metsch, "New results on covers and partial spreads of polar spaces",
Innovations in Incidence Geometry 1 (2005) 19-34. DOI 10.2140/iig.2005.1.19
https://msp.org/iig/2005/1-1/p02.xhtml

> "The bound in Theorem 1.3 is of size q^2 + (sqrt(2) - 1)q, which is a significant improvement
>  in comparison with the bound of size q^2 + (1/3)q proven in [5]. We recall that W(3,q), q even,
>  has an ovoid, which is a blocking set of size q^2 + 1. **The smallest known blocking set of
>  W(3,q), when q is odd, has size q^2 + q - 1 and was found by Govaerts in [6].**"

> "Note that W(3,q) has a blocking set with q^2 + q points, since the points != P in the tangent
>  hyperplane P^perp of a point P provide such a blocking set. If one replaces in this blocking
>  set the q + 1 points on a non-absolute line l of PG(3,q) with P notin l subseteq P^perp by the
>  q points != P of l^perp, a blocking set of size q^2 + q - 1 is obtained. **This example first
>  appeared in [6] and is the smallest known blocking set for W(3,q).**"

with [6] = "P. Govaerts, Ph.D. Thesis, Ghent University, Belgium, Gent, 2003" and
[5] = Eisfeld, Storme, Szőnyi, Sziklai, "Covers and blocking sets of classical generalized
quadrangles", Discrete Math. 238 (2001) 35-51.

De Beule, PhD thesis ("Blocking sets and partial spreads in finite polar spaces"),
https://cage.ugent.be/~jdebeule/phdthesis.pdf , Ch. 3:

> "An example of a minimal blocking set of W(2n+1,q) is also constructed in [45]. **The question
>  whether the lower bound is sharp remains open however.**"

Govaerts' thesis itself has **no** conjecture about W(3,q), q general: the only "conjectur*"
occurrences in the whole thesis are about Cameron-Liebler line classes.

=> "tau(W(3,q)) = q^2+q-1 for all odd q" is nowhere stated as a conjecture, and nowhere stated
as a question in that exact form. It is only present implicitly, as the gap between
"smallest known = q^2+q-1" and the lower bound.

---

## 3. Is tau(W(3,3)) = 11 recorded? YES — and its equality case is characterised.

Source: P. Govaerts, PhD thesis, Ghent University 2003,
https://cage.ugent.be/geometry/Theses/60/govaerts.pdf
(also in the Dutch summary of the same thesis, "Stelling C.4.11")

Section 5.5 is introduced as:

> "In the first part of this section, the smallest blocking set in W3(3) is described and a
>  (small) blocking set of W2n+1(q) is constructed, while the second part discusses bounds on
>  the sizes of blocking sets of finite classical polar spaces."

List of figures, p. 99: "The smallest blocking set on W3(3) . . . 99"; the figure caption is
"Figure 5.3: The smallest blocking set on W3(3)".

> "**Theorem 5.5.1** A blocking set B of W3(3) has size at least 11. If |B| = 11, then there
>  exist two points P and Q on W3(3), P not~ Q, such that B consists of, see also Figure 5.3,
>  * the points of P^perp \ (Q^perp union {P}), and
>  * the points of {P,Q}^{perp perp} \ {P}."

**Caveat on the exact set description:** in the pdftotext output the two bullets are mangled
around the perp/braces, and read literally they give 12 points, not 11
(|P^perp \ Q^perp| - 1 = 13 - 4 - 1 = 8, plus |{P,Q}^{perp perp}| = 4). So the bullets must be
re-read against the PDF/Figure 5.3 before being quoted as a definition; the *number* 11 and the
*uniqueness* claim are unambiguous. The `{P,Q}^{perp perp}` term is a line of q+1 = 4 points and
P,Q are not on it, which is where the ambiguity sits.

The theorem is not proved directly: it is the **dual** of a theorem about covers of Q(4,3):

> "Remember Theorem 4.7.6. As Q(4,q) is the dual of W3(q), see Theorem 1.1.3.2, dualising, the
>  following result is obtained. It is stated in the language of generalised quadrangles."

> "**Theorem 4.7.6** A cover C of Q(4,3) has size at least 11. If C is a cover of Q(4,3) of
>  size 11, then there exist two disjoint lines l and m on Q(4,3) such that C consists of, see
>  also Figure 4.1,
>  * the lines different from l that intersect l but not m, and
>  * the lines different from l of the regulus on Q(4,3) containing l and m."

This one *is* checkable and gives exactly 11: (q^2+q) - (q+1) + q = q^2+q-1 = 12-4+3 = 11 for
q=3. **So the q=3 case of the q^2+q-1 construction is exactly this, in dual (cover) language.**

Also in the thesis, the size-12 (= q^2+q) case for comparison:

> "**Remark 5.5.3** ... 3. Also the dual of Remark 4.7.7 holds: the minimal blocking sets of
>  size 12 of W3(3) are always the known example. ... they are a set P^perp \ {P} for some point
>  P of W3(3)."

and the general-n construction:

> "**Theorem 5.5.2** The symplectic space W2n+1(q) has a blocking set of size
>  q^{n+1} + q^n - q^{n-1}."   (n=1 gives q^2+q-1)

**Verdict for item 3: fully recorded, including a uniqueness/equality statement.** Our q=3 value
and equality structure are a rediscovery of Govaerts 2003 Theorem 5.5.1 (= Theorem 4.7.6).

---

## 4. Later (2006-2025) improvements of the odd-q lower bound for W(3,q)? Exact values?

**None found.** Searches for blocking sets in polar spaces 2006-2025 return: De Beule-Storme
work on Q(2n,q)/Q^-(2n+1,q), De Beule's book chapter, Hermitian GQ blocking sets
(H(3,q^2), H(4,q^2)), Cimráková-Fack search papers, and the "strong blocking sets / minimal
codes" literature (a different notion, PG-based). Nothing that revisits the Klein-Metsch
bound for W(3,q), q odd.

The pre-2005 chain for the W(3,q) lower bound is:
* Eisfeld-Storme-Szőnyi-Sziklai 2001 (Discrete Math. 238): |B| > q^2 + 1 + (q-1)/3
  (stated in Govaerts' thesis as Theorem 5.5.4.1; and as Theorem 4.4.2.4 in cover form:
  "Let C be a cover of Q(4,q), q odd. Then |C| > q^2 + 1 + (q-1)/3.")
* Klein-Metsch 2005, Theorem 1.3: the sqrt(8q^2+20q+25) bound (numerically
  q=5 -> 28, q=7 -> 53, q=9 -> 86; the parent's arithmetic checks out).

**No exact value for any odd q >= 5 is recorded anywhere I could find.** q=3 is the only exact
value in the literature. For even q, tau = q^2+1 (ovoid; Klein-Metsch §3).

---

## 5. What is known about blocking sets of size q^2+q-1 in W(3,q)? Classification?

* **Existence, all q (odd and even), attributed to Govaerts 2003**: Klein-Metsch quote above,
  "found by Govaerts in [6]", "This example first appeared in [6]". Govaerts' thesis
  Theorem 5.5.2 gives the general-n version with size q^{n+1}+q^n-q^{n-1}.
* **Independent earlier appearance in cover form**: Govaerts' thesis §4.7.2, attributing to
  Eisfeld et al. [49] (= Discrete Math. 238, 2001):
  > "In the same article [49], the following construction of a minimal cover of Q(4,q) of size
  >  q^2 + 1 + (q - 2) is given. Fix a line l on Q(4,q) and consider the set C' of all q^2 + q
  >  lines different from l that intersect l. Now let H be a 3-space containing l that
  >  intersects Q(4,q) in a hyperbolic quadric Q^+(3,q) and let R be the regulus of Q^+(3,q)
  >  that does not contain l. Then the set C = (C' \ R) union (R^opp \ {l}) is a minimal cover
  >  of Q(4,q) of size q^2 + 1 + (q - 2)."
  (q^2+1+(q-2) = q^2+q-1. Dualising gives a blocking set of W(3,q) of size q^2+q-1, so the
  construction is in the literature twice over, 2001 and 2003.)
* **Classification**: only for q=3 (Govaerts Thm 5.5.1, uniqueness of the 11-set; Thm 4.7.6 for
  the 12-cover analogue via Blokhuis et al.: "If C is a minimal cover with excess 1 of a
  generalised quadrangle, then there exists a line l ... all points of which are covered
  twice"). For general q, and in particular for q >= 5, **no classification and no counting of
  the q^2+q-1 sets exists** in what I found. Govaerts' thesis does not discuss equality for
  general q at all.
* Note the q=3 uniqueness result is a genuine uniqueness statement ("the minimal blocking sets
  of size 12 ... are always the known example"), so a large count at q=5 (50,700) would be a
  *contrast* with q=3, not a contradiction.

---

## NOT RECORDED (as far as found)

1. tau(W(3,7)); no 53-, 54- or 55-point blocking set of W(3,7) is recorded anywhere reachable.
   (54 is recorded for **Q(4,7)**, and 28 for **Q(4,5)** — different GQ, different problem.)
2. Any exact value of tau(W(3,q)) for any odd q >= 5. Only q=3 (11) is in the literature.
3. Any explicit conjecture/question "tau(W(3,q)) = q^2+q-1 for odd q" (or "= q^2+q-1 for all q").
   Only "smallest known" (Klein-Metsch 2005) and "the question whether the lower bound is sharp
   remains open" (De Beule thesis, stated for W(2n+1,q)).
4. Any improvement of the Klein-Metsch 2005 odd-q lower bound after 2005.
5. Any classification or enumeration of blocking sets of size q^2+q-1 in W(3,q) for q >= 5.
6. Any count of blocking sets of a given size in W(3,q) at all (nothing analogous to a
   50,700-type census was found for any polar space).
7. The precise contents of Govaerts' Figure 5.3 and of the two bullets of Theorem 5.5.1
   (text-extraction is ambiguous; would need the printed figure).

## RISK: our claim X may duplicate [ref]

| Our claim | Status | Reference to cite / differentiate from |
|---|---|---|
| tau(W(3,3)) = 11 | **DUPLICATES** Govaerts 2003 | Govaerts, PhD thesis Ghent 2003, Thm 5.5.1 (and Thm 4.7.6 + "This theorem can be dualised") |
| equality structure at q=3 | **likely DUPLICATES** | same Thm 5.5.1 second sentence (P not~ Q, P^perp, {P,Q}^{perp perp}); check whether our "double plane" equality case is the same family |
| construction q^2+q-1 for all q ("K1483 double pencil") | **DUPLICATES** | Govaerts 2003 (Klein-Metsch 2005: "found by Govaerts in [6]", "This example first appeared in [6]"); in cover form already Eisfeld-Storme-Szőnyi-Sziklai, Discrete Math. 238 (2001) |
| tau(W(3,5)) = 29 (i.e. excluding 28) | **NOT in literature** — genuinely beyond Klein-Metsch, whose q=5 bound is only >= 28 | cite Klein-Metsch 2005 Thm 1.3 as the bound we improve; note 28 is exactly the value De Winter/Cimráková-Fack realise in **Q(4,5)**, so the q=5 gap is a nice contrast, not a conflict |
| tau(W(3,7)) in {53,54,55} / = 55 | **NOT in literature** | closest: Cimráková-Fack 2005 (54 in Q(4,7), 52 excluded in Q(4,7)) — must be described as Q(4,q)-only |
| lower bound beating Klein-Metsch for general odd q | **NOT in literature** | would be the strongest novel item |
| 50,700 blocking sets of size 29 in W(3,5) | **NOT in literature** | nothing comparable exists; but see q=3 uniqueness above |

Positioning advice: the q=3 theorem and the q^2+q-1 construction should be presented as
**known (Govaerts 2003)**, with our contribution being (a) the exact value at q=5, (b) the exact
value at q=7 if obtained, (c) the census/classification at q=5, (d) any general-q bound
improvement. Do **not** claim the q^2+q-1 construction or tau(W(3,3))=11 as new.

---

## Sources consulted / not reachable

Read in full text (via pdftotext, scratch copy outside the repo):
* P. Govaerts, PhD thesis, Ghent University 2003 — https://cage.ugent.be/geometry/Theses/60/govaerts.pdf
* A. Klein, K. Metsch, IIG 1 (2005) 19-34 — https://msp.org/iig/2005/1-1/iig-v1-n1-p02-s.pdf
* M. Cimráková, V. Fack, DMTCS Proc. AE (2005) 299-302 — https://inria.hal.science/hal-01184455
* J. De Beule, PhD thesis, Ghent University — https://cage.ugent.be/~jdebeule/phdthesis.pdf

Not reached (paywalled / no HTML full text), so not verified:
* J. Eisfeld, L. Storme, T. Szőnyi, P. Sziklai, "Covers and blocking sets of classical
  generalized quadrangles", Discrete Math. 238 (2001) 35-51 — quoted only second-hand through
  Govaerts' thesis and Klein-Metsch.
* K. Metsch, "Blocking sets in projective spaces and polar spaces", J. Geom. 76 (2003) 216-232
  (survey) — paywalled; could not check for a W(3,q) table.
* De Beule & Storme (eds.), "Current Research Topics in Galois Geometry" (2011), chapter on
  blocking sets in polar spaces — not checked; a possible place a W(3,q) status table could hide.
* S. De Winter's original Q(4,5) construction paper (ref. [7] of Cimráková-Fack) — not identified.

Bottom line: the only hard novelty found is (i) exact tau(W(3,5)) = 29 and (ii) exact
tau(W(3,7)) if we get it, (iii) the q=5 census. Everything else in our package is in
Govaerts 2003 / Eisfeld et al. 2001 / Klein-Metsch 2005.
