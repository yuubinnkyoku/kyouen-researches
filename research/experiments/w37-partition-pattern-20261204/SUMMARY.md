# w37-partition-pattern-20261204 — independent check of the 4-partition line-pattern claims for `W(3,7)`

Session 2026-12-04. Independent re-derivation: **no code from any other experiment directory is
imported or read**. `geom.py` is a from-scratch builder (points = 1-spaces of `F_q^4`, lines =
totally isotropic 2-spaces of a nondegenerate alternating form, prime field arithmetic by hand).

```
cd research/experiments/w37-partition-pattern-20261204
python check.py          # ~18 s, writes output/report.json
```

## 0. Where the numbers come from

**Geometry (recomputed, not assumed).** `q=7`: 400 points, 400 isotropic lines out of the
`[4 choose 2]_7 = 2850` 2-spaces of `PG(3,7)` (400 + 2450 non-isotropic, both counted directly),
8 points on every line, 8 lines through every point, 56 collinear neighbours per point,
`collinear <=> B(p,q)=0` verified pointwise. `q=5`: 156/156 of 806. `q=3`: 40/40 of 130.

**The stored enumeration is inferred, not assumed.** The witness files are bare index lists. All
`9 forms x 96 labellings = 864` candidates per `q` were tried, and a candidate is accepted only if
*every* stored witness simultaneously becomes a genuine m-ovoid (all lines hit exactly `m` times):

| q | candidates tried | accepted | distinct labelled line sets among accepted |
|---|---|---|---|
| 7 | 864 | 24 | **1** |
| 5 | 864 | 24 | 1 |
| 3 | 864 | 26 | 2 |

At `q=7` the 24 accepted descriptions (`6` block-diagonal forms x `4` coordinate orders, all of the
form `first-asc-*`) produce **one and the same labelled geometry** (identical 400 line-8-sets), so
the stored convention is pinned down uniquely. Primary description:
`form 01+23` (`B = x0y1-x1y0+x2y3-x3y2`), points = canonical representatives (first nonzero entry 1)
sorted lexicographically, lines = isotropic 2-spaces. Discrimination control: **0 of 200 random
relabellings** make the stored sets m-ovoids, so the acceptance is not an accident. All 24 accepted
`q=7` labellings give **identical** values for every number reported below.

**Cross-validation.** Every headline number is recomputed a second time by an independent code
path (plain Python `set`s, no bitmasks, no shared helper) and must agree exactly — it does
(`pattern hist 277/84/39`, `sum e_i = 355`, `rhs = 316`, `e(W[S]) = 2400`, `a`-table
`82/88/97/88`, part degrees `8`, part edges `400`).

## 1. The partition — **PASS**

4 parts, sizes `100,100,100,100`, pairwise intersections all `0`, union = **400** = all points, and
each part meets each of the 400 isotropic lines in exactly **2** points. So each part is a genuine
2-ovoid (`2*400/8 = 100` ✔), and `P_1..P_4` is a partition of the point set into four 2-ovoids.

## 2. (a) and (b) — **PASS (both)**

Exhaustive over all 400 lines for 13 witnesses, including every set the data allows:

* `S` = each stored 2-ovoid `P_i` (`m=2`), the stored 4-ovoid (`m=4`),
* `P_i ∪ P_j` (`m=4`), `P_i ∪ P_j ∪ P_k` and `P_i^c` (`m=6`), all points (`m=8`), empty set (`m=0`),
* calibration at `q=5`: stored `m=3` (78 pts), `m=2` (52), `m=4` (104) and their complements
  (`m=3,4,2`); at `q=3`: stored `m=2` (20 pts) and its complement (`m=2`).

**(a)** `sum_i k_i(L) = m` on every line for every witness (it is forced: the `P_i` partition the
point set, so the `S∩L∩P_i` partition `S∩L`), and `0 ≤ k_i(L) ≤ 2` on every line for every `i`
(forced by `|L∩P_i| = 2`). Both hold everywhere; `max k_i = 2` for every non-empty witness.

**(b)** `#{i : k_i(L)=2} = t(L) ≤ floor(m/2)` on every line, and the bound is **attained** in every
case: `max t = 1,2,3,4` for `m = 2,4,6,8`.

Pattern histograms (400 lines, multiset of `(k_1,..,k_4)`):

