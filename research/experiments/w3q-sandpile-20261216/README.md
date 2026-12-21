# Round 114 — chip-firing on the collinearity graph

Every round before this one measured the cap complex `Delta`: Betti numbers, torsion, cup
products, links, Mayer--Vietoris bookkeeping, equivariant decompositions.  All of those are
invariants of the *homotopy type*.

This round measures a different invariant of the same geometry: the **critical (sandpile)
group** of the collinearity graph, `K = coker(L')` with `L = kI - A` the Laplacian and `L'`
one row and column deleted.  ("`Z^n / im L`" is *not* `K`; that group is `Z (+) K`, the free
part being the constants.  The first draft of this round wrote it wrongly.)

Three things came out of it, in increasing order of interest:

1. The critical groups of the four boards and their complements, recomputed from scratch.
   Most of these *reproduce published values*; section 5 says which.
2. `K` is a function of the 1-skeleton of `Delta` and is **not a homotopy invariant**, so it
   is information the corpus's machinery cannot see (section 4).
3. **`W(3,3)` and `Q(4,3)` have the same `srg(40,12,2,4)` parameters, the same spectrum and
   the same `|K| = 2^81 5^23`, the same 5-part `(Z/5)^23`, and different 2-parts.**  So the
   critical group is not determined by the parameters, by the spectrum, or by the minimal
   polynomial -- at the one prime where the published parameter theorems are silent
   (section 3).

## 1. The object

For a connected graph on `n` vertices, `K = coker(L')`; `|K| = tau(Gamma) = (1/n) prod` of the
non-zero Laplacian eigenvalues (Kirchhoff).  The order is a function of the spectrum, the group
is not -- which is exactly what section 3 exploits.

## 2. The dictionary, and a proof that had to be repaired

Let `d_1 | ... | d_{n-1}` be the invariant factors of `K`.  For every connected graph on `n`
vertices and every prime `p`, including `p | n`:

    #{ i : p | d_i }  =  nullity_{F_p}( L )  -  1,   =  nullity_{F_p}( A - k I ) - 1  if k-regular.

**Proof.**  (a) The row sums of `L` are zero, so its last row is minus the sum of the others:
deleting it does not change the rank over `F_p`.  (b) In what remains, the column sums are zero,
so the last column is minus the sum of the others: deleting it does not change the rank either.
Hence `rank_p(L') = rank_p(L)` for every Laplacian and every `p`.  Since
`dim_{F_p} K/pK = (n-1) - rank_p(L')` and that dimension counts the invariant factors divisible
by `p`, the count is `(n-1) - rank_p(L) = nullity_p(L) - 1`.  QED

**Two errors in this round's first draft, both caught by the audits.**

* It split `Z^n = Z.1 + Lambda`.  False over `Z` (the sum has index `n`), and false mod `p`
  when `p | n`, where the all-ones vector lands in `Lambda`.  Both opencode runs flagged it.
* It then claimed `L'` represents `L` restricted to `Lambda` up to isomorphism of lattices.
  Also false: for `K_2`, `L' = [1]` while `L|_Lambda = [2]`, so the cokernels differ.  The muse
  run supplied this counterexample.  `K = Lambda / L(Z^n)`, not `Lambda / L(Lambda)`.

The two-line rank argument above needs neither statement.  It does need connectedness: for
`2K_2` the reduced Laplacian is singular and `K` is infinite (the round rejects disconnected
graphs rather than reporting a group).

**Novelty: none for the algebra.**  This is the mod-`p` case of the standard
elementary-divisor/rank relations; `rank_p(L)` is the quantity Ducey et al. call `e_0`.  What is
worth recording for this corpus is the *proof*, because the natural proof is wrong in two
places, and the *dictionary*: the p-torsion pattern is a spectral invariant mod `p` readable
without a Smith form.  The **valuations** are not determined by it -- that is what the Smith
form adds.

## 3. The isospectral pair: `W(3,3)` versus `Q(4,3)`

`Q(4,3)` is the dual quadrangle of `W(3,3)`, so its point graph is the *line* graph of
`W(3,3)` -- the corpus already stores it as `ladj`.  Both point graphs are `srg(40,12,2,4)`,
hence isospectral, with the same minimal polynomial and the same `|K|`:

| | `W(3,3)` | `Q(4,3)` |
|---|---|---|
| parameters | srg(40,12,2,4) | srg(40,12,2,4) |
| Laplacian spectrum | `0, 10^24, 16^15` | same |
| order of `K` | `2^81 5^23` | `2^81 5^23` |
| exponent | `160` | `160` |
| invariant factors | `10 x8, 40, 160 x14` | `2 x6, 10 x8, 40, 80 x6, 160 x8` |
| 5-part | `(Z/5)^23` | `(Z/5)^23` |
| 2-part | `(Z/2)^8 + Z/8 + (Z/32)^14` | `(Z/2)^14 + Z/8 + (Z/16)^6 + (Z/32)^8` |

