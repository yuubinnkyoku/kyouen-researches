# The spread-resolution formulation of the m-ovoid condition on W(3,q)

**Experiment:** `research/experiments/w37-spread-resolution-theory-20261204/`
**Date of search:** 2026-12-04 (UTC)
**Scope:** literature + theory check of one reformulation, namely

> **R(m):** choose `m` of the `q+1` points on each of the `q²+1` lines of a fixed spread `S` of `W(3,q)`,
> such that every one of the remaining `q²(q+1)` totally isotropic lines also carries exactly `m` chosen points.

This is a *lossless* reformulation of "`m`-ovoid of `W(3,q)`" (a spread consists of isotropic lines, so
"every line has `m` points" ⇒ "every spread line has `m` points"; conversely the 50 spread lines plus the
350 remaining lines are all 400 lines). Verified numerically for `q = 7`:
50 + 350 = 400 (see §6 and `spread_resolution_probe.out.json`).

**Companion artifacts in this directory**

| file | what it is | runtime |
|---|---|---|
| `spread_resolution_probe.py` / `.out.json` | builds `W(3,7)`, a spread of 50 lines, the 400×400 incidence system; measures what the reformulation does and does not cut | 2-5 s |
| `incidence_kernel_probe.py` / `.out.json` | proves `ker(incidence) =` the `−(q+1)`-eigenspace of the collinearity graph | ≈3 s |
| `scratch/` | `pdftotext` conversions of the consulted sources (the PDFs themselves were dropped from the checkout as duplicates of ones already in the repo or re-fetchable by arXiv id; `*.txt` are verbatim conversions) | — |

**Reading conventions.** "read" below means I obtained the text and quote from it; quotes are pinned to
section/theorem numbers rather than page numbers, because the conversions I worked from (author preprints,
arXiv PDFs) do not give reliable page boundaries. Where `pdftotext` lost a superscript
(`2^{(q²+1)/2}`, `½(q+1)`) I give a cleaned transcription *and* the raw line, flagged. Anything I could not
read is marked **UNVERIFIED** or listed in §9, and no claim rests on it.

---

## 0. Two traps that govern every answer below

**Trap 1 (the duality).** `W(3,q)` and `Q(4,q)` are point/line dual, but for `q` odd they are **not
isomorphic**; the literature's strongest statements about `Q(4,q)` therefore say nothing about `W(3,q)`.
Verbatim, Cossidente–Marino–Pavese–Smaldore, *On regular systems of finite classical polar spaces*,
European J. Combin. **100** (2022) 103439, arXiv:2103.09336, §"m-regular systems of rank two":

> "The generalized quadrangle W(3,q) is self–dual if and only if q is even. Hence, when q is even m–ovoids
> and m–regular systems of W(3,q) (or Q(4,q)) are equivalent objects."

At `q = 7` this is *the* decisive caveat: a 3-ovoid of `Q(4,7)` **exists** (§2.3), a 3-ovoid of `W(3,7)` is
**open** (§2). "3-ovoid of `W(3,7)`" and "3-ovoid of `Q(4,7)`" are different questions.

**Trap 2 (the word "transversal").** In `PG(3,q)`/GQ language a *transversal* is a **line**, not a point set.
Verbatim, arXiv:1704.06024 (*Ovoidal fibrations in PG(3,q), q even*), §1:

> "It is easy to see that any three mutually skew lines in PG(3,q) have exactly q+1 transversals (lines
> meeting each of the three given lines). Such a set of q+1 transversals is called a regulus in PG(3,q)."

So "transversal of a spread" already means "a line meeting every member of the spread". A point set meeting
every member of a spread in `m` points must **not** be called a transversal of the spread in a paper.
"Spread resolution" is likewise **not** an established term in this literature (no occurrence found; §1.5).

---

## 1. Question 1 — is the "spread resolution" viewpoint already in the m-ovoid literature?

**Answer: partially, and in a much weaker form than (R(m)).** Three things *are* in print:

### 1.1 The summary, before the evidence

1. the trivial half — an ovoid/`m`-ovoid meets each line of a spread in `m` points;
2. one genuine **spread-resolution proof**, used as an *existence* engine, and it is structurally confined to
   `m = (q+1)/2` (§1.2);
3. the **dual** notion, where "meets every spread in a constant number of lines" is a *named and much
   studied* object: **Cameron–Liebler line classes** (§1.3).

What is **not** in print (search verdict, §1.5): the specific lossless formulation (R(m)) — "fix one spread,
require `m` on its lines **and** `m` on all remaining lines" — as a *technique* for search or for
non-existence, for any `m ∉ {1, (q+1)/2}`. I found no paper that states it, uses it, or names it.

### 1.2 The one published spread-resolution proof — and why it stops at m = (q+1)/2

**A. Cossidente, C. Culbert, G. L. Ebert, G. Marino, *On m-ovoids of W₃(q)*, Finite Fields Appl. **14**
(2008) 76–84, DOI `10.1016/j.ffa.2006.04.001`** [read: author preprint `movoids_sub.pdf`, via the text
conversion in `research/experiments/w37-movoid-literature-20261204/scratch/`].

Definition (§2, verbatim):

> "A spread S of Σ will be called polarity–paired with respect to δ provided S consists of ½(q²+1)
> δ−conjugate skew pairs of lines. That is, S is left invariant by δ, but δ fixes no line of S and hence S
> contains no totally isotropic lines."

**Theorem 2.1** (verbatim; the raw `pdftotext` line is
`polarity δ gives rise to 2(q +1)/2 21 (q + 1)–ovoids of W3 (q)`, i.e. the superscripts
`2^{(q²+1)/2}` and `½` are lost):

> "A polarity–paired spread S of Σ with respect to a symplectic polarity δ gives rise to 2^{(q²+1)/2}
> ½(q+1)–ovoids of W₃(q) (hemisystems of Q(4,q))."

**Proof** (verbatim — *this is the spread-resolution argument, and it is the only complete one I found*):

