# W(3,7) 3-ovoid: the 2-ovoid-partition route — proof notes and data

Dir: `research/experiments/w37-k53-20261202/independent_m3_partitions/`
Run: independent attack on **BLP Question 9.1** — *does W(3,7) have a 3-ovoid?* — via the
Bamberg–Law–Penttila partition of W(3,q) into 2-ovoids (q = 7 ⇒ four 2-ovoids of 100 points).

Every label below is one of **PROVED** (mathematical argument, written out),
**VERIFIED** (exact integer computation reproducible from the files in this dir),
**TESTED** (heuristic evidence, no proof).

---

## 0. Verdict

| item | status |
|---|---|
| explicit partition of W(3,7) into **four disjoint 2-ovoids** | **VERIFIED** (§1, `partition_2ovoids.txt`) |
| per-line type classification of a hypothetical 3-ovoid over that partition | **PROVED** (§3): only `(2,1,0,0)` and `(1,1,1,0)` |
| counting identities + the exact feasible set of `(t₁,…,t₄)` | **PROVED / VERIFIED** (§3): 491 572 feasible profiles, no contradiction |
| new obstruction: no 3-ovoid meets a part in 100 points (would give an ovoid) | **PROVED** (§4), `t_i ≤ 99` |
| `t_i = 99` forces a rigid "pencil-minus-one-point" fingerprint | **PROVED** (§4.2) |
| *all* linear-algebraic / LP / spectral arguments are blind to m = 3 | **PROVED** (§2, Theorem A) |
| explicit 3-ovoid | **NOT FOUND** (best: 8 defective lines, §5) |
| 3-ovoid does not exist | **NOT PROVED** — rigorously open here |

So: the partition route delivers a **verified structural skeleton** (§1), a **proof that the
aggregate counting conditions of that skeleton are consistent** (§3) — i.e. the partition cannot
give a counting contradiction — plus one **genuinely new obstruction** (§4), and an
explanation of *why* every relaxation/spectral attack so far has failed (§2).

---

## 1. The partition (VERIFIED)

Board: `board_w37.txt` — W(3,7) in the standard symplectic coordinate model
(points = 1-dim subspaces of F₇⁴ with `B(x,y)=x₀y₁−x₁y₀+x₂y₃−x₃y₂`), 400 points, 400 lines.

Verified from the raw text file (`verify.py`, `make_partition.py`):

* 400 lines of 8 distinct points, every point on exactly 8 lines;
* exactly 11 200 collinear pairs = 400·C(8,2), each on a **unique** line (so the line system is
  a linear space with GQ(7,7) parameters 8/8 and 11 200 edges);
* four sets `P1..P4` (`partition_2ovoids.txt`, `partition_2ovoids.json`), each of size 100,
  pairwise disjoint, union = all 400 points;
* **every one of the 400 lines meets every P_i in exactly 2 points** (`hist = {2: 400}` for all
  four parts, `bad = 0`).

Hence a partition of W(3,7) into four 2-ovoids, as predicted by BLP Cor. 5.2 for odd q; the
existence is a *computation*, the credit for the theorem is BLP's.

Search used: `mfind.c` (single-flip WalkSAT/min-conflicts on `F = Σ_L |Σ_{p∈L} x_p − m|`,
m = 2). P1 in 34 540 iterations, P2 with P1 forbidden in 175 824, P3 with P1 ∪ P2 forbidden in
150 723; **P4 is then forced to be the complement** — and it is automatically a 2-ovoid (an
internal consistency check that only passes if P1, P2, P3 are genuinely correct). Nothing was
assumed about P4.

Extra structure (VERIFIED, `partition_structure.json`): each part P_i together with its 400
"line pairs" forms an **8-regular, triangle-free graph G_i on 100 vertices** with 400 edges —
i.e. the partition splits every line's C(8,2) = 28 pairs into 4 pairs, one per part.

---

## 2. Theorem A (PROVED): the whole linear relaxation is m-blind

Let `A` be the 400×400 point–line incidence matrix, `1` the all-ones vector.

**Lemma A1.** `A·1 = 8·1`, `Aᵀ·1 = 8·1`. *(VERIFIED: all row/column sums are 8.)*

**Lemma A2.** `rank_Q A = 225`, `ker A = E_{−8}`, where `E_{−8}` is the eigenspace of the
point-collinearity matrix `C = AᵀA` (8 on the diagonal, 1 for collinear pairs, 0 otherwise) for
the eigenvalue 0, `dim E_{−8} = 175`. *(VERIFIED: `np.linalg.matrix_rank` = 225;
eigenvalues of `C` = 64 (×1), 14 (×224), 0 (×175). `C = 8I + Adj`, so `Adj` has eigenvalues
56 (×1), 6 (×224), −8 (×175) — the GQ(7,7) strongly regular graph.)*

