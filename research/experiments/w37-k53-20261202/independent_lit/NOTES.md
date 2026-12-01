# Independent literature check: tau(W(3,q)), status of q=7

Scope: two previously-unchecked paywalled sources, plus a sweep for any table recording
tau(W(3,q)) or "smallest blocking set of W(3,q)". Accessed 2026-12-02.
All PDFs were fetched to a temp dir outside the repo; only these notes are stored.

## 1. Metsch 2003 survey — title CORRECTED

- **Actual title: "Blocking sets in projective spaces and polar spaces"** (NOT "On the number
  of blocking sets of finite projective spaces" — that title does not appear to exist).
- Klaus Metsch, *Journal of Geometry* **76** (2003) 216-232.
- https://link.springer.com/article/10.1007/s00022-003-1699-6
- Paywalled (Springer idp redirect; link-hkg mirror returns login HTML). Full text not obtained.

What is verifiable about its content/scope:
- Semantic Scholar abstract: "The cardinality of a smallest set of t-subspaces of the finite
  projective spaces PG(n,q) such that every s-subspace is incident with at least one element
  of T, where 0 <= t < s <= n, is studied."
- Publisher/PDF snippet: "In Section 2 we survey all known results of the main problem for
  projective spaces PG(d, q). As we shall see, this problem is solved for only very
  restrictive parameters d, s, t." ... "Here the case of projective planes plays a particular
  role, which will not be covered in this paper." ... "We give some recent and prove some new
  result on generating m-blocking sets in Section 4."

Assessment: the survey's main problem is the PG(d,q) covering problem (t-subspaces vs
s-subspaces) plus generating m-blocking sets. It is *not* a status table for tau(W(3,q)).
**No statement about W(3,q) or tau was found in the accessible portions.**

## 2. Nova 2011 "Current Research Topics in Galois Geometry" — chapter located, PDF dead

- Chapter: **J. De Beule, "Substructures of finite classical polar spaces"**, in *Current
  Research Topics in Galois Geometry*, eds. J. De Beule & L. Storme, Mathematics Research
  Developments, Nova Science Publ., chapter 2, pp. 35-61 (2012 imprint; often cited 2011).
- Book: https://novapublishers.com/shop/current-research-topics-in-galois-geometry/
- Author's own listing: https://cage.ugent.be/~jdebeule/publications.html
- Record: https://biblio.ugent.be/publication/6717190
- Preprint link listed by the author (`.../postprints/DBKM_NOVA2012.pdf`) is **404** — removed
  from the server. ResearchGate copies return HTTP 403. Full text not obtained.

Scope (from publisher + abstract): "We survey results and particular facts about (partial)
ovoids, (partial) spreads, m-systems, m-ovoids, covers and blocking sets in finite classical
polar spaces." So the chapter *does* cover blocking sets in polar spaces and is the single
most likely place for such a status table — but I could not read the table. **Unverified.**

Citing evidence that the chapter is the canonical pointer for polar-space status, and that
the blockers' own surveys defer to it rather than tabulating tau:
> "Q+(2n+1,q) is not solved in general. For an up-to-date overview of the known cases, we
> refer to the chapter Substructures of finite classical polar spaces in ..."
(from a De Beule survey, "Blocking sets in finite projective spaces and coding theory")

## 3. Klein & Metsch 2005 — PRIMARY SOURCE obtained (open access)

- A. Klein, K. Metsch, "New results on covers and partial spreads of polar spaces",
  *Innovations in Incidence Geometry* **1** (2005) 19-37.
- https://msp.org/iig/2005/1-1/iig-v1-n1-p02-s.pdf (open)

Verbatim, Theorem 1.3:
> "Theorem 1.3. Let q be odd. Then a blocking set of W(3, q) contains at least
> q^2 - q - 3/2 + sqrt(8q^2 + 20q + 25)/2 points."

Verbatim, following paragraph:
> "The bound in Theorem 1.3 is of size q^2 + (sqrt2 - 1)q, which is a significant improvement
> in comparison with the bound of size q^2 + (1/3)q proven in [5]. We recall that W(3, q),
> q even, has an ovoid, which is a blocking set of size q^2 + 1. The smallest known blocking
> set of W(3, q), when q is odd, has size q^2 + q - 1 and was found by Govaerts in [6]."

Key negative: the paper contains **no table**, and **no occurrence of q = 3, 5 or 7** anywhere
in the text (grepped). Purely general in q. It states no exact value for any q.

