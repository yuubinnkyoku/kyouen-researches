# FINAL REPORT — CDCL sweep over the 86 triple orbits for k = 53 in W(3,7)

`research/experiments/w37-k53-20261202/independent_sweep_final/`, generated 2026-12-02T06:21:02+09:00.
Source: `research/experiments/w37-k53-20261202/independent_sat/results_long.jsonl` (mtime 2026-12-02T05:51:24+09:00). No git commands, no PDF/HTML; nothing outside this directory was written and the parent's job was never touched.

**Sweep completeness: 56 / 86 orbits recorded — THE SWEEP STOPPED EARLY.**

| status | orbits |
|---|---:|
| UNKNOWN | **56** |
| total recorded | 56 |
| not yet recorded | 30 |

> **Read this first.** The parent's `--job long` run stopped after 56 of the 86 orbits: `results_long.jsonl` has not grown for 30 min (last record 2026-12-02T05:51:24+09:00) and no `run_sweep.py`/`solve_one.py` process was alive at 06:15 JST. Per the monitoring rule (> 20 min without growth) this is therefore reported as the **final state of the run as it was left**, not as an in-flight snapshot: 30 orbits were never started (orbits 56–85). Nothing in this directory killed or restarted it. If the sweep is ever resumed (a *new* job name is required — `run_sweep.py` treats any existing record, including UNKNOWN, as done), re-run `python report.py` to refresh this file and `summary.json`.

## 1. Status counts, effort, and the per-orbit conflict distribution

| quantity | value |
|---|---|
| orbits recorded | **56 / 86** |
| SAT | **0** |
| UNSAT | **0** |
| UNKNOWN | **56** |
| ERROR / KILLED | **0** |
| total conflicts charged | **420,640,000** |
| total CPU time | **67,864.4 s = 18.85 CPU-hours** |
| conflicts per orbit | min 6,240,000, median 7,690,000, mean 7,511,429, max 8,340,000 |
| seconds per orbit | median 1212.6 s (configured wall 1200 s) |
| throughput | 6198 conflicts/s per worker (86.8 k/s aggregate at 14 workers) |
| 30 M conflict cap reached? | **never** (max 8,340,000 = 28 % of cap) |

Conflict distribution over the 56 recorded orbits (bucket = 0.5 M conflicts):

| conflicts | orbits |
|---|---:|
| 6.0 – 6.5 M | 5 |
| 6.5 – 7.0 M | 7 |
| 7.0 – 7.5 M | 8 |
| 7.5 – 8.0 M | 26 |
| 8.0 – 8.5 M | 10 |

Conflicts by excess-triple class (all runs are cut by the same 1200 s wall, so these differences measure solver *throughput*, not instance difficulty):

| pattern | orbits recorded | conflicts median | range |
|---|---:|---:|---|
| (1,1,1) | 35 | 7,640,000 | 6.54 M – 8.34 M |
| (2,1) | 16 | 7,640,000 | 6.24 M – 8.04 M |
| (3) | 5 | 7,940,000 | 6.24 M – 8.14 M |

The recorded set is the **contiguous prefix** orbits 0–55, and there are **0 ERROR/KILLED records** — the shape of a driver that stopped submitting, not of orbits failing individually.

Quartiles: Q1 7,140,000, median 7,690,000, Q3 7,940,000. Every recorded orbit consumed essentially the full 1200 s wall (median 1212.6 s) and stopped there, so the *wall*, not the conflict cap, terminated each run.

## 2. SAT witnesses

**None. No orbit returned SAT**, so there is no 53-point blocking set to report from this run — and therefore no claim of τ(W(3,7)) ≤ 53.

**The verifier used above has controls** (`selfcheck.py` → `selfcheck.json`), so "no witness" is not an artefact of a checker that always says no:

- positive: the K1483 55-point double-pencil set is **blocking** on all 400 lines (0 uncovered), `max_line_hit` **6** = the cap-lemma bound 55 − 49, and its excess triple w.r.t. `spread_w37.txt` comes out as [71, 78, 85, 92, 99] — exactly the `{71, 78, 85, 92, 99}` the parent records.
- negative: 5 random 53-sets (one point per spread class + 3 random extras) are all non-blocking, leaving **104–113 of the 400 lines uncovered**.

## 3. What an all-UNKNOWN outcome does and does not prove