**Theorem A.** For any rational `m`,
```
A x = m·1   ⟺   x − (m/8)·1 ∈ ker A .
```
Consequently **for every real m the solution set of the linear relaxation is a non-empty
175-dimensional affine subspace** of Q⁴⁰⁰, and the *same* statement holds for every
multiplicity m: 1-ovoids, 2-ovoids, 3-ovoids, 4-ovoids all live in the single family of
parallel affine spaces `(m/8)·1 + ker A`.

*Proof.* `A(1) = 8·1` (A1), so `A(m/8 · 1) = m·1`; and `A x = m·1 = A(m/8·1)` iff
`A(x − (m/8)1) = 0`. ∎

**Numerical confirmation** (`structure_analysis.json`): `|A(1_{P_i} − ¼·1)|_∞ = 0` for the four
parts of §1 (they realise the m = 2 coset), and 4-ovoids realise the m = 4 coset
(2·1_{P_i}, and 4-ovoids were found by the sibling run).

**Why this matters.** Any argument that only uses the equation `A x = m·1`, its LP relaxation,
the rank of A, the spectrum of the collinearity graph, or mod-2/mod-p linear algebra over a
field **cannot distinguish m = 3 from m = 2 and m = 4**: the feasible affine spaces are
isomorphic (translate one into another by `((m−m′)/8)·1`, which is a *rational*, not integral,
vector). The only obstruction available must be arithmetic/discrete (the 0/1 condition), never
linear. This is the structural reason the spread-CSP, ILP/LP and spectral attacks do not bite,
and it is why we look for a *counted* obstruction in §3–§4 instead.

(Checked and negative: the F₂ test. `rank_{F₂} A = 225 = rank_Q A`, so the F₂ solution space is
exactly the reduction of the rational kernel; `m·1` is in the column space of `A` over F₂ for
every m ∈ {1,…,8}. No parity obstruction. `gf2_report.json`.)

---

## 3. The 3-ovoid over the partition: types and identities (PROVED)

Let `S` be a hypothetical 3-ovoid: `|S| = 150`, `|S ∩ L| = 3` for all 400 lines. Put
```
a_i(L) = |S ∩ P_i ∩ L| ∈ {0,1,2}      (because |P_i ∩ L| = 2)
Σ_i a_i(L) = |S ∩ L| = 3 .
```

**Proposition 3.1 (local types).** `(a₁,a₂,a₃,a₄)` is a composition of 3 into parts ≤ 2, hence
exactly one of
```
(2,1,0,0) and its 4 permutations      — "type I"
(1,1,1,0) and its 4 permutations      — "type II"
```
8 possible patterns per line. *Proof:* parts ≤ 2 and sum 3 leave only 2+1 and 1+1+1. ∎

*Interpretation.* Type I: one part is **full** on that line (both of its points are in S), one
part is half-full, two are empty. Type II: three parts are half-full, one empty.

**Proposition 3.2 (counting identities).** With
`t_i = |S ∩ P_i|`, `f_i = #{L : a_i(L)=2}`, `h_i = #{L : a_i(L)=1}`, `F = #{type I lines}`:
```
(i)   Σ_i t_i = 150                                    (|S| = 150)
(ii)  2 f_i + h_i = 8 t_i                              (double count S_i–line incidences)
(iii) Σ_i f_i = F,   Σ_i h_i = 1200 − 2F,   F ≤ 400    (only 400 lines)
(iv)  f_i + h_i ≤ 400,   f_i ≤ 4 t_i
(v)   f_i = e(G_i[S_i])  and   f_i ≤ t_i²/4            (G_i triangle-free + Mantel)
```
*Proof.* (ii): every point of `S_i` is on 8 lines; a line with `a_i = 2` accounts for 2
incidences, `a_i = 1` for 1. (iii): summing (ii) over i gives `2F + Σh_i = 1200`; a type I line
has exactly one `a_i = 2` and one `= 1`, a type II line three `= 1`s. (v): pairs of collinear
points of `S_i` are exactly the edges of `G_i` inside `S_i`; `G_i` is triangle-free (VERIFIED
in §1: each part has 0 triangles), so its induced subgraphs are triangle-free and Mantel
applies. ∎

**Proposition 3.3 (the counting skeleton is consistent — no contradiction).** The conditions
(i)–(v) admit **491 572** vectors `(t₁,t₂,t₃,t₄)` with `Σt_i = 150`, `0 ≤ t_i ≤ 99`, and a
feasible `f_i` for each. *(VERIFIED by exhaustive enumeration, `structure_analysis.json`.)*
The feasible `(t,f)` window is wide, e.g. `t = 90 ⇒ f ∈ [320,360]`, `t = 50 ⇒ f ∈ [0,200]`.