The order is parameter-forced (Kirchhoff plus the spectrum), the exponent is parameter-forced
(Hung--Yuen: the exponent is `theta_1 theta_2 = 10 * 16`), and the 5-part is parameter-forced
here (5 divides exactly one `theta`, the case covered by Ducey et al. Theorem 3.1).  The 2-part
is not: 2 divides both eigenvalues, which is the case their Theorems 3.2--3.3 do not close, and
the two graphs differ there.

So: **the Sylow-2 subgroup of the critical group separates two isospectral strongly regular
graphs.**  Per the audit this is the round's genuine increment; it is also falsifiable, which is
why it is stated as a measurement of these two graphs rather than as a general theorem.

## 4. The separation from the corpus's invariants

`Delta` is the clique complex of the complement of `Gamma`, so the 1-skeleton of `Delta` is a
graph and `K` of that graph is a function of `Delta`.  It is not a function of its homotopy
type: `C_5` and `C_6` are connected, each is the clique complex of its own 1-skeleton, both are
homotopy circles (`H_* = (1,1)`), and their critical groups are `Z/5` and `Z/6`.

(`C_4` is *not* usable as the witness under the corpus convention: the complement of `C_4` is
two disjoint edges, so `Delta(C_4)` is not a circle.  The first draft made that slip; the muse
audit caught it.)

The sharpest instance on these boards: the cap complex of the doily has integral homology
`(1, 0, 10, 0, 0)` with **no torsion** (`K2011`, re-derived here from scratch), while the
critical group of its point graph has order `3^9 5^8 = 7,688,671,875`.  So no Betti number, no
torsion group, no cup product and no equivariant splitting of `Delta` can see it.

## 5. The values, and what they reproduce

| board | graph | n | k | lambda | mu | order of K | factorisation |
|---|---|---|---|---|---|---|---|
| doily | Gamma | 15 | 6 | 1 | 3 | 7,688,671,875 | 3^9 5^8 |
| doily | Gamma-bar | 15 | 8 | 4 | 4 | 518,400,000,000 | 2^14 3^4 5^8 |
| GQ(2,4) | Gamma | 27 | 10 | 1 | 5 | 5,129,015,115,539,641,837,921,875 | 3^43 5^6 |
| GQ(2,4) | Gamma-bar | 27 | 16 | 10 | 8 | 1,409,852,939,643,675,077,467,378,286,592 | 2^32 3^43 |
| W(3,3) | Gamma | 40 | 12 | 2 | 4 | 2^81 5^23 | |
| W(3,3) | Gamma-bar | 40 | 27 | 18 | 18 | 2^66 3^39 5^23 | |
| Q(4,3) | Gamma | 40 | 12 | 2 | 4 | 2^81 5^23 | |
| H(3,4) | Gamma | 45 | 12 | 3 | 3 | 3^62 5^23 | |
| H(3,4) | Gamma-bar | 45 | 32 | 22 | 24 | 2^64 3^62 5^23 | |

Nontrivial invariant factors (the rest are 1):

```
doily   Gamma : 5 x3, 15, 45 x4
doily   G-bar : 2 x2, 10 x4, 60 x4
GQ(2,4) Gamma : 9 x13, 45, 135 x5
GQ(2,4) G-bar : 2, 18 x13, 72, 216 x5
W(3,3)  Gamma : 10 x8, 40, 160 x14
W(3,3)  G-bar : 3 x6, 30 x8, 60, 240 x4, 720 x10
Q(4,3)  Gamma : 2 x6, 10 x8, 40, 80 x6, 160 x8
H(3,4)  Gamma : 3 x6, 15 x4, 45 x5, 135 x14
H(3,4)  G-bar : 2, 6 x6, 30 x3, 60, 180 x5, 1080 x14
```

Two of these are checks against published tables, not new values:

* **doily `Gamma`** is `KG(6,2)`, the Kneser graph on the 2-subsets of a 6-set -- the classical
  model of the doily (points = duads, collinear = disjoint).  Ducey--Hill--Sin compute
  `(Z/5)^3 + Z/15 + (Z/45)^4`, which is exactly the row above.
* **`GQ(2,4)` `Gamma-bar`** is the Schläfli graph `srg(27,16,10,8)`, and its 2-part
  `(Z/2)^14 + (Z/8)^6` is Ducey--Duncan--Engelbrecht Example 3.6, again exactly the row above.
  (The whole group is that 2-part times the odd part `9 x13, 9, 27 x5`.)

Both are gates in the suite: the round reproduces two independent published computations it was
not calibrated against.

## 6. The action is rank 3, not 2-transitive

Measured: on all four boards the collineation group has exactly two orbits on ordered pairs and
two on unordered pairs -- transitive on collinear pairs and on non-collinear pairs, but neither
2-transitive nor 2-homogeneous.

This killed a design.  A 2-transitive hypothesis would have made the standard module irreducible
and given a *dichotomy* ("the number of invariant factors divisible by `p` is 0 or `n-1`").  The
measurement says the hypothesis is false on all four boards, and section 2's dictionary is the
correct replacement -- an equality, not a dichotomy, valid for every `p`.

## 7. Gates

1. `|K|` equals the determinant of a reduced Laplacian (Bareiss; no Smith form).
2. `|K|` equals `(k-r)^{m_r} (k-s)^{m_s} / n`, with the multiplicities from the two trace
   equations.
