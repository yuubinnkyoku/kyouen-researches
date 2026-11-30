# Cross-board table of the blocking number τ for every uniform board in this repo

`tau` = the blocking number: the minimum size of a point set `C ⊆ P` that meets **every**
block of the board. This file records, for every *uniform* board in the repository (all
blocks of one size `L`) for which the recorded data allow it:

```
|P|,  L,  s = L-1,  K (maximum safe size at s = L-1),  tau = |P| - K,
#extremal (= number of sets attaining K = number of minimum blocking sets),
and the evidence path for each number.
```

Written 2026-12-01 under `research/experiments/w33-blocking-20261201/independent_table/`.
Everything below is either (i) read from an existing artifact (path + locator given) or
(ii) explicitly labelled as a **new** computation of this directory. No unrecorded value is
guessed; unrecorded values say `not recorded`.

This pass was **read-only** with respect to the rest of the repository: no existing file was
modified or deleted, no `git` command was run, and the only files created are in this
directory (`TABLE.md`, `table.json`, `verify_identity.py`, `identity_check.json`).

---

## 1. The identity `tau = |P| - K`

### 1.1 Setting

A board is a pair `(P, Blk)` with `P` a finite point set and `Blk` a family of subsets of `P`
(the blocks). It is **uniform of block size `L`** if `|B| = L` for every `B ∈ Blk`.
The `s`-game (K1300) has position set `{S ⊆ P : |S ∩ B| ≤ s for every B ∈ Blk}`; call those
`S` **safe**, and let

```
K = K(s) = max { |S| : S safe }        (maximum safe size at parameter s).
```

### 1.2 Statement

For a uniform board of block size `L` and `s = L − 1`, writing `N = |P|`:

```
K  =  N − tau,          and more precisely
{S : S safe}          =  { P \ C : C blocking },                        (sets)
{S : S maximal safe}  =  { P \ C : C minimal blocking },                (inclusion-extremal)
{S : |S| = K}         =  { P \ C : |C| = tau }.                         (size-extremal)
```

Hence `K = N − tau`, and the sets attaining `K` are exactly the complements of minimum
blocking sets, so their number equals the number of minimum blocking sets.

### 1.3 Proof (the complement of the "no block inside S" condition)

Fix `S ⊆ P` and put `C = P \ S`. Two elementary equivalences.

**(i) The safe condition is the "no block inside `S`" condition.**
Because every block has exactly `L` points, `S ∩ B ⊆ B` with `|B| = L`, so

```
|S ∩ B| = L   ⟺   S ∩ B = B   ⟺   B ⊆ S.
```

Therefore

```
|S ∩ B| ≤ L − 1  for all B   ⟺   no block B satisfies B ⊆ S.            (★)
```

For `s = L − 1` the parameterised game is *literally* the game "`S` contains no block".
(If `s ≥ L` the condition `|S ∩ B| ≤ s` is automatic and the game is vacuous; if `s < L − 1`
the condition is `|S ∩ B| ≤ s`, which is the complement of a `t`-fold blocking condition with
`t = L − s ≥ 2`, not of ordinary blocking. So the identity is specific to `s = L − 1`.)

**(ii) "No block inside `S`" is "the complement meets every block".**

```
B ⊆ S   ⟺   B ∩ (P \ S) = ∅   ⟺   B ∩ C = ∅.
```

So `S` contains a block iff some block misses `C`, i.e.

```
no block B ⊆ S   ⟺   B ∩ C ≠ ∅ for every B   ⟺   C is a blocking set.   (★★)
```

Chaining (★) and (★★): **`S` is safe at `s = L − 1` ⟺ `C = P \ S` is a blocking set.**

**(iii) The bijection reverses inclusion, so extremes swap.**
`S ↦ P \ S` is an involution of the Boolean lattice `2^P` with `S ⊆ S' ⟺ (P\S) ⊇ (P\S')`,
and `|P \ S| = N − |S|`. Hence it maps

- the safe family onto the blocking family (by (i)+(ii)),
- "maximal (by inclusion) among safe sets" onto "minimal (by inclusion) among blocking sets",
  because extending `S` shrinks `C`;
- sets of maximum size among the safe sets onto sets of minimum size among the blocking sets,
  because `|C| = N − |S|` is strictly decreasing in `|S|`.

A maximum-size safe set is automatically inclusion-maximal (a safe superset would be larger),
and dually a minimum-size blocking set is automatically inclusion-minimal, so the two
extremal statements above coincide on the size-extremal sets. This gives

