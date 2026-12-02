# Independent literature lane: BKL(P) 2007 polar spaces + Thas 2026 arXiv

Date: 2026-12-02. Scope: read in full (a) Bamberg–Kelly–Law–Penttila, *Tight sets and
m-ovoids of finite polar spaces*, JCTA 114 (2007) 1293–1314; (b) J. A. Thas,
*Generalized affine spaces, generalized ovoids and generalized quadrangles*,
arXiv:2606.13836. Because Question 9.1 lives in the **Combinatorica** companion paper,
that paper was also obtained and read (Bamberg–Law–Penttila, *Tight sets and m-ovoids of
generalised quadrangles*, Combinatorica 29 (2009) 1–17).

No PDF/HTML was written into the repo; text was extracted with `pdftotext` in `%TEMP%`.

## Sources (URLs)

| Ref | URL |
|---|---|
| BKL 2007 (JCTA) | https://cage.ugent.be/~bamberg/Research_files/Tight%20Sets%20and%20movoids%20of%20Polar%20Spaces.pdf |
| BKL 2007 (publisher) | https://www.sciencedirect.com/science/article/pii/S0097316507000209 |
| BLP 2009 (Combinatorica) | https://cage.ugent.be/~bamberg/Research_files/Tight%20sets%20and%20m-ovoids%20of%20finite%20generalised%20quadrangles.pdf |
| BLP 2009 (DOI) | https://doi.org/10.1007/s00493-009-2179-x |
| Thas 2026 | https://arxiv.org/abs/2606.13836 · https://arxiv.org/html/2606.13836v1 |

The previous lane probably failed because `web_fetch` refuses `application/pdf`
("unsupported content type"). Working route: `Invoke-WebRequest` to `%TEMP%`, then
`pdftotext -layout` (TeXLive is on PATH at `C:\texlive\2025\bin\windows\pdftotext.exe`).

---

## 1. BKL 2007 (JCTA) — extracted statements

### 1(a) Definitions: m-ovoid, tight set, intriguing set

m-ovoid (§2, verbatim):

> "A set of points P of a finite polar space S is an m-ovoid if each maximal of S meets P
> in m points."

Tight set (§3, the "two intersection number" form, verbatim):

> "A set of points T is i-tight if
> |P^⊥ ∩ T| = i (q^{r−1}−1)/(q−1) + q^{r−1} if P ∈ T,   and   i (q^{r−1}−1)/(q−1) if P ∉ T."

with sizes (§4, after Lemma 3, verbatim):

> "an m-ovoid has size mθ_r (i.e., m times the size of an ovoid) and an i-tight set has
> size i(q^r − 1)/(q − 1) (i.e., i times the size of a maximal)."

θ_r from Table 1: for `W(2r−1,q)`, θ_r = q^r + 1. **For W(3,q) (r = 2) this means
|O| = m(q²+1) and |T| = i(q+1).** For q = 7: a 3-ovoid of W(3,7) has **150 points**,
and an i-tight set has 8i points.

Structure theorem for intriguing sets (§4, Theorem 6, verbatim):

> "Let I be a proper intriguing set of a finite polar space S and suppose that its
> associated eigenvalue e is not equal to k. (a) If e is negative, then I is an m-ovoid
> (for some m). (b) If e is positive, then I is a tight set. Hence a proper intriguing set
> is a tight set or an m-ovoid (for some m)."

### 1(b) Constructions of m-ovoids

* **Trivial algebra** (§2): if A ⊆ B then B\A is an (n−m)-ovoid; if A ∩ B = ∅ then A ∪ B is
  an (n+m)-ovoid; whole point set is a `(q^r−1)/(q−1)`-ovoid, so complements give
  `(q^r−1)/(q−1) − m`-ovoids. Reducible/irreducible defined accordingly.
* **m-systems** (§2): the point set covered by an m-system is a
  `(q^{m+1}−1)/(q−1)`-ovoid.