**It proves nothing about k = 53 — in either direction, and here not even the coverage is complete.** Each of the 56 recorded orbits hit its 1200 s wall at 6.2 M–8.3 M conflicts without a verdict. An UNKNOWN record means exactly "the budget ran out": it is not evidence of unsatisfiability, and the absence of a witness is not evidence of unsatisfiability either. The only sound reading is that the decision procedure was under-resourced, plus the (useful) negative information that no 53-point blocking set was hit in a 7.7 M-conflict search of each orbit.

Concretely: the published window 53 ≤ τ(W(3,7)) ≤ 55 (Klein–Metsch 2005 / K1483) is **unchanged**. No orbit was refuted, so nothing forces τ ≥ 54; no witness was found, so nothing gives τ ≤ 53. The run's entire content is the *negative search* statement "no 53-point blocking set whose excess triple is the representative of orbit i was found within the conflicts each orbit received".

Note the second, independent deficit: only **56 of 86** orbits were even attempted (orbits 56–85 were never started), so this run is incomplete *and* undecided. A complete all-UNKNOWN sweep and a 2/3-complete all-UNKNOWN sweep carry the same mathematical content — none — but they differ in what they *exclude*: this one excludes a witness only for the 56 orbit classes it touched.

**Survival bound (recomputed here from the full record set).** 0 resolutions in a total exposure of 420,640,000 conflicts. Under a constant-hazard model the rule of three gives a 95 % upper bound λ ≤ 3/T on the per-conflict resolution hazard:

| quantity | 95 % bound |
|---|---:|
| P(orbit resolved within the 6.2 M it actually got) | ≤ 4.4 % |
| P(orbit resolved within the 7.5 M it got on average) | ≤ 5.2 % |
| **median conflicts per orbit** | **≥ 97,188,477** |
| mean conflicts per orbit | ≥ 140,213,333 |
| that median, relative to what was given | **15.6×** |
| that median, relative to the 30 M conf cap | 3.2× |

So a continuation of the same kind (1200 s of CDCL per orbit) is not a matter of "a bit more time": the cheapest median consistent with 95 % confidence is ≈ 16× the smallest budget any orbit has received and ≈ 13× the median one (the earlier 42-record estimate was 70.5 M; it hardens as unresolved orbits accumulate). Caveat: orbits are not exchangeable (M = 329/330/331, three multiplicity patterns), so this is an order-of-magnitude bound, not a per-orbit prediction.

### What would be needed to actually decide k = 53

**1. CPU budget, if CDCL is the tool.** At the decay-adjusted rate the monitor measured independently (`rate(c) = 9.06 k/s · (c/1M)^−0.36` per core), reaching the 97 M-conflict median bound costs ≈ **11.4 h per orbit**, i.e. **≈ 979 CPU-hours for all 86 orbits, ≈ 2.9 days of wall clock at 14 workers** — and that is only the *median* bound, i.e. it would still leave about half the orbits undecided. Getting all 86 decided means paying the far tail of the same distribution, so the honest figure is "thousands of CPU-hours, with no upper bound in sight". For comparison, the solved controls cost 0.115 M (SAT, 55-set) and 0.226 M (UNSAT, m = 0) conflicts: these instances are 300–600× harder than the nearest solved relative.

**2. The missing algorithmic ingredient is inference, not throughput.** Concretely:

- *No global counting/capacity reasoning.* The load-bearing structure of the problem is counting. Every point lies on exactly 8 lines, one of them a spread line, so a 50-point transversal places 50·7 = 350 markers on the 350 non-spread lines: a transversal may waste at most 21 markers (M = 329–331 lines must be covered). For a *blocking* 53-set C the identity is exact, because every non-spread line is hit: Σ_L max(0, |C∩L| − 1) = 53·7 − 350 = **21 with equality**. That is a pseudo-Boolean/global-cardinality fact, and the encoding can only express its weak shadow (Σ z_L ≥ M, which is *entailed* by the base clauses and therefore cannot change SAT/UNSAT — it only helps propagation). CDCL has to rediscover the counting one conflict at a time. A DPLL(T)-style PB propagator with explanations, or a MaxSAT/PB solver with native cardinality reasoning, is the missing piece.
- *Residual symmetry inside each orbit.* Orbit reduction removed the 86-fold equivalence on the excess triple but the *stabiliser* of each representative still acts on the model set (all 53-sets with excess E in one orbit are equivalent), so the search tree is full of isomorphic duplicates and CDCL learns clauses that are isomorphic images of each other. Nothing in the run does within-orbit symmetry breaking (lex-leader / SBP / SBDS); this is the standard, cheap multiplier that is absent.
- *A proof-producing path for UNSAT.* Even a successful UNSAT sweep is only auditable if each of the 86 refutations comes with a DRAT/LRAT proof and the reduction is re-derived (section 4). The run emits no certificates.
- *Or an algebraic lower bound.* τ ≥ 53 is Klein–Metsch; deciding whether τ = 53 or 54 is a statement about a strongly regular geometry, and the realistic route to a *proof* is an algebraic/combinatorial lower bound (or a computer-assisted exhaustive argument with isomorph rejection), not a conflict-count race. This is also what the parent's own DFS conclusion says.

