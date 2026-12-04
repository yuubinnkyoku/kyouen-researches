# The 2-ovoid partition of W(3,q) as a coordinate system for m-ovoids

## What was tested

`W(3,7)` admits a partition into four pairwise disjoint 2-ovoids
(`w37-k53-20261202/independent_m3_partitions/partition_2ovoids.json`,
re-verified here from scratch: 4 parts, 100 points each, disjoint, union = 400,
each part meets every isotropic line in exactly 2 points).

Because a 2-ovoid meets every isotropic line in exactly 2 points, the partition
splits every line into `r = 4` labelled pairs.  For an m-ovoid `S` put

    k_i(L) = |S cap L cap P_i|.

The pairs are fixed by the geometry and do not depend on `S`, so `k` is a
*coordinate* of `S` and not just a counting device.  This script measures that
coordinate system, and checks a claim inherited from
`w37-polarity-partition-20261204/partition.py` that turns out to be false.

## Results

**1. Pattern theorem (proved, then verified).**
`sum_i k_i(L) = |S cap L| = m` and `0 <= k_i(L) <= |L cap P_i| = 2` for every
line and every `i`, because the parts partition the points.  Hence
`#{i : k_i(L) = 2} <= floor(m/2)`.  The number of parts is forced:
`r * 2(q^2+1) = (q+1)(q^2+1)` gives `r = (q+1)/2`, so at `q = 3` the partition
is a 2-ovoid plus its complement (`r = 2`) and at `q = 7` it has four parts.

Verified exhaustively on every available case; the per-line patterns found are:

| q | m | witness | distinct patterns | allowed shapes | within-part edges |
|---|---|---|---|---| ---|
| 7 | 4 | stored 4-ovoid | 19 | (0,1,1,2) / (0,0,2,2) / (1,1,1,1) | 355 |
| 7 | 4 | its complement | 19 | same | 355 |
| 7 | 4 | 4-ovoid vs conjugate partition | 19 | same | 328 |
| 7 | 4 | its complement vs conjugate | 19 | same | 328 |
| 7 | 2 | partition part | 1 | (0,0,0,2) | 400 |
| 7 | 2 | 2-ovoid vs conjugate partition | 10 | (0,0,0,2) / (0,0,1,1) | 55 |
| 3 | 2 | stored 2-ovoid + complement | 1 | (0,2) | 40 |

**2. Corollary set is *conditional* for m = 3.** A tempting but wrong reading is
"m = 3 forces (2,1,0,0) on every line".  With four parts, both `(2,1,0,0)` and
`(1,1,1,0)` sum to 3 with every entry at most 2, so a line need not carry a full
pair.  Consequently the three candidate corollaries — exactly 400 within-part
edges, `sum_p r(p) = 400`, `|F| >= 100` — hold **only** under the extra
assumption that every line has a full pair, which is not implied.  The admissible
local state space for `m = 3` is 16 of the `C(8,3) = 56` triples of a line (12
permutations of `(2,1,0,0)` plus 4 of `(1,1,1,0)`).

**3. A closed-form identity (new).** With

    a_i = #{L : k_i = 2},  b_i = #{L : k_i = 1},  z_i = #{L : k_i = 0},
    c_i = |S cap P_i|,

each point of `S cap P_i` lies on exactly `q+1` isotropic lines, so

    2 a_i + b_i = (q+1) c_i        (verified in every case above)

and the three line counts per part sum to `L = (q+1)(q^2+1)`.  Summing over the
`r = (q+1)/2` parts with `sum_i c_i = m(q^2+1)`:

    sum_i z_i  -  sum_i a_i  =  (q^2+1)(q+1) * ( (q+1)/2 - m ).

So `sum_i a_i = sum_i z_i` exactly when `m = (q+1)/2`, the complement-closed
case.  Checked: q=7,m=2 gives `855-55 = 800` and `1200-400 = 800` (prediction
`400*2 = 800`); q=7,m=4 gives `355-355 = 0` and `328-328 = 0`; q=3,m=2 gives
`40-40 = 0`.