> "Since S is polarity–paired, we can express S as a union of ½(q²+1) conjugate skew pairs of lines. Let H be
> a subset of S of size ½(q²+1) obtained by selecting one line from each of these conjugate skew pairs, and let
> O denote the set of points covered by the lines in H. Thus there are 2^{(q²+1)/2} ways of constructing O. …
> We claim that O is a ½(q+1)–ovoid of W₃(q).
> Let r be any totally isotropic line of δ. Then r is not in the spread S, and hence meets q+1 lines of S in
> one point each. But if r meets the spread line ℓ, then r necessarily meets ℓ^⊥ as well. Since {ℓ, ℓ^⊥} is
> one of the conjugate skew pairs comprising S, precisely one of these spread lines is in the subset H. Thus r
> meets O in exactly ½(q+1) points, proving the result."

Read as a spread resolution, this is: the resolution is by **pairs** `{ℓ, ℓ^⊥}` of spread lines, the choice is
**all-or-nothing per pair**, and the verification is a **fixed-point-free involution on the `q+1` spread lines
that `r` meets**, which forces exactly half of them to be chosen. Consequently:

> **the resolution implemented in print is the *saturated* end of the spectrum — the chosen set meets each
> spread line in `0` or in `q+1` points — and it necessarily produces `m = (q+1)/2` and nothing else.**
> At `q = 7` that is `m = 4`, not `m = 3`.

The "3 of 8" regime of (R(m)) — a genuine partial selection on each spread line — is not touched by this
technique at all. (Arithmetic check: choosing `½(q²+1)` of the `q²+1` spread lines and taking their full point
sets gives `½(q²+1)(q+1) = ½(q+1)(q²+1)` points, i.e. `m = ½(q+1)`; for `q = 7`, 25 lines × 8 = 200 = 4·50.)

### 1.3 The dual "spread-transversal" notion is a named theory: Cameron–Liebler line classes

**J. Bamberg, M. Law, T. Penttila, *Tight sets and m-ovoids of generalised quadrangles*, Combinatorica **29**
(2009) 1–17, DOI `10.1007/s00493-009-2179-x`** [read: author preprint, `cage.ugent.be/~bamberg/`], §4,
verbatim:

> "A Cameron-Liebler line class of PG(3,q) with parameter x is a set L of lines of PG(3,q) that shares
> precisely x lines with each spread of PG(3,q) (see [4])."

> "**Corollary 4.11.** A Cameron-Liebler line class L in PG(3,q) with parameter x gives an x-tight set of
> Q(4,q)."
> "**Proof.** First note that every spread of W(3,q) is a spread of PG(3,q). The set of lines of L in W(3,q)
> meets each spread of W(3,q) in x lines and so is an x-tight set of Q(4,q)."

(BLP's `[4]` is Bruen–Drudge, *The construction of Cameron–Liebler line classes in PG(3,q)*, Finite Fields
Appl.; the notion goes back to Cameron–Liebler 1982.)

This is *precisely* the reformulation (R(m)) with points replaced by lines and one spread replaced by all
spreads — and it is a mature theory (see also arXiv:2006.16352, arXiv:2110.09330, arXiv:2002.02700 for the
standard phrasing "a set of lines … meeting every spread in exactly x lines"). So:

> In the **line** world, "meets every spread in a constant number" is a *definition*. In the **point** world
> the same sentence is only used spread-by-spread and only for `m=1` or `m=(q+1)/2`.

### 1.4 The dual spread resolution used as a construction (BLP Theorem 6.1)

BLP §6, verbatim:

> "**Theorem 6.1.** Let Π be a partition of the lines of Q(4,q) into reguli, which is closed under the taking
> of opposite reguli. Then q is odd and 2^{(q²+1)/2} hemisystems of lines of Q(4,q) (and so the same number of
> hemisystems of points of W(3,q)) arise, by taking one regulus from each of the regulus–opposite regulus
> pairs in Π, and forming the union of these chosen reguli."

and the dictionary sentence that ties it to CCEM, §6, verbatim:

> "We should also mention a connection here with a "symplectic polarity paired spread" in the work of
> Cossidente, Culbert, Ebert, and Marino [6]. A symplectic polarity paired spread corresponds to an ovoid of
> the Klein quadric under the Klein correspondence on which a reflection acts fixed-point-freely. The polars of
> the lines spanned by the orbits are then a set of (q²+1)/2 hyperbolic quadric 3-spaces of the Q(4,q) on the
> axis of the reflection, pairwise meeting in conic planes (and conversely). The reguli of these hyperbolic
> quadrics are then a partition of the lines of Q(4,q) into regulus–opposite regulus pairs (and conversely)."

This is the same mechanism in the dual world: a resolution (of the *line* set of `Q(4,q)`) into
polar-paired classes, one choice per pair, `(q+1)/2` forced. Again it yields `m = (q+1)/2` only.

### 1.5 Search terms tried, and the verdict

Terms searched (web search: 20+ distinct queries; arXiv API abstract search for `"m-ovoid"` → 18 papers;
arXiv API for `"3-ovoid"` / `"W(3,7)"` → **1** paper, *The m-ovoids of W(5,2)*; full-text `grep` of 16
downloaded papers): `"m-ovoid" "W(3,q)"`, `spread transversal`, `"spread resolution"`,
`"transversal of a spread"`, `Cossidente ovoid spread`, `Bamberg Law Penttila m-ovoids`,
`"m-ovoids of generalised quadrangles"`, `hemisystem spread`, `"2-ovoid spread"`, `translation ovoid`,
`EggOne software`.