```
K = max |S| = N − min |C| = N − tau,      # { |S| = K } = # { |C| = tau }.   ∎
```

### 1.4 Consequences used below

1. **`tau ≥ 1` and `K ≤ N − 1`** whenever `Blk ≠ ∅`: the empty set is safe but not blocking,
   and `P` is blocking but not safe (it contains every block, so `|P ∩ B| = L > L − 1`).
2. **When no block is disjoint from another block, the blocks are themselves blocking sets and
   `tau ≤ L`.** In a projective plane any two lines meet, so every line blocks; there
   `tau = L`, the minimum blocking sets are exactly the lines, and `#extremal = b` (PG(2,2),
   PG(2,3), PG(2,4); likewise W_11 and W_23, whose blocks pairwise meet). Conversely in an
   affine plane a line has a disjoint parallel line, so no line blocks — and indeed `tau > L`
   for AG(2,3) (5 > 3), AG(2,4) (7 > 4), AG(2,5) (9 > 5). Two boards give the finer case
   `tau = L` with `#extremal > b`, i.e. minimum blocking sets that are not blocks: AG(3,2)
   (4 = L, 56 > 14; its planes come in parallel pairs) and W_12 (6 = L, 792 > 132; every block
   is disjoint from its complementary block). Finally the 3×3 rook board has `tau = 3 = L` with
   `#extremal = 6 = b` only by coincidence: rows are disjoint from rows, so the 6 minimum
   blocking sets are the permutation (transversal) matrices, not the 6 lines — a warning that
   `#extremal = b` alone does not prove "the blocks are the minimum blocking sets". These are
   consistency observations on the recorded numbers, not new proofs.
3. **Distributions mirror per size.** For every `m`,
   `#{maximal safe sets of size m} = #{minimal blocking sets of size N − m}`.
   So the *total* number of inclusion-minimal blocking sets equals the *total* number of
   inclusion-maximal safe sets (summed over all sizes), whereas `#extremal` — the quantity
   tabulated here — only counts the largest size `m = K`. On boards with a **mixed** maximal
   spectrum the two differ; confusing them is the one realistic source of a false
   "inconsistency" (see §5).
4. **Non-uniform boards are out of scope**, and the reason is (★): for a fixed parameter `s`
   the condition `|S ∩ B| ≤ s` equals "no block inside `S`" only when `s = |B| − 1` for every
   block, i.e. only when the block size is constant. For the integer-lattice Kyouen boards
   (parameter `q`, "no `q` collinear/cocircular points") blocks of size `> q` exist, so
   `S` can be safe while containing a whole block; their `q`-game is not a blocking problem
   for a single `L`. (Their dual object would be a *multi*-blocking condition with varying
   `t = |B| − q + 1`.)
5. **Cross-check with the repo's own formulation.** K1365 states the duality
   `|S ∩ B| ≤ s ⟺ |C ∩ B| ≥ L − s` for all `B`, i.e. the complement of an `s`-safe set is a
   `(L − s)`-fold blocking set; at `s = L − 1` this is the ordinary blocking condition
   (`t = 1`) and K1369 tabulates "maximal safe count = minimum blocking count" per size for
   four boards. The argument of §1.3 is the same statement in the form needed here, plus the
   size-extremal conclusion `K = N − tau`.

---

## 2. The table

Uniform boards with `s = L − 1` recorded. Column `marks` is `K:· τ:· #ext:·` with the legend
of §3; `#ext` counts the sets of size exactly `K` (= minimum blocking sets).