## 4. Govaerts 2003 PhD thesis — PRIMARY, contains the q=3 exact value

- P. Govaerts, *Classifications of blocking set related structures in Galois geometries*,
  PhD thesis, Ghent University, 2003. https://cage.ugent.be/geometry/Theses/60/govaerts.pdf

Verbatim, Theorem 5.5.1:
> "Theorem 5.5.1 A blocking set B of W3(3) has size at least 11. If |B| = 11, then there
> exist two points P and Q on W3(3), P not~ Q, such that B consists of, see also Figure 5.3,
> - the points of P^perp \ (Q^perp union {P}), and
> - the points of {P,Q}^{perp perp} \ {P}."

Verbatim, Theorem 5.5.2 (the construction):
> "Theorem 5.5.2 The symplectic space W2n+1(q) has a blocking set of size q^{n+1}+q^n-q^{n-1}."

Verbatim, Remark 5.5.3(1):
> "We are now investigating whether, in the case q = 3, this blocking set is the smallest
> blocking set of W2n+1(q)."

Verbatim, Theorem 5.5.4 (Eisfeld et al. [49] = the weaker earlier bound):
> "If B is a blocking set of W3(q), q odd, then |B| > q^2 + 1 + (q-1)/3."

Also records (Remark 5.5.3(3)): "the minimal blocking sets of size 12 of W3(3) are always the
known example ... they are a set P^perp \ {P} for some point P".

Assessment: exact value recorded for **q=3 only (=11)**; the thesis explicitly frames the
general sharpness as under investigation. **No q=5 and no q=7 value.** Confirms provenance:
construction q^2+q-1 is Govaerts [6] in Klein-Metsch.

## 5. Metsch, "Small point sets that meet all generators of W(2n+1,q)" — a SECOND, weaker bound

- Des. Codes Cryptogr. (cited as "to appear" in De Beule's 2005-era thesis). Distinct from the
  2003 J. Geom. survey (De Beule's ref [70]).
- Verbatim via De Beule's thesis, Theorem 3.4.1 / Stelling A.3.11:
> "Every set of points of W(2n+1, q) that meets all generators has at least q^{n+1} + q^{n-1}
> points. Equality can only occur for even q..."
  For n=1 this is q^2+1 — weaker than Klein-Metsch's q^2+(sqrt2-1)q.
- De Beule's thesis adds, verbatim: "The lower bound achieved in [70] is improved in [45]
  [Govaerts 2003], using an inductive argument and a result from [42]. ... The question whether
  the lower bound is sharp remains open however."

## 6. Serdica 2008 survey — tables exist but only for ovoids/spreads

- J. De Beule, A. Klein, K. Metsch, L. Storme, "Partial ovoids and partial spreads of classical
  finite polar spaces", Serdica Math. J. **34** (2008) 689-714.
  http://www.math.bas.bg/serdica/2008/2008-689-714.pdf (open)
- Contains an ovoid/spread existence table (e.g. "W(3,q)  q even: Yes  [44]") — **not** a
  table of minimum blocking set sizes. No tau values.

## Summary table

| Source | Year | Records exact tau(W(3,q))? | Better lower bound than K-M 2005? |
|---|---|---|---|
| Metsch, J. Geom. 76 | 2003 | no (unverified, paywalled) | no |
| Nova chapter, De Beule | 2011/12 | **unverified — PDF dead** | unverified |
| Klein-Metsch, IIG 1 | 2005 | no (general q only) | it *is* the bound |
| Govaerts thesis | 2003 | q=3 only (11) | no (weaker) |
| Metsch, DCC (W(2n+1,q)) | ~2005 | no | no (q^2+1 for n=1) |
| Serdica survey | 2008 | no | no |

NOT RECORDED (as far as found): no source in this pass states tau(W(3,7)) = 53, 54 or 55, nor
any lower bound for W(3,7) stronger than Klein-Metsch 2005 Thm 1.3 (which yields 53). No
table of minimum blocking set sizes for W(3,q), q small, was located in any accessible text.

RISK: our claim "tau(W(3,7)) >= 53 is the best known lower bound" may duplicate
Klein-Metsch 2005 Thm 1.3 (we would be re-deriving/instantiating, not originating, the bound
for q=7). The q=3 value 11 must be attributed to Govaerts 2003 Thm 5.5.1, not treated as new.
Residual risk: De Beule's Nova chapter (ch. 2, pp. 35-61) remains UNREAD — it is the one place
a q=7 status table could still hide.
