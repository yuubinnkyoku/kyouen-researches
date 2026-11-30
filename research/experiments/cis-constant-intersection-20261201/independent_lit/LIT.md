# Literature survey: the "constant-intersection spectrum" (CIS)

Date: 2026-12-01. Survey by literature subagent; read-only w.r.t. the rest of the repo.
Outputs: this file + [`lit.json`](lit.json) (same claims, machine-readable).

**Object surveyed.** A point–block incidence structure with point set $P$ ($|P| = v$), block
family $\mathcal{B}$ ($|\mathcal{B}| = b$), all blocks of size $k$, every point in $r$ blocks.
For $S \subseteq P$ let $\mathcal{B} \cap S := \{|B \cap S| : B \in \mathcal{B}\}$. Then

$$\mathrm{CIS}(\mathcal{B}) \;=\; \{\, t \in \mathbb{Z} : \exists S \subseteq P,\ \forall B \in \mathcal{B},\ |B \cap S| = t \,\}.$$

(Trivially $0, k \in \mathrm{CIS}$ via $S = \varnothing, S = P$.) The parent's framing: $t$ is the
parameter for which the double-counting ceiling $K(s) \le s b / r$ of the "at most $s$ points per
block" maximum is attained.

## 0. Verification-status vocabulary used below

Every claim carries one of these; nothing in this file is asserted beyond its status.

| Tag | Meaning |
|---|---|
| **[V]** verified | The quoted text was read in a fetched HTML page in this session. |
| **[V-abs]** verified abstract | Only the abstract/metadata was read in a fetched page; body not read. |
| **[IX]** index excerpt | Verbatim text extracted by the search index from the publisher/institution PDF. I could **not** open the full text (PDF fetch unsupported; several publishers returned 403). Treat as strong but second-hand; the bibliographic record was cross-checked. |
| **[S2]** metadata | Author/year/venue taken from the Semantic Scholar API record. |
| **[D]** derived here | Not a quotation. Elementary derivation given in this file, marked with its own proof. |
| **[NV]** not verified | Pointer only; I did not confirm the content or the bibliographic details. |

**Negative results are reported as negative** (see §7). No citation in this file was invented;
where I could not confirm something I say so.

---

## 1. What the standard name is, and which neighbouring notions coincide

### 1.1 The one notion that *is* the definition: **m-ovoid**

**C1 [V].** For the point–line structure of a generalised quadrangle, "constant intersection with
every block" is exactly an **$m$-ovoid**.

