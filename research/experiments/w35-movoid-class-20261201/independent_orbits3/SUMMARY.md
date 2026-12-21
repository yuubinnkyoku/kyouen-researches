# Independent check: PSp(4,5)-orbits of 3-ovoids of W(3,5)

Date: 2026-12-01. Scripts: `orbits3.py` (board, group, sampling, invariants, orbit sizes),
`postprocess.py` (exact merge of sampled PSp₀-orbits into PSp-orbits). Output: `result.json`.

## 1. Board (verified)

* Points: the 156 one-dimensional subspaces of F₅⁴, canonical representative = first non-zero
  coordinate 1.
* Form: B(x,y) = x₀y₁ − x₁y₀ + x₂y₃ − x₃y₂ (alternating, non-degenerate).
* Lines: totally isotropic 2-spaces. Each line = the 6 pairwise-isotropic points of a maximal
  clique of the collinearity graph u ~ v ⟺ B(u,v) = 0, u ≠ v.
* Checks that all pass: 156 points, 156 lines, every line has 6 points, every point lies on
  6 lines, the collinearity graph is 30-regular (156·30/2 = 2340 collinear pairs), every
  collinear pair lies on exactly one line (2340 pairs on a line), and all points of a line are
  pairwise isotropic. A 3-ovoid is a 78-point set meeting every line in exactly 3 points
  (the 78 is forced by double counting: 156·3 = 6·|S|).

## 2. Group

* Transvections T_u = I + u(Au)ᵀ (A = matrix of B) generate Sp(4,5).
* The point stabiliser PSp(4,5)₀ was built as an explicit permutation group on the 156 points
  by closure. Its order came out **30000 = 4 680 000/156**, i.e. exactly the full point
  stabiliser, which validates the representation. |Sp| = 9 360 000, |PSp| = 4 680 000.
* A coset-representative table g_q (g_q·base = q) was built for all 156 points, with inverses.

## 3. Finding 3-ovoids

A plain exact DFS (fix point 0, choose 2 points on each of the 6 lines through it, propagate)
was implemented but is far too slow in pure Python (the through-0 solution set has 3.029·10⁸
elements), so sampling was done by randomised 1–1-swap simulated annealing on 0/1 vectors with
(incidence)ᵀx = 3 on every line, keeping the base point 0 inside. **Every returned candidate
was independently verified** to be a 3-ovoid before use. 36 distinct verified 3-ovoids through
point 0 were processed (the run produced 80 candidates; candidates whose PSp₀-orbit did not
contain the base point, k = 0, were discarded).

## 4. Exact orbit size / stabiliser without a huge orbit BFS

Let S be a 3-ovoid containing the base point and o = |PSp₀·S| ≤ 30000 (computed by explicit
BFS, ≤ 30000 nodes, under the full generating set). For q ∈ S let T_q = g_q⁻¹S, which also
contains the base point. Then

  |Stab_PSp(S)| = k · |Stab_{PSp₀}(S)|,   k = #{q ∈ S : T_q ∈ PSp₀·S},

because {g : g·base = q} = g_q·PSp₀ is a coset, and {g ∈ Stab(S) : g·base = q} is a coset of
Stab_{PSp₀}(S) whenever it is non-empty. Hence

  **orbit_size(PSp) = 156·o/k,  |Stab_Sp| = 9 360 000/orbit_size = 2·|Stab_PSp|**

(−I acts trivially, so Sp-orbits and PSp-orbits coincide as sets). Every size obtained divides
4 680 000, as it must.

**Why PSp₀-orbits are finer than PSp-orbits.** A PSp-orbit of size n contains n/2 through-base
3-ovoids, split into 78/k PSp₀-orbits (k = length of the stabiliser orbit of the base point).
So distinct PSp₀-orbits do not by themselves give distinct PSp-orbits. Two 3-ovoids T₁,T₂ are
in the same PSp-orbit iff ∃q : g_q⁻¹T₂ ∈ PSp₀·T₁. This exact coset test was run on every pair
with equal orbit size, equal 4-cycle count and equal spectrum (a necessary condition), and it
merged 5 pairs: 36 sampled PSp₀-orbits → **31 distinct PSp-orbits**.

## 5. Result: orbits found

Sample of 36 verified 3-ovoids → 31 distinct PSp(4,5)-orbits.

| orbit size | # orbits found | \|Stab_PSp\| | \|Stab_Sp\| |
|---|---|---|---|
| 4 680 000 | 19 | 1 | 2 |
| 2 340 000 | 8 | 2 | 4 |
| 1 560 000 | 1 | 3 | 6 |
| 1 170 000 | 1 | 4 | 8 |
| 936 000 | 1 | 5 | 10 |
| 234 000 | 1 | 20 | 40 |

Sum of the sampled orbit sizes: **111 540 000**. The recorded total number of 3-ovoids is
605 800 000, so the sample accounts for 111 540 000 and leaves 494 260 000. Since every orbit
has size ≤ 4 680 000, at least ⌈494 260 000/4 680 000⌉ = 106 further orbits exist, i.e.
**≥ 137 orbits in total** (the crude bound from the total alone is ≥ 130). The sample therefore
establishes a lower bound, not the classification; the consistent identity is

  605 800 000 = 111 540 000 + 494 260 000.

The generic 3-ovoids (19 of the 31 orbits) have **trivial projective stabiliser**: |Stab_PSp| = 1
(|Stab_Sp| = 2 = {±I}), so their orbit is the whole group of order 4 680 000.

## 6. Do the invariants separate the orbits?  No.

Invariants used, all from the induced collinearity graph on the 78 points (u ~ v ⟺ B(u,v)=0):

* regular of degree 12 (no information),
* every adjacent pair has exactly 1 common neighbour, every non-adjacent pair 0–4,
* triangle count 156 (constant), 4-cycle count 3204 … 3660 (varies),
* spectrum (78 real eigenvalues, computed to 9 decimals).

31 orbits fall into **25 invariant classes**: the full invariant (#4-cycles, #triangles, the
two common-neighbour histograms) does **not** separate the orbits. Collision groups:
{1,3}, {8,29,34}, {15,17,20}, {10,33}. The spectrum alone gives 29 classes (collisions
{8,29} and {15,20}), so on this sample the spectrum is a *better* discriminator than the
4-cycle/common-neighbour data, but it is still not complete. An explicit isomorphic-graph
analysis is needed to separate the remaining orbits; note that equal invariants here are
genuinely different PSp-orbits, confirmed by the exact coset test.

## 7. Caveats

* The sample is random, not exhaustive: 31 orbits is a lower bound. The exact number of
  PSp(4,5)-orbits on all 605 800 000 3-ovoids was not determined (it needs an exhaustive
  canonical-augmentation search over 3.029·10⁸ through-point solutions, or a classification
  of the 228 configuration orbits of the point stabiliser).
* `k` uses the exact coset test; if a candidate's PSp₀-orbit is the full 30000 (trivial
  stabiliser in PSp₀), then k = 1 and the orbit is the full |PSp| = 4 680 000.
* With 4 680 000/234 000 = 20, the smallest sampled orbit has stabiliser of order 20 in PSp.