**Corollary 3.4 (the counting of 3.2 is vacuous — this is the sharp negative result).**
(ii) is *not* a constraint at all: `Σ_{p∈S_i} 8 = Σ_L a_i(L) = 2f_i + h_i` holds for **every**
point set `S` and **every** 2-ovoid partition (it never uses `|S∩L| = 3`), and (iii) is
equivalent to (i) `|S| = 150`. *(CONFIRMED numerically on 11 junk 150-point sets: the identity
`2f_i + h_i = 8t_i` holds exactly for all of them, `nearmiss_vs_partition.json`.)* So the
complete content of the partition's local data is:

* the **type classification** (Prop. 3.1) — only `(2,1,0,0)`, `(1,1,1,0)`;
* `Σ t_i = 150`, hence the **balanced profile is impossible** (Cor. 3.5);
* the only inequality that bites: **Mantel** `f_i ≤ t_i²/4` together with `f_i + h_i ≤ 400`
  (§4).

In particular the tempting parity guess "3 = 2+1+0+0 always, so some part carries a
1-ovoid which cannot exist" is **false as stated**: type II lines `(1,1,1,0)` are not excluded
by anything, and a part carrying `a_i ∈ {0,1}` on every line would need `t_i = 50`, which is
*not* forced (and `t_i = 50` with `f_i = 0` is allowed by (i)–(v), see the `t_f_range` table).

**Corollary 3.5 (the "balanced" profile is impossible — the only arithmetic bite).**
A 3-ovoid cannot be *equally distributed* over the partition: `Σt_i = 150` and `t₁=…=t₄` would
force `t_i = 37.5 ∉ Z`. *(VERIFIED: the enumeration of §3.3 returns `balanced_t_vectors = []`.)*
So any 3-ovoid must be genuinely unbalanced with respect to any 2-ovoid partition — but *every*
unbalanced profile (491 572 of them) passes the aggregate sieve, so this does not close the
question. This also shows that a hypothetical 3-ovoid cannot be invariant under the
automorphism group of the partition (which would permute the parts and hence force the balanced
profile) — with a caveat: the parts of our partition may be pointwise-fixed by nothing, so this
only rules out the *symmetric* 3-ovoids, not all.

---

## 4. A new obstruction: the partition forbids `t_i = 100` (PROVED)

**Proposition 4.1.** If `t_i = |S ∩ P_i| = 100` for some part, then W(3,7) has an ovoid —
contradiction. Hence **every 3-ovoid satisfies `t_i ≤ 99` for all i**.

*Proof.* `t_i = 100` means `S ⊇ P_i`. Put `T = S ∖ P_i`, `|T| = 50`. For every line `L`,
`2 = |P_i ∩ L| = |S ∩ P_i ∩ L| ≤ |S ∩ L| = 3` and `|T ∩ L| = |S ∩ L| − |S ∩ P_i ∩ L| = 3 − 2 = 1`.
So `T` is a set of 50 = q²+1 points meeting every line exactly once, i.e. a **1-ovoid
(ovoid)** of W(3,7). But W(3,q) with q odd has **no ovoid** (Thas; see Bamberg–Law–Penttila,
Combinatorica 29 (2009), and the classical references there). ∎

*Note.* The no-ovoid theorem for q odd is the classical input; our own control run is
consistent with it (§5: the m = 1 search never reaches `F = 0`, best effort far away).

**Proposition 4.2 (`t_i = 99` is almost as rigid).** If `t_i = 99` then, writing `u` for the
single point of `P_i ∖ S`,
```
f_i = 392,  h_i = 8,
a_i(L) = 2 for the 392 lines not through u,   a_i(L) = 1 for the 8 lines through u,
```
so all 8 lines of the pencil at `u` are of type I with part i half-full, and
`T = S ∖ P_i` has `|T| = 51` with `|T ∩ L| = 1` for the 392 lines not through `u` and
`|T ∩ L| = 2` for the 8 lines through `u` (a "1-ovoid with a doubled pencil" — the exact
hybrid that the no-ovoid theorem does *not* immediately exclude).
*Proof.* `f_i + h_i ≤ 400` and `2f_i + h_i = 8·99 = 792` give `f_i ≥ 392`; Mantel gives
`f_i ≤ 99²/4`, and `f_i ≤ 400`; a line not through `u` has both `P_i`-points in `S`, so
`a_i = 2` on all 392 of them, so `f_i = 392` exactly, `h_i = 8`; the 8 lines through `u`
contribute the `h_i`. ∎