3. `(A-kI)(A-rI)(A-sI) = 0` as an integer matrix identity -- the exact spectrum statement, no
   floating point.
4. Every cofactor of `L` equals `tau` (all vertices for `n <= 27`, a fixed five-vertex sample on
   the wide boards, because Bareiss entries grow to the size of the determinant).
5. The Smith form of the reduced Laplacian is the same for *every* deleted vertex (`n <= 27`).
6. The dictionary on all 25 primes up to 97; the doily cap complex re-derived as
   `(1, 0, 10, 0, 0)`; the exponent equal to `theta_1 theta_2` on all nine rows; the two
   published reproductions of section 5; the isospectral contrast of section 3.

Negative controls that must fail and do: the dictionary with `nullity_p(A - kI)` on a
non-regular graph (path `P5`, fails at every prime from 5 up); a disconnected graph is
rejected; `C_5` and `C_6` differ.

## 8. The Smith-form instrument

Pivoting on the entry of **minimum absolute value** is what makes width 45 affordable: an
arbitrary pivot lets the coefficients grow without bound.  Measured here: the corpus's
`integral.smith` did not finish the 26 x 26 reduced Laplacian of `GQ(2,4)` within a 90 s cap;
the routine here finishes that matrix in 0.002 s and the 45 x 45 case in 0.2 s.

The pivot order still matters -- one cofactor of `H(3,4)` thrashes under the natural order and
finishes in 0.2 s after a row/column permutation, which cannot change the Smith form.  The
engine therefore bounds the step count, retries a deterministic family of permutations, and
requires two independent orders to agree and the product to match the determinant.  This is not
a claim that exact Smith form is cheap at width 216 or 6844; it is not.

## 9. Limits

* The theorem gives divisibility counts; the valuations need the Smith form.
* Nothing here bears on the torsion of `Delta` or on `M`.  `K` is an invariant of the
  1-skeleton, not a refinement of `H_*(Delta)`.
* The isospectral contrast is measured on one pair of graphs.  Whether every isospectral pair
  of strongly regular graphs is separated at some prime is not claimed.
* Why the invariant factors are always a small set of values with large multiplicities is not
  proved here (Ducey et al.'s local idempotent splitting is the standard explanation when `p`
  divides at most one eigenvalue).

## 10. Audit

`output/oc-deepseek.txt` and `output/oc-muse.txt` are two opencode runs on `brief.md`.  Both
were asked to break the theorem and to find prior art.  Between them they found:

* the `Z^n = Z.1 + Lambda` error (both);
* the `L'` versus `L|_Lambda` error, with the `K_2` counterexample (muse);
* the `Z^n / im L` definition error in the first draft's header (muse);
* the `C_4`/`C_5` type-mismatch under the corpus convention (muse);
* the arithmetic slip in `brief.md`'s `W(3,3)` row -- the brief said `10 x7, 160 x15`, the
  artifact has `10 x8, 160 x14`.  The artifact was right; the brief is kept as the audit input
  with this note;
* the prior art of section 5 and the `Q(4,3)` comparison of section 3, which is now the round's
  increment.

The audits refer to this round's two items by their provisional numbers `K2486`/`K2487`.  Another
lane published its own `K2486` before this one merged, so the items are `K2488` (the dictionary
theorem) and `K2489` (the computation) on `main`; the audit transcripts are left as raw primary
sources and not rewritten.

## References

Prior art, as reported by the audit and spot-checked here (title/venue confirmed by search; the
contents are credited, not reproduced):

* C. Lorenzini, *Smith normal form and Laplacians*, J. Combin. Theory Ser. B (2008) -- every
  invariant factor divides `theta_1 theta_2`.
* A. E. Brouwer, C. A. van Eijl, *On the `p`-rank of the adjacency matrices of strongly regular
  graphs*, J. Algebraic Combin. 1 (1992) 329--346.
* J. E. Ducey, D. L. Duncan, W. J. Engelbrecht et al., *Critical group structure from the
  parameters of a strongly regular graph*, J. Combin. Theory Ser. A 180 (2021) 105424 --
  Theorem 3.1 (a prime dividing exactly one eigenvalue forces the Sylow subgroup from the
  parameters), Theorems 3.2--3.3 (small valuation patterns), Example 3.6 (the Schlafli graph).
* K. Hung, C. H. Yuen, *A note on the critical groups of strongly regular graphs and their
  generalizations* (arXiv:2203.11384; Innov. Incidence Geom. 19 (2022) 95--109) -- the exponent
  is `theta_1 theta_2`.
* J. E. Ducey, I. Hill, P. Sin, *The critical group of the Kneser graph on 2-subsets of an
  `n`-element set*, Linear Algebra Appl. 546 (2018) 154--168 (arXiv:1707.09115) -- `KG(6,2)`.
* Genre: Chandler--Sin--Xiang on Paley graphs (J. Algebraic Combin. 41 (2015) 1013--1022);
  Ducey--Gerhard--Watson on the square rook's graph (Electron. J. Combin. 2016); Berget et al.
  on the critical group of a line graph (details not verified here).
