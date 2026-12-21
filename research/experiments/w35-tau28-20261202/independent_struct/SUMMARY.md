# Independent verification — W(3,5) spread / blocking-set structure

Scope: fresh code (no reuse of any other agent's script), reading only
`../../w35-close-k1-tau-20261201/independent_tau/board.txt` (156 points, 156 lines
of 6 point ids). Everything below is recomputed from that file.
Working dir: `research/experiments/w35-tau28-20261202/independent_struct/`.

## PASS/FAIL

| # | Claim | Verdict | Exact numbers |
|---|-------|---------|---------------|
| 1a | greedy spread: 26 pairwise disjoint lines covering all 156 points | **PASS** | 26 lines, every point covered exactly once |
| 1b | between two distinct spread classes the collinearity relation is a perfect matching | **PASS** | all 26·25 = 650 ordered class pairs: every point has exactly 1 neighbour in the other class (degree set {1}) and the map is onto (26 images). 0 bad pairs |
| 2 | total number of spreads (exact covers by 26 lines) | **PASS** | **300** (matches the earlier claim). Two independent search orders (MRV and lexicographic-first) both give 300 and the identical 300 distinct 26-line sets |
| 2b | number of spreads containing a fixed line L | **PASS** | **50 for every one of the 156 lines** (min = max = 50; Σ = 7800 = 26·300) |
| 3 | sharpened bound: a blocking C with \|C\|=28 has \|C ∩ L\| ≤ 3 for every line L | **PASS** | proof check + exhaustive ILP over all 156 lines: for every line there is **no** blocking 28-set with ≥ 4 points on it (156/156 infeasible) |
| 3b | hypothesis "every line lies in some spread" | **PASS** | every line lies in exactly 50 of the 300 spreads (0 lines with 0) |
| 4 | identity Σ_x C(e(x),2) = 6C(K,2) − 15(156−K) − 36X + 10E | **PASS** | holds exactly on 9 random sets K ∈ {1,6,13,28,29,40,78,130,155} and on W29 (LHS = RHS = 143) |
| 4b | E ≤ 18 for K = 28 | **PASS** | derivation below: E = 12 + a, a ≤ 6 |
| 5 | W29 = 4 on L0 + 5×2 through x=77 + 5×3 through y=146 | **PASS** | group sizes 4 / 10 / 15, disjoint, union = W29 (29 points); 11 multi-lines distinct; every W29 point on exactly 1 multi-line and on exactly 5 lines meeting W29 only in itself |
| 6a | W29 blocks all 156 lines | **PASS** | line-load histogram {1:145, 2:5, 3:5, 4:1} (Σ = 174 = 6·29) |
| 6b | removing any single W29 point leaves exactly 5 lines uncovered (every point essential) | **PASS** | all 29 points: exactly 5 uncovered lines each, and those are the 5 "private" lines |
| 6c | no 27-point blocking set exists | **PASS** | strengthened ILP infeasible in 30.4 s (formulation: cover all 156 lines, k_L ≤ 2 for all L, Σx ≤ 27) |
| 6d | max partial ovoid of W(3,5) = 18 (the cited K(1)=18) | **PASS (recomputed)** | ILP optimum = 18, dual bound 18.000000000001, status OPTIMAL, 38.8 s |

Computer: Python 3.12 + `scipy.optimize.milp` (HiGHS). No other agent's code was used.

## Detail per item

### 1. Spread structure (`s1_spreads.py`, `spreads.json`)

Board sanity first: all 156 lines have 6 distinct points, every point on 6 lines,
2340 = 156·15 line pairs all distinct, degree 30, and the collinearity graph is
srg(156,30,4,6) (0 mismatching pairs).

Greedy exact cover (always extend the uncovered point with the fewest available
lines): 26 lines
`[0, 7, 14, 21, 28, 35, 58, 62, 66, 75, 79, 83, 87, 91, 100, 104, 108, 112, 116, 125, 129, 133, 137, 141, 150, 154]`,
each point covered exactly once (no multi-cover, so the lines are pairwise disjoint).

1b: for every ordered pair (i,j), i ≠ j, of spread classes, every p ∈ class i has
exactly one neighbour in class j (so the induced bipartite graph is 1-regular on
both sides of size 6) and the neighbour map is injective/surjective: a perfect
matching. 650/650 pairs OK.

### 2. Spread enumeration (exhaustive)

DFS over exact covers, branching only on the uncovered point with the fewest
still-available lines (so each spread is generated exactly once). Result **300**,
identical under a second, independent branching rule (always the smallest
uncovered point), and 300 distinct line-sets (no duplicates). All 300 sets are
verified to be 26-line covers of 156 points. Each of the 156 lines occurs in
exactly **50** spreads (uniform; 26·300 = 7800 = 156·50).

### 3. Sharpened line bound for |C| = 28

Proof (verified logic, all hypotheses checked):
* spread S: Σ_{L∈S} k_L = |C| = 28 (S partitions the points), so
  Σ_{L∈S}(k_L − 1) = 28 − 26 = 2.
* C blocking ⇒ k_L ≥ 1 ⇒ every term ≥ 0 ⇒ every term ≤ 2 ⇒ k_L ≤ 3 for all L ∈ S.
* every line lies in some spread (verified: 50 spreads each) ⇒ k_L ≤ 3 for **all** 156 lines.

The "every line lies in a spread" hypothesis is not just checked on one spread: the
enumeration shows every line is in 50 spreads.
Exhaustive confirmation: for each of the 156 lines L, the ILP
{blocking, Σx = 28, Σ_{p∈L} x_p ≥ 4} is infeasible (156/156, 4.3 s total).

*Caveat (reported, not assumed):* the bound is a conditional statement. Whether any
28-point blocking set exists at all is **not** settled here — the bare minimum-blocking
ILP reached primal 29 / dual bound 27 within 120 s (time limit), and the
"size ≤ 28, k_L ≤ 3" feasibility ILP also hit its 240 s limit. So the sharpened bound
is verified as a statement about all blocking 28-sets (there are no counterexamples on
any line), but vacuity of the hypothesis is left open.

### 4. Identity and E ≤ 18

k_L = |C ∩ L|, e_L = k_L − 1, e(x) = Σ_{L∋x} e_L, X = 6K − 156, E = Σ_L C(k_L,2),
T = Σ_x C(e(x),2). Verified exactly (integers, no tolerance) that
T = 6C(K,2) − 15(156−K) − 36X + 10E
for K ∈ {1,6,13,28,29,40,78,130,155} (random sets) and for W29 (K=29: X=18, E=26,
T=143=RHS). For K=28 the identity specialises to T = 10E − 84.

Derivation of E ≤ 18 (K = 28, C blocking):
* Σ_L k_L = 6K = 168, and 168 − 156 = 12 = Σ_L e_L.
* blocking ⇒ k_L ≥ 1; §3 ⇒ k_L ≤ 3, so k_L ∈ {1,2,3}.
* let a = #{L : k_L = 3}, b = #{L : k_L = 2}, c = #{L : k_L = 1}. Then
  a + b + c = 156 and 3a + 2b + c = 168 ⇒ **2a + b = 12**, hence a ≤ 6 and b = 12 − 2a ≥ 0.
* E = 3a + b = 12 + a ≤ **18** (and E ≥ 12; equality E = 18 ⇔ a = 6, b = 0, i.e.
  6 lines with 3 points and 150 lines with exactly 1).
* Consistency with the identity: T = 10E − 84 = 36 + 10a, i.e. 36 ≤ T ≤ 96.
  (The identity alone gives only the weaker lower bound E ≥ 9 from T ≥ 0; the upper
  bound E ≤ 18 comes from k_L ≤ 3 plus 2a + b = 12.)
* Sanity check that `blocking` is essential: a random 28-set has a line with 4 points
  (k-histogram includes 4:2) and E = 72 ≫ 18; also W29 minus a point has a 4-point line
  and E = 24 but is not blocking (5 uncovered lines).

### 5. Decoded structure of W29 (`s2_identity_w29.py`, `identity_w29_control.json`)

L0 = line 122 = {24, 39, 77, 95, 108, 146}; x = 77, y = 146 both on L0 (collinear),
neither is in W29; W29 ∩ L0 = {24, 39, 95, 108} (4 points).
The 11 multi-lines (lines with ≥ 2 points of W29) and their W29 points:

| line | W29 ∩ line | through |
|------|------------|---------|
| 122 | 24 39 95 108 | L0 (contains x=77, y=146 ∉ W29) |
| 32 | 69 73 | x |
| 36 | 7 103 | x |
| 59 | 47 112 | x |
| 103 | 20 125 | x |
| 141 | 35 99 | x |
| 11 | 1 131 141 | y |
| 49 | 49 72 123 | y |
| 75 | 14 57 90 | y |
| 96 | 19 67 113 | y |
| 148 | 44 62 85 | y |

Checks: the 11 lines are distinct; groups (4 on L0, 5×2 on lines through x, 5×3 on
lines through y) are pairwise disjoint and their union is exactly W29 (4+10+15 = 29);
every W29 point lies on exactly one multi-line; every W29 point lies on exactly 5
lines whose W29-intersection is just itself (6 lines through a point, one of them the
multi-line).

### 6. Control

* W29 is blocking: 0 uncovered lines; load histogram {1:145, 2:5, 3:5, 4:1}
  (Σ = 174 = 6·29; E = 5·1 + 5·3 + 1·6 = 26).
* Essentiality: for each of the 29 points, W29 − {p} leaves exactly 5 lines uncovered
  — precisely p's 5 private lines. So W29 is a minimal blocking set.
* No 27-point blocking set: for K = 27 the same spread argument gives
  Σ_{L∈S}(k_L − 1) = 1 ⇒ k_L ≤ 2, and then 2a + b = 162 − 156 = 6 with a = 0, so
  b = 6: exactly 6 lines carry a collinear pair (E = 6), the other 150 lines carry 1.
  Verified independently by ILP: {cover all lines, k_L ≤ 2 ∀L, Σx ≤ 27} is
  **INFEASIBLE** (30.4 s). The k_L ≤ 2 strengthening is legitimate because every line
  lies in a spread (item 3b).
* Partial ovoid bound: ILP max Σx s.t. k_L ≤ 1 ∀L is **OPTIMAL 18**
  (dual bound 18.000000000001), i.e. the cited maximum partial ovoid 18 is reproduced,
  so the "26-point partial ovoid" route also contradicts.

## Files

| file | content |
|------|---------|
| `s1_spreads.py` / `spreads.json` | Q1 spread structure, Q2 exhaustive enumeration 300 / 50 per line, Q3 hypothesis |
| `s2_identity_w29.py` / `identity_w29_control.json` | Q3 arithmetic, Q4 identity + E ≤ 18, Q5 W29 decoding, Q6 control + ILP (min blocking 29 with dual 27 in 120 s, max partial ovoid 18 OPTIMAL) |
| `s3_ilp_bounds.py` / `ilp_bounds.json` | K=27 infeasible (30.4 s); "size ≤ 28 with k_L ≤ 3" hit the 240 s limit |
| `s3b_28_exists.py` / `ilp_28_exists.json` | existence probe for a 28-point blocking set with k_L ≤ 3 (see caveat in §3) |
| `s1.log`, `s2a.log`, `s2b.log`, `s3.log`, `s3b.log` | run logs |

Reproduce: `python s1_spreads.py`, `python s2_identity_w29.py --ilp`, `python s3_ilp_bounds.py`.
