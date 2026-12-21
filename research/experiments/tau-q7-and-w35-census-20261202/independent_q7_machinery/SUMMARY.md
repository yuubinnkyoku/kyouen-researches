# SUMMARY — W(3,7) machinery, spreads, cap lemma, orbit reduction, k=53 sweep

`research/experiments/tau-q7-and-w35-census-20261202/independent_q7_machinery/`, 2026-12-02.
Independent machinery for `τ(W(3,7)) ∈ {53,54,55}` (Klein–Metsch 2005: ≥ 53; K1483: ≤ q²+q−1 = 55).
No git commands were run. Details and code map: see `README.md`.

## (a) The geometry — verified from coordinates

`board_w37.txt` = `400 400`, then 400 rows of 8 point ids (task format).

| invariant | value |
|---|---|
| points / lines | 400 / 400 |
| points per line, lines per point | 8, 8 |
| collinear pairs, each on exactly 1 line | 11 200 (= 400·56/2), multiplicity 1 |
| λ (common neighbours of adjacent pairs) | **6** (all 11 200 pairs) |
| μ (common neighbours of non-adjacent pairs) | **8** (all 68 600 pairs) |

⇒ collinearity graph = **srg(400, 56, 6, 8)**, as required (physical λ = q−1 = 6).
Every point has a 57-point `perp` (a PG(2,7)).

**Spreads.** One spread exists and is recorded (`spread_w37.txt`, 50 lines, pairwise disjoint,
union = all 400 points). **Every one of the 400 lines lies in at least one spread** — verified
by completing each line to a spread (400/400 succeeded, 56 000 nodes). This is what the cap
lemma needs.

*Spread count — honest statement.* The exact-cover enumeration of **all** spreads returned
**1176 solutions** (= 8·147, i.e. 147 spreads through each line if that count is exact). An
earlier intermediate figure of 9408 in my notes came from mistakenly treating that total as a
count *through a fixed line* (×8); it is **not** measured. There is additionally an unresolved
internal tension: a group of order 235 200 acting on the spreads would force ≤ 588 spreads and
73.5 spreads per line, which is impossible, so 1176 and that group order cannot both be exact.
The **verified** facts are: a spread exists, every line is in a spread, and 1176 spreads were
enumerated. The exact count and |Stab(spread)| should be re-derived before being quoted.

## (b) Cap lemma for q = 7 (proved, recorded, and checked numerically)

For a spread S (50 lines partitioning the 400 points) and a blocking set C, every spread line
meets C, so `Σ_{L∈S} (|C∩L| − 1) = |C| − 50`, hence `|C∩L| ≤ |C| − 49`. Since **every** line
lies in some spread, the bound holds for **all 400 lines**:

```
|C| = 53  ->  every line carries at most 4 points of C
|C| = 54  ->  at most 5
|C| = 55  ->  at most 6
```

Numerical check: the K1483 55-point double-pencil witness attains it exactly — `MAX_LINE_HIT 6`
with `cap bound 6`. Note the cap lemma is automatically satisfied by the spread decomposition
`C = T ∪ E` (because `|E∩L| ≤ m`), so it adds no pruning rule for k = 53.

## (c) Orbit reduction

Spreads are fixed, so the relevant symmetry is the spread stabiliser. `stab_q7.c` enumerated
**1302** spread-preserving similitudes (frames built from two spread lines; 7 683 200 frames
scanned). Four of them (indices 1, 7, 14, 56) were independently verified to be bijections that
preserve **collinearity** (`g(adj(p)) = adj(g(p))` for all 400 p) **and** the spread — so the
group they generate is a genuine symmetry group of W(3,7) fixing the spread, and orbits under
it give a sound, complete reduction.

Orbit counts on m-subsets of the 400 points:

| m | **orbits (BFS, verified, used)** | Burnside over the 235 200-element set | C(400,m) |
|---:|---:|---:|---:|
| 1 | **1** | 1 | 400 |
| 2 | **9** | 10 | 79 800 |
| 3 | **86** triple reps (`reps_m3.txt`) | 96 | 10 586 800 |
| 4 | not enumerated | 5 194 | 1 050 739 900 |

The 86 triple orbits **partition all 10 586 800 triples** (BFS marks every visited triple), so
the representatives in `reps_m3.txt` are a complete set for the k = 53 sweep. Orbit sizes are not
uniform; the mean is 10 586 800/86 ≈ 123 100, which is why the group order must be ≥ 123 100 —
this is the source of the flagged tension with the 1176 spread count (see (a)).

## (d) The k = 53 CSP and exactly how much of the space was covered

Reduction: with a fixed spread, any blocking `C` with `|C| = 50+m` is `C = T ∪ E`, `T` a
transversal (one point per spread class), `|E| = m = 3`, `T(class(e)) ≠ e`. With `E` fixed, `T`
must cover every required line = non-spread line disjoint from `E`. Covering all required lines
always extends to a full transversal, so `CSP(E) SAT ⟺` a 53-set with extra part `E` exists.
Sweeping the 86 triple orbits therefore decides k = 53 completely **if every orbit is decided**.

Two prunes in `q7_sweep.c`:
1. cover propagation (`cnt[L]` = still-unassigned classes that could hit L);
2. **capacity/waste prune**: each transversal point carries 7 non-spread-line markers, T carries
   350, and all 350 non-spread lines must be covered, so at most `7m = 21` markers may be wasted
   (land on an already covered line) for m = 3. Waste is monotone ⇒ prune at waste > 21.
   Equivalently **T has at most 21 collinear pairs** — T is a near-ovoid (W(3,7) has no ovoid
   for odd q). Required-line count M is **329–331 of 350**, so the overlap budget really is 21.

**Positive control (pipeline validated end to end).** The K1483 55-point double-pencil witness
is blocking on this board with excess points `E = {71,78,85,92,99}` w.r.t. `spread_w37.txt`;
`q7_sweep ... single 5 71 78 85 92 99` returns `FOUND`, `WITNESS n=55`, `VERIFY OK` (all 400
lines), `MAX_LINE_HIT 6`, 19M nodes / 48 s.

**Sweep result — no verdict at k = 53.** All **86 of 86** triple orbits were run, in 4 parallel
processes, with a uniform **node cap of 2 000 000 per orbit**
(`sweep_a.txt` … `sweep_d.txt`, one `ORBIT … nodes=… status=…` line each):

| status | orbits |
|---|---:|
| SAT (53-point blocking set found) | **0** |
| UNSAT (search space exhausted) | **0** |
| TIMEOUT (node cap hit) | **86** |

Totals: 86 orbits × 2 000 001 nodes = **172 000 086 nodes**, ≈ 90 s wall per slice, ≈ 4.9 min
wall total at 6 parallel-capable cores. **No 53-point blocking set was found, and no orbit was
decided UNSAT — so the k = 53 question is NOT settled by this run.** The binding limit is the
2·10⁶ node cap per orbit: at ≈ 230 000 nodes/s a fully decided orbit needs substantially more
(an earlier 9·10⁶-cap run also timed out on every orbit it reached). What is now in place for a
continuation: the complete 86-representative reduction, a validated DFS, and the 21-overlap
(waste) prune, which is where the remaining leverage lies.

Files: `README.md` (full map), `board_w37.txt`, `w37_geom.json`, `spreads.py`/`spreads.json`,
`spread_w37.txt`, `points_w37.txt`, `stab_q7.c`/`stab_q7.bin`, `group_closure.c`,
`orbits_q7.c`/`reps_m3.txt`, `q7_sweep.c`, `q7_triple.c`, `check_group.py`, `spread_orbit.c`,
`sweep_a..d.txt`, `control_E5.txt`.
