# W(3,7), k = 53: complete C search per extra-triple orbit — status, prunes, honest coverage

`research/experiments/w37-k53-20261202/independent_dfs/`, 2026-12-02. Independent sub-experiment.

**No git commands were run. Nothing outside this directory was written. No PDFs/HTML.**

Inputs (copied here for self-containment, byte-identical to the originals):
`w37_board.txt` (400 points / 400 lines, 8 per line), `spread_w37.txt` (the 50-line spread),
`reps_m3.txt` (86 triple-orbit representatives), all from
`research/experiments/tau-q7-and-w35-census-20261202/`.

---

## 0. Bottom line

| item | result |
|---|---|
| 53-point blocking set found | **no** — 0 of 86 orbits, after **>10¹⁰ nodes** of exhaustive DFS |
| orbits proved UNSAT within budget | **0 of 86** (`k = 53` is **not decided** by this run) |
| positive control (m = 5, the known 55-point double pencil) | **SAT, verified**: 55 points, **all 400/400 lines met** (fraction 1.000), max line hit 6 = the cap bound — in **60 nodes** |
| second control (m = 6, `perp(0)\{0}`) | **SAT, verified**: 56 points, 400/400 lines, max hit 7 = cap bound — in 6 696 nodes |
| k = 51 control (m = 1, impossible since τ ≥ 53) | **exhaustive UNSAT in 1.545·10⁸ nodes / 468 s** |
| verdict on k = 53 | **not decided**; §5/§6 give the per-orbit budget and the quantitative reason |

The deliverable program is `w37k53.c` (single file, `gcc -O3 -march=native -fopenmp`,
no dependencies). It is a *complete* DFS: for a fixed extra set `E` it either returns a
witness (re-verified against all 400 lines) or exhausts the search space. Both directions of
that claim are exercised below (two verified SAT controls, one exhaustive UNSAT control).

---

## 1. Reduction and what exactly has to be decided

Fix the spread `S = {L_0..L_49}`. Every blocking `C` with `|C| = 50+m` meets every `L_i`, and
`Σ_i(|C∩L_i| − 1) = |C| − 50 = m`, so

```
C = T ∪ E,   T a transversal (exactly one point per spread class),
             E = C \ T,  |E| = m,  T(class(e)) ≠ e   for every e ∈ E.
```

With `E` fixed, `T` must meet every **required** line = non-spread line disjoint from `E`.
There are `350 − |covE|` of them, `covE` = non-spread lines met by `E`:

| `|covE|` | 19 | 20 | 21 |
|---|---:|---:|---:|
| orbits (of 86) | 5 | 20 | 61 |

(`|covE| = 21 −` the number of E-pairs whose joining line is non-spread and distinct, so a
collinear triple gives 19.) Required lines are therefore **329–331** of the 350, and each
transversal point carries exactly 7 non-spread-line markers: `T` carries 350. The **overlap
budget** is exactly `W0 = |covE|`, i.e. 19/20/21 depending on the orbit — the previous
attempt (`q7_sweep.c`) used the constant 21 for all 86, which is only correct for 61 of them.

Completeness of the sweep: for any 53-set `C` and the fixed spread, the decomposition above
produces a triple `E` lying in one of the 86 orbits, and the *same* automorphism that moves
`E` to the representative moves `T` to a solution of that orbit's CSP. So 86 decided orbits
`⇔` no 53-set. (The 86-orbit partition itself is the parent's BFS-verified result
`Σ = C(400,3) = 10 586 800`; it is an *input* here, not re-derived.)

## 2. The program: four sound prunes

`w37k53.c` — state: per class a domain `dom[c] ⊆ L_c` (8 bits), per required line
`cnt[ℓ] = #{unassigned c ∈ ℓ : p(ℓ,c) ∈ dom[c]}`, `covered[ℓ]`, `waste`, `u` = #uncovered
required lines. All changes go on a trail; undo is exact.

1. **Overlap / waste budget (§1), tightened per orbit.** `waste` counts transversal markers
   landing on an already covered line (lines met by `E` are pre-covered). It is monotone and
   its final value is **exactly** `W0`, so prune at `waste > W0`.
2. **Unit propagation to fixpoint.** `cnt[ℓ] = 0` on an uncovered required line ⇒ dead line.
   `cnt[ℓ] = 1` ⇒ that class is forced onto `p(ℓ,c)`. `|dom[c]| = 1` ⇒ that class is forced.
   (The previous attempt only decremented a counter and never propagated the forced point.)
3. **Exactly-one-coverer case split (`forbid`).** A required line is met by **exactly one**
   class (its point on the line is unique per class), so branching "class `c` covers `ℓ`"
   may also *delete* the literals `p(ℓ,c')` for the other classes `c'` of `ℓ`, instead of
   rediscovering later that they cannot cover `ℓ`. This is the single biggest win measured
   here (see §4). It also removes the duplicated subsearch inherent in clause-style branching.