| board | family | \|P\| | L | s = L−1 | K | tau | #extremal | marks | evidence (K / tau / #extremal) |
|---|---|---:|---:|---:|---:|---:|---:|---|---|
| PG(2,2) | projective plane q=2 | 7 | 3 | 2 | 4 | 3 | 7 | K:a τ:b #ext:c | K `grundy_general.json [PG2(2)_s2].max_size = 4`; #ext `[PG2(2)_s2].maximal_by_size = {4:7}`; τ identity; re-verified §4 |
| PG(2,3) | projective plane q=3 | 13 | 4 | 3 | 9 | 4 | 13 | K:a τ:a #ext:a | K K1356 "最大安全サイズ 9" + `minimal_blocking.json .maximal_safe_s3_by_size = {9:13, 7:234}`; τ `minimal_blocking.json .minimal_blocking_by_size = {4:13, 6:234}`; re-verified §4 |
| PG(2,4) | projective plane q=4 | 21 | 5 | 4 | 16 | 5 | 21 | K:a τ:a #ext:a | K `grundy_general.json [PG2(4)_s4].max_size = 16` + K1340; τ `pg2q4-blocking-duality …/minimal_blocking.json {5:21, 7:360, 8:10080, 9:280}` (K1366) |
| AG(2,3) | affine plane q=3 | 9 | 3 | 2 | 4 | 5 | 54 | K:a τ:a #ext:a | K `grundy_general.json [AG2(3)_s2].max_size = 4`; τ `independent_luniform/…/bruteforce_results.json [ag2q3_boundary_s2].minimal_blocking_sizes = {5:54}`; re-verified §4 |
| AG(2,4) | affine plane q=4 | 16 | 4 | 3 | 9 | 7 | 1,120 | K:a τ:a #ext:a | K `grundy_general.json [AG2(4)_s3].max_size = 9` + K1340; τ `ag2q4-blocking-duality …/minimal_blocking.json {7:1120, 8:120}` (K1367); re-verified §4 |
| AG(2,5) | affine plane q=5 | 25 | 5 | 4 | 16 | 9 | 28,375 | K:a τ:a #ext:a | K K1364 "極大サイズ 14/15/16", K1365 "最大安全サイズ 16"; #ext `ag2q5-s4-20261128/output/gsize_ag2q5_s4.txt` line `SIZE 16 28375 28375 28375`; τ K1369 "最小ブロッキング 9 が 28,375" |
| AG(3,2) = S(3,4,8) | affine geometry 3-(8,4,1) | 8 | 4 | 3 | 4 | 4 | 56 | K:a τ:b #ext:c | K K1293 table `K_3 = 4`; #ext `design-kyouen-witt-20261125/output/grundy_ag32.txt` line `SIZE 4 56 56 56`; τ identity (not recorded); re-verified §4 |
| AG(4,2) = S(3,4,16) | affine geometry 3-(16,4,1) | 16 | 4 | 3 | 6 | 10 | 448 | K:a τ:b #ext:c | K K1293 table `K_3 = 6`; #ext `…/grundy_ag42.txt` line `SIZE 6 448 448 448`; τ identity (not recorded); re-verified §4 |
| W_11 = S(4,5,11) | biplane 4-(11,5,1) | 11 | 5 | 4 | 6 | 5 | 66 | K:a τ:b #ext:c | K K1293 table `K_4 = 6`; #ext `…/grundy_w11_s4.txt` line `SIZE 6 66 66 66`; τ identity; re-verified §4 (τ = 5 = L, 66 = b = #blocks) |
| W_12 = S(5,6,12) | Witt 5-(12,6,1) | 12 | 6 | 5 | 6 | 6 | 792 | K:a τ:b #ext:c | K K1293 table `K_5 = 6`; #ext `…/grundy_w12_s5.txt` line `SIZE 6 792 792 792`; τ identity; re-verified §4 (792 ≠ b = 132, so most minimum blocking sets are not blocks) |
| W_22 = S(3,6,22) | Witt 3-(22,6,1) | 22 | 6 | 5 | 15 | 7 | 352 | K:a τ:a #ext:a | K K1293 table `K_5 = 15`; #ext `stats_w22_s5.txt` / `grundy_w22_s5.txt` line `SIZE 15 352 352 352` (K1341, K1376); τ K1376 "heptad（ブロッキング 7 点集合）352 個" (K1382 the same 352) |
| W_23 = S(4,7,23) | Witt 4-(23,7,1) | 23 | 7 | 6 | 16 | 7 | 253 | K:c τ:b #ext:c | K = largest maximal size, `…/grundy_w23_s6.txt` line `SIZE 16 253 253 253` (K1293, K1385 give `12: 16,744 / 16: 253`); τ identity; τ = 7 = L and #ext = 253 = b |
| W_24 = S(5,8,24) | Witt 5-(8,24) | 24 | 8 | 7 | 13 | 11 | 30,912 | K:c τ:b #ext:c | K = largest maximal size, `witt-s-spectrum-20261125/output/spectrum.json s.7.maximal_sizes = {12: 1,020,096, 13: 30,912}` (= `grundy_w24_s7.txt` line `SIZE 13 30912 30912 30912`, K1342 table); τ identity (not recorded) |
| doily = GQ(2,2) | generalised quadrangle | 15 | 3 | 2 | 10 | 5 | 6 | K:a τ:a #ext:a | K K1461 系1a **proved** ("最大の直線を含まない集合は 10 点、極値は ovoid の補集合 6 個") + `doily_spectrum.json s2.maximal_by_size = {6:10, 8:60, 9:15, 10:6}`; τ K1461 命題1 **proved** (blocking number 5, equality iff ovoid, exactly 6 ovoids); re-verified §4 |
| 3x3 rook (rows+columns) | 3×3 grid, 3 rows + 3 cols | 9 | 3 | 2 | 6 | 3 | 6 | K:c τ:b #ext:c | K = largest maximal size, `gq22-spread-blocking-20261201/output/small_boards.json [grid3x3\|s=2].maximal_by_size = {5:9, 6:6}` (= `independent_grid33/result_s2.json`); τ identity; re-verified §4 |
| M(3) inversive plane | inversive 3-(10,4,1) | 10 | 4 | 3 | 5 | 5 | 72 | K:a τ:b #ext:c | K `finite-field-kyouen-20261120/output/inv_grundy_q34.json [q=3].max_safe_size = 5` (+ `min_maximal_size = 5`); #ext `grundy_q3.txt` line `SIZE 5 72 72 72`; τ identity; re-verified §4 |
| 2×2×2 coplanar cube | 8 cube vertices, 12 planes of 4 | 8 | 4 | 3 | 5 | 3 | 8 | K:a τ:b #ext:c | K `cube-coplanar-q4-20261024/results.json maximum_safe_size = 5`, `maximal_sizes = {4:24, 5:8}`; τ identity; re-verified §4 |

