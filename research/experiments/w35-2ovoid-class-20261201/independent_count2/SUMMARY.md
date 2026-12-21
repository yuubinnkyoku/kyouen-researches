# W(3,5) 2-ovoids through a fixed pair — independent count 2

## Board
- 156 points (canonical 1-spaces of F_5^4), 156 totally isotropic lines,
  6 points per line, 6 lines per point, collinearity degree 30.
- Point graph srg(156,30,4,6): 2,340 collinear pairs, 9,750 non-collinear pairs.
- `p = 31 = <(1,0,0,0)>` (index 31).
  - `q_col = <(0,0,1,0)>` (index 1), `B(p,q_col)=0`.
  - `q_non = <(0,1,0,0)>` (index 6), `B(p,q_non)=1`.
- Transvection orbits of ordered pairs: 4,680 collinear and 19,500 non-collinear
  (Sp(4,5) is transitive on each pair type).

## Method
Primary method: explicit full BFS of the two known Sp(4,5)/PSp(4,5)-orbits of
2-ovoids, using 10 generators whose generated permutation group has order
4,680,000 = |PSp(4,5)| (verified independently with a Schreier-Sims
computation), and a bitwise test whether each 52-point orbit member contains
the fixed pair. This is not a DFS over solutions. The orbit sizes came out
exactly 1,170,000 and 780,000.

Secondary method: a from-scratch hand-written exact-cover DPLL on the 156 line
constraints (unit propagation + minimum-completions line heuristic). It was
validated on a guided path to an explicit solution (51 nodes), but exhaustive
enumeration exceeded the timebox (30,000,000 nodes per case, no completed
leaf); it is reported as a failed/partial handle, not used for the counts.

Wall-clock: orbit BFS 5.71 s total
(3.44 s orbit A + 2.27 s orbit B).

## Counts

| fixed pair | orbit A (1,170,000, hist 684/504/138) | orbit B (780,000, hist 720/432/174) | total |
|---|---|---|---|
| collinear | 78,000 | 52,000 | **130,000** |
| non-collinear | 140,400 | 93,600 | **234,000** |

These are exact counts of the orbit members containing the pair. Under the
two-orbit hypothesis they are the full counts; otherwise they are an explicit
lower bound (1,950,000 explicit 2-ovoids are exhibited by the two orbit BFSs).

## Invariant histograms
The common-neighbour histogram of the induced collinearity graph is an
Sp(4,5)-orbit invariant:
- orbit A: `{0:684, 1:504, 2:138}` — 78,000 collinear-pair
  solutions and 140,400 non-collinear-pair solutions;
- orbit B: `{0:720, 1:432, 2:174}` — 52,000 and
  93,600 respectively.

## Two-orbit prediction and comparison
Each 2-ovoid has 156 collinear and 1,170 non-collinear pairs; the board has
2,340 collinear and 9,750 non-collinear pairs. Hence the multiplicity of a
fixed pair in orbit A is
`1,170,000 * 156 / 2340 = 78,000` (collinear) and
`1,170,000 * 1170 / 9750 = 140,400` (non-collinear); in orbit B it is
`780,000/15 = 52,000` and `780,000*0.12 = 93,600`.

Observed: exactly 78,000 / 52,000 and 140,400 / 93,600. The totals
130,000 and 234,000 match the prediction exactly. Consistency check through a
fixed point: `(30*130,000 + 125*234,000)/51 = 650,000`, and
`650,000 * 3 = 1,950,000 = 1,170,000 + 780,000`.

**Verdict: consistent with the two-orbit hypothesis.** The orbit census is an
exact verification of both orbit sizes and of the pair multiplicities; it does
not independently exclude a third orbit, so the full-count equality is
conditional on the stated two-orbit hypothesis.