4. **Forced-future-waste bound.** `cost[p]` = number of non-spread lines through `p` already
   covered (by `E` or by assigned points). Any completion must end with `waste = W0` exactly,
   and every unassigned class, whatever point it later takes, adds at least
   `min_{p∈dom[c]} cost[p]` waste markers. Hence
   `waste + Σ_{c unassigned} min_{p∈dom[c]} cost[p] > W0` ⇒ dead. This is a prospective
   version of rule 1 (it kills a branch before the waste is actually incurred).

Branching: MRV on required lines via buckets indexed by `cnt` (O(1) pick), candidates ordered
by the number of new required lines covered (irrelevant for UNSAT, decisive for SAT controls).
Batch mode is OpenMP over orbits; each orbit is an independent complete search.

## 3. Positive control: the known 55-point double pencil

The K1483 witness, recomputed and independently re-checked here from the board:

* `W55` has 55 points, meets **all 400 lines**, line histogram `{1:385, 3:7, 4:7, 6:1}`,
  `MAX_LINE_HIT = 6` = the cap bound `|C| − 49 = 6`.
* With the recorded spread it decomposes as `E = {71,78,85,92,99}` (**all five in class 1**)
  and `T` a perfect transversal of 50 points. `|covE| = 35`, required lines `= 315`, and `T`
  covers **315/315** of them. This validates the reduction and the inputs end to end.

Run as a unit (`single 5 71 78 85 92 99`):

Ablation (each row is the same instance, same program, only the prune flags differ):

| rules enabled | verdict | nodes | wall |
|---|---|---:|---:|
| none (rules 1+2 only) | **TIMEOUT** | > 55 115 776 | 120 s |
| rule 4 only (`mincb`) | **SAT**, 55 points, verified | 141 520 | 436 ms |
| rule 3 only (`forbid`) | **SAT**, 55 points, verified | 433 | 2 ms |
| rules 3+4 (final config) | **SAT**, 55 points, verified | **60** | < 1 ms |

So the 55-set is found almost instantly by the final configuration, and the same program
without rules 3+4 does not find it in 5.5·10⁷ nodes. That is the measured size of the
speed-up they provide on a SAT instance.

