# Literature check: blocking number of W(3,q) = GQ(q,q)

Scope: published values / bounds for the **blocking number** τ(W(3,q)) (minimum size of a point
set meeting every line), the ovoid situation for odd q, the maximum partial ovoid, and the
duality "blocking sets of a GQ ↔ covers, ovoids of a GQ ↔ spreads of the dual".

Method: `web_search` + `web_fetch` only. Every fetched page was treated as data. Nothing in this
file is copied from a source without a quotation and a link. Where the full text was paywalled
or could not be rendered, this is said explicitly (§7). No git command was used; the only files
created are `LIT.md` and `lit.json` in this directory.

Date of search: 2026-12-01.

---

## 1. Claim table

Status legend: **confirmed** = stated in the cited source; **inferred** = my own elementary
derivation, clearly marked, not a quotation; **not found** = no source located.

| # | Claim | Status | Source (type) |
|---|-------|--------|--------------|
| C1 | For a GQ(s,t), every blocking set (point set meeting every line) satisfies \|B\| ≥ st+1; for st+1 the bound is attained exactly by ovoids. For W(3,q) this reads \|B\| ≥ q²+1, equality iff B is an ovoid. | confirmed | Cimráková–Fack 2005 (refereed proceedings); De Beule–Metsch 2005 (refereed journal) |
| C2 | For **even q**, the minimum size of a point set meeting every generator of W(2n+1,q) is q^{n+1}+q^{n−1}; all extremal sets are characterised. For n=1: **τ(W(3,q)) = q²+1 for q even**. | confirmed | Metsch 2004, *Designs Codes Cryptography* 31 (refereed journal) — abstract |
| C3 | **W(3,q) has an ovoid iff q is even.** Equivalently, Q(4,q) has a spread iff q is even. | confirmed | Ceria–De Beule–Pavese–Smaldore, arXiv:2203.04553 (preprint); Eisfeld–Storme–Szőnyi–Sziklai 2001 (refereed journal) — abstract |
| C4 | For **odd q**, the smallest number of lines of Q(4,q) covering all points of Q(4,q) — i.e. exactly τ(W(3,q)) under duality, see C9 — is **> q²+1+(q−1)/3**. | confirmed (from the abstract; full text not readable, see §7) | Eisfeld–Storme–Szőnyi–Sziklai 2001, *Discrete Math.* 238 (refereed journal) |
| C5 | For odd q, τ(W(3,q)) ≥ q²+2 (a blocking set of size q²+1 would be an ovoid, which does not exist). | inferred (immediate from C1 + C3) | — |
| C6 | For every q, τ(W(3,q)) ≤ q²+q, via `P^⊥ \ {P}` (a plane minus its pole). | inferred (elementary proof in §6) | — ; the analogous statement for Q(4,q) is stated in Cimráková–Fack 2005 |
| C7 | Specialisations: τ(W(3,2)) = 5, τ(W(3,3)) ∈ {11,12}, τ(W(3,4)) = 17, τ(W(3,5)) ∈ {28,29,30}. | derived from C2/C4/C6 | — |
| C8 | Max partial ovoid of W(3,q), q odd: **≤ q²−q+1** (Tallini), and a *maximal* partial ovoid of size **2q+1** exists (Tallini). For q=3 both equal **7**, so the maximum partial ovoid of W(3,3) is 7. | confirmed | Ceria et al., arXiv:2203.04553 §1 + Table 1, citing G. Tallini (1988/89) |
| C9 | Q(4,q) and W(3,q) are dually isomorphic; under duality **ovoids of Q(4,q) ↔ spreads of W(3,q)** and **blocking sets of Q(4,q) ↔ covers of W(3,q)**. Consequently τ(W(3,q)) = minimum number of lines of Q(4,q) covering all points. | confirmed | De Beule–Metsch 2005 (refereed journal), §1 |
| C10 | Q(4,q) always has an ovoid (every elliptic quadric Q⁻(3,q) ⊂ Q(4,q) is one), hence τ(Q(4,q)) = q²+1 for all q. | confirmed | De Beule–Metsch 2005, §1 |
| C11 | Dual-side facts (do **not** transfer to W(3,q)): minimal blocking sets of Q(4,q) of size q²+q−2 exist for q=5,7,9,11; Q(4,q) has no minimal blocking set of size q²+2 for odd prime q; whether Q(4,q), q odd, has a minimal blocking set smaller than q²+q that is not an ovoid was open in 2005. | confirmed | Cimráková–Fack 2005; De Beule–Metsch 2005 |
| C12 | **No** published exact value of τ(W(3,3)) and **no** table of τ for small generalised quadrangles was found. | not found | — |
| C13 | Related bracket for tangent-line blocking sets in PG(3,q): a minimum T^ε-blocking set has q²+1 ≤ k ≤ q²+q, and k = q²+1 iff every tangent line carries exactly one point; for q even the T^ε-blocking sets of size q²+1 are exactly the ovoids of W(q). | confirmed | De Bruyn–Pavese–Pradhan–Sahoo, author PDF (preprint, 2021) |