| search term | outcome |
|---|---|
| `"spread resolution"` | **no hits in this sense**; not an established term. |
| `translation ovoid` | a *different* notion: an ovoid with a group of elations fixing the lines through a point. Verbatim, I. Bloemen, *Translation ovoids of generalized quadrangles and hexagons* (`cage.ugent.be/~hvm/artikels/66.pdf`): "…ovoid O is a translation ovoid with respect to the point x if O is a translation ovoid with respect to the flag {x,M}, for each line M through x." **Unrelated** to (R(m)). |
| `EggOne` | **not found.** No finite-geometry software of that name surfaced. The actual tools in use in this literature are **Magma** (on which CCEM's `q = 7` runs were done) and **FinInG** (GAP package, `cage.ugent.be/geometry/fining/`). Marked **UNVERIFIED** that no such package exists — I simply could not find it. |
| `"m-ovoid" + "spread"` | hits are all of one of the two types in §1.2/§1.3; none states (R(m)). |

---

## 2. Question 2 — is a 3-ovoid of W(3,7) stated as OPEN, NON-EXISTENT, or EXISTENT?

### 2.1 Answer: **OPEN**, with a published *conjecture* that the answer is NO.

This is stated, in one paragraph, in the paper that also constructed the `q = 5` case.

**Bamberg–Law–Penttila 2009, §9 ("Open problems and conjectures"), verbatim:**

> "In this paper, we have constructed m-ovoids for W(3,q), q odd for all possible even integers m, but for odd
> m, the situation is unclear. The dual of a hemisystem of lines of Q(4,5) is a 3-ovoid of W(3,5), which we
> constructed in Section 6. **We conjecture that 3-ovoids of W(3,q) do not exist in larger characteristic.**"

> "**Question 9.1.** Is there a 3-ovoid of W(3,q) for q an odd prime power greater than 5?"

`q = 7` is an odd prime power greater than 5, so Question 9.1 *is* the repository's question Q9.1 at `q = 7`.
The same paper's companion question (verbatim):

> "**Question 9.3.** (a) For what values of m do m-ovoids of W(3,q) exist? (b) For what values of m do
> m-ovoids of Q(4,q) exist?"

So: **conjectured NO, not proved either way, and not conjectured YES by anyone I could find.**

### 2.2 Independent 2019–2020 restatement of the same gap

**T. Feng, Y. Wang, Q. Xiang, *On m-ovoids of symplectic polar spaces*, J. Combin. Theory Ser. A **175**
(2020) 105279, DOI `10.1016/j.jcta.2020.105279`, arXiv:1909.07954** [read: arXiv PDF], §1, verbatim
(the "p 2+1" is a lost `(p+1)/2` superscript; `[7]` = CCEM 2008):

> "We start with W(3,p^e): When p is odd, there are no ovoids in W(3,p^e), cf. [19]; but there is a partition
> of W(3,p^e) into 2-ovoids, so there exists an m-ovoid in W(3,p^e) for each even positive integer m, cf. [4];
> moreover Cossidente et al. gave a construction of ((p+1)/2)-ovoids in W(3,p^e) when p is odd in [7]."

> "As can be seen from the above summary there has been very little work on m-ovoids [in symplectic spaces]"

— i.e. as of 2020 the full list of published `m` for `W(3,q)`, `q` odd, is still `{even m}` ∪ `{(q+1)/2}`,
and nothing is added later that I could find.

Also (same paper) the explicit statement of the general openness, verbatim:

> "In sharp contrast, the existence problem for m-ovoids with m ≥ 2 is wide open."

### 2.3 The `Q(4,7)` trap, spelled out (so that it is never quoted for `W(3,7)`)

**BLP 2009, §8, Example 5, verbatim:**

> "For q = 7, let Q⁻ be a 3-dimensional elliptic quadric embedded in Q(4,7) as a hyperplane section. Then the
> stabiliser in PGO(5,7) of Q⁻ has two conjugacy classes of subgroups of order 96 with orbits on the points of
> Q(4,7) of lengths {2, 6, 8, 24⁴, 48⁶}. These subgroups are isomorphic to C2⁴⋊(C2×C2), and exactly one of them
> has orbits on lines of Q(4,7) of lengths {16, 48², 96³}. The union of a particular choice of orbits on points
> of this subgroup of lengths 6, 24, 24, 48, 48 is a 3-ovoid of Q(4,7)."
>
> *(superscripts restored: the raw text conversion reads "C24 o (C2 × C2)" and "244 , 486".)*

Size check: `6+24+24+48+48 = 150 = 3·(7²+1)` ✓ — but this is a **3-ovoid of `Q(4,7)`**, i.e. 150 points with
3 per line *of the parabolic quadric*. In the `W(3,7)` dictionary it is a **3-cover of lines**, not a
3-ovoid of points. Independent confirmation that `m=3` is abundant on the `Q(4)` side:

**T. Feng, K. Momihara, Q. Xiang, *A family of m-ovoids of parabolic quadrics*, J. Combin. Theory Ser. A
**140** (2016) 97–111, DOI `10.1016/j.jcta.2016.01.002`, arXiv:1509.00550**, abstract, verbatim:

> "We construct a family of (q−1)/2-ovoids of Q(4,q), the parabolic quadric of PG(4,q), for q ≡ 3 (mod 4).
> The existence of (q−1)/2-ovoids of Q(4,q) was only known for q = 3, 7, or 11. Our construction provides the
> first infinite family of (q−1)/2-ovoids of Q(4,q)."

At `q = 7` this is `m = 3` — an **infinite family of 3-ovoids of `Q(4,7)`**, in the *dual* GQ. BLP's Table 1
is a table of **m-ovoids of `Q(4,q)`** (its `q = 7` row reads "known m: 1, 3, 4, 5, 7 / unknown m: 2, 6") and
must never be cited for `W(3,7)`.

### 2.4 Coverage of the "OPEN" verdict (so the claim is falsifiable)

* the full citation list of BLP 2009 via Semantic Scholar: **57 citing works**, years up to 2027, title-scanned
  (`scratch/s2_cit.json`); none is about `W(3,7)` 3-ovoids.
* arXiv abstract search `all:"m-ovoid"`: **18** papers, all listed and screened; none on `W(3,7)` at `m=3`.
* arXiv search `all:"3-ovoid" OR all:"W(3,7)"`: **1** hit (*The m-ovoids of W(5,2)*, Ceria–Pavese,
  arXiv:2207.01128) — a rank-3, `q = 2` classification.
* full-text `grep` for `3-ovoid` / `W(3,7)` / `W₃(7)` across 16 downloaded papers: only B+KLP 2007 and BLP 2009
  contain the strings, and every occurrence is about `W(5,2)`, `W(5,3)`, or `Q(4,7)` (§4.2).
* web search on ~8 phrasings of `"3-ovoid" "W(3,7)"` etc.
* **Not covered:** Google Scholar, MathSciNet, zbMATH, and paywalled full texts without an author copy (§9).

---

## 3. Question 3 — do published necessary conditions on m exclude m = 3 at q = 7?

### 3.1 Answer: **No.** Every published necessary condition that actually applies to `W(3,q)` is passed by
`(m,q) = (3,7)`; the strong conditions in the literature either need rank `r ≥ 3` or are about
`H(3,q²)`/`Q⁻(5,q)`.

### 3.2 The complete list, with pass/fail at `m = 3`, `q = 7`

| # | necessary condition | source | applies to `W(3,q)`? | `m=3`, `q=7` |
|---|---|---|---|---|
| 1 | `m ∈ {0,1,…,q+1}` (integrality + size) | definition; `\|S\| = m(st+1)` (Thas 1989, Lemma 1, quoted in BLP §3) | yes | **passes** (`3 ∈ [0,8]`; `\|S\| = 150`) |
| 2 | `m ∉ {1, q}` for `q` odd (no ovoids, no complements) | Thas, *Ovoids and spreads of finite classical polar spaces*, Geom. Dedicata **10** (1981); quoted verbatim in BLP §3 as "It is well-known that there are no 1-ovoids of W(3,q) for q odd (see [14] or [19])." | yes | **passes** (`3 ∉ {1,7}`; complement `8−3 = 5 ∉ {1,7}`) |
| 3 | `m` and `q+1−m` stand or fall together | complement of an `m`-ovoid is a `(q+1−m)`-ovoid (BLP Lemma 3.1) | yes | **passes** (symmetric: `3 ↔ 5`) |
| 4 | `S` is a two-character set of type `(m(q+1)−q, m(q+1))` w.r.t. **planes** of `PG(3,q)` | BLP §4, verbatim: "Note that an m-ovoid of W(3,q) is a set of m(q²+1) points of PG(3,q) of type (m(q+1)−q, m(q+1)) with respect to planes." | yes | **passes** — and the parameter arithmetic is consistent for *every* `m` (§3.3) |
| 5 | eigenvalue condition: `1_S − (m/(q+1))·1` lies in the `−(q+1)`-eigenspace | BLP §4 machinery ("intriguing sets"); verified exactly here (§5.0) | yes | **passes** (it is an identity, not a constraint: it holds for every `m`) |
| 6 | lower bound on `m` for `Q⁻(2r+1,q)`, `W(2r−1,q)`, `H(2r,q²)` | J. De Beule, J. Mannaert, V. Smaldore, European J. Combin. **118** (2024) 103943, DOI `10.1016/j.ejc.2024.103943`, arXiv:2305.06285, **Theorem 1.1**: "Let q > 2 and r ≥ 3. …" | **no** — needs `r ≥ 3`; `W(3,q)` is `r = 2` | n/a |
| 7 | "`m ≥ (−3+√(9+4(q^r+q−2)))/(2(q−1))` if `P′_{r,e} = W(2r−1,q)` **and `r > 2`**" | J. Mannaert, PhD thesis (VUB 2025), Thm 9.1.2(2); and Remark 9.1.3, verbatim: "The lower bound on m in Table 9.1 is always greater than 1, except in the case W(2r−1,q), r = 2." | **no**, explicitly excluded | n/a |
| 8 | "`m log_p(2r+2+p) < (r−1)/(p−1)` ⇒ no `m`-ovoid" | J. Bamberg, A. Bishnoi, F. Ihringer, A. Ravi, *New bounds and constructions for large partial m-ovoids and related structures*, arXiv:2406.03043v3 (2026), **Corollary 1.2** | formally yes (any rank) | **vacuous** — see below |
| 9 | "for odd `q`, an `m`-regular system of `H(3,q²)` needs `m = (q+1)/2`" | Segre 1965; quoted verbatim by DMS 2024 §1: "Segre showed that when q is odd, such an m-regular system can only exist if m = (q+1)/2, and called it a hemisystem." | **no** — this is `H(3,q²)` ≅ dual `Q⁻(5,q)`, not `W(3,q)` | n/a |
| 10 | parity / mod-2 obstruction | — (no such published condition; the mod-2 relaxation is checked here in §5.2(d)) | n/a | **passes** (consistent, nullity 175) |

So `m = 3` at `q = 7` passes 1,2,3,4,5,10 and is untouched by 6,7,8,9.

### 3.3 Why condition 4 (and every parameter-only condition) is automatically satisfied

For an `m`-ovoid of `W(3,7)`, the plane-intersection numbers would be `a = m(q+1)−q = 17` and `b = m(q+1) = 24`,
with `k = |S| = 150`. The counts of planes of each type are then forced by the two moments:

`N_b = (q²+1)(q+1−m) = 250`, `N_a = m(q²+1) = 150`, and `17·150 + 24·250 = 8550 = 150·57` (57 planes per point).

Both are **integers, for every `m ∈ {0,…,q+1}`** (verified exhaustively for `q = 7` in
`spread_resolution_probe.out.json → two_character_set_parameters`). Hence no divisibility, two-weight-code,
or parameter-arithmetic argument can single out `m = 3`. (Cross-check with the repo's earlier finding that the
type `(17,24)` is *realised* by genuine point sets — unions of 3 Singer elliptic quadrics — in `PG(3,7)`.)

### 3.4 Condition 8 is vacuous at rank 2 (worth recording, because it looks applicable)

arXiv:2406.03043v3, Corollary 1.2 verbatim:

> "**Corollary 1.2.** An m-ovoid in a finite classical polar space of rank r over a finite field of
> characteristic p does not exist if m log_p(2r+2+p) < (r−1)/(p−1)."

and the authors' own scope remark, verbatim:

> "We note that the results of [6], [19], and [27] on the non-existence of m-ovoids only apply to the polar
> spaces Q⁻(2r+1,q), W(2r−1,q) and H(2r,q²). In contrast, the bound in Corollary 1.2 applies to all finite
> classical polar spaces, thus proving the non-existence of m-ovoids in all polar spaces of large rank."

**At `r = 2` the inequality can never hold.** The right side is `1/(p−1) ≤ 1` and the left side is
`m·log_p(6+p) ≥ log_p(6+p) > 1` for every `p ≥ 2` and every `m ≥ 1`. At `(r,p,m) = (2,7,3)`:
`3·log_7(13) = 3.954` vs `1/6 = 0.1667` — off by a factor of ~24. So Corollary 1.2 excludes nothing in any
generalised quadrangle (`r = 2`), in particular not `m = 3, q = 7`. This is consistent, since at `q` even
`W(3,q)` *does* have 1-ovoids and the bound must not exclude them (`p = 2, r = 2, m = 1`: `3 < 1` is false).

---

## 4. Question 4 — is there a published algorithmic/computer search for m-ovoids of W(3,7) at m = 3?

### 4.1 Answer: **No.** There is no published search at `m = 3` for `W(3,7)` in any scope — not exhaustive,
not symmetry-restricted, not heuristic.

### 4.2 What *is* published, with exact scope

| search | space | `m` | scope reported | quote |
|---|---|---|---|---|
| Bamberg–Kelly–Law–Penttila 2007, §7.1 | `W(3,3)` | all | exhaustive | "Moreover, it has been shown recently by computer that **the only m-ovoid of W(3,3) is the 2-ovoid** constructed in [2]." |
| B+KLP 2007, §7.1 (same paragraph) | `W(3,7)` | — | **about tight sets, not m-ovoids** | "In the last section of [2], there were descriptions of some computer results in W(3,7) where there are **partitions of the set of points of W(3,7) into tight sets**." |
| CCEM 2008, §2 | `W(3,7)` | **4** | **"extensive (but not exhaustive)"** | "Starting with the Hall spread of PG(3,7), **extensive (but not exhaustive) searching with Magma [7] found 4–ovoids** with stabilizers of orders 1, 2, 3, 4 and 6. For the other symplectically–paired spreads of PG(3,7), random searching found 4–ovoids with stabilizers only of size 1 or 2." |
| CCEM 2008, §2 (preceding sentence) | `W(3,7)` | 4 | 2²⁵ per spread, 4 inequivalent spreads | "For q = 7, Theorems 2.2 and 2.7 allow us to work with the Hall spread, the regular nearfield spread, a non–nearfield André spread of index 3, and the "special" transitive spread of Σ. These symplectically–paired spreads are mutually inequivalent, and each spread yields 2²⁵ 4–ovoids of W₃(7)." |
| CCEM 2008, §2 | `W(3,5)` | 3 | 2¹³ constructed, 16 classes under `G` | "For q = 5, the Hall spread of Σ yields 2¹³ 3–ovoids of W₃(5) as above. Magma [7] computations show that under the group G one obtains 16 projectively distinct 3–ovoids …" |
| Ceria–Pavese 2022, arXiv:2207.01128 | `W(5,2)` | all | **exhaustive classification** | "a computer classification of the m-ovoids of W(5, 2) is acquired. It turns out that W(5, 2) has m-ovoids if and only if m = 3 and that there are exactly three pairwise non-isomorphic examples." |
| B+KLP 2007, §7 | `W(5,2)`, `W(5,3)` | 3 | computer | "By computer, we have classified the proper m-ovoids of W(5,2) which turn out to be 3-ovoids or complements thereof. In fact, there are 13,384 of these 3-ovoids …" |

**Scope summary.** The only *exhaustive* classifications of m-ovoids anywhere in this family are
`W(3,3)` (all `m`), `W(5,2)` (all `m`, 13,384 3-ovoids), and the complete classifications of hemisystems of
the two flock GQ(5²,5) (Arnold–Penttila–others, arXiv:1012.3819). **None of them is `W(3,7)`, and none is a
symplectic GQ at `m = 3` with `q = 7`.** For `W(3,7)` in print there is only the *non-exhaustive* `m = 4`
search of CCEM.

**Consequence for the repository.** A negative result at `W(3,7)`, `m = 3` — even a machine-checkable
exhaustive one — would be **new to the literature** and is not pre-empted by, and does not contradict, anything
published. The genre precedent in the same projective space is Chan–Davis–Jedwab, *On the non-existence of a
projective (75,4,12,5) set in PG(3,7)*, J. Geom. **97** (2010) 29–44 (**not read**; bibliographic only).

---

## 5. What a spread resolution can and cannot prove

### 5.0 The reformulation, in exact linear algebra (this is the useful form)

Let `M` be the `400 × 400` point/line incidence matrix of `W(3,7)` (rows = the 400 isotropic lines,
columns = the 400 points). Then, for `S ⊆ points`:

> `S` is an `m`-ovoid ⟺ `M x_S = m·1` ⟺ `x_S ∈ (m/8)·1 + K`, where `K = ker(M)`.

Multiplying by 8 and writing `u = 8x − m·1`, since `K` is a ℚ-vector space (`8K = K`):

> **`S` is an `m`-ovoid of `W(3,7)` ⟺ `K` contains a vector `u` with all entries in `{8−m, −m}`;
> then `S = {p : u_p = 8−m}`.**

The condition "every line has exactly `m` points" is **one** linear condition per line; (R(m)) is just the
same 400 conditions grouped as 50 + 350. Measured facts about `M` (this directory, residuals ≤ 3·10⁻¹⁵):

| quantity | value |
|---|---|
| `rank(M)` over `GF(p)`, `p = 2,3,5,7` | **225** (all four primes agree) |
| `nullity` = `dim K` | **175** |
| spectrum of the collinearity graph `SRG(400,56,6,8)` | `56¹, 6²²⁴, (−8)¹⁷⁵` |
| `K` vs the `−8`-eigenspace | **identical** (`max abs(M·E₋₈) = 3.1·10⁻¹⁵`; residual of `K` outside `E₋₈` = `2.3·10⁻¹⁵`) |

So the "3 of 8 on 50 lines, then 350 checks" picture is *the same object* as "a 0/1 point of a fixed coset of
a 175-dimensional rational subspace". That identity is the whole content of the reformulation, and it is what
makes the can/cannot statements below sharp.

### 5.1 What a spread resolution CAN do

1. **Certify existence cheaply.** To prove `W(3,7)` *has* a 3-ovoid one need only exhibit one; the spread
   resolution turns the certificate into 50 independent 3-subsets of the 8 points of each spread line, plus a
   350-line re-check. This is exactly how CCEM certify their `(q+1)/2`-ovoids (§1.2) and how the `q = 5` `m = 3` case is
   certified.
2. **Organise an exhaustive search with a real, quantifiable saving.** Requiring exactly `m` per spread line
   is satisfied *by construction*, so the branching drops from `2^400 ≈ 2.6·10¹²⁰` indicator vectors to
   `C(8,3)^50 ≈ 2.57·10⁸⁷` (an 88-digit integer; exact value in
   `spread_resolution_probe.out.json → counts`) — a factor of about `10³³`. That is a genuine but *modest*
   gain: `10⁸⁷` is still far out of reach, so the reformulation is not by itself a search strategy; it only
   becomes one in combination with symmetry reduction or with the 350 residual constraints used as pruning.
3. **Structure a construction.** This is where it has actually produced theorems: when the `m`-subset chosen
   on each spread line is forced by a *global* involution, the 350 remaining conditions hold for **all**
   choices at once, giving exponentially many ovoids (§1.2, §1.4).

### 5.2 What a spread resolution CANNOT do

**(a) It cannot support a linear, counting, averaging, spectral or Farkas argument.** For *every* `m`, the
uniform fractional point `x = (m/(q+1))·1 = (m/8)·1` satisfies **all 400** line equations *exactly*:
`M·((m/8)·1) = (m/8)·8·1 = m·1`, residual `0.0`, and it lies in `[0,1]^400`
(verified for `m = 0..8` in `spread_resolution_probe.out.json → real_relaxation_all_uniform_is_feasible`).
Hence:

> the real/LP relaxation of (R(m)) is **non-empty for every `m`**, so there is no Farkas certificate, no
> double-counting identity, no variance/Cauchy–Schwarz bound and no spectral gap argument that can exclude
> `m = 3`. Any such argument would have to be an infeasibility certificate for a system that is in fact
> feasible.

This also disposes of the tempting "count the ternary choices and show they cannot balance" route: the
balancing point `(3/8,…,3/8)` exists in the relaxation.

**(b) It cannot be reduced to a bounded number of spread lines — the residual constraints have no locality.**
Each of the 350 non-spread isotropic lines meets a spread line in **at most one** point (two distinct lines
meet in ≤ 1 point), so it meets **exactly 8 distinct** spread lines, once each — never 2 points on one line.
Measured (`q = 7`, all 400 lines, `spread_resolution_probe.out.json`):

| quantity | value |
|---|---|
| spread lines | 50 |
| non-spread isotropic lines | 350 |
| number of *distinct* spread lines met by a non-spread line | **8** (for all 350) |
| non-spread lines meeting a given spread line | **56** (for all 50) |
| non-spread lines meeting a given *pair* of spread lines | **8** (for all `C(50,2) = 1225` pairs) |

So the 350 constraints form a **2-(50, 8, 8) design** on the 50 spread lines (`b = 350`, `v = 50`, `k = 8`,
`r = 56`, `λ = 8`; `b·k = 350·8 = 2800 = v·r`). There is no "local gadget" of a few spread lines that already
forces a contradiction, and the constraint hypergraph is as symmetric as a design can be. Any obstruction
must be **global**.

**(c) It cannot supply a parameter-only obstruction.** See §3.3: `k = 150`, `a = 17`, `b = 24`, `N_a = 150`,
`N_b = 250` are all integral and moment-consistent for every `m`; the analogue for `m = 4` is
`k = 200, a = 25, b = 32, N_a = N_b = 200`. Parameter data cannot separate `m = 3` from `m = 2, 4`.

**(d) It cannot supply the obvious parity obstruction.** Since `3` is odd, a 3-ovoid of `W(3,7)` gives a
`0/1` vector with `M x ≡ 1 (mod 2)`. Measured (`spread_resolution_probe.out.json → gf2`):

| quantity | value |
|---|---|
| `rank_{GF(2)}(M)` | 225 |
| consistency of `M x = 1` over `GF(2)` | **consistent** |
| dimension of the solution space | **175** (so `2¹⁷⁵` "odd" sets) |

The only structural obstruction available at this level is that `𝟙ᵀM = 8·𝟙ᵀ ≡ 0 (mod 2)`, which would
require `𝟙·𝟙 = 400 ≡ 0 (mod 2)` — and it holds. So the mod-2 relaxation is consistent and hugely degenerate;
no parity argument bites. **This is the specific reason "a parity or counting obstruction on the 50 ternary
choices" cannot be manufactured from the line equations alone.**

**(e) It cannot reuse the `Q(4,7)` 3-ovoids.** `W(3,q)` is self-dual only for `q` even (§0), so the objects
do not transfer in either direction for `q = 7`.

### 5.3 So what *would* a non-existence proof have to look like?

By §5.0, Q9.1 at `q = 7` is exactly the following finite question:

> **Q9.1(7):** does the affine ℚ-subspace `(3/8)·1 + K ⊂ ℚ⁴⁰⁰` (`dim K = 175`) contain a `0/1` vector?
> (Any such vector automatically has exactly 150 ones, because summing all 400 equations gives
> `8·Σx = 3·400`.)
>
> Equivalently: does `K` contain a vector all of whose entries lie in `{−3, 5}`?

That is a question about a **specific 175-dimensional rational subspace and a two-level condition** — a
"does this subspace meet a combinatorial cube" question. Any proof must therefore be one of:

1. **An integrality/arithmetic obstruction.** Not linear consistency (already satisfied, §5.2(a),(d)), but an
   argument that uses `0/1`-ness in an essential way — e.g. a `p`-adic/divisibility statement about the
   coordinates of a two-level vector in `K`, or an exact-rational Gröbner basis / lattice argument
   (`K ∩ ℤ⁴⁰⁰` is a lattice; the question is whether it contains a vector in `{−3,5}⁴⁰⁰`).
2. **A structural classification.** Show that every `0/1` point of `(m/8)1 + K` for the *known* cases
   `m ∈ {2,4}` has a specific form, and that the form provably cannot be adapted to `m = 3`.
3. **An exhaustive but symmetry-reduced computation** — the only currently realistic route, and the one the
   repository is already pursuing (MILP/SAT/local search). Not a proof technique for general `q`.

**A genuinely illuminating consequence of the `{8−m, −m}` form** (my synthesis, not a quotation): the
hemisystem value `m = (q+1)/2` is *exactly* the value for which the required vector is **two-level with
symmetric levels** `{+4, −4}` (in general `{+(q+1)/2, −(q+1)/2}`, i.e. `±(q+1)/2`). That is the classical
Seidel / regular-two-graph setting (`±1` vectors in an eigenspace, switching classes). For `m = 3` the levels
are `{5, −3}`, ratio `−3/5`, which is **not** symmetric — so Seidel's switching theory, the standard tool for
`±1` eigenvectors, is structurally unavailable at `m = 3`. For `m = 2` the levels are `{6,−2}` (ratio `−1/3`),
also non-symmetric; correspondingly the published 2-ovoid constructions are not switching arguments either.
This matches the literature: the hemisystem case is the one with a real theory (the
Cameron–Liebler / Seidel / two-graph machinery, §1.3); the other values of `m` are handled ad hoc.

### 5.4 Does any known technique supply such an obstruction?

**No — and I checked the candidates explicitly.**

| candidate technique | verdict at `W(3,7)`, `m = 3` |
|---|---|
| LP / Farkas / spectral / counting | **impossible in principle** — relaxation is feasible (§5.2(a)); measured |
| two-character-set / two-weight-code parameter arithmetic | **vacuous** — all parameters integral for every `m` (§3.3); measured |
| mod-2 parity (odd `m`) | **vacuous** — consistent with nullity 175; measured (§5.2(d)) |
| `p`-rank + Ramsey bounds (Bamberg–Bishnoi–Ihringer–Ravi 2026) | **vacuous at rank 2** for all `q`, `m` (§3.4); their theorem is for partial `m`-ovoids and a 3-ovoid attains the extremal size `m(d+1) = 150`, so the partial-ovoid shadow bound cannot exclude it |
| geometric non-existence bounds (De Beule–Mannaert–Smaldore 2024; Mannaert 2025 thesis) | **not applicable** — stated for `r ≥ 3`; `W(3,q)` is `r = 2` |
| Segre's `m = (q+1)/2` constraint | **wrong space** — it is `H(3,q²)` ≅ dual `Q⁻(5,q)`, not `W(3,q)` |
| Seidel switching / two-graphs | **not available** — needs symmetric `±1` levels, i.e. `m = (q+1)/2` (§5.3) |
| CCEM's polar-paired-spread mechanism | **produces only `m = (q+1)/2`** by construction (§1.2) |

Conclusion: at `q = 7`, `m = 3` the question is open **because every general technique in the literature
provably does not reach rank 2**, not because nobody looked. The spread resolution is a legitimate and
lossless restatement, but on its own it weakens nothing: it hands you back the same 400 equations.

---

## 6. Reproducibility (what was actually run)

Both scripts are pure Python (+ numpy), deterministic, and take seconds (`python script.py > out.json`).
`spread_resolution_probe.py` builds `W(3,7)` from the symplectic form
`β(u,v) = 2(u₀v₂ − u₂v₀) + 2r(u₁v₃ − u₃v₁)`, `r = 3` (a non-square mod 7 — the same form as
`x₀y₁ − x₁y₀ + x₂y₃ − x₃y₂` up to the coordinate permutation `(0,1,2,3) ↦ (0,2,1,3)`), enumerates the 400
totally isotropic lines as spans of orthogonal point pairs, and constructs the **Desarguesian spread**
`{b = t a : t ∈ F₄₉ ∪ {∞}}` of `F₄₉²` (50 `F₇`-subspaces, all totally isotropic for `β`). Every check listed
in §5.2 and §3.3 passed; the raw JSON is alongside.

---

## 7. One-paragraph verdict

The spread-resolution formulation (R(m)) is **sound, lossless, and folklore**: its two ingredients are
published separately — as CCEM's polar-paired-spread proof (a spread resolution with an all-or-nothing
choice, which yields `m = (q+1)/2` and only that) and as the Cameron–Liebler "meets every spread in `x` lines"
theory in the line world — but the "fix one spread, then check the other 350 lines" formulation itself is not
in print. A 3-ovoid of `W(3,7)` is **OPEN**; Bamberg–Law–Penttila (Combinatorica 2009, §9) pose it as
Question 9.1 and *conjecture* the answer is no, and the abundant 3-ovoids of the **dual** `Q(4,7)` must not be
confused with it. No published necessary condition excludes `m = 3` at `q = 7`: every rank-2-compatible
condition passes, and every strong condition in the literature needs rank ≥ 3 or lives in `H(3,q²)`. No
published computer search addresses `m = 3` for `W(3,7)` in any scope. And (R(m)) cannot, by itself, prove
non-existence: the uniform vector `(3/8)·1` satisfies all 400 line equations exactly, the 350 residual
constraints form a 2-(50,8,8) design with no local structure, and the mod-2 relaxation is consistent with a
175-dimensional solution space. What (R(m)) *does* buy is a sharp restatement: **Q9.1 at `q = 7` is exactly
"does the affine space `(3/8)·1 + ker(M)` meet `{0,1}⁴⁰⁰`", i.e. "does the 175-dimensional kernel of the
`W(3,7)` incidence matrix contain a vector with all entries in `{−3, 5}`"** — a concrete integrality question
that no existing technique answers.