Totals over the 17 rows: `tau` is determined for all of them, of which

* `K` directly recorded: 14 rows (`K:a`) — including AG(3,2)/AG(4,2)/W_11/W_12/W_22, whose `K`
  is the labelled `K_3`/`K_4`/`K_5` value of K1293's table;
* `K` only as "largest recorded maximal size": 3 rows (`K:c` = W_23, W_24, 3x3 rook);
* `tau` independently recorded, not merely inferred: 7 rows (`τ:a` = PG(2,3), PG(2,4), AG(2,3),
  AG(2,4), AG(2,5), W_22, doily), and for those same 7 `#extremal` is confirmed on the
  blocking side too (`#ext:a`);
* `tau` by the identity from a recorded `K`: the remaining 10 rows (`τ:b`).

Notes on individual rows.

- **PG(2,2), PG(2,3), PG(2,4), AG(2,3), AG(2,4), AG(2,5)**: `tau` is the classical blocking
  number and `tau = L` for the projective planes (the lines are minimum blocking sets, so
  `#extremal = b = q²+q+1`). For AG(2,3) / AG(2,4) / AG(2,5) the minimum blocking sets are
  *not* the lines (`tau = 5, 7, 9 > L = 3, 4, 5` and the counts 54 / 1,120 / 28,375 exceed
  `b = 12 / 20 / 30`); K1369 records the non-line minimum sizes 7 / 6 / 7 / 9 for
  AG(2,4) / PG(2,3) / PG(2,4) / AG(2,5) respectively, consistent with the Bose–Burton-type
  lower bounds quoted there. These are observations about the recorded numbers, not new
  proofs.
- **AG(3,2)**: `tau = 4 = L` but `#extremal = 56 > b = 14`, so minimum blocking sets of size 4
  exist that are not blocks. This is forced by the geometry: distinct planes of AG(3,2) are
  either disjoint (parallel) or meet in a line, so a single plane never blocks.
- **W_11 / W_23**: `tau = L` and `#extremal = b` (66 = 66, 253 = 253), i.e. here the minimum
  blocking sets are exactly the blocks — consistent with every two blocks of a Steiner system
  meeting nontrivially, so no block lies inside the complement of another block.
- **W_12**: `tau = 6 = L` but `#extremal = 792 > b = 132`. Since `C(12,6) = 924 = 132 + 792`,
  this says exactly "a 6-set is blocking iff it is not a block" — the two families partition
  the 6-sets. (§4 verifies this set-theoretically.)
- **W_24 s = 7** has the most lopsided maximal spectrum: 30,912 maximal 13-caps against
  1,020,096 maximal 12-caps (K1342, K1350). The tabulated `#extremal = 30,912` is the count at
  `m = K = 13` only; the total number of inclusion-minimal blocking sets is
  1,051,008 = 1,020,096 + 30,912. The same asymmetry appears in W_23 (16,744 vs 253),
  the 3×3 rook board (9 vs 6) and the 2×2×2 cube (24 vs 8) — all four are "mixed" boards
  where `#extremal` is much smaller than the total (see §5.2).