## 4. Residual risk: the orbit-completeness premise

The logical skeleton of the 86-orbit argument is: *fix the spread S; any 53-point blocking set is C = T ∪ E with |E| = 3; if C exists then, for the orbit of E, the representative's instance is satisfiable; therefore 86 UNSATs ⇒ no 53-set.* The first two steps are reductions, and the third is the part that was **inherited from `independent_q7_machinery` and not re-derived** by the monitor, by the parent, or here. What has been independently re-checked (here, from the raw files, in `verify_geometry.py`):

| checked | result |
|---|---|
| `w37_board.txt` | 400 lines × 8 points, 8 lines/point, 11 200 collinear pairs each on exactly one line, λ = 6 / μ = 8 for all 11 200 / 68 600 pairs ⇒ srg(400,56,6,8) |
| `spread_w37.txt` | 50 distinct lines, every point covered exactly once ⇒ a partition |
| non-spread lines | 350, each meeting 8 distinct spread classes |
| `reps_m3.txt` | 86 valid, pairwise distinct, sorted triples |
| class-multiplicity pattern of the 86 reps | (1,1,1): 65, (1,2): 16, (3,): 5 — and the closed forms 50·C(8,3) = 2 800, 50·49·C(8,2)·8 = 548 800, C(50,3)·8³ = 10 035 200 sum to exactly C(400,3) = 10 586 800 |
| required-line count M = 350 − |cov(E)| | 329 for 61 orbits, 330 for 20, 331 for 5 (waste budget 21/20/19) |
| collinearity type of each rep (an orbit invariant: collineations preserve it) | 1,1,1: {0→44 1→16 2→4 3→1}, 2,1: {1→12 2→4}, 3: {3→5} — the (3,)-type reps are all fully collinear and the (2,1)-type never are, exactly as the pattern forces |

**What was NOT re-derived, and what a future UNSAT verdict would need.** Four things, all cheap to check but none of them checked so far:

1. **The group action itself.** Each of the four permutations used as BFS generators (`stab_q7.bin` indices 1, 7, 14, 56) must be verified to be (i) a bijection of the 400 points, (ii) a *collineation* — it maps the 400 lines onto the 400 lines — and (iii) *spread-preserving* — it maps the 50 spread lines onto the 50 spread lines. The inherited record states (i)+(ii)+(iii) for those four, and separately checks (i)+(iii) for all 235 200 elements of `group_q7.bin`, but (ii) was never checked for the closure, and the check scripts read `group_q7.bin`/`stab_q7.bin`, which no longer exist in the tree (they must be regenerated by `stab_q7.c` + `group_closure.c`). Note that (ii)+(iii) for the generators is enough for the whole group, since composition preserves both properties — so this is a 4-element check, not a 235 200-element one.
2. **The orbit partition sum.** The BFS marks triples in a 400³ bit map and starts a new orbit at every unmarked triple, so its orbits partition all triples *by construction* — but only if it terminates with the map exactly full. The machinery never recorded per-orbit sizes, so the identity **Σ_i |orbit_i| = C(400,3) = 10 586 800** (and the per-pattern sums 2 800 / 548 800 / 10 035 200) was never checked numerically. A re-derivation should emit the 86 orbit sizes, verify that each divides |G| (|orbit| = |G|/|Stab(E)|), and verify the sum. This matters here because the inherited arithmetic is *not* internally clean: `orbits_q7.c` obtains **86** orbits from its BFS on four generators, whereas its own Burnside computation over the 235 200-element set returns **96** (and 10 instead of 9 for m = 2), and `group_closure.c`'s own header flags that order 235 200 is incompatible with the measured 1176 spreads (= 8·147) unless |Stab(spread)| = 117 600 = |PSp(4,7)|/1176. Those four numbers cannot all be right. The benign reading is that `group_q7.bin` is not closed under composition (its closure loop stops after 60 generators), in which case the Burnside column is not an orbit count at all and the 86 BFS orbits are unaffected; the `86 < 96` direction is the tell-tale, since a subgroup can only *increase* the orbit count. The decisive check is the sum identity above, plus recomputing Burnside over ⟨the four generators⟩. (A subgroup never hurts completeness: using *fewer* symmetries only refines the partition, and every triple still lands in exactly one listed orbit — so the residual risk is specifically that a generator is not a collineation, or that the BFS silently exhausted memory/capped out mid-run.)