* **Non-degenerate hyperplane sections** (§5.1, Lemma 7) — this is the only source of
  *odd* m in the paper:
  - `H(2r−1,q²) ∩ H` is a `(q^{2r−2}−1)/(q²−1)`-ovoid of `H(2r−1,q²)`;
  - `Q(2r,q) ∩ H = Q⁻(2r−1,q)` (q odd) is a `(q^{r−1}−1)/(q−1)`-ovoid of `Q(2r,q)`;
  - `Q⁺(2r−1,q) ∩ H` is a `(q^{r−1}−1)/(q−1)`-ovoid.
  **None of these is a symplectic space: W(2r−1,q) has no exterior points and no
  non-degenerate hyperplane section.** So this construction never yields an m-ovoid of
  W(3,q).
* **Field reduction** (§5.3, table; attributed to Kelly [24]): the W → W line of the table
  reads verbatim

  > "W(2r−1, q^e) → W(2er−1, q)      m-ovoid      m (q^e−1)/(q−1) -ovoid"

  and the H → W line

  > "H(2r, q^{2e}) → W(2e(r+1)−1, q)   m-ovoid   m (q^{2e}−1)/(q−1) -ovoid"

  **Arithmetic for the target W(3,7):** `2er − 1 = 3` forces `er = 2`, so the only
  non-trivial option is (e,r) = (2,1), i.e. the source is the **rank-1** space W(1,q²),
  whose m-ovoids are only m ∈ {0,1}; the multiplier is `(49−1)/6 = 8`. Likewise
  `2e(r+1) − 1 = 3` forces `e(r+1) = 2` → (e,r) = (1,1), source H(2,q²) (rank 1),
  multiplier `(49−1)/6 = 8`. **Conclusion: field reduction can only produce 8-ovoids
  (= (q+1)-ovoids) of W(3,7), never a 3-ovoid.** This is the sharpest negative answer to
  "is there a field-reduction construction of odd m?" for our target.
* **Derivation** (§5.3, Theorem 9, quoted from Kelly): `O' := (O\ℓ) ∪ (ℓ^⊥ ∩ S)` is again
  an m-ovoid when `ℓ` is an r-subspace with `ℓ^⊥ ∩ O ⊆ ℓ`. **m is preserved** — so
  derivation cannot turn an even m into 3 either. It applies to H(2r−1,q²) and
  Q⁺(2r−1,q), not to W(3,q).
* **Subfield embeddings** (§5.2, Theorem 8): these produce *tight sets*, not m-ovoids.

So: **no construction in BKL 2007 produces an m-ovoid of W(3,q) with odd m**, and none
produces an m-ovoid of W(3,q) at all other than via m-systems / complements / the trivial
algebra.

### 1(c) Non-existence results