- **M(3)**: the recorded inversive-plane game forbids 4 cocircular points, which for the
  order-3 plane is exactly "no circle inside `S`" because the circles have 4 points. For
  `q ≥ 4` the same experiment still forbids only 4 cocircular points, which is *not*
  `s = L − 1`; those boards are therefore gaps (§6), not rows.

---

## 3. Legend of the marks

| mark | meaning |
|---|---|
| `a` | **directly recorded**: the number appears as a labelled value in a recorded artifact (a field such as `max_size`, `max_safe_size`, a `K_s` entry such as `K_3`/`K_4`/`K_5`, an explicit "最大安全サイズ"/"極大安全" statement, or an enumerated minimum-blocking list) |
| `b` | **derived by the identity from a recorded `K`**: `tau = \|P\| − K` with the `K` of the same row (this is exactly §1.3); used where no independent minimum-blocking enumeration exists |
| `c` | **cheap to derive from a recorded maximal-safe-size distribution**: `K` = largest key of the recorded `maximal_by_size` / `SIZE … maximal` column (one step, no new search); also used for `#extremal` = the value attached to that largest key when the blocking side was not enumerated |
| `d` | **missing**: not recorded anywhere in the repo; such boards are listed in §6 instead of receiving a row |

Each row therefore reads like `K:a τ:b #ext:c`: `K` direct, `tau` by the identity, `#extremal`
from the same distribution as `K` without an independent dual check.

---

## 4. Independent spot-check of the identity (new computation in this directory)

`verify_identity.py` (this directory, `python verify_identity.py`) enumerates **all** `2^N`
subsets of a board and, for every `S ⊆ P` with `C = P \ S`, checks the three predicates

```
A(S) : |S ∩ B| ≤ L − 1 for every block B
B(S) : no block B satisfies B ⊆ S
D(S) : C meets every block
```

and verifies `A(S) ⟺ B(S)` and `B(S) ⟺ D(C)` for **every** subset, then computes `K`, `tau`,
`#extremal`, the full size distributions on both sides, and compares them with the recorded
values of the table. Result (`identity_check.json`):

| board | \|P\| | L | s | K | tau | #extremal | mismatches A⟺B / B⟺D(C) | recorded K/tau/#ext reproduced |
|---|---:|---:|---:|---:|---:|---:|---|---|
| PG(2,2) | 7 | 3 | 2 | 4 | 3 | 7 | 0 / 0 | yes |
| PG(2,3) | 13 | 4 | 3 | 9 | 4 | 13 | 0 / 0 | yes |
| AG(2,3) | 9 | 3 | 2 | 4 | 5 | 54 | 0 / 0 | yes |
| AG(2,4) | 16 | 4 | 3 | 9 | 7 | 1,120 | 0 / 0 | yes |
| AG(3,2) | 8 | 4 | 3 | 4 | 4 | 56 | 0 / 0 | yes |
| AG(4,2) | 16 | 4 | 3 | 6 | 10 | 448 | 0 / 0 | yes |
| W_11 | 11 | 5 | 4 | 6 | 5 | 66 | 0 / 0 | yes |
| W_12 | 12 | 6 | 5 | 6 | 6 | 792 | 0 / 0 | yes |
| 3x3 rook | 9 | 3 | 2 | 6 | 3 | 6 | 0 / 0 | yes |
| doily = GQ(2,2) | 15 | 3 | 2 | 10 | 5 | 6 | 0 / 0 | yes |
| 2×2×2 coplanar cube | 8 | 4 | 3 | 5 | 3 | 8 | 0 / 0 | yes |
| M(3) inversive plane | 10 | 4 | 3 | 5 | 5 | 72 | 0 / 0 | yes |

- **12 boards, zero mismatches**, `all_identity_checks_pass = true`,
  `all_recorded_values_reproduced = true`; `K + tau = |P|` and `#extremal = #minimum
  blocking sets` hold on all of them.
- The complete safe-size distribution was also reproduced exactly for these boards, e.g.
  AG(2,4): `1, 16, 120, 560, 1800, 4128, 6688, 7200, 4440, 1120`, identical to the
  `size_counts` of `grundy_general.json [AG2(4)_s3]`; PG(2,3): `1, 13, 78, 286, 702, 1170,
  1248, 702, 117, 13`, identical to the table of K1356; doily: `1, 15, 105, 440, 1185, 2058,
  2215, 1380, 465, 75, 6`, identical to `N_k` of K1462; M(3): `1, 10, 45, 120, 180, 72`
  summing to 428 = the recorded `safe_sets` of `inversive_plane.json`.