*Parallel note (a separate artifact in this same directory, not part of the computation behind this report):* another attempt re-derived 8 spread-preserving elements from GF(7) coordinates and, running BFS from the 86 representatives, reached 1,851,484 of the 10,586,800 triples. That outcome is **consistent** with the partition rather than evidence against it — orbits of a proper subgroup are strictly finer, so 86 representatives of the *large* group cannot be expected to cover the whole triple space under a smaller one — but it does not confirm it either. Its own verdict is recorded as "UNVERIFIED - requires regenerating the full stabiliser (stab_q7.c) and checking sum of orbit sizes = C(400,3)".
3. **Each orbit closed under the spread stabiliser.** The reduction needs the acting group to be a subgroup of Stab(S), not merely of Aut(W(3,7)): if a generator moves the spread, then C ↦ C^g is still a blocking 53-set but its excess triple is computed against a *different* spread, and the correspondence "excess triple of C lies in orbit i" breaks. That is why (iii) above is not optional, and why the 50-line spread must be the same object in `spread_w37.txt`, in `sat_common.build`, and in the orbit computation. A rigorous version should also state that the four generators keep S *setwise* (they do, per `check_group.py`, for all 235 200 elements) and that the 86 orbits are closed under the group they generate.
4. **The two other premises that UNSAT (unlike SAT) depends on.** (a) `--cap-k 4`, i.e. |C ∩ L| ≤ |C| − 49 = 4 for every line, which needs *every* line to lie in some spread — verified for 400/400 lines by the machinery, and it is only the lines outside the fixed spread for which it bites. (b) The `--exact` WLOG: a 53-set satisfies Σ_c (|C ∩ class_c| − 1) = 3 with every term ≥ 0, so it decomposes as one point per spread class plus exactly three extras, and *any* choice of the three extras (one per unit of excess) is a valid excess triple — which is what makes sweeping the 86 triples sufficient. Both are sound on inspection (and (a) is what the 55-set control attains with equality), but neither is machine-checked.

Bottom line for the risk statement: **a SAT record from this sweep can be trusted immediately** (models are verified directly against all 400 lines — see section 2); **an UNSAT record cannot**, until 1–3 above are re-derived with recorded orbit sizes and regenerated group files. All-UNKNOWN does not depend on any of them.

## 5. Files and reproduction

| file | content |
|---|---|
| `final_report.md` | this report |
| `report.py` | the generator of this file and `summary.json`; re-run it if the sweep is ever resumed |
| `summary.json` | machine-readable version of every number above, incl. the per-orbit table |
| `verify_geometry.py`, `check_geometry.json` | independent re-audit of board / spread / reps (section 4 table) |
| `selfcheck.py`, `selfcheck.json` | controls for the blocking verifier (section 2) |
| `poll.py`, `poll_log.jsonl` | read-only watcher: one JSON snapshot per minute, with the exact wave-arrival times |
| `README.md` | short index of the directory |

```sh
python verify_geometry.py
python selfcheck.py         # section 2's verifier controls
python report.py            # -> final_report.md + summary.json
```

The parent's job was never killed or restarted; this directory only reads `../independent_sat/results_long.jsonl`.

## Appendix A. Per-orbit table (all 56 recorded orbits)

`E` = the representative excess triple (`reps_m3.txt`); conflicts are the charged budget (`conf_budget_used`), i.e. what CaDiCaL actually consumed.