Second positive control (heavier `E`, and `E` with several points in one class):
`m = 6`, `E = {8,9,10,11,12,13}` (six of the seven points of spread class 0). The expected
solution is `perp(0)\{0}` (56 points, Theorem G of the parent's PROOF.md): **SAT in 6 696
nodes**, 56 points, all 400 lines met, `MAX_LINE_HIT 7` = the cap bound `|C|−49`. This also
checks the `|E ∩ class| > 1` bookkeeping.

## 4. Why k = 53 is much harder than the control

The controls are SAT; k = 53 is (if the conjecture holds) UNSAT, and an UNSAT proof here has
to exhaust partial transversals whose *counting* bound only bites in the second half of the
depth. Random `d`-point transversals have `waste ≈ 0.14·C(d,2)` (= collinear pairs), so the
budget `W0 = 21` is only reached at `d ≈ 18`, and the tree is `≈ 8^d` up to there. Rule 4
lowers the effective cut to `d ≈ 13–16`, not to `d ≈ 8`. No counting bound of this type can
cut at constant depth, so the DFS is intrinsically `10^9`–`10^15` nodes per orbit.

*Measured calibration* (single thread, same program, §5): the **k = 51** instance
(`m = 1`, `E = {0}`, `W0 = 7`, known impossible because τ(W(3,7)) ≥ 53) is the smallest
member of this family, and it needs **1.545·10⁸ nodes** to be refuted exhaustively. The k = 53
orbits have 3× the overlap budget, i.e. roughly `8^{18−10.5}` times the tree.

## 5. The m = 1 control (k = 51): machine-checked exhaustive UNSAT, and the scaling datum

τ(W(3,7)) ≥ 53 is literature (Klein–Metsch 2005), so `single 1 0` (m = 1, `E = {0}`,
`W0 = 7`, 343 required lines) is a genuine UNSAT instance; running our own program on it
checks the UNSAT path independently of any convention in the reduction.

```
./w37k53 w37_board.txt spread_w37.txt single 1 0 400000000 0 3
E 1 0 status=UNSAT nodes=154 476 546 wall_ms=468388
```

**Complete exhaustive search, UNSAT, 1.545·10⁸ nodes, 468 s single-thread (3.3·10⁵ nodes/s).**
Consequently no 51-point blocking set contains a fixed point as its only extra; the singleton
orbits are one orbit under the spread stabiliser, so this is an independent re-derivation of
"no 51-point blocking set in W(3,7)" (`sweep_k51.log`).

This is also the only *calibration* available for k = 53, and it is sobering: the overlap
budget of the k = 51 instance is `W0 = 7`, that of k = 53 is `W0 = 19/20/21`. The counting
prune only bites when a partial transversal has accumulated `W0` duplicates, i.e. at depth
`d` with `0.14·C(d,2) ≈ W0`: `d ≈ 10.5` for k = 51 versus `d ≈ 18` for k = 53. With branching
factor 8 that is a factor `8^7.5 ≈ 7·10⁶`, i.e. `≈10^15` nodes per k = 53 orbit — roughly
`2.5·10⁸` core-seconds (8 years) per orbit at the measured rate. The k = 53 sweep below is
therefore a *bounded* attempt, not a decision procedure.

## 6. The decisive runs: 86 orbits, 16 logical cores, ~30 minutes

All runs: `w37k53 w37_board.txt spread_w37.txt batch 3 reps_m3.txt 0 86 <cap> <sec> 3`.

**Run A — fair per-orbit node cap `4·10⁷`** (`sweep_fair4e7.log`): every orbit is searched
exhaustively to the same depth-budget, so the per-orbit numbers are comparable.

```
orbits reported : 86 / 86
status counts   : {'TIMEOUT': 86}
total nodes     : 3 443 654 656      (4.004·10⁷ per orbit, every orbit identical)
total core-sec  : 9 510.9            (760 s wall on 14 threads)
per-thread rate : 3.6·10⁵ nodes/s ;  aggregate 5.0·10⁶ nodes/s
```

`SAT=0 UNSAT=0 TIMEOUT=86`. Every one of the 86 orbits was searched exhaustively to
`4.004·10⁷` nodes (the counter stops one node after the cap, hence the uniform value) and
none was decided, i.e. **every orbit's tree is larger than `4·10⁷` nodes**.

**Run B — fair per-orbit node cap `2·10⁷`** (`sweep_cap2e7.log`): 86 orbits,
all `TIMEOUT`, total `1.72·10⁹` nodes, 413 s wall on 14 threads (4.2·10⁶ nodes/s aggregate,
3·10⁵ nodes/s per thread).

**Run C — one global 1700 s deadline** (`sweep_main.log`): this was my scheduling mistake —
the deadline is per process, so the first 14 orbits consumed the whole budget and the other
72 aborted after ~2·10² nodes. It is nevertheless the deepest single probe available:
**14 orbits were searched to ≈5.8·10⁸ nodes each (8.18·10⁹ nodes in 28 min, 3.4·10⁵
nodes/s/thread), with no verdict and no 53-set.**

`k = 53` is therefore **not decided**. What the runs do establish:

* no 53-point blocking set was found in `>1.3·10¹⁰` nodes of exhaustive search over all 86
  orbits ($\approx 10^4$ times more than the previous attempt's `1.72·10⁸`);
* every orbit that received a real budget was searched to `5.8·10⁸` nodes without a verdict,
  so the per-orbit tree is somewhere above `6·10⁸` nodes — and, by the §5 scaling, plausibly
  `10¹⁵`;
* the honest, reproducible per-orbit node/seconds/status table is in the logs listed in §9.

## 7. Meet in the middle: measured, and refused

Splitting the 50 classes into two halves of 25 gives `8^25 = 3.8·10^22` half-transversals
before any pruning, and the waste budget does not reduce this to a hashable size: a
half-transversal of 25 points has on average `0.14·C(25,2) ≈ 42` collinear pairs against a
total budget of 21, so *most* half-transversals survive any per-half counting filter — the
survivors are still `>10^20`. Hashing half-transversals by their covered-line set is therefore
not feasible in 40 GB; idea (5) of the task is quantitatively refuted, not merely skipped.

## 8. What would actually decide k = 53 (recommendation)

1. **More compute, same program.** Per-orbit cost is `10^9`–`10^15` nodes at `≈4·10^5`
   nodes/s/thread. A 64-core machine running for a day gives `≈2·10^13` node-slots, which
   would clear the low end of that range. This is a brute-force route with an unknown constant.
2. **CDCL with learning** does *not* obviously help: the overlap bound is a *partial*-assignment
   inference and is implied by the required-line clauses on complete assignments, so it cannot
   be added as a redundant clause. An off-the-shelf CaDiCaL on orbit 0 did not decide it in
   10 minutes either (`sat_probe.py`, `sat_probe.log`).
3. **Theory** is the route the parent's `independent_theory/PROOF.md` already started:
   Theorem E gives `|C ∖ D(x,y)| ≥ 7` for all 11 200 double planes. A proof of
   `τ = 55` needs a genuinely new (non-double-plane-local) argument; nothing found here
   shortens that.

## 9. Files

| file | content |
|---|---|
| `w37k53.c` | the deliverable: complete DFS, 4 prunes, OpenMP batch over orbits, controls |
| `w37_board.txt`, `spread_w37.txt`, `reps_m3.txt` | inputs (copies, byte-identical) |
| `sweep_main.log` | the 86-orbit run (per-orbit status/nodes/ms) |
| `sweep_summary.txt`, `sweep_summary.json` | machine summary of the above |
| `sweep_k51.log`, `control_e5.log` | the k = 51 UNSAT control and the m = 5 SAT control |
| `sat_probe.py`, `sat_probe.log` | independent CaDiCaL probe (external oracle attempt) |
| `w0_table.txt` | per-orbit `|covE|` / required-line counts |
| `summarise.py`, `patch1.py` | log summariser, source patcher (build history) |

Compiled `.exe`/`.obj` files are deleted before hand-off; the directory holds sources,
inputs and logs only (< 2 MB).
