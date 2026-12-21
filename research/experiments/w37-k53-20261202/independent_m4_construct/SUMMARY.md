# Explicit 4-ovoids of W(3,7) — K(4) = 200 achieved constructively

**Bottom line.** An explicit 200-point set meeting each of the 400 lines of W(3,7)
in exactly 4 points is produced and verified line-by-line against the raw board
file. In fact **six** such sets are produced. The construction is the one-line
observation in the task brief: *the union of two disjoint 2-ovoids is a 4-ovoid*.
Nothing needed to be searched.

Because 4 = (q+1)/2 at q = 7, these sets are precisely **hemisystems** of
W(3,7) (they meet every line in exactly half of its 8 points, and |S| = 200 =
|P|/2). So the K(4) = 200 entry of the W(3,7) K(s) ladder now has an explicit
witness, aligned with Bamberg–Law–Penttila 2009 Cor. 5.2.

## 1. Construction

Let P1, P2, P3, P4 be the verified partition of the 400 points into four
2-ovoids (`independent_m3_partitions/partition_2ovoids.txt`, re-verified here).
For every line L and disjoint i, j:

    |(Pi u Pj) cap L| = |Pi cap L| + |Pj cap L| - |Pi cap Pj cap L|
                      = 2 + 2 - 0 = 4.

Since the union has 200 points, it is a 4-ovoid. This is a proof, not a search:
the only computational input is the 4-partition into 2-ovoids.

## 2. Verified output

Histogram of |S cap L| over all 400 board lines, for each produced set:

| set   | union      | \|S\| | histogram |
|-------|------------|-------|-----------|
| S1    | P1 u P2    | 200   | {4: 400}  |
| S2    | P1 u P3    | 200   | {4: 400}  |
| S3    | P1 u P4    | 200   | {4: 400}  |
| S4    | P2 u P3    | 200   | {4: 400}  |
| S5    | P2 u P4    | 200   | {4: 400}  |
| S6    | P3 u P4    | 200   | {4: 400}  |

* 6/6 unions verify; all 6 point sets are distinct.
* The complement of a 4-ovoid is a 4-ovoid (8 − 4 = 4), and S1^c = S6,
  S2^c = S5, S3^c = S4: the six come in **3 complementary (antipodal) pairs**,
  i.e. 3 essentially different hemisystems up to complementation.
* Each of the six meets each of the 50 lines of the verified spread in exactly
  4 points (consistent, as those are lines).

Independent board checks (all in `verification.txt`): 400 lines of 8 points,
every point on exactly 8 lines, every pair of points on at most one line, two
distinct lines meet in at most 1 point — i.e. the file really is a GQ(7,7)
point–line system, so the histogram test is the correct definition of m-ovoid.

## 3. C_4-invariance ansatz — negative for *this* spread (honest report)

The structural reasoning in the brief is correct in itself: if an ovoid S is
invariant under C_4 and C_4 acts on a line with orbits of size 4 (8 = 4+4), then
|S cap L| ≡ 0 (mod 4), so m ∈ {4} — whereas C_2 only forces m even (m = 2, 4, 6
all allowed), so C_2 cannot force m = 4. Thus a C_4-invariant 4-ovoid is
exactly "one C_4-half on each spread line".

But the counting cannot be run against the supplied spread, and this was checked
rather than assumed. Using the lemma

> (L) for a spread line L0 and a point p not on L0, exactly one point of L0 is
> collinear with p (verified: 0 exceptions among the 350 points off L0),

every collineation fixing each spread line setwise is completely determined by
its restriction sigma to L0 via g(m_M(a)) = m_M(sigma(a)), where m_M : L0 -> M is
the unique-collinear-point bijection. Testing all 8! = 40320 sigma gives:

* exactly **2** spread-preserving collineations: the identity and **one
  fixed-point-free involution** (200 2-cycles, 0 fixed points, 4 transpositions
  on each spread line);
* **no element of order 4 or 8**. In particular there is no order-8 element
  whose orbits are the 50 spread lines.

Conclusion: the supplied `spread_w37.txt` (a DFS-found spread) is **not** the
spread whose lines are the orbits of F_{q^2}^*/F_q^* ~ C_8. The ansatz is not
false — it simply does not apply to this (board, spread) pairing, and the number
of C_4-invariant 4-ovoids therefore remains uncounted here. What the data does
give is the compatible C_2: a fixed-point-free involution preserving all 50
spread lines, exactly as F_{q^2}^*/F_q^* predicts for its order-2 element
(scalar multiplication by a square root of a non-square acts on each spread
line — a 2-dimensional F_q-space — with no eigenvalue in F_q, hence as 4
transpositions). A genuine count needs the *subfield* spread of W(3,7), i.e. an
explicit identification of the board with the F_{q^2}-model; that is the
remaining piece of work, and it is independent of the existence question, which
is now settled constructively.

## 4. Is the construction general (q = 3, 5)?

"Union of two disjoint 2-ovoids" is general, but it reproduces the *hemisystem*
only at q = 7:

* An m-ovoid of W(3,q) has m(q^2+1) points; its complement is a (q+1−m)-ovoid.
* **q = 7**: 2-ovoids have 100 points, four of them partition 400, and
  2+2 = 4 = (q+1)/2 — a hemisystem. This is the case realised here.
* **q = 3** (40 points, 4 per line, m-ovoids of size 10m): 2-ovoids have 20
  points and the complement of a 2-ovoid is again a 2-ovoid (4−2 = 2), so the
  2-partition always exists — but the union is all 40 points, i.e. m = 4 = q+1,
  the **trivial** ovoid. The trick degenerates.
* **q = 5** (156 points, 6 per line, m-ovoids of size 26m): 2-ovoids have 52
  points, so a union of two disjoint ones gives m = 4 (104 points) — but the
  hemisystem value at q = 5 is m = 3, so this is *not* a hemisystem; a
  3-partition into 2-ovoids would be needed for the analogous "union" statement
  and is not established here.

So: the implication "disjoint 2-ovoids ⇒ 4-ovoid" holds for every q where
2-ovoids exist (m=2 witnesses exist at q = 3, 5, 7 in the census work), while
the numerically interesting coincidence m = 4 = (q+1)/2 is special to q = 7.

## 5. Files

| file | content |
|------|---------|
| `construct_m4.py` | independent verifier/constructor: reads the raw board, re-verifies the 2-ovoids, builds and verifies the 6 unions, complements, spread cross-check |
| `verification.txt` | full log (board axioms, 2-ovoid histograms, all 6 unions, complements, spread intersections) |
| `four_ovoids.json` | machine-readable: the 6 sets (200 point labels each), members, histograms, provenance |
| `four_ovoids.txt` | same 6 sets as plain one-line point lists |
| `c4_search.py` | spread-preserving collineation search (lemma L, all 40320 sigma) |
| `c4_invariant.txt` | its log / the negative order-4,8 result |
| `c4_group.json` | outcome record |

Reproduce: `python construct_m4.py` (≈1 s), `python c4_search.py` (≈26 s).

Point labels are the board's own 0..399; board =
`research/experiments/tau-q7-and-w35-census-20261202/w37_board.txt`,
partition =
`research/experiments/w37-k53-20261202/independent_m3_partitions/partition_2ovoids.txt`,
spread =
`research/experiments/w37-k53-20261202/independent_dfs/spread_w37.txt`.