---

## 8. Sources

| # | source | identifier | read? |
|---|---|---|---|
| 1 | J. Bamberg, M. Law, T. Penttila, *Tight sets and m-ovoids of generalised quadrangles* | Combinatorica **29** (2009) 1–17 · DOI `10.1007/s00493-009-2179-x` · author PDF `cage.ugent.be/~bamberg/Research_files/…pdf` | **yes** (author preprint) |
| 2 | A. Cossidente, C. Culbert, G. L. Ebert, G. Marino, *On m-ovoids of W₃(q)* | Finite Fields Appl. **14** (2008) 76–84 · DOI `10.1016/j.ffa.2006.04.001` | **yes** (author preprint text, via sibling experiment) |
| 3 | J. Bamberg, S. Kelly, M. Law, T. Penttila, *Tight sets and m-ovoids of finite polar spaces* | J. Combin. Theory Ser. A **114** (2007) 1293–1314 · DOI `10.1016/j.jcta.2007.01.009` | **yes** (text via sibling experiment) |
| 4 | A. Cossidente, G. Marino, F. Pavese, V. Smaldore, *On regular systems of finite classical polar spaces* | European J. Combin. **100** (2022) 103439 · DOI `10.1016/j.ejc.2021.103439` · arXiv:2103.09336 | **yes** (arXiv PDF) |
| 5 | J. De Beule, J. Mannaert, V. Smaldore, *Some non-existence results on m-ovoids in classical polar spaces* | European J. Combin. **118** (2024) 103943 · DOI `10.1016/j.ejc.2024.103943` · arXiv:2305.06285 | **yes** (arXiv PDF) |
| 6 | J. Bamberg, A. Bishnoi, F. Ihringer, A. Ravi, *New bounds and constructions for large partial m-ovoids and related structures* | arXiv:2406.03043v3 (2026) | **yes** (arXiv PDF; abstract, §1, Cor 1.2) |
| 7 | T. Feng, Y. Wang, Q. Xiang, *On m-ovoids of symplectic polar spaces* | J. Combin. Theory Ser. A **175** (2020) 105279 · DOI `10.1016/j.jcta.2020.105279` · arXiv:1909.07954 | **yes** (arXiv PDF, §1) |
| 8 | T. Feng, K. Momihara, Q. Xiang, *A family of m-ovoids of parabolic quadrics* | J. Combin. Theory Ser. A **140** (2016) 97–111 · DOI `10.1016/j.jcta.2016.01.002` · arXiv:1509.00550 | **yes** (abstract + body, via sibling experiment) |
| 9 | M. Ceria, F. Pavese, *The m-ovoids of W(5,2)* | arXiv:2207.01128 | **yes** (abstract) |
| 10 | J. Bamberg, M. Giudici, J. Lansdown, G. F. Royle, *Tactical decompositions in finite polar spaces and non-spreading classical group actions* | Des. Codes Cryptogr. **93** (2024) 1127–1141 · DOI `10.1007/s10623-024-01490-y` · arXiv:2403.17576 | **yes** (arXiv PDF; no `W(3,7)` statement) |
| 11 | J. Mannaert, *Boolean functions with a geometric domain…*, PhD thesis | VUB, 2025 | **yes** (text; §9.1, Rem. 9.1.3) |
| 12 | I. Bloemen, *Translation ovoids of generalized quadrangles and hexagons* | `cage.ugent.be/~hvm/artikels/66.pdf` (Geom. Dedicata, 2000) | **yes** (definition passage) |
| 13 | *Ovoidal fibrations in PG(3,q), q even* | arXiv:1704.06024 | **yes** (definition of "transversal") |
| 14 | J. A. Thas, *Ovoids and spreads of finite classical polar spaces* | Geom. Dedicata **10** (1981) 135–143 · DOI `10.1007/BF01447417` | **no** — quoted via [1] §3, [2] §1, [7] §1 |
| 15 | J. A. Thas, *Interesting pointsets in generalized quadrangles and partial geometries* | Linear Algebra Appl. **114/115** (1989) 103–131 · DOI `10.1016/0024-3795(89)90454-0` | **no** — the size lemma `\|S\| = m(st+1)` quoted via [1] §3 |
| 16 | B. Segre, *Forme e geometrie hermitiane…* | Ann. Mat. Pura Appl. (4) **70** (1965) 1–201 | **no** — quoted via [5] §1 and [3] §7.4 |
| 17 | A. A. Bruen, K. Drudge, *The construction of Cameron-Liebler line classes in PG(3,q)* | Finite Fields Appl. (cited as `[4]` in [1]) | **no** — bibliographic only |
| 18 | A. C. S. Chan, J. A. Davis, J. Jedwab, *On the non-existence of a projective (75,4,12,5) set in PG(3,7)* | J. Geom. **97** (2010) 29–44 | **no** — bibliographic only |
| 19 | G. L. Ebert, *Partitioning projective geometries into caps* | Canad. J. Math. **37** (1985) 1163–1175 · DOI `10.4153/CJM-1985-063-1` | **no** — cited as `[11]` by [1] |