- Boards whose block list is published in a `board_*.txt` were read from that file. Three
  boards were rebuilt from their defining rule because no board file exists: the 3×3 rook
  board (3 rows + 3 columns), the doily (points = 2-subsets of `{1..6}`, blocks = the 15
  partitions into 3 pairs) and the 2×2×2 coplanar cube (12 planes × 4 vertices). For M(3) the
  3-(10,4,1) design was constructed as the `PGL(2,9)`-orbit of the subline `P^1(F_3)` and
  validated inside the script (30 circles of size 4, every triple on exactly one circle, 428
  safe sets before `K`/`tau` are read off).
- This table is **new** and is not part of the repo's recorded data; it is a check of it.
  Being a full `2^N` enumeration it is a proof for each listed board, but it does not scale to
  PG(2,4) (21 points, not run here) / AG(2,5) / W_22 / W_23 / W_24, whose rows rest on the
  recorded enumerations cited above.

---

## 5. Consistency audit (step 4): recorded `K`, `#extremal` and minimum-blocking data

### 5.1 Rows where both sides are recorded independently — all consistent

| board | recorded maximal safe (size: count) | recorded minimal blocking (size: count) | mirror `N − m` | verdict |
|---|---|---|---|---|
| AG(2,3) | `{4: 54}` | `{5: 54}` | 9−4 = 5 | consistent |
| PG(2,3) | `{9: 13, 7: 234}` | `{4: 13, 6: 234}` | 13−9 = 4, 13−7 = 6 | consistent |
| PG(2,4) | `{16: 21, 14: 360, 13: 10,080, 12: 280}` | `{5: 21, 7: 360, 8: 10,080, 9: 280}` | 21−m | consistent |
| AG(2,4) | `{9: 1,120, 8: 120}` | `{7: 1,120, 8: 120}` | 16−m | consistent |
| AG(2,5) | `{16: 28,375, 15: 6,600, 14: 1,500}` | `{9: 28,375, 10: 6,600, 11: 1,500}` | 25−m | consistent |
| doily | `{10: 6, 9: 15, 8: 60, 6: 10}` | `{5: 6, 6: 15, 7: 60, 9: 10}` | 15−m | consistent |
| W_22 | `{15: 352, 12: 22,176, 11: 1,344}` | `{7: 352}` (heptads; the remaining minimal-blocking sizes are not catalogued) | 22−15 = 7 | consistent on the extremal size |

Sources: `pg2q3/ag2q4/pg2q4-blocking-duality-20261128/output/minimal_blocking.json`,
`gq22-spread-blocking-20261201/independent_luniform/output/bruteforce_results.json`,
`…/output/doily_spectrum.json` + K1462's minimal-blocking catalogue, K1364/K1369 and
K1376/K1382 for AG(2,5) and W_22. The independent `2^N` runs of §4 agree with every entry
(including the full doily catalogue `{5:6, 6:15, 7:60, 8:0, 9:10}` and the W_12 fact
`blocking 6-sets = 792 = C(12,6) − 132`).

**No row of the table is inconsistent.** Two arithmetic checks that would catch a wrong
count also pass: the totals of the two distributions agree on all seven boards
(1,240 / 247 / 10,741 / 36,475 for the K1369 four, 91 for the doily, 352 for W_22), and
`#extremal = #minimum blocking sets` holds per size.

### 5.2 The one trap: `#extremal` vs the *total* number of minimal blocking sets

On mixed-spectrum boards the total maximal-safe count is strictly larger than `#extremal`,
and only the total equals the total minimum-blocking count (§1.4 item 3):

| board | maximal spectrum | `#extremal` (largest size) | total maximal safe = total minimal blocking |
|---|---|---:|---:|
| PG(2,3) | 7 (234), 9 (13) | 13 | 247 |
| PG(2,4) | 12 (280), 13 (10,080), 14 (360), 16 (21) | 21 | 10,741 |
| AG(2,4) | 8 (120), 9 (1,120) | 1,120 | 1,240 |
| AG(2,5) | 14 (1,500), 15 (6,600), 16 (28,375) | 28,375 | 36,475 |
| doily | 6 (10), 8 (60), 9 (15), 10 (6) | 6 | 91 |
| W_22 | 11 (1,344), 12 (22,176), 15 (352) | 352 | 23,872 |
| W_24 | 12 (1,020,096), 13 (30,912) | 30,912 | 1,051,008 |
| W_23 | 12 (16,744), 16 (253) | 253 | 16,997 |