| orbit | E | status | conflicts | seconds |
|---:|---|---|---:|---:|
| 0 | 0 1 2 | UNKNOWN | 7,540,000 | 1212 |
| 1 | 0 1 8 | UNKNOWN | 6,240,000 | 1203 |
| 2 | 0 1 9 | UNKNOWN | 6,240,000 | 1212 |
| 3 | 0 1 10 | UNKNOWN | 7,240,000 | 1214 |
| 4 | 0 1 11 | UNKNOWN | 7,140,000 | 1213 |
| 5 | 0 1 12 | UNKNOWN | 6,440,000 | 1210 |
| 6 | 0 1 13 | UNKNOWN | 7,040,000 | 1217 |
| 7 | 0 1 14 | UNKNOWN | 6,340,000 | 1214 |
| 8 | 0 1 15 | UNKNOWN | 6,840,000 | 1218 |
| 9 | 0 1 16 | UNKNOWN | 6,740,000 | 1204 |
| 10 | 0 1 17 | UNKNOWN | 6,540,000 | 1215 |
| 11 | 0 1 18 | UNKNOWN | 6,840,000 | 1204 |
| 12 | 0 1 19 | UNKNOWN | 7,140,000 | 1218 |
| 13 | 0 1 20 | UNKNOWN | 7,540,000 | 1203 |
| 14 | 0 1 21 | UNKNOWN | 7,440,000 | 1206 |
| 15 | 0 1 106 | UNKNOWN | 7,540,000 | 1217 |
| 16 | 0 1 107 | UNKNOWN | 7,840,000 | 1216 |
| 17 | 0 1 108 | UNKNOWN | 7,640,000 | 1207 |
| 18 | 0 1 109 | UNKNOWN | 7,940,000 | 1215 |
| 19 | 0 1 110 | UNKNOWN | 7,440,000 | 1212 |
| 20 | 0 1 111 | UNKNOWN | 8,340,000 | 1216 |
| 21 | 0 1 112 | UNKNOWN | 7,840,000 | 1218 |
| 22 | 0 1 114 | UNKNOWN | 8,240,000 | 1208 |
| 23 | 0 1 115 | UNKNOWN | 8,140,000 | 1208 |
| 24 | 0 1 116 | UNKNOWN | 8,340,000 | 1208 |
| 25 | 0 1 117 | UNKNOWN | 7,740,000 | 1214 |
| 26 | 0 1 118 | UNKNOWN | 8,140,000 | 1220 |
| 27 | 0 1 119 | UNKNOWN | 7,940,000 | 1218 |
| 28 | 0 1 122 | UNKNOWN | 8,140,000 | 1210 |
| 29 | 0 1 123 | UNKNOWN | 7,840,000 | 1215 |
| 30 | 0 1 124 | UNKNOWN | 6,740,000 | 1211 |
| 31 | 0 1 125 | UNKNOWN | 7,640,000 | 1207 |
| 32 | 0 1 126 | UNKNOWN | 7,740,000 | 1216 |
| 33 | 0 1 130 | UNKNOWN | 7,840,000 | 1214 |
| 34 | 0 1 131 | UNKNOWN | 6,940,000 | 1203 |
| 35 | 0 1 132 | UNKNOWN | 8,040,000 | 1213 |
| 36 | 0 1 138 | UNKNOWN | 6,740,000 | 1212 |
| 37 | 0 1 139 | UNKNOWN | 7,240,000 | 1215 |
| 38 | 0 1 146 | UNKNOWN | 7,540,000 | 1210 |
| 39 | 0 1 147 | UNKNOWN | 7,440,000 | 1216 |
| 40 | 0 8 9 | UNKNOWN | 7,940,000 | 1213 |
| 41 | 0 8 10 | UNKNOWN | 6,240,000 | 1204 |
| 42 | 0 8 12 | UNKNOWN | 8,140,000 | 1206 |
| 43 | 0 8 71 | UNKNOWN | 7,840,000 | 1204 |
| 44 | 0 8 85 | UNKNOWN | 7,940,000 | 1211 |
| 45 | 0 10 11 | UNKNOWN | 8,140,000 | 1214 |
| 46 | 0 10 12 | UNKNOWN | 7,840,000 | 1216 |
| 47 | 0 10 57 | UNKNOWN | 7,640,000 | 1200 |
| 48 | 0 10 64 | UNKNOWN | 8,040,000 | 1227 |
| 49 | 0 10 71 | UNKNOWN | 7,640,000 | 1215 |
| 50 | 0 11 57 | UNKNOWN | 7,940,000 | 1208 |
| 51 | 0 11 78 | UNKNOWN | 7,840,000 | 1230 |
| 52 | 0 12 57 | UNKNOWN | 7,740,000 | 1203 |
| 53 | 0 12 64 | UNKNOWN | 7,940,000 | 1207 |
| 54 | 0 57 58 | UNKNOWN | 7,740,000 | 1206 |
| 55 | 0 57 65 | UNKNOWN | 7,740,000 | 1218 |