Text conversions used for the quotes: `scratch/{blt2009,ccem2008,bklp2007,cmpvs2022,dms2024,bglr2024,fwx2020,mannaert_thesis,2305.06285…}.txt`
plus `scratch/x2406.03043.txt`, `scratch/ovfibr.txt`, `scratch/bloemen.txt`.

---

## 9. Limitations, and what I could not verify

1. **"No published X" is a search verdict, not a proof of absence.** Coverage is listed in §2.4. Notably
   **not** covered: Google Scholar, MathSciNet, zbMATH, and paywalled full texts with no author copy.
2. **CCEM 2008** was read as an author preprint (the UDel host was rate-limited/redirecting from this machine;
   I used the `pdftotext` conversion produced in `w37-movoid-literature-20261204/scratch/`). Theorem numbers
   (2.1, 2.2, 2.7, Cor. 2.3/2.4/2.8) should be checked against the published FFA version before being quoted
   in a paper. This is also the most likely hiding place for a `q = 7` remark that the preprint lacks — but
   CCEM's whole `q = 7` section is about 4-ovoids, so a `m = 3` statement there is very unlikely.
3. **BLP 2009** was read as the author preprint; quotes are located by section/theorem, not page.
4. **Thas 1981, Thas 1989, Segre 1965, Ebert 1985, Bruen–Drudge, Chan–Davis–Jedwab** were **not read**;
   statements about them are second-hand and flagged in §8.
5. **`EggOne`** — I could not find any finite-geometry software of that name (**UNVERIFIED** whether it exists;
   the tools this literature actually uses are Magma and FinInG).
6. **No claim is made about `q ≠ 7` from my own computation.** The `q = 7` numbers in §3.3/§5 are computed;
   the general-`q` statements are either quoted or explicitly flagged as mine.
7. **The `{8−m,−m}` / Seidel observation (§5.3)** is my synthesis, not a quotation. It is elementary and
   checkable, but it is not in the literature as far as I can find, and should be presented as an observation
   rather than a citation.
8. The scripts use `numpy` (available here); the geometry construction itself is pure Python. Both take
   < 4 s; nothing in this report required a long computation.