**4. Correction of a false equality.**
`partition.py` (and the prose of K1643 定理 E) asserted

    sum_i (#edges of W[S cap P_i])  =  #{L : some i has k_i(L) = 2}.

It fails because the parts partition the **points**, not the edges: an edge of
`W[S]` may join two different parts.  Measured on the stored 4-ovoid:
`sum_i e_i = 355` while `#{L : some i has k_i = 2} = 316` and `#edges(W[S]) = 2400`.
The per-part equality `e_i = #{L : k_i(L) = 2}` is correct; only the sum is not.
The bound `sum_i e_i <= floor(m/2) * L` that K1643 records is correct, but it is
attained only by the union-of-parts family (`m = 4`: `800`), not by a generic
4-ovoid (`355`).

**5. Complement symmetry at m = (q+1)/2.**  Complementing a 4-ovoid of `W(3,7)`
is again a 4-ovoid and sends `k_i -> 2 - k_i`, so `sum_i a_i` is preserved.  Both
4-ovoids gave 355 (partition `P`) and 328 (conjugate `Pconj`) independently.
The pattern *multisets* are not equal, so the invariance is only of the aggregate.

**6. A second partition, and its joint refinement.**  A pseudo-random product of
14 symplectic transvections `x -> x + lam * <x,a> * a` (verified to preserve the
form on all 160 000 point pairs) carries the partition to a genuinely different
one.  The joint refinement of the two partitions has all 16 cells non-empty but
of unequal size (16 to 42), so the two coordinate systems are independent enough
to be used jointly and not orthogonal enough to be an affine-plane structure.

## What this does not do

It does not decide Q9.1.  The pattern constraint is a real restriction on the
local structure but both admissible `m = 3` shapes remain globally consistent
with every identity verified here.

## Files

- `pattern.py` — builds nothing itself; imports the from-scratch `W(3,q)`
  builder of `w37-polarity-partition-20261204/geom.py`, constructs the conjugate
  partition, and runs every check above as an `assert`.
- `output/report.json` — all histograms, per-part tables, cell sizes, and the
  falsified-identity record.

Run `python pattern.py` (about 90 s, dominated by the two `W(3,q)` builds).

## 9. Does the partition hypothesis generalise? (q = 5)

The pattern theorem needs a partition into `r = (q+1)/2` disjoint 2-ovoids. At
`q = 3` (`r = 2`) it is automatic, at `q = 7` (`r = 4`) the stored partition
exists. At `q = 5` (`r = 3`) existence is not known. `q5_partition_probe.py`
fixes one stored 2-ovoid and asks whether the remaining 104 points split into two
52-point 2-ovoids: after 251 restarts / 110 s the best defect was 68 (out of 156
lines). This is **not** a proof of non-existence — it only rules out 3-partitions
containing that particular 2-ovoid. Recorded as an open sub-question.

## 10. Why this cannot be turned into a parameter-only exclusion

`singer_elliptic_probe.py` builds an element of `GL(4,7)` of order 50 (a Singer
cycle, then its 8th power) whose eight orbits on `PG(3,7)` each have 50 points
and are caps — by Ebert (1985) these are elliptic quadrics. Findings:

- all eight orbits are caps: every one of the 2850 lines of `PG(3,7)` meets each
  in at most 2 points, and no orbit is a 2-ovoid;
- **every** one of the 56 unions of three orbits has 150 points and plane numbers
  exactly `{17, 24}` — precisely the plane type a 3-ovoid of `W(3,7)` would have,
  since `|S cap x^perp| = (q+1)m - q[x in S]` gives 24 or 17;
- none of the 56 is a 3-ovoid, and all of them have isotropic-line intersection
  numbers spread over the whole range `0..6`.

So the plane-type condition, and with it any argument phrased in the size of `S`,
the plane numbers, or the parameters of the associated two-weight code, is
already satisfied by honest subsets. The obstruction to Q9.1 has to come from the
polarity-specific line data — which is where the partition pattern (§2, §5) and
the local clique theorem (K1643) live.

### A caution about the published mechanism

BLP describe the partition of `W(3,q)` into 2-ovoids by pairing eight Singer
elliptic quadrics with an extra symmetry `ρσ`. The pairing is **not** automatic:
for the Singer cycle used above, and for a second one chosen independently, *no*
union of two orbits is a 2-ovoid at all (0 of 28 pairs each time), so no perfect
matching of the eight orbits into four 2-ovoids exists. Different Singer cycles
are conjugate in `GL(4,7)` but not by elements preserving the symplectic form, so
they sit differently against the polar space; only the `ρσ`-compatible choice
produces 2-ovoids. Consequently neither `singer_elliptic_probe.py` nor this
experiment reproduces the partition from a generic Singer cycle — the stored
partition remains an input, not a derived object. (Only two Singer cycles were
sampled; this is an observation, not a theorem about all of them.)