So the obstruction of §4 rules out the extreme profiles and constrains a hypothetical 3-ovoid
to `t_i ≤ 99`, but the remaining 491 572 aggregate profiles survive. **This is a rigorous
partial obstruction, not an exclusion.**

---

## 5. Search evidence (TESTED, with controls)

Engine `mfind.c`: single-flip WalkSAT/min-conflicts on `F(x) = Σ_L |Σ_{p∈L} x_p − m|`,
`F = 0 ⟺ m-ovoid`; `F = 0` also pins `|S| = 50m` automatically (since
`Σ_L Σ_{p∈L} x_p = 8|S|` and `Σ_L m = 400m = 8·50m`). Runs on 16 cores, 6 processes.

| target | status | cost | evidence |
|---|---|---|---|
| m = 2 (2-ovoid) | **found** | 34 540 iters | `p1.txt` (VERIFIED, 400/400 lines = 2) |
| m = 4 (4-ovoid) | **found** | **877 iters** | control, shows the engine is strong when solutions exist |
| m = 1 (ovoid) | not found | 19·10⁶ iters | consistent with Thas (no ovoid for q odd) |
| **m = 3 (3-ovoid)** | **not found** | ≈ 10⁹ iters in 6 + 6 processes | best `F = 8` (8 defective lines), see below |

m = 3 detail: 12 independent runs (seeds 11,22,33,44,55,66,101,202,303,404,505,606), 100–150 s
each, ≈ 1.0–1.5 · 10⁹ single flips total. Best configurations seen: `F = 8`
(run `m3b_505`: `F = 38 → 30 → 28 → 26 → 20 → 16 → 14 → 8`, reached at iteration 7 833),
`F = 20` elsewhere; most runs plateau far higher. For comparison the sibling run's tabu search
(6.2·10⁶ moves) plateaued at `F = 14`. **No run reached `F = 0`.**

`F = 8` means: a 150-point set with line-size histogram e.g. `{2: 4, 3: 392, 4: 4}` — 392 of 400
lines exact, 8 defective. This is *not* a witness and nothing here is a proof of non-existence.

---

## 6. What would close the problem

1. Exclude `t_i = 99` (and the other near-extreme profiles) by a pencil/ovoid-style argument in
   the spirit of §4.2 — the obstacle is exactly the "ovoid with a doubled pencil" structure,
   which is the shape of the classical "no ovoid ⇒ no near-ovoid" rigidity results; or
2. prove that the map `S ↦ (a_i(L))_L` cannot be realised for any of the 491 572 profiles, e.g.
   by a *design-theoretic* identity for the part graphs `G_i` (8-regular triangle-free on 100
   vertices) that §3.2 (v) does not use; or
3. an exhaustive search with propagation exploiting Theorem A only as a consistency check (the
   linear part is provably blind, §2, so the whole burden is on the 0/1 side).

---

## Files

| file | content |
|---|---|
| `gq.py` | coordinate model of W(3,q) (independent copy) |
| `build_board.py` → `board_w37.txt`, `board_w37.json` | verified board, 400 points / 400 lines |
| `mfind.c` | the search engine (WalkSAT/min-conflicts); rebuild with `gcc -O2 -o mfind mfind.c` |
| `p1.txt`, `p2.txt`, `p3.txt` | the three searched 2-ovoids; `P4` = complement |
| `partition_2ovoids.txt`, `partition_2ovoids.json` | **the verified 4-part partition** |
| `make_partition.py`, `verify.py` | independent verification (raw text → line-by-line counts) |
| `partition_structure.json` | part graphs: 8-regular, triangle-free, 400 edges |
| `structure_analysis.py` → `structure_analysis.json` | ranks, spectra, type classification, counting tables |
| `gf2_obstruction.py` → `gf2_report.json` | F₂ test for m = 1..8 (no parity obstruction) |
| `milp_find.py` | HiGHS MIP attempt (times out: symmetry, weak LP bound — see Theorem A) |
| `m3*.log`, `m*_ctrl.log` | honest search logs (best F reached, iterations) |
| `PROOF.md` | this file |

---

## 7. Near-miss cross-check (VERIFIED)

`nearmiss_vs_partition.py` re-reads the sibling run's 11 saved 150-point near-misses (`independent_m3/sa*.json`, best F = 14) and profiles them against OUR partition. Result: **no near-miss has `t_i = 99`** (the Prop. 4.2 fingerprint); their profiles are diffuse, e.g. `t = (44,41,36,29)`, `f = (57,48,34,21)`. So the searches do not pile up at the obstruction site of §4 — the local-search landscape is not explained by the near-ovoid fingerprint, which is consistent with the obstruction being of a global (design-theoretic) nature rather than a local one. Data: `nearmiss_vs_partition.json`.