> "Let $m \ge 1$ be an integer. A set of points is said to be an *$m$-ovoid* of $\mathcal{Q}^-(5,q)$
> if every line of $\mathcal{Q}^-(5,q)$ meets the set in $m$ points."
> — J. Bamberg, M. Lee, K. Momihara, Q. Xiang, *A new infinite family of hemisystems of the
> Hermitian surface*, [arXiv:1512.00962v2](https://arxiv.org/abs/1512.00962) §2.1.

**C2 [IX].** In polar spaces of rank $\ge 2$ the block family is the set of **maximal** totally
isotropic subspaces, not the lines. From the polar-space paper that extended the notion:

> "The concept of an $m$-ovoid was extended to finite polar spaces in a paper of Shult and Thas
> [35] where it was defined to be a set of points meeting each maximal in $m$ points."
> — J. Bamberg, S. Kelly, M. Law, T. Penttila, *Tight sets and $m$-ovoids of finite polar spaces*,
> J. Combin. Theory Ser. A **114** (2007) 1293–1314,
> [PDF](https://cage.ugent.be/~bamberg/Research_files/Tight%20Sets%20and%20movoids%20of%20Polar%20Spaces.pdf)
> (index excerpt; DOI [10.1016/j.jcta.2007.01.009](https://doi.org/10.1016/j.jcta.2007.01.009), authors via [S2]).

So: **the answer to "what is this called" is `m-ovoid`**, provided the block family is the set of
lines (rank 2 / generalised quadrangles) or the set of maximals (higher rank polar spaces).
Two named specialisations:

**C3 [V].** *Hemisystem* $=$ the case $m = (s+1)/2$ with $s$ odd.

> "A hemisystem of a generalized quadrangle of order $(q^{2},q)$, $q$ odd, is a set of lines
> $\mathcal{H}$ containing half of the lines on every point."
> "A hemisystem (of points) of $\mathcal{Q}^-(5,q)$ in this context is defined as a set of points
> $\mathcal{M}$ containing half of the points on every line."
> — Bamberg–Lee–Momihara–Xiang, [arXiv:1512.00962](https://arxiv.org/abs/1512.00962), §1.

> "A hemisystem of $\mathcal{G}$, where $s$ is odd, is a set of points $\mathcal{H}$ of
> $\mathcal{G}$ such that every line meets $\mathcal{H}$ in $(s+1)/2$ points (i.e., it is an
> $m$-ovoid with $m=(s+1)/2$)."
> — J. Bamberg, F. De Clerck, N. Durante, *Intriguing sets of partial quadrangles*,
> [arXiv:0812.2871](https://arxiv.org/abs/0812.2871) §1 (journal version: J. Combin. Designs,
> DOI [10.1002/jcd.20269](https://doi.org/10.1002/jcd.20269)).

**C4.** *Ovoid* $=$ the case $m=1$ (standard usage throughout the above papers). **[V]** in effect,
since "$m=1$" is the base case everywhere in these texts (e.g. the $m$-cover discussion below).

**C5 [V].** The **dual** notion (points and lines interchanged) is an **$m$-cover**.

> "An *$m$-cover* of a generalized quadrangle is a set of lines such that every point is incident
> with $m$ lines from this set. For instance, a *spread* is a $1$-cover ..."
> — Bamberg–Lee–Momihara–Xiang, [arXiv:1512.00962](https://arxiv.org/abs/1512.00962) §1.

Because duality is an equivalence of incidence structures, "$m$-cover of $\Gamma$" and
"$m$-ovoid of the dual of $\Gamma$" are the *same* notion applied to the dual board. This is worth
recording because most of the sharp existence theorems are stated on one side of the duality
(§3.2).

**C6 [D].** *Size of an $m$-ovoid.* In $\mathrm{GQ}(s,t)$ the number of points is
$v=(s+1)(st+1)$, $b=(t+1)(st+1)$, $r=t+1$, $k=s+1$, so the ceiling $|S| = t\,b/r$ of §2 gives
$$|S| = m\,(st+1).$$
This matches the literature where it is stated concretely: "Let $\mathcal{M}$ be a set of
$m(q^{3}+1)$ points in $\mathcal{Q}^-(5,q)$" (Bamberg–Lee–Momihara–Xiang, Lemma 2.1) **[V]**, since
$\mathcal{Q}^-(5,q)=\mathrm{GQ}(q,q^{2})$ has $st+1=q^{3}+1$; and the general formula
$|m\text{-ovoid}| = m(st+1)$ is the parent's ceiling identity specialised. **[D]** here, consistent
with all sources.

### 1.2 Notions that are *adjacent but different* — and exactly how they differ

**C7 [V].** **Intriguing set / equitable 2-partition** fixes **two** values, not one. This is
precisely the discrepancy the task suspected.

> "A set of points $\mathcal{I}$ of a generalised quadrangle is defined in [3] to be *intriguing*
> if the number of points of $\mathcal{I}$ collinear to an arbitrary point $P$ is a constant
> $h_{1}$ if $P$ lies in $\mathcal{I}$, and another constant $h_{2}$ if $P$ resides outside of
> $\mathcal{I}$."
> — Bamberg–De Clerck–Durante, [arXiv:0812.2871](https://arxiv.org/abs/0812.2871) §1.

Equivalently (§2.1 of the same paper **[V]**): the characteristic vector of $\mathcal{I}$ is
annihilated by a minimal idempotent of the Bose–Mesner algebra. So an intriguing set is a
**coset-type** condition ("one value on the set, another off it"), implemented by an equitable
2-partition of the collinearity graph. An $m$-ovoid *is* an intriguing set, but it is the special
one whose defining geometry is a single constant $m$ on lines. The dictionary:

**C8 [V].** Bamberg–Law–Penttila's unification theorem (as quoted by the follow-up paper):

> "it is shown in [3] that the intriguing sets of a generalised quadrangle are precisely the
> $m$-ovoids and tight sets introduced by J. A. Thas [21] and S. E. Payne [19] respectively. ...
> the positive eigenvalue corresponds to the tight sets, and the negative eigenvalue corresponds
> to the $m$-ovoids"
> — Bamberg–De Clerck–Durante, [arXiv:0812.2871](https://arxiv.org/abs/0812.2871) §1, citing
> J. Bamberg, M. Law, T. Penttila, *Tight sets and $m$-ovoids of generalised quadrangles*,
> Combinatorica **29** (2009),
> DOI [10.1007/s00493-009-2179-x](https://doi.org/10.1007/s00493-009-2179-x) (authors/venue via [S2]).

So in a GQ: $\{$intriguing sets$\}$ = $\{$$m$-ovoids$\}$ ⊔ $\{$$i$-tight sets$\}$, and the
$m$-ovoids are the "negative"/$\lambda_2$-side, the tight sets the "positive" side. **Your notion
is the negative half of the intriguing-set theory, not the whole of it.**

**C9 [V].** **$i$-tight set** — an *average* condition, again with two values.

> "A set of points $\mathcal{T}$ in $Q^{+}(5,q)$ is said to be $i$-*tight* if
> $|P^{\perp} \cap \mathcal{T}| = i(q+1)+q^{2}$ if $P \in \mathcal{T}$ and $i(q+1)$ if
> $P \notin \mathcal{T}$."
> — M. Rodgers, *Cameron–Liebler line classes*, [arXiv:2006.16352](https://arxiv.org/abs/2006.16352),
> Definition 2.2.

Note the asymmetry with the $m$-ovoid local count (Bamberg–Lee–Momihara–Xiang Lemma 2.1 **[V]**):
for an $m$-ovoid in $\mathcal{Q}^-(5,q)$ the count is $m(q^{2}+1)$ off the set and
$(m-1)(q^{2}+1)+1$ on it — the **off-set** value is the larger one. For a tight set the pattern is
reversed: the **on-set** value $i(q+1)+q^{2}$ is the larger one. The two families are mirror images
under the sign of the spectral parameter. Neither is a constant-intersection condition, and making
the two local values coincide is impossible for $q \ge 1$ (it would force $q^{2}+1 = 1$, resp.
$q^{2} = 0$), so no parameter choice turns either family into CIS.

**C10 [V].** **Cameron–Liebler line class** — two values *plus* a size normalisation; explicitly
not a single constant.

> "A Cameron–Liebler line class $\mathcal{L}$ is a set of lines in $\mathrm{PG}(3,q)$ such that any
> line $\ell$ of $\mathrm{PG}(3,q)$ is incident with
> $|\{m \in \mathcal{L} : m \text{ meets } \ell,\ m \ne \ell\}| = (q+1)x+(q^{2}-1)$ if
> $\ell \in \mathcal{L}$, and $(q+1)x$ if $\ell \notin \mathcal{L}$, for a fixed integer $x$."
> "A Cameron–Liebler line class of $\mathrm{PG}(3,q)$ with parameter $x$ Klein-corresponds to an
> $x$-tight set of $Q^{+}(5,q)$."
> — Rodgers, [arXiv:2006.16352](https://arxiv.org/abs/2006.16352), Definition 2.1 and §2.

So CL line classes are the *tight* family in disguise (via Klein), not the $m$-ovoid family. They
are the closest classical notion to "constant intersection", and they are **not** it.

**C11 [V].** **Sets of type $(m,n)$** — the equal case is excluded *by the definition*, which is
why "constant intersection" has no separate name in that literature.

> "A set of type $(m,n)$ in a projective or affine plane is a set $\mathcal{K}$ of points such that
> every line of the plane contains either $m$ or $n$ points of $\mathcal{K}$; we require that
> $m<n$, and we want both values to occur."
> — Rodgers, [arXiv:2006.16352](https://arxiv.org/abs/2006.16352) §4.

The CIS condition is the degenerate case $m=n$, systematically excluded. That is the single most
important reason the notion has no name in the finite-geometry literature: **the literature studies
the two-value relaxation and treats the one-value case as trivial.**

**C12 [IX] (secondary, non-peer-reviewed).** **"Constant block intersection" is a false friend.**
In design theory the phrase means *pairwise* constant block intersection, i.e. the defining
property of symmetric designs:

> "Symmetric Designs: an intersection property. Theorem (a symmetric design is 'linked', i.e. has
> constant block intersection $\lambda$)"
> — L. Moura, course slides *Symmetric Designs*, Univ. of Ottawa,
> [PDF](https://site.uottawa.ca/~lucia/courses/7160-17/slides/03SymmetricDesigns.pdf).
> Same statement in a low-profile note: "a 2-design has constant block intersection numbers
> precisely when it is symmetric",
> [Int. J. Math. (Iris)](https://irispublishers.com/ijm/fulltext/An-Elementary-Proof-of-the-Intersection-Number-Property.ID.000502.php)
> — **not** a venue I would cite in a paper.

So "2-designs with constant block intersection" does **not** mean what the task's phrasing suggests;
it means $\lambda$ constant between two blocks.

**C13 [IX].** **Design-orthogonality (Delsarte)** — an adjacent "constant intersection" property,
but quantified over a group orbit, not over blocks.

> "Delsarte [9] showed that if $G$ acts generously transitively on a finite set $\Omega$, and if
> $A,B \subseteq \Omega$, then $|A \cap B^{g}|$ is constant (over $g \in G$) if and only if $A$ and
> $B$ are design-orthogonal. This is a surprising result that relates the constant intersection
> property to an orthogonal decomposition of the permutation module ..."
> — J. Bamberg, J. Lansdown, *The synchronisation hierarchy via coherent configurations*,
> [arXiv:2407.07352](https://arxiv.org/abs/2407.07352) (preprint, 2024; abstract **[V-abs]**).

**C14 [IX].** **The literal phrase** "constant intersection" is used, but only as a description of
a technique, in the newest peer-reviewed paper I found:

> "... we will also investigate those vectors that have a constant intersection with the incidence
> vectors of lines (see Lemma 10)."
> — S. Petit, G. Van de Voorde, *On certain blocking sets and the minimum weight of the code of
> generalised polygons*, Des. Codes Cryptogr. **94**(2), Art. 27 (2026),
> DOI [10.1007/s10623-025-01784-9](https://doi.org/10.1007/s10623-025-01784-9),
> [arXiv:2511.07697](https://arxiv.org/abs/2511.07697) (abstract **[V-abs]**).

This is the closest thing to a *use* of the notion in a peer-reviewed venue: vectors with constant
intersection with line incidence vectors are a tool for bounding minimum-weight codewords. It is
not a study of the set of admissible $t$.

**C15 [NV].** **Distance-$j$ ovoids** of generalised polygons are a different family of
"ovoid-type" objects (existence constrained by arithmetic conditions on the order); I could not
open the paper, so I only record the pointer:
[ScienceDirect record](https://www.sciencedirect.com/science/article/pii/S0012365X05000257),
preprint [PDF](https://cage.ugent.be/~hvm/artikels/142.pdf). Authorship unconfirmed (the Semantic
Scholar indexer rate-limited me); **do not cite this row without opening it**.

### 1.3 One-line summary of §1

| Notion | Same as CIS? | Why |
|---|---|---|
| $m$-ovoid (GQ / polar space), blocks $=$ lines / maximals | **Yes, identical** | "every line meets the set in $m$ points" |
| ovoid ($m=1$), hemisystem ($m=(s+1)/2$) | Yes, special $t$ | named special cases of the above |
| $m$-cover | Yes, on the dual board | lines-with-respect-to-points |
| intriguing set / equitable 2-partition | No | two constants $(h_1,h_2)$; CIS is the negative half |
| $i$-tight set | No | two constants; average condition; the positive half |
| Cameron–Liebler line class | No | two constants $+(q+1)x$ vs $+(q^2-1)$; $=$ $x$-tight sets |
| set of type $(m,n)$ | No (definition excludes it) | requires $m<n$; $m=n$ is CIS |
| $t$-fold blocking set | No (inequality) | "$\ge t$"; CIS is the equality case |
| "2-design with constant block intersection" | No | means pairwise $\lambda$ (symmetric designs) |
| design-orthogonality (Delsarte) | No | constant $|A\cap B^g|$ over a group |
| "constant-intersection set", "CIS", "spectrum" | — | **no standard use found** (§7) |

---

## 2. The counting bound $K(s) \le s\,b/r$ and the equality characterisation

**C16 [D].** (The bound, with proof; elementary, and I found no paper that states it as a named
theorem — see §7.)

Let every point lie in exactly $r$ blocks. For any $S \subseteq P$,
$$\sum_{B \in \mathcal{B}} |B \cap S| \;=\; \sum_{x \in S} r(x) \;=\; |S|\,r .$$
Hence $\max_B |B \cap S| \ge |S|r/b$, i.e., with $K(s) := \max\{|S| : |B\cap S| \le s\ \forall B\}$,

$$K(s) \;\le\; \Big\lfloor \frac{s\,b}{r} \Big\rfloor .$$

Moreover **equality holds for a set $S$ of size exactly $sr/b$ iff every block meets $S$ in exactly
$s$** (all $b$ summands equal the average), and in that case $|S| = sb/r$ exactly. So:

* $S$ is a constant-intersection set with value $s$ $\iff$ $S$ attains the ceiling $K(s)=sb/r$;
* the ceiling can be attained only at $s$-values in $\mathrm{CIS}(\mathcal B)$;
* $\mathrm{CIS}(\mathcal B) \subseteq \{0,1,\dots,k\}$ and is closed under $t \mapsto$ nothing in
  general, but for a GQ under $t \mapsto s+1-t$ (complementation: the complement of an $m$-ovoid
  meets each line in $s+1-m$ points) **[D]**.

**C17 [V].** The literature's version of C16 in the intriguing-set theory: the size is *forced* by
the two local parameters. From Bamberg–De Clerck–Durante, Lemma 1(ii) (proof by the same
double-counting-plus-orthogonality):

> "$|\mathcal{I}| = h_{2}\,v/(k-h_{1}+h_{2})$"
> — [arXiv:0812.2871](https://arxiv.org/abs/0812.2871), Lemma 1(ii).

Specialising $h_1=(t+1)(m-1)$, $h_2=(t+1)m$, $k=s(t+1)$, $v=(s+1)(st+1)$ returns
$|\mathcal{I}| = m(st+1)$, i.e. exactly $t b/r$ with $t=m$ **[D]** — so C16 is the "$h_1=h_2$-free"
special case of a standard formula, and the standard formula is strictly stronger (it also covers
tight sets).

**C18 [D].** (Second moment; this is the sharpest cheap obstruction, and the one the parent's
`independent_w24/SUMMARY.md` already uses.) For a $2$-$(v,k,\lambda)$ design, counting
(pair, block) incidences:
$$\sum_{B} \binom{|B \cap S|}{2} = \lambda \binom{|S|}{2}.$$
If every block meets $S$ in exactly $t$, then $|S| = tb/r = tv/k$ (using $bk = vr$) and
$$b\binom{t}{2} = \lambda \binom{tv/k}{2}
\;\Longrightarrow\; (v-1)\,k\,(t-1) = (k-1)\,(tv-k)
\;\Longrightarrow\; t\,(v-k) = k\,(v-k)
\;\Longrightarrow\; \boxed{t = k}.$$
(The last step for $v \ne k$, $t \ge 1$; the case $t=0$ gives $|S|\le 1$ and then $S=\varnothing$
since blocks cover $P$.)

**C19 [D].** (Linear-algebra form of the same fact, which is what makes the *rank* framing of §4
work.) For a $2$-$(v,k,\lambda)$ design the incidence matrix $N$ ($v \times b$) satisfies the
textbook identity $NN^{\mathsf T} = (r-\lambda)I + \lambda J$. For a nontrivial design
($v>k \Rightarrow r>\lambda$) this matrix is positive definite, so $\operatorname{rank} N = v$
(full column rank) and $Nx = t\mathbf{1}$ has the **unique** solution $x = (t/k)\mathbf{1}$. Hence
$x \in \{0,1\}^{v}$ forces $t \in \{0,k\}$.

**C20 [D]. Theorem (CIS of a 2-design is trivial).** For every $2$-$(v,k,\lambda)$ design with
$v > k$,
$$\mathrm{CIS} = \{0,\,k\},$$
attained only by $\varnothing$ and $P$. — Immediate from C18 or C19.

This is the answer to most of question 3 of the task, and it is why the exhaustive searches below
are confirmations rather than discoveries.

**C21 [D, cross-checked].** The same conclusion from the standard design-arithmetic side: for a
$k$-set of type $(m,n)$ in a projective plane the classical necessary conditions
(Tallini Scafati 1966, **[IX]**, see
[Cambridge chapter record](https://www.cambridge.org/core/books/finite-geometries-and-designs/on-ksets-of-type-mn-in-projective-planes-of-square-order/DBB2457666A934F6B389078637D0179F):
"In 1966, Tallini Scafati [6] gave necessary arithmetical conditions for a $k$-set of type $(m,n)$
to exist in a projective plane of order $q$") degenerate at $m=n$ to
$$k(q+1)=m(q^{2}+q+1),\qquad k(k-1)=m(m-1)(q^{2}+q+1)
\;\Longrightarrow\; m=q+1 .$$
So a set of type $(m,m)$ in $\mathrm{PG}(2,q)$ is either empty or the whole plane. The literature
never states this separately because the definition of "type $(m,n)$" posits $m<n$ (C11).

---

## 3. The spectrum for the specific structures named in the task

### 3.1 The 2-designs in the task list: all trivial, by C20

All of the following are $2$-designs, therefore $\mathrm{CIS} = \{0,k\}$ with exactly one set per
value. Parameters are the standard ones; the column "$t$ forced" is C18's equation, whose only
positive root is $k$.

| design | $v$ | $k$ | $b$ | $r$ | $\lambda_2$ | $t$ forced by C18 | CIS | parent's exhaustive result |
|---|---|---|---|---|---|---|---|---|
| $S(5,8,24)$, octads | 24 | 8 | 759 | 253 | 77 | $t=8$ | $\{0,8\}$ | $\{0,8\}$ (`independent_w24`) |
| $S(4,7,23)$ | 23 | 7 | 253 | 77 | 21 | $t=7$ | $\{0,7\}$ | $\{0,7\}$, rank $23=v$ (`independent_w2223`) |
| $S(3,6,22)$ | 22 | 6 | 77 | 21 | 5 | $t=6$ | $\{0,6\}$ | $\{0,6\}$, rank $22=v$ (`independent_w2223`) |
| $S(5,6,12)$ | 12 | 6 | 132 | 66 | 30 | $t=6$ | $\{0,6\}$ | $\{0,6\}$ (`independent_small_designs`) |
| $S(4,5,11)=W_{11}$ | 11 | 5 | 66 | 30 | 12 | $t=5$ | $\{0,5\}$ | $\{0,5\}$ (`independent_small_designs`) |
| biplane $2$-$(11,5,2)$ | 11 | 5 | 11 | 5 | 2 | $t=5$ | $\{0,5\}$ | (not on the board list; same $k$) |
| inversive plane, order $q$ | $q^2{+}1$ | $q{+}1$ | $q(q^2{+}1)$ | $q(q{+}1)$ | $q{+}1$ | $t=q{+}1$ | $\{0,q{+}1\}$ | — |
| $\mathrm{PG}(2,q)$ | $q^2{+}q{+}1$ | $q{+}1$ | $q^2{+}q{+}1$ | $q{+}1$ | 1 | $t=q{+}1$ | $\{0,q{+}1\}$ | $\{0,k\}$ for $q=2,3,4,5$ |
| $\mathrm{AG}(2,q)$ | $q^2$ | $q$ | $q(q{+}1)$ | $q{+}1$ | 1 | $t=q$ | $\{0,q\}$ | $\{0,k\}$ for $q=2,3,4,5$ |
| $\mathrm{AG}(3,2)$, points vs planes | 8 | 4 | 14 | 7 | 3 | $t=4$ | $\{0,4\}$ | $\{0,4\}$ (`independent_small_designs`) |
| $\mathrm{AG}(4,2)$, points vs planes | 16 | 4 | 140 | 35 | 7 | $t=4$ | $\{0,4\}$ | $\{0,4\}$ (`independent_small_designs`) |

Sources for the design parameters: $S(5,8,24)$ parameters are re-verified from the board file in
[`independent_w24/SUMMARY.md`](../independent_w24/SUMMARY.md) ($\lambda_1=253,\lambda_2=77,
\lambda_3=21,\lambda_4=5,\lambda_5=1$); the others are the standard Steiner-system parameters.
The parent's plane results are in
[`independent_planes/result.json`](../independent_planes/result.json) (PG and AG order $2..5$:
spectrum $\{0,k\}$ only).

**The parent's own `independent_w2223` output already contains a numerical proof of C19.** That run
records `rank_A` $= v$ (22 for $S(3,6,22)$, 23 for $S(4,7,23)$, i.e. full column rank) and checks
the closed form
$$\det(A^{\mathsf T}A) = (r-\lambda)^{v-1}\,r\,k$$
against exact integer arithmetic (both boards: `det_ATA_matches_closed_form = true`). But
$A^{\mathsf T}A = NN^{\mathsf T} = (r-\lambda)I + \lambda J$ has eigenvalues $(r-\lambda)$
(multiplicity $v-1$) and $r-\lambda+\lambda v = r+\lambda(v-1) = rk$, so
$(r-\lambda)^{v-1}rk$ *is* $\det(NN^{\mathsf T})$ — that is, the parent verified C19's identity on
those two designs without naming it. The same computation shows $\operatorname{rank}N = v$ and
hence (C29) the triviality of the spectrum, without any search. This is the cleanest available
demonstration that the exhaustive enumerations over these boards were never necessary.

**Therefore: for every design in the task list, "is there a constant-intersection set with
$0<t<k$?" has the answer NO, provably in one line (C18/C19), and this is not a computer result.**
No literature enumerates these because there is nothing to enumerate.

### 3.2 Generalised quadrangles and polar spaces: here the spectrum is genuinely non-trivial, and it is *tabulated*

This is the real home of the question. The literature does not say "spectrum", but it asks and
partially answers exactly "for which $m$ does an $m$-ovoid exist".

**C22 [IX].** The question is posed as an open problem in a peer-reviewed paper, in almost the
task's own words:

> "... the spectral problem of the existence of $m$-ovoids in these generalised quadrangles.
> **Question 9.3.** (a) For what values of $m$ do $m$-ovoids of $W(3,q)$ exist? (b) For what values
> of $m$ do $m$-ovoids of $Q(4,q)$ exist?"
> — Bamberg–Law–Penttila, Combinatorica **29** (2009),
> DOI [10.1007/s00493-009-2179-x](https://doi.org/10.1007/s00493-009-2179-x), §9 (index excerpt of
> the published PDF; I could not open the publisher page or the author PDF, both blocked).

Note the phrase **"the spectral problem"** — this is as close to "spectrum" as the literature gets,
and it is about the *set of admissible $m$*.

**C23 [V].** $\mathcal{Q}^-(5,q)$ — the spectrum is known exactly, via the dual $m$-cover theorem
of Segre and Bruen–Hirschfeld.

> "Note that an $m$-ovoid is the dual concept to an $m$-cover of lines ..., and in particular from
> the above results, a nontrivial $m$-ovoid of $\mathcal{Q}^-(5,q)$ must have $m=(q+1)/2$."
> "It was shown by Segre [12] that the only nontrivial $m$-covers of $\mathsf{H}(3,q^{2})$, $q$
> odd, are hemisystems and he gave an example on $\mathsf{H}(3,3^{2})$. Bruen and Hirschfeld [7]
> showed that there are no nontrivial $m$-covers of $\mathsf{H}(3,q^{2})$ when $q$ is even."
> — Bamberg–Lee–Momihara–Xiang, [arXiv:1512.00962](https://arxiv.org/abs/1512.00962) §1, §2.1.

Since $\mathcal{Q}^-(5,q)$ and $\mathsf{H}(3,q^{2})$ are duals **[V]**, this gives

$$\mathrm{CIS}(\mathcal{Q}^-(5,q)) =
\begin{cases}\{0,\ (q+1)/2,\ q+1\}, & q \text{ odd},\\[2pt] \{0,\ q+1\}, & q \text{ even}.\end{cases}$$

This is a **theorem** about the spectrum of a specific board, published (Segre 1965; Bruen–
Hirschfeld), harvested here through the duality bookkeeping in Bamberg–Lee–Momihara–Xiang. It is
the single best precedent for the CIS framing.

**C24 [IX].** $W(3,q)$ — spectrum is **everything** for $q$ even, and contains $(q+1)/2$ for $q$
odd.

> "We show that the generalized quadrangle $W_{3}(q)$ for odd $q$ has exponentially many
> $\tfrac12(q+1)$-ovoids, thus implying that the generalized quadrangle $Q(4,q)$ has exponentially
> many hemisystems for odd $q$. For $q$ even, we show that $W_{3}(q)$ has $m$-ovoids for all
> [integers $m$, $1 \le m \le q$]."
> — A. Cossidente, C. Culbert, G. Ebert, G. Marino, *On $m$-ovoids of $W_3(q)$*, Finite Fields
> Appl. **14** (2008) 76–84, DOI [10.1016/j.ffa.2006.04.001](https://doi.org/10.1016/j.ffa.2006.04.001)
> (authors/venue/year via [S2]; the quoted abstract text via index excerpt of the ACM/ScienceDirect
> records; the "[…]" is my completion, corroborated by the Academia.edu summary "For even $q$,
> $W_3(q)$ contains $m$-ovoids for all integers $m$, $1 \le m \le q$").

Hence $\mathrm{CIS}(W(3,q)) = \{0,1,\dots,q+1\}$ for $q$ even — **the whole interval**. This
settles the "is the spectrum ever full" question: yes.

**C25 [IX]/[V-abs].** $Q(4,q)$ — partially known; explicitly open beyond a list.

> "… ovoids for $m=1$, $m=(q+1)/2$ and $m=q$. It is not known in general for what other values of
> $m$ the generalized quadrangle $Q(4,q)$ contains $m$-ovoids."
> — T. Feng, K. Momihara, Q. Xiang, *A family of $m$-ovoids of parabolic quadrics*,
> [arXiv:1509.00550](https://arxiv.org/abs/1509.00550) (index excerpt; abstract **[V-abs]**:
> construction of $(q-1)/2$-ovoids for $q \equiv 3 \pmod 4$, previously known only for $q=3,7,11$).

> "… this establishes the existence of $\frac{q-1}{2}$-ovoids in $Q(4,q)$ for each odd prime
> power $q$."
> — T. Feng, R. Tao, *An infinite family of $m$-ovoids of $Q(4,q)$*,
> [arXiv:1905.06085](https://arxiv.org/abs/1905.06085), abstract **[V-abs]**.

So $\mathrm{CIS}(Q(4,q)) \supseteq \{0,1,(q-1)/2,(q+1)/2,q,q+1\}$ and the rest is open (C22).

**C26 [D + local cross-check].** The parent's two non-2-design boards land exactly on the
published predictions:

| board | parent's exhaustive $\mathrm{CIS}$ | published prediction | verdict |
|---|---|---|---|
| doily $\mathrm{GQ}(2,2) = W(3,2)$ ($q=2$ even) | $\{0,1,2,3\}$ | all $m$, $1\le m\le q=2$ (C24) | **matches exactly** |
| $W(3,3)$ ($q=3$ odd) | $\{0,2,4\}$ | $m=(q+1)/2=2$ exists (C24); no other $m$ claimed | **matches exactly** |

(`output/cis_ranks.json`, `output/cis_small_boards.json`.) This is a strong, independent validation
of both the parent's code and the literature reading. Note also that $m=1$ (ovoids) is *absent* in
$W(3,3)$, so the ovoid statement is $q$-dependent — do not generalise "ovoids always exist".

**C27 [D].** Consequence for the task's question 3: for **generalised quadrangles** the answer is
emphatically **not** "only trivial": $W(3,q)$ ($q$ even) has all $q+2$ values, $\mathcal{Q}^-(5,q)$
has three, and the general problem is open. Triviality is a *2-design* phenomenon.

---

## 4. Rank of incidence matrices of generalised quadrangles

**C28 [D].** For a generalised quadrangle $\Gamma$ of order $(s,t)$ with point–line incidence
matrix $N$ and collinearity-graph adjacency $A$:
$$(NN^{\mathsf T})_{PQ} = \#\{\text{lines through } P \text{ and } Q\} =
\begin{cases} t+1, & P=Q,\\ 1, & P\sim Q,\\ 0, & \text{otherwise,}\end{cases}
\qquad\text{so}\qquad NN^{\mathsf T} = (t+1)I + A .$$
The collinearity graph is strongly regular with parameters
$\big((s+1)(st+1),\ s(t+1),\ s-1,\ t+1\big)$ (**[V]**,
[Wikipedia: Generalized quadrangle](https://en.wikipedia.org/wiki/Generalized_quadrangle), §Graphs;
textbook), so $A$ has eigenvalues $s(t+1)$ (once), $s-1$, and $-(t+1)$. Therefore
$$\operatorname{rank} N \;=\; v - m_{-(t+1)}, \qquad m_{-(t+1)} = v-1-\frac{st(s+1)(t+1)}{s+t}.$$
For $q$-GQs ($s=t=q$) this is the "rank $=v-\mathrm{mult}(-(q+1))$" formula of the task.

**Numerical confirmation against the parent's own computations** (`output/cis_ranks.json`):

| board | $v$ | $m_{-(t+1)}$ | predicted rank | parent's rank |
|---|---|---|---|---|
| doily $\mathrm{GQ}(2,2)$ ($s=t=2$) | 15 | $15-1-9=5$ | $10$ | **10** |
| $W(3,3)$ ($s=t=3$) | 40 | $40-1-24=15$ | $25$ | **25** |

**C29 [D].** The rank gives the clean *criterion* behind the whole CIS question:
$$\operatorname{rank} N = v \;\Longrightarrow\; \mathrm{CIS} = \{0,k\}\quad(\text{the solution } x=(t/k)\mathbf 1 \text{ is unique}),$$
while $\operatorname{rank} N < v$ is *necessary* (not sufficient) for a non-trivial value. Every
2-design has full column rank (C19); every GQ has corank $m_{-(t+1)} \ge 1$. This is exactly the
`rank`/`corank` column of the parent's `cis_ranks.json`, and I found **no paper that states the
corank criterion in this form** (§7).

**C30 [IX].** The published activity on ranks of $NN^{\mathsf T}$ for GQs is about the **$p$-rank**
(over $\mathbb{F}_p$), not the rational rank; useful if a mod-$p$ refinement is ever wanted:
D. Chandler, P. Sin, Q. Xiang, *The $p$-rank of the $Sp(4,q)$ generalized quadrangle*
([slides PDF](https://people.clas.ufl.edu/sin/files/amsdelaware.pdf)), and
E. Moorhouse, *The $p$-rank of the $Sp(4,p)$ generalized quadrangle*
([PDF](https://ericmoorhouse.org/pub/sp4p.pdf)) — both **[NV]** as to exact content; and
Bagchi–Brouwer–Wilbrink is cited inside them for the binary case. **Do not cite these for the
rational rank**; C28 is the derivation you want, and it needs no citation beyond the srg parameters.

---

## 5. Does anyone call it a "spectrum" / "admissible set", or tabulate it?

* **"spectrum":** no occurrence found as a name for the set of admissible $t$. The closest is
  Bamberg–Law–Penttila's **"the spectral problem of the existence of $m$-ovoids"** (C22) — used for
  *one specific GQ family at a time*, in a paper whose Section 9 poses it as an open question.
* **"admissible set":** no occurrence found in this sense.
* **Tabulation:** partial tables exist, always *per board family*, always in the "$m$-ovoid exists
  iff …" form: $\mathcal{Q}^-(5,q)$ complete (C23), $W(3,q)$ complete for $q$ even and one value
  known for $q$ odd (C24), $Q(4,q)$ a known-subset list (C25). I found **no** cross-family table
  and **no** table keyed on the integer $t$ itself.
* **Named special values:** only $t=1$ (*ovoid*) and $t=(s+1)/2$ (*hemisystem*) are named; $t=0$,
  $t=k$ are "trivial"; nothing in between.

---

## 6. Novelty verdict

**Substance of the notion: standard, under the name `m-ovoid`.** For polar spaces and generalised
quadrangles, "a point set meeting every line (maximal) in exactly $m$ points" is a 60-year-old
object (Thas 1989 for GQs, Shult–Thas for polar spaces; ovoids and hemisystems older still — Segre
1965). Its size is forced to $m(st+1)$ by the same double count as the task's ceiling, and the
question "which $m$ occur" is **explicitly posed as an open problem** in a Combinatorica paper and
called *the spectral problem* there. Neither the concept, nor the question, nor the per-family
answers is new. Anyone presenting the CIS as a new invariant of generalised quadrangles would be
re-deriving §3.2.

**Substance for the design-theoretic targets: trivial, and provably so.** $S(5,8,24)$, $S(4,7,23)$,
$S(3,6,22)$, $S(5,6,12)$, $S(4,5,11)$, the biplane $2$-$(11,5,2)$, inversive planes,
$\mathrm{PG}(2,q)$ and $\mathrm{AG}(2,q)$ are all 2-designs, and for *every* 2-design the CIS is
$\{0,k\}$ by a two-line second-moment argument (C18) or a one-line rank argument (C19). So the
answer to the task's question 3 for all of those is **yes, known — indeed elementary**, and the
"ceiling attained" case never occurs in the interior. Note this also means the parent's exhaustive
computations over these boards are *verifications of a theorem*, not explorations.

**Packaging: probably new, but thin.** What I did **not** find anywhere:
1. the definition of the spectrum as a *set of integers attached to an arbitrary point–block
   structure* (as opposed to "$m$ such that an $m$-ovoid exists in this GQ");
2. the identification "constant intersection $\iff$ attainment of the averaging ceiling
   $K(s)=sb/r$" stated as a principle, although the arithmetic is the standard forced-size count
   (C17);
3. the rank/corank criterion of C29 (full column rank $\Rightarrow$ trivial spectrum) as a
   *classification tool*;
4. a cross-family table (2-designs vs. GQs vs. planes) of these spectra, or the observation that
   the phenomenon is exactly "$\operatorname{rank} N < v$ plus integrality";
5. the words "spectrum" / "admissible set" for it.

So the honest verdict: **the CIS framing is a new *name and packaging* for a classical notion whose
non-trivial instances are exactly the $m$-ovoids of polar spaces (already a mature industry), and
whose instances on all the design-theoretic boards in the task list are trivial by a one-line
theorem.** Novel publishable content would have to be either (a) the general ceiling/rank criterion
as a *method* (C16+C29) applied to a board family where the answer is not already in the
literature, or (b) an actual new existence/non-existence theorem for a board whose rank is
deficient and whose $t$-values are not yet settled (the $Q(4,q)$ list of C25 and the $W(3,q)$, $q$
odd list of C22 are the obvious open targets). Framing alone will not survive a referee who knows
Bamberg–Law–Penttila.

---

## 7. What I looked for and did not find (explicit negatives)

1. **No standard name** "constant-intersection set", "CIS", "constant-intersection spectrum",
   "admissible set" for this object. Searches for all of these returned only the $m$-ovoid /
   intriguing-set / blocking-set literature. (The only literal uses of "constant intersection" were
   C13, C14 and the design-theoretic false friend C12.)
2. **No paper stating the bound $K(s)\le sb/r$** or its equality characterisation as a named
   theorem. It is the standard first-moment/forced-size count; the closest published form is
   Bamberg–De Clerck–Durante Lemma 1(ii) (C17), and in finite geometry the same count appears as the
   *trivial lower bound* for $t$-fold blocking sets ($|B|\ge t\,v/k$). I did **not** verify a
   blocking-set survey statement of that bound, so I am not citing one.
3. **No enumeration in the literature** of admissible $t$ for $S(5,8,24)$, $S(4,7,23)$,
   $S(3,6,22)$, $S(5,6,12)$, the biplane $2$-$(11,5,2)$, or for inversive planes — because C20 makes
   them all $\{0,k\}$. **I searched and found nothing; I am not asserting that nothing exists**, only
   that I found nothing and that C20 explains why nobody would write it down.
4. **No explicit statement** of "a projective plane (or affine plane) has no non-trivial
   constant-intersection set". It is implicit in the $m=n$ degeneration of the classical arithmetic
   conditions for sets of type $(m,n)$ (C21) and in the fact that the definition of type $(m,n)$
   requires $m<n$ (C11). I found no paper that says it as a theorem. **The triviality is certainly
   true** (C18/C19 give a proof), just not written down as a headline.
5. **No source** for the rational rank formula $\operatorname{rank}N = v - m_{-(t+1)}$ in that form.
   The identity $NN^{\mathsf T}=(t+1)I+A$ is standard and C28's derivation is immediate; the
   published rank literature for GQs is about $p$-ranks (C30). Treat the formula as folklore and
   cite it as "derived from the standard srg parameters", not as a quoted theorem.
6. **Inversive planes:** I found no use of "hemisystem"/"$m$-ovoid" for the point–circle structure.
   Note that an exact-half set (every circle in $(q+1)/2$ points, $q$ odd) is **impossible** by C18
   — the moment equation gives $q = q+1$, a contradiction — so any "hemisystem of an inversive
   plane" in the literature (if it exists) must be a *two-value/equitable* notion, not a CIS. I did
   not find such a paper either way.
7. **Could not open:** all publisher PDFs (PDF content type rejected) and several landing pages
   (Springer idp redirect, ACM/Scilit/CORE/Academia 403). Items marked **[IX]** are quoted from the
   search index's extraction of those PDFs; the bibliographic data for the important ones was
   cross-checked against the Semantic Scholar API. Two items (**C15**, **C30**) are pointers whose
   content I did not read at all.

---

## 8. Reference list (only works actually used above)

1. J. Bamberg, M. Lee, K. Momihara, Q. Xiang, *A new infinite family of hemisystems of the Hermitian
   surface*, [arXiv:1512.00962v2](https://arxiv.org/abs/1512.00962) (2016). Preprint; journal version
   not verified. — **[V]** for §1, §2.1, Lemma 2.1.
2. J. Bamberg, F. De Clerck, N. Durante, *Intriguing sets of partial quadrangles*,
   [arXiv:0812.2871](https://arxiv.org/abs/0812.2871) (2008); J. Combin. Designs,
   DOI [10.1002/jcd.20269](https://doi.org/10.1002/jcd.20269) (peer-reviewed). — **[V]** for §1,
   §2.1, Lemma 1.
3. J. Bamberg, M. Law, T. Penttila, *Tight sets and m-ovoids of generalised quadrangles*,
   Combinatorica **29** (2009), DOI [10.1007/s00493-009-2179-x](https://doi.org/10.1007/s00493-009-2179-x)
   (peer-reviewed; authors/venue [S2]). — **[IX]** for Question 9.3 and "the spectral problem".
4. J. Bamberg, S. Kelly, M. Law, T. Penttila, *Tight sets and m-ovoids of finite polar spaces*,
   J. Combin. Theory Ser. A **114** (2007) 1293–1314,
   DOI [10.1016/j.jcta.2007.01.009](https://doi.org/10.1016/j.jcta.2007.01.009) (peer-reviewed;
   authors/venue [S2]);
   [author PDF](https://cage.ugent.be/~bamberg/Research_files/Tight%20Sets%20and%20movoids%20of%20Polar%20Spaces.pdf).
   — **[IX]** for the "meeting each maximal in $m$ points" definition.
5. A. Cossidente, C. Culbert, G. Ebert, G. Marino, *On $m$-ovoids of $W_3(q)$*, Finite Fields Appl.
   **14** (2008) 76–84, DOI [10.1016/j.ffa.2006.04.001](https://doi.org/10.1016/j.ffa.2006.04.001)
   (peer-reviewed; authors/venue [S2]). — **[IX]** for the abstract.
6. M. Rodgers, *Cameron–Liebler line classes*, [arXiv:2006.16352](https://arxiv.org/abs/2006.16352)
   (2013/2020). Preprint; journal version not verified. — **[V]** for Defs. 2.1, 2.2 and §4.
7. T. Feng, K. Momihara, Q. Xiang, *A family of $m$-ovoids of parabolic quadrics*,
   [arXiv:1509.00550](https://arxiv.org/abs/1509.00550) (2015). — **[V-abs]**, **[IX]**.
8. T. Feng, R. Tao, *An infinite family of $m$-ovoids of $Q(4,q)$*,
   [arXiv:1905.06085](https://arxiv.org/abs/1905.06085) (2019). — **[V-abs]**.
9. S. Petit, G. Van de Voorde, *On certain blocking sets and the minimum weight of the code of
   generalised polygons*, Des. Codes Cryptogr. **94**(2), Art. 27 (2026),
   DOI [10.1007/s10623-025-01784-9](https://doi.org/10.1007/s10623-025-01784-9),
   [arXiv:2511.07697](https://arxiv.org/abs/2511.07697) (peer-reviewed). — **[V-abs]**, **[IX]**.
10. J. Bamberg, J. Lansdown, *The synchronisation hierarchy via coherent configurations*,
    [arXiv:2407.07352](https://arxiv.org/abs/2407.07352) (2024). — **[V-abs]**, **[IX]**.
11. [Wikipedia: Generalized quadrangle](https://en.wikipedia.org/wiki/Generalized_quadrangle)
    (tertiary; used only for the srg parameters of the collinearity graph). — **[V]**.
12. L. Moura, *Symmetric Designs* (course slides, uOttawa),
    [PDF](https://site.uottawa.ca/~lucia/courses/7160-17/slides/03SymmetricDesigns.pdf)
    (not peer-reviewed; used only for the terminology false-friend C12). — **[IX]**.
13. Tallini Scafati (1966), arithmetical conditions for $k$-sets of type $(m,n)$ — known to me only
    through the record of
    [this Cambridge chapter](https://www.cambridge.org/core/books/finite-geometries-and-designs/on-ksets-of-type-mn-in-projective-planes-of-square-order/DBB2457666A934F6B389078637D0179F)
    (**[IX]**). I did **not** see the original and therefore give no bibliographic details for it.
14. Internal (parent's own, read-only): [`independent_w24/SUMMARY.md`](../independent_w24/SUMMARY.md),
    [`independent_planes/result.json`](../independent_planes/result.json),
    [`output/cis_ranks.json`](../../cis-constant-intersection-20261201/output/cis_ranks.json).