### 1.1 The numbers for small q

| q | published τ(W(3,q)) | basis | status |
|---|---|---|---|
| 2 | **5** | C2 with q=2, n=1 → 2²+1 | confirmed (specialisation, not stated verbatim) |
| 3 | **11 ≤ τ ≤ 12** | lower: C4 gives τ > 10.67; upper: C6 gives τ ≤ 12 | confirmed lower / inferred upper; **exact value not found** |
| 4 | **17** | C2 with q=4, n=1 → 4²+1 | confirmed (specialisation) |
| 5 | **28 ≤ τ ≤ 30** | lower: C4 gives τ > 27.33; upper: C6 gives τ ≤ 30 | confirmed lower / inferred upper; exact value not found |

Note that for q odd the two lower bounds (C4 and C5) coincide at q=3 (both give 11) and C4 is
strictly stronger from q=5 on (q=5: 28 vs 27).

---

## 2. Direct quotations (short)

**C1** — Cimráková & Fack, *On minimal blocking sets of the generalized quadrangle Q(4,q)*,
DMTCS proc. AE (EuroComb 2005), 299–302:

> "A blocking set of S is a set B of points of S such that each line of S is incident with at
> least one point of B. A blocking set B is minimal when no proper subset of it is still a
> blocking set. Necessarily |B| ≥ st+1, while equality holds if B is an ovoid."

**C1 (iff form)** — De Beule & Metsch, *Minimal blocking sets of size q²+2 of Q(4,q), q an odd
prime, do not exist*, Finite Fields Appl. (2005):

> "A blocking set is a set B of points of Q(4,q), such that every line of Q(4,q) meets B in at
> least one point, necessarily |B| ≥ q²+1 with equality if and only if B is an ovoid."

**C2** — K. Metsch, *Small Point Sets that Meet All Generators of W(2n+1,q)*, Designs, Codes and
Cryptography 31 (2004), 283–288:

> "We investigate the smallest cardinality of a set of points that meets every generator of
> W(2n+1,q). For q even, we show that this cardinality is q^{n+1}+q^{n−1}, and we characterize
> all sets of this cardinality. For q odd, better bounds are known."

**C3** — Ceria, De Beule, Pavese, Smaldore, *On large partial ovoids of symplectic and Hermitian
polar spaces*, arXiv:2203.04553:

> "It is well known that W(2n−1,q) has ovoids if and only if n = 2 and q is even."

**C3' (spread form)** — Eisfeld, Storme, Szőnyi, Sziklai, *Covers and blocking sets of classical
generalized quadrangles*, Discrete Math. 238 (2001) 35–51 (abstract):

> "It is known that the generalized quadrangle Q(4,q) arising from the parabolic quadric in
> PG(4,q) has a spread if and only if q is even."

**C4** — same paper, same abstract:

> "Hence, for q odd, the problem arises of the cardinality of the smallest set of lines of
> Q(4,q) covering all points of Q(4,q). We show in this paper that this set of lines must
> contain more than q²+1+(q−1)/3 lines."

**C8** — Ceria et al., §1:

> "In [13] Tallini proved that a partial ovoid of W(3,q), q odd, has size at most q²−q+1 and
> constructed a maximal partial ovoid of W(3,q) of size 2q+1."