* Theorem 13 (m ⩾ b): for `W(2r−1,q)`, `b = (−3 + √(9+4q^r))/(2q−2)`. For r = 2, q = 7
  this is `(−3+√205)/12 ≈ 0.94`, i.e. **vacuous** — the bound is designed for r > 2 (the
  paper's scope is "polar spaces of rank at least 3").
* Theorem 14: no 2-ovoids of `W(2r−1,q)` for **r > 2** and q odd. Does **not** cover r = 2.
* Theorem 15: no irreducible i-tight sets in `W(2r−1,q)` for `2 < i < √q`. For q = 7,
  `√7 ≈ 2.65`, so the interval is empty. Useless here.
* (Note the paper's own remark that the Theorem 13 bound being > 1 for r > 2 reproves
  Thas's theorem that W(2r−1,q), r > 2, q odd, has no ovoids.)

**No non-existence result in BKL 2007 touches m = 3 for W(3,q).** The paper is explicitly
rank ≥ 3.

### 1(d) Tight-set / m-ovoid interaction, and the W(3,q) data

The key theorem (§4, Corollary 5, verbatim):

> "Let S be a finite polar space, and let O and T be an m-ovoid and an i-tight set
> respectively. Then O and T intersect in mi points."

(Proved via Theorem 4: two intriguing sets with different associated eigenvalues intersect
in |O||T|/|P| points — i.e. it is a spectral fact.)

What this does and does not give for W(3,7):

* In W(3,q) a **1-tight set is exactly a line** (§3, quoting Drudge [15, Thm 9.1]:
  "a 1-tight set is the set of points on a maximal"; BLP 2009 §1: "It is not difficult to
  show that a 1-tight set is the set of points on a line"). **So the working assumption
  "W(3,q) has no 1-tight sets" is false as stated** — 1-tight sets are precisely the
  lines (8 points in W(3,7)). Corollary 5 with i = 1 just restates the definition of
  3-ovoid (`|O ∩ line| = 3`). Nothing is lost, but the belief should be corrected.
* The *non-trivial* content for W(3,7) is Corollary 5 applied to the known tight sets of
  W(3,7) from §7.1 (verbatim):

  > "In the last section of [2], there were descriptions of some computer results in
  > W(3,7) where there are partitions of the set of points of W(3,7) into tight sets.
  > They arise by taking A7 acting on its fully deleted permutation module. It has two
  > orbits on points (each is therefore intriguing) which are 15-tight and 35-tight
  > respectively. The subgroup A6 of A7 has four orbits on points of W(3,7) of lengths
  > 40, 120, 120, and 120. By taking a union of two of the larger orbits, one obtains a
  > partial spread of 30 lines. The remaining orbits are 5-tight and 15-tight
  > respectively."

  (Same data in BLP 2009 Example 4, verbatim: "It has two orbits on points ... of lengths
  {120, 280}, and hence each of these is intriguing. Thus the first orbit is 15-tight. The
  subgroup A6 of A7 has four orbits on points of W(3,7) of lengths {40, 120³}, with the
  orbit of length 40 being 5-tight, and one orbit of length 120 being 15-tight ... The
  union of the remaining 2 orbits is the set of points covered by a partial spread of 30
  lines of W(3,7).")

  Hence **any 3-ovoid O of W(3,7) must satisfy the exact intersection numbers**

  | tight set T | |T| | index i | forced |O ∩ T| = 3i |
  |---|---|---|---|
  | A7 orbit | 120 | 15 | **45** |
  | A7 orbit | 280 | 35 | **105** |
  | A6 orbit | 40 | 5 | **15** |
  | 30-line partial spread | 240 | 30 | **90** |
  | a line | 8 | 1 | 3 (definition) |

  These are cheap, strong necessary conditions for any search/pruning (they are *not* a
  proof, and they are consequences of the spectral argument, so if our spectral route is
  blind this is too — but as a filter for a SAT/DFS search they are new and free).

### 1(e) BLP 2009 (Combinatorica) — the actual home of Question 9.1

Verbatim, §9:

> "In this paper, we have constructed m-ovoids for W(3,q), q odd for all possible even
> integers m, but for odd m, the situation is unclear. The dual of a hemisystem of lines of
> Q(4,5) is a 3-ovoid of W(3,5), which we constructed in Section 6. We conjecture that
> 3-ovoids of W(3,q) do not exist in larger characteristic."

> "**Question 9.1.** Is there a 3-ovoid of W(3,q) for q an odd prime power greater than 5?"

> "**Question 9.3.** (a) For what values of m do m-ovoids of W(3,q) exist? (b) For what
> values of m do m-ovoids of Q(4,q) exist?"

Constructions for W(3,q) in that paper, verbatim:
* §5, Theorem 5.1: from an ovoid O of PG(3,q) and a suitable null polarity σ,
  "O^{ρσ} is an ovoid of PG(3,q) disjoint from O, and O ∪ O^{ρσ} is a 2-ovoid of W(3,q)."
* §5, Corollary 5.2: "For q odd, there is a partition of W(3,q) into 2-ovoids and hence
  for all even m, there exist m-ovoids of W(3,q)."
* §6: `(q+1)/2`-ovoids of W(3,q) from hemisystems of lines of Q(4,q) (Theorem 6.1:
  `2^{(q²+1)/2}` of them from one regulus partition). **For q = 7 this gives 4-ovoids, not
  3-ovoids.**
* §8 Example 5 is where the Q(4,7) 3-ovoid lives (150 points, from orbits
  6+24+24+48+48 of a subgroup `C2⁴⋊(C2×C2)` of the stabiliser of an elliptic quadric
  Q⁻(3,7) ⊂ Q(4,7)), with Table 1: for q = 7, known m = {1,3,4,5,7}, unknown m = {2,6}.
  Note this is **Q(4,7)**, i.e. the dual statement — a 3-*cover* of W(3,7).
* §4, Theorem 4.3: "Let S be a generalised quadrangle, let O be an m-ovoid of S and let T
  be an i-tight set of S. Then O and T intersect in mi points."
* §4, Theorem 4.10 (partial converse — the only "certification" tool found):
  "If there is an i-tight set of S and B' is a set of m(st+1) points of S such that
  |B' ∩ T| = mi for all i-tight sets T of S, then B' is an m-ovoid."
* §4 (after Thm 4.10): "a set O of points is an m-ovoid if and only if χ_O − m/(s+1) η is
  an eigenvector of the adjacency matrix with eigenvalue −(t+1)" — the spectral
  characterisation, i.e. the route we already know is blind.

Also useful datapoint (§7.1 of BKL 2007): "it has been shown recently by computer that the
only m-ovoid of W(3,3) is the 2-ovoid constructed in [2]."

---

## 2. Thas 2026 (arXiv:2606.13836) — extracted statements

* **Author:** Joseph Adolphe Thas (Ghent University), single author. Submitted 11 Jun 2026,
  15 pages, math.CO, MSC 05B25/51A05/51A30/51A45/51A15/51A40/51E12/51E20/51E21/51E22/51E23.
* **Abstract (verbatim):** "We consider a partition of the projective space PG(m+n−1,K),
  with K any (commutative) field, into one space of dimension m−1 while all other spaces of
  the partition have dimension n−1. Characterizations of particular partitions of this type
  are given. This research is motivated by some interesting problems on translation
  generalized quadrangles. In the paper we apply our results to generalized ovoids and
  generalized quadrangles. Finally we give some ideas for further research."
* **What a "generalized ovoid" is here (§6, verbatim):** "In Ω = PG(4n−1,q), let O be a set
  of (n−1)-dimensional subspaces ξ_i, i = 0,1,…,q^{2n}, such that (a) every three generate a
  PG(3n−1,q); (b) for every i there is a (3n−1)-dimensional subspace τ_i that contains ξ_i
  and is disjoint from ξ_j for j ≠ i. … The set O is a generalized ovoid or a pseudo-ovoid
  or an egg or an [n−1]-ovoid of PG(4n−1,q)."
  With **Remark 6.1: "A [0]-ovoid of PG(3,q) is just an ovoid of PG(3,q)."**
* **Does it specialise to m-ovoids of W(3,q)? No.** The objects are *sets of (n−1)-spaces*
  in PG(4n−1,q) (pseudo-ovoids / eggs), tied to translation GQs of order (q^n, q^{2n}) via
  `O ↦ T(O)` (§7). An m-ovoid of W(3,q) is a set of *points* of PG(3,q) meeting each line
  in m points. Different objects, different ambient space, different rank of the associated
  GQ. The only overlap case n = 1 is a [0]-ovoid = ovoid of PG(3,q) — a cap of q²+1 points,
  which does not exist for q odd (Barlotti–Panella), and in any case is a 1-ovoid-like
  object, not a 3-ovoid.
* **Any bearing on 3-ovoids of W(3,7)? No.** §6–§7 concern `q ≠ 2`, `(T1)/(T2)/(E)/(P)`
  regularity conditions for pseudo-ovoids, goodness, and classification of TGQ of order
  (s,s²). §8 "Ideas for further research" lists: the q = 2 case, classification of
  generalized affine spaces satisfying (R), and conditions (E)/(P) — **nothing about
  m-ovoids, nothing about W(3,q), nothing about 3-ovoids**. The paper never cites
  BLP/BKL, and never uses the words "m-ovoid", "tight set" or "W(3,q)".

---

## 3. Verdict against our open questions

| Our question | Touched by | Verdict |
|---|---|---|
| Does W(3,7) have a 3-ovoid? (Q9.1) | BLP 2009 §9 | **Still open.** No construction, no exclusion. BLP explicitly *conjecture* no 3-ovoids for q > 5. |
| Is there a field-reduction construction of odd m for W(3,q)? | BKL 2007 §5.3 table | **No.** Only `er = 2` is admissible for target W(3,7) → multiplier `(q^e−1)/(q−1) = 8`. Field reduction is a dead end for 3. |
| Does tight-set structure constrain a 3-ovoid? | BKL 2007 Cor. 5; BLP 2009 Thm 4.3 | Only via `|O ∩ T| = 3i`. Non-trivial for W(3,7): 45 / 105 / 15 / 90 against the A7-, A6-orbits and the 30-line partial spread. Cheap pruning filter, not a proof. |
| Are there non-existence results for m = 3? | BKL 2007 Thm 13/14/15 | **No.** All rank ≥ 3 or vacuous at r = 2, q = 7. |
| Does "generalized ovoid" (Thas 2026) help? | arXiv:2606.13836 | **No.** Different notion (pseudo-ovoids/eggs in PG(4n−1,q)). |

**Nothing in either assigned paper lets us construct or exclude a 3-ovoid of W(3,7).**

## 4. Corrections / flags for the parent

1. **Size correction.** In W(3,q) an m-ovoid has `m(q²+1)` points and an i-tight set has
   `i(q+1)` points. So a 3-ovoid of W(3,7) has **150 points** (not 24), and the dual
   Q(4,7) 3-ovoid of BLP Example 5 also has 150 — consistent, as it should be.
2. **"No 1-tight sets in W(3,q)" is false.** The 1-tight sets of W(3,q) are exactly the
   lines (BLP 2009 §1; BKL 2007 §3 via Drudge). Corollary 5 with i = 1 is then just the
   definition. If an earlier lane needed "no 1-tight sets" for a counting argument, that
   argument needs re-examination.
3. **Question 9.1 is in BLP 2009 (Combinatorica), not in BKL 2007 (JCTA).** The JCTA paper
   is rank ≥ 3 and says nothing about 3-ovoids of W(3,q).
4. **3-ovoids are automatically irreducible in W(3,7):** W(3,q), q odd, has no 1-ovoids, so
   a 3-ovoid cannot contain a 2-ovoid or a 1-ovoid (else the difference would be a 1-ovoid,
   resp. 0). Since BLP's 2-ovoids do exist in W(3,7), this is a real constraint on any
   construction from parts.

## 5. Sharpening: for W(3,7) exactly ONE value of m is open

|W(3,7)| = 400, θ₂ = q²+1 = 50, so |m-ovoid| = 50m and the **whole space is an 8-ovoid**
(`(q²−1)/(q−1) = 8`). Possible m: 0,…,8.

* m = 0, 8: trivial.
* m = 1, 7: impossible — W(3,q) has **no 1-ovoids for q odd** (BLP 2009 §3: "It is
  well-known that there are no 1-ovoids of W(3,q) for q odd"), and 7 = 8−1 would be the
  complement of a 1-ovoid.
* m = 2, 4, 6: exist — BLP 2009 Cor. 5.2 gives a partition into 2-ovoids for every odd q,
  so all even m exist; and 4 = (q+1)/2 also exists via hemisystems (§6).
* **m = 3 and m = 5 are the only undecided values**, and they are complementary
  (5 = 8−3).

So for q = 7, Question 9.1 is *equivalent* to: "does W(3,7) contain a 5-ovoid?" — i.e. the
answer is a single yes/no, not a family. Any construction of a 5-ovoid settles it just as
well as a 3-ovoid (150 points ↔ 250 points).