Comparing a total (e.g. W_24's 1,051,008) with `#extremal` (30,912) would *look* like an
inconsistency but is not one. K1369's per-size statement and K1358's per-size maximal lists
are consistent with this table when read per size. (W_22's and W_23's totals are confirmed in
K1376 and K1385 respectively: "終端 cap 23,872 個" and "終端 16,997 (12: 16,744 / 16: 253)".)

### 5.3 Rows that rest on a single recorded side

For the following rows there is **no independent minimum-blocking enumeration** recorded, so
the identity itself is the only link between `K` and `tau`; a wrong `K` would go undetected by
cross-checking:

`AG(3,2)`, `AG(4,2)`, `W_11`, `W_12`, `W_23`, `W_24`, `PG(2,2)`, `3x3 rook`, `M(3)`,
`2×2×2 cube` — of these, §4 closes the gap for all except `W_23` and `W_24` (too large for the
`2^N` sweep run here).

- For `W_23` the inferred `tau = 7` does pass an independent structural check: heptads pairwise
  meet (K1385 records the complete intersection profile `{1: 14,168, 3: 17,710}` and no 0), so
  the complement of every heptad is a safe 16-set; that already gives 253 safe 16-sets, and the
  recorded `#extremal` is also 253, so `tau = 7` and the minimum blocking sets are exactly the
  253 heptads.
- For `W_24` no such check exists in the recorded data: `tau = 11` is a pure consequence of
  `K = 13`, and the only support for `K` is the record itself (a `2^24` mask sweep with two
  independent implementations, K1342/K1350, where every 14-subset is already unsafe, so the
  maximum really is 13). A wrong `K` in the record would not be caught by any dual count here.

### 5.4 Recorded-value conflicts found

None. The only doc-level discrepancy met in this pass is a *superseded* claim, already
corrected inside the repo and not affecting the table: K1348's `k = 12` row / K1342's evidence
once listed the W_24 dodecads as maximal at `s = 7`; K1350's full DP shows the dodecads are
non-maximal (`G = 1`) and the maximal 12-caps are 1,020,096 other sets. The table above uses
the corrected numbers, and `K = 13` / `#extremal = 30,912` is unaffected.

---

## 6. Gaps — every uniform board in the repo whose `K` at `s = L − 1` is NOT recorded

`d` in the sense of §3. For each board, what *is* recorded (and why it does not determine
`tau`). None of these can be filled without a new computation: for `s < L − 1` the recorded
data describes the complement of a `t`-fold blocking set with `t = L − s ≥ 2`, not the
blocking number.

| # | board | \|P\| | L | s = L−1 required | what IS recorded | why insufficient |
|---:|---|---:|---:|---:|---|---|
| 1 | PG(2,5) | 31 | 6 | 5 | s=2 (`grundy_general.json [PG2(5)_s2]`, 41,572 caps, maximal `{6: 3,100}`) and s=3 (`grundy_pg2q5_s3.txt`, K1361, 7,906,892 positions, maximal 9/10/11) | both `s < 5`: their complements are 3-fold / 2-fold blocking sets |
| 2 | PG(2,7) | 57 | 8 | 7 | s=2 only (`grundy_pg2q7_s2.txt`, 2,446,460 caps, maximal `{6: 625,632 / 8: 16,758}`) | `s = 2`; also no `s ≥ 3` data at all |
| 3 | PG(2,8) | 73 | 9 | 8 | s=2 census only (`census_pg2q8.txt`, 19,550,350 caps, maximal `{6 / 10}`) | census (size distribution), different `s` |
| 4 | PG(2,9) | 91 | 10 | 9 | s=2 census only (`K1352`, 128,917,712 caps, maximal `{6, 7, 8, 10}`) | census, different `s` |
| 5 | AG(2,2) | 4 | 2 | 1 | s=2 only (`grundy_general.json [AG2(2)_s2]`), which is the vacuous `s = L` game (all 16 subsets safe, maximal `{4: 1}`) | `s = L` is vacuous; `s = 1` never computed |
| 6 | AG(2,7) | 49 | 7 | 6 | s=2 (`stats_ag2q7_s2.txt`, 1,108,724, maximal `{6, 7, 8}`) | `s = 2` |
| 7 | AG(2,8) | 64 | 8 | 7 | s=2 (`census_ag2q8.txt`, 9,136,801, maximal `{6, 8, 10}`) | `s = 2` |
| 8 | AG(2,9) | 81 | 9 | 8 | s=2 (`ag2q9-cap-game-20261128/output/ag2q9_spectrum.json`, K1354, 63,277,282, maximal `{6..10}`) | `s = 2` |
| 9 | AG(2,11) | 121 | 11 | 10 | s=2 cone data (`ag2q13-childprofile-determinacy-20261128/out/cq11.json`, max_G 3, cone maximal counts 7–12) | `s = 2`; board is built in-script, no `board_ag2q11.txt` |
| 10 | AG(2,13) | 169 | 13 | 12 | s=2 cone data (`…/out/cq13.json`, max_G 5) | `s = 2`; board built in-script |
| 11 | W(3,3) = GQ(3,3) | 40 | 4 | 3 | s=1 complete spectrum (`w33-ovoid-20261201/output/w33_s1_spectrum.json`, K1463, 40,055 positions, maximal `{4: 90 / 7: 2,880}`) | `s = 1`; K1463's own 限界 states "s=3（直線を含まない）… 極小ブロッキング集合の列挙に還元できるが未計算" |
| 12 | M(4) inversive plane | 17 | 5 | 4 | s=3 (`inv_grundy_q34.json [q=4]`, `grundy_q3/q5` family; 4,914 positions, `max_safe_size = 5`, maximal size 5 only) | the recorded game forbids 4 cocircular points, i.e. `s = 3 < L − 1 = 4` |
| 13 | M(5) inversive plane | 26 | 6 | 5 | s=3 (`grundy_q5_recheck.txt`, 47,152 positions, maximal `{5: 10,400 / 6: 5,200}`) | `s = 3 < 5` |
| 14 | M(7) inversive plane | 50 | 8 | 7 | s=3 (`grundy_q7.txt`, 2,551,236 positions) | `s = 3 < 7` |
| 15 | M(8) inversive plane | 65 | 9 | 8 | s=3 (`grundy_q8.txt`, 15,665,794 positions) | `s = 3 < 8` |
| 16 | M(9) inversive plane | 82 | 10 | 9 | s=3 (`grundy_q9.txt`, 88,504,364 positions) | `s = 3 < 9` |
| 17 | Suzuki–Tits inversive plane, order 8 | 65 | 9 | 8 | s=3 (`grundy_tits_q8.txt`, 15,694,914 positions) | `s = 3 < 8` |

Additional boards that are **excluded from the census rather than gaps** (with the reason):

- **Integer-lattice Kyouen boards** (`n×m` grids, `2×2×2`-type cubes at other parameters,
  prisms, the `3×3×3` cube, …): blocks have several sizes, so a fixed `s = q − 1` is not
  `|B| − 1` for all `B` and the identity's first equivalence fails (§1.4 item 4). The one
  exception with a uniform block family is the `2×2×2` coplanar cube, which is a row above.
- **`AG(2,q)` / `PG(2,q)` "lines + circles" boards** (e.g. `AG(2,3)` with 12 lines + 18
  circles): non-uniform (sizes 3 and 4).
- **Vacuous parameters on boards already tabulated** (`W_24 s = 8`, `AG(2,3) s = 3`,
  `PG(2,3) s = 4`, `AG(3,2)/AG(4,2) s = 4`, `PG(2,2) s ≥ 3`, …): `s ≥ L`, so every subset is
  safe, `K = |P|`, and the identity would return `tau = 0`, which is *not* the blocking
  number. These are not blocking data.
- **Design boards at other `s`** (`W_24 s = 1..6`, `W_22 s = 3, 4`, `W_23 s = 4, 5`,
  `W_11 s = 3`, `W_12 s = 3, 4`): all `s < L − 1`, already recorded and deliberately not used.
- **`PG(2,q)` for `q ≥ 11`**: no such board exists in the repo (the `q = 11, 13` board files
  are `AG(2,q)`).

---

## 7. Files in this directory

| file | role |
|---|---|
| `TABLE.md` | this report |
| `table.json` | machine-readable rows, marks, evidence paths, gaps, consistency checks |
| `verify_identity.py` | new independent `2^N` checker of `A ⟺ B ⟺ D(complement)` and of `K`, `tau`, `#extremal` on 12 boards |
| `identity_check.json` | its output (all checks pass; all recorded values reproduced) |

Reproduce the check with:

```sh
python research/experiments/w33-blocking-20261201/independent_table/verify_identity.py
```