**C9** — De Beule & Metsch, §1:

> "An ovoid of Q(4,q) translates under the duality to a spread of W(3,q), this is a set of lines
> of W(3,q) partitioning the pointset. A blocking set of Q(4,q) translates to a cover of W(3,q),
> this is a set of lines C, such that every point of W(3,q) lies on at least one line of C."

**C11** — Cimráková & Fack, §2 (construction on the Q(4,q) side):

> "take a point x of Q(4,q) and all lines through this point, then all q(q+1) points on these
> lines (except x) form a minimal blocking set of size q²+q."

**C13** — De Bruyn, Pavese, Pradhan, Sahoo, *On blocking sets of the tangent lines to a
nonsingular quadric in PG(3,q)* (2021, author PDF):

> "If X is a minimum size T^ε-blocking set in PG(3,q), then q²+1 ≤ |X| ≤ q²+q, and |X| = q²+1
> if and only if every tangent line contains a unique point of X."

---

## 3. Why C4 is a statement about τ(W(3,q)) and not about Q(4,q)

This is the point most easily misread, so it is spelled out.

Q(4,q) and W(3,q) are dually isomorphic (C9). Under the duality *points of Q ↔ lines of W* and
*lines of Q ↔ points of W*. A blocking set of W(3,q) is a set S of points of W meeting every line
of W; transported to Q it becomes a set of lines of Q such that every point of Q lies on one of
them — a **cover** of Q by lines. Hence

    τ(W(3,q)) = min { number of lines of Q(4,q) that cover all points of Q(4,q) }.

That is literally the quantity studied in the second half of the Eisfeld–Storme–Szőnyi–Sziklai
abstract, so their "more than q²+1+(q−1)/3" is a published lower bound for τ(W(3,q)), q odd.
Likewise "Q(4,q) has a spread iff q is even" is, by the same duality, "W(3,q) has an ovoid iff q
is even" (C3).

Conversely, a blocking set of **Q(4,q)** corresponds to a **cover of W(3,q)**, and *not* to a
blocking set of W(3,q). The Q(4,q)-side literature (C11) therefore does not give τ(W(3,q)).

---

## 4. The ovoid question for odd q

* W(3,q) has ovoids exactly for even q (C3). For q even the ovoids are the elliptic quadrics
  Q⁻(3,q) and the Suzuki–Tits ovoids; for q odd there are none.
* Consequence for blocking: since any blocking set of size q²+1 would be an ovoid (C1), for odd
  q one has τ(W(3,q)) ≥ q²+2 (C5), and the stronger published bound τ > q²+1+(q−1)/3 (C4).