| witness | m | pattern histogram |
|---|---|---|
| `P_i` (each of the 4) | 2 | `(2,0,0,0)` × 400 |
| **stored 4-ovoid** | 4 | `(1,1,1,1)` **84**, `(2,1,1,0)` **277**, `(2,2,0,0)` **39** |
| complement of the 4-ovoid | 4 | `(1,1,1,1)` 84, `(2,1,1,0)` 277, `(2,2,0,0)` 39 (forced by complementation) |
| `P_1∪P_2`, `P_1∪P_3`, `P_3∪P_4` | 4 | `(2,2,0,0)` × 400 |
| `P_1∪P_2∪P_3`, `P_1^c` | 6 | `(2,2,2,0)` × 400 |
| all points / empty set | 8 / 0 | `(2,2,2,2)` × 400 / `(0,0,0,0)` × 400 |
| `q=5`: `m=3 / m=2 / m=4` | 3/2/4 | single load `3 / 2 / 4` on all 156 lines; complements `3/4/2` ✔ |
| `q=3`: `m=2` | 2 | single load `2` on all 40 lines; complement `2` ✔ |

For the 4-ovoid the ordered pattern histogram has 19 distinct values; the 39 lines with a `(2,2)`
split are distributed over all six part-pairs: `1+2:3, 1+3:10, 1+4:6, 2+3:8, 2+4:6, 3+4:6`.
`|S∩P_i| = 50,48,52,50`, so the stored 4-ovoid is **not** a union of partition classes.

## 3. (c) — the numbered identity is **FALSE**, and here is the failure — **PASS (refutation confirmed)**

For the stored 4-ovoid (`m=4`, 200 points):

| quantity | value |
|---|---|
| `e_i = e(W[S∩P_i])` per part | **82, 88, 97, 88** |
| `sum_i e_i` (= true within-part edge count) | **355** |
| `#{L : some i has k_i(L)=2}` | **316** |
| **gap** | **39** |
| `#{L : exactly two parts have k_i=2}` | **39** (= gap ✔) |
| `e(W[S])`, total edges of the induced graph | **2400** = 400·C(4,2) ✔ |
| within-part / cross-part split of `e(W[S])` | **355 / 2045** (85.2 % cross-part) |

`e_i = a_i^(0)` was verified two independent ways (graph adjacency vs. line patterns), and the
cross-part count from patterns matches the graph count: `4·39 + 5·277 + 6·84 = 2045`.

The gap has an exact reading: per line let `t = #{i : k_i=2}`. `sum_i e_i = sum_L t(L)` while the
right-hand side is `#{L : t(L) ≥ 1}`, so the failure is exactly `#{L : t(L)=2}` — the lines where
(b) is tight. Since `t ≤ floor(m/2)` and `sum_i k_i = m` force `t ≤ 1` for `m ≤ 3`, the identity is
**automatically true for `m ≤ 3`** and can only fail from `m ≥ 4`; this matches the data
(`gap = 0` for all `m=2` witnesses; 39 and 400 for the two kinds of `m=4` witness; 800 for `m=6`;
1200 for the whole point set). The conceptual reason given in the claim is confirmed: 2045 of the
2400 edges of `W[S]` have their two endpoints in *different* parts.

## 4. The derived table — the literal identities **FAIL**, the general ones hold — **PASS (with correction)**

`a_i^(j) := #{L : k_i(L) = 2-j}`, i.e. `a_i^(0) = #{L : k_i=2}`, `a_i^(1) = #{L : k_i=1}`,
`a_i^(2) = #{L : k_i=0}`; witness = stored 4-ovoid (`m=4`):