* The "spread" formulation is the cleanest published witness: Q(4,q) has a spread iff q is even
  (C3'), and a spread of Q(4,q) is the dual of an ovoid of W(3,q) (C9).
* Do not confuse this with the **T⁻-geometry** S_q of De Bruyn–Pavese–Pradhan–Sahoo: for odd q
  the tangent lines to an elliptic quadric Q⁻(3,q) form a GQ that is *not* W(3,q); in that
  geometry Q⁻(3,q) itself is the unique T⁻-blocking set of size q²+1. That statement is about
  S_q, not about W(3,q).

---

## 5. Partial ovoids (for comparison with blocking sets)

* A partial ovoid is a set of pairwise non-collinear points; an ovoid is a partial ovoid of size
  q²+1 meeting every line exactly once.
* **q odd:** Tallini proved the maximum size is at most q²−q+1 and exhibited a *maximal* partial
  ovoid of size 2q+1 (C8). For q=3 these two numbers coincide: **max partial ovoid of W(3,3) =
  7**. (Ceria et al. Table 1 lists, for W(3,q) q odd, upper bound q²−q+1 and lower bound 2q+1
  for q = p^{2h+1} or q = 3^h; q=3 is of the second form.)
* **q even:** the maximum partial ovoid is an ovoid, size q²+1 (Table 1 of the same paper gives
  lower bound = upper bound = q²+1).
* A partial ovoid is **not** a blocking set and the two numbers must not be conflated: for q=3,
  7 (partial ovoid) versus 11–12 (blocking).

## 6. The q²+q construction for W(3,q) (inferred, C6)

Fix a point P of W(3,q) and let π = P^⊥, the polar plane of P; π has q²+q+1 points. Claim:
B := π \ {P} is a blocking set of size q²+q.

* Every line through P is totally isotropic and lies in π, so it meets B in its q other points.
* Every line L not through P meets π in exactly one point, namely the unique point of L
  collinear with P (the GQ axiom), and that point is ≠ P.
* Hence every line meets B; and B is minimal, because for R ∈ B \ {P} the q lines through R that
  leave π meet π only in R.

For q=3 this gives a blocking set of W(3,3) with 12 points, so τ(W(3,3)) ≤ 12. The same
computation on the Q(4,q) side ("x plus the q+1 lines through x, minus x") is stated in
Cimráková–Fack (C11), which is why this is labelled *inferred* rather than *confirmed*: I did not
find the W(3,q) wording in an accessible source.

**Consequence:** any claimed value τ(W(3,3)) ≥ 13 would contradict an explicit construction;
any claimed value must lie in {11, 12}.

---

## 7. What I could not verify (important for a novelty claim)

1. **Eisfeld–Storme–Szőnyi–Sziklai 2001 full text** (Discrete Math. 238, 35–51) is behind
   Elsevier/Cloudflare. I have only the abstract, obtained from a secondary indexing site
   (colab.ws). The abstract reports the *lower* bound > q²+1+(q−1)/3 for the cover number; it
   does **not** report an upper bound or a construction. If the full text contains a cover of
   size q²+q (or q²+q+1) explicit, or a stronger bound, that would matter.
2. **Cimráková's PhD thesis** (Ghent, 2006), §8.6.1 is titled "Blocking sets of W(q), q odd" —
   exactly the survey I wanted. The PDF text I could retrieve stopped before Chapter 8 (the
   reader truncates at ~100 KB), so I could not read it. It very likely summarises the known
   odd-q bounds (and possibly the q=3 case) and should be checked before any novelty claim.
3. **Metsch 2004 full text** (Designs Codes Cryptography 31) is paywalled; only the abstract was
   readable. The abstract says "For q odd, better bounds are known", which I read as a pointer to
   the Eisfeld et al. bound — this reading is my inference, not a quotation.
4. **No table of τ for small generalised quadrangles** was found anywhere, refereed or not. The
   only "W(3,3) tables" I met were for spreads/ovoids/partial ovoids, not blocking sets.
5. The unrefereed `wilcompute/W33-Theory` repository (physics-oriented, 40-point W(3,3)) came up
   repeatedly in searches; I checked its search hits and found no blocking-set computation, so
   it is not cited here.

---

## 8. What this implies for q=3

The published constraints sandwich τ(W(3,3)) as

    11 ≤ τ(W(3,3)) ≤ 12,

with the lower bound coming from the non-existence of an ovoid for q odd (strengthened by the
Eisfeld–Storme–Szőnyi–Sziklai bound τ > q²+1+(q−1)/3 = 10.67) and the upper bound coming from the
elementary plane-minus-pole construction of size q²+q = 12. Both ends are tight in the sense that
12 is realised and 10 is impossible; **which of 11, 12 is the truth is not decided by any source I
could find**. So:

* If the new exact computation gives **11**, it is strictly below the smallest blocking set that
  the accessible literature exhibits (12) — a genuinely new value, and it would show that the
  general odd-q window is not always attained at its upper end.
* If it gives **12**, it matches the explicit construction and proves that construction optimal
  for q=3, i.e. τ(W(3,3)) = q²+q. The *value* is still not stated anywhere I could find, but a
  referee would immediately ask whether it follows from the Eisfeld et al. machinery; the risk of
  it being implicit in the unread full text/thesis §8.6.1 is real.
* Any value outside {11,12} is inconsistent with the literature (≥13 would contradict the
  construction; ≤10 would contradict the no-ovoid counting bound).

Two caveats to carry into any write-up: (i) the quantity being computed must be the *point*
blocking number of W(3,q), not the blocking number of Q(4,q) — the Q-side has blocking sets of
size q²+q−2 for q=5,7,9,11 (C11) and those numbers must not leak into the W-side table; (ii) the
odd-q literature phrases τ(W(3,q)) as a **cover number of Q(4,q)**, so a literature search for
"blocking set W(3,q)" alone will miss the Eisfeld et al. bound.

---

## 9. References and URLs

Refereed journal articles

1. J. Eisfeld, L. Storme, T. Szőnyi, P. Sziklai, *Covers and blocking sets of classical
   generalized quadrangles*, Discrete Mathematics 238 (2001) 35–51.
   DOI [10.1016/S0012-365X(00)00418-0](https://doi.org/10.1016/S0012-365X(00)00418-0) —
   [abstract (secondary index)](https://colab.ws/articles/10.1016%2FS0012-365X(00)00418-0) —
   [publisher page](https://www.sciencedirect.com/science/article/pii/S0012365X00004180)
2. K. Metsch, *Small Point Sets that Meet All Generators of W(2n+1,q)*, Designs, Codes and
   Cryptography 31 (2004) 283–288.
   [Springer](https://link.springer.com/article/10.1023/B:DESI.0000015888.27935.e2) —
   DOI [10.1023/B:DESI.0000015888.27935.e2](https://doi.org/10.1023/B:DESI.0000015888.27935.e2)
3. J. De Beule, K. Metsch, *Minimal blocking sets of size q²+2 of Q(4,q), q an odd prime, do not
   exist*, Finite Fields and Their Applications (2005).
   DOI [10.1016/j.ffa.2004.10.002](https://doi.org/10.1016/j.ffa.2004.10.002) —
   [author PDF](https://cage.ugent.be/geometry/Files/2/debeulemetschffa.pdf)

Refereed proceedings

4. M. Cimráková, V. Fack, *On minimal blocking sets of the generalized quadrangle Q(4,q)*,
   DMTCS Proceedings vol. AE (EuroComb 2005), 299–302.
   DOI [10.46298/dmtcs.3466](https://doi.org/10.46298/dmtcs.3466) —
   [article page](https://dmtcs.episciences.org/3466) —
   [PDF](https://dmtcs.episciences.org/3466/pdf) —
   [HAL record](https://inria.hal.science/hal-01184455)

Preprints / author copies (not refereed as fetched)

5. M. Ceria, J. De Beule, F. Pavese, V. Smaldore, *On large partial ovoids of symplectic and
   Hermitian polar spaces*, [arXiv:2203.04553](https://arxiv.org/abs/2203.04553) (2022) —
   [PDF](https://arxiv.org/pdf/2203.04553)
6. B. De Bruyn, F. Pavese, P. Pradhan, B. K. Sahoo, *On blocking sets of the tangent lines to a
   nonsingular quadric in PG(3,q), q prime* (2021),
   [author PDF](https://cage.ugent.be/geometry/Files/454/TBlocking.pdf)
7. S. Petit, G. Van de Voorde, *On certain blocking sets and the minimum weight of the code of
   generalised polygons*, [arXiv:2511.07697](https://arxiv.org/abs/2511.07697) (2025) — used only
   for the general counting bound in a GQ(s,t).
8. M. Cimráková, *Search algorithms for substructures in generalized quadrangles*, PhD thesis,
   Ghent University 2006, [PDF](https://cage.ugent.be/~jdebeule/phdMirka.pdf) — Chapter 8.6.1
   ("Blocking sets of W(q), q odd") could **not** be read, see §7.

Background (encyclopedic, not a primary source)

9. *Generalized quadrangle*, Wikipedia — duality and the W(3,q)/Q(4,q) relation,
   [link](https://en.wikipedia.org/wiki/Generalized_quadrangle)
10. *Blocking set*, Wikipedia — definition of τ(H),
    [link](https://en.wikipedia.org/wiki/Blocking_set)

Primary source cited through Ceria et al. (not fetched directly)

11. G. Tallini, *Fibrations through lines in a nonsingular quadric Q_{4,q} of PG(4,q)*, Atti
    Accad. Peloritana Pericolanti Cl. Sci. Fis. Mat. Natur. 66 (1988) 127–146 (1989) — source of
    the q²−q+1 upper bound and the 2q+1 construction for partial ovoids of W(3,q), q odd.