| part | `a_i^(0)` (# k=2) | `a_i^(1)` (# k=1) | `a_i^(2)` (# k=0) | row sum | `|S∩P_i|` |
|---|---|---|---|---|
| P1 | 82 | 236 | 82 | 400 | 50 |
| P2 | 88 | 208 | 104 | 400 | 48 |
| P3 | 97 | 222 | 81 | 400 | 52 |
| P4 | 88 | 224 | 88 | 400 | 50 |
| **sum** | **355** | **890** | **355** | 1600 | 200 |

The numbered identities `sum_i a_i^(0) = sum_i a_i^(1) = 400`, `sum_i a_i^(2) = 800` are **false**
for the 4-ovoid (actual `355 / 890 / 355`). This is not a convention artefact: under the
alternative reading `a_i^(j) = #{L : k_i=j}` the triple becomes `355/890/355` again, and under the
reading "multiplicity of *other* parts at 2" it is `277/78/0`. No reading reproduces `400/400/800`.

**Forced always** (any 4-partition into 2-ovoids, any m-ovoid `S`), all verified numerically:

* `a_i^(0)+a_i^(1)+a_i^(2) = 400` for each `i` (there are 400 lines);
* `a_i^(1)+2a_i^(2) = 8·|S∩P_i|` (double count of incidences `(x,L)`, `x ∈ S∩P_i`), hence
  `a_i^(0)-a_i^(2) = 8|S∩P_i| - 400`;
* summing: **`sum_i a_i^(0) - sum_i a_i^(2) = 400·(m-4)`** and `sum_i a_i^(0)+sum_i a_i^(1)+sum_i a_i^(2) = 1600`.
  At `m=4` it forces `sum a^(0) = sum a^(2)` (here `355`, observed) and hence
  `sum a^(1) = 1600 - 2·355 = 890` ✔.

**Only `m=3` can give `(400,400,800)`.** Write `x = #{L : pattern is a permutation of (1,1,1,0)}`.
For `m=3`: `sum_i a_i^(0) = 400-x`, `sum_i a_i^(1) = 400+2x`, `sum_i a_i^(2) = 800-x`. So the triple
`(400,400,800)` is *equivalent to* `x = 0`, i.e. equivalent to claim (d) — it is **not** a
consequence of the counting identities, which leave `x` free.

## 5. `W[P_i]` — **PASS**

For each of the four parts: 100 vertices, induced degrees all **8** (8-regular), **400** edges
(`100·8/2`), and **connected** — exactly one component, of size 100. (For reference `W[S]` for the
4-ovoid is 24-regular on 200 vertices with 2400 edges, also connected.) So no part decomposes into
smaller pieces of the induced graph; a search argument may not split `P_i`.

## (d) the `m=3` pattern claim — **NOT IMPLIED; not testable with the stored data**

For `m=3`, `sum_i k_i = 3` with `0 ≤ k_i ≤ 2` leaves exactly two pattern types: `(2,1,0,0)` and
`(1,1,1,0)`. Both satisfy (a) and (b) (`t=1` resp. `t=0 ≤ 1`), so the "therefore" in (d) does not
follow, and the equivalent counting triple `(400,400,800)` does not follow either (see item 4).
No `q=7` 3-ovoid is stored, and its existence is the open problem BLP Q9.1, so the statement cannot
be confirmed or refuted by these witnesses. Data-supported indication that no general principle
forces it: the exact `m=4` analogue — lines on which *no* part achieves `k_i = 2`, i.e.
`(1,1,1,1)` — really occurs, on **84 of 400** lines.

## Verdicts

| item | claim | verdict |
|---|---|---|
| 1 | 4 disjoint 2-ovoids covering all 400 points | **PASS** |
| 2 (a) | `sum_i k_i(L) = m`, `0 ≤ k_i ≤ 2` | **PASS** |
| 2 (b) | `#{i : k_i=2} ≤ floor(m/2)` | **PASS** (bound attained) |
| 2 cal | stored `q=5` `m=3,2,4` and `q=3` `m=2` witnesses | **PASS** |
| 3 (c) | the numbered identity is false | **PASS — refuted, gap 39 (`355` vs `316`)** |
| 4 | `sum a_i^(0)=sum a_i^(1)=400`, `sum a_i^(2)=800` | **FAIL for the 4-ovoid** (`355/890/355`); the always-forced identities (`sum a^(0)-sum a^(2)=400(m-4)` etc.) **PASS** |
| 5 | `W[P_i]` 8-regular, 100 vertices, 400 edges, connected | **PASS** (connected) |
| (d) | `m=3` patterns are always `(2,1,0,0)` | **NOT IMPLIED by (a)+(b)**; unverifiable here (open existence) |

## Files

| file | contents |
|---|---|
| `geom.py` | own `W(3,q)` builder: field, forms, points, isotropic lines, bitmask helpers, induced-graph utilities, `selftest`, the 96 candidate point enumerations |
| `check.py` | full pipeline: geometry self-test, enumeration inference, items 1–5, calibration, invariance, `output/report.json` |
| `output/report.json` | every number above, machine-readable (per-witness pattern histograms, a-table, edge counts, verdicts) |
| `output/run.log` | full stdout of one `python check.py` run |

Scope: exhaustive finite computation over all 400 lines of `W(3,7)` under the unique labelled
geometry consistent with the stored data. It confirms/refutes the listed statements for the stored
witnesses; it is not a statement about all `m`-ovoids or about the existence question.
