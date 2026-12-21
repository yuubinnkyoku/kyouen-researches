# W(3,7), k = 53: the "point-transitivity" symmetry break (p0 = point 0)

`research/experiments/w37-k53-20261202/independent_sat_p0/`, 2026-12-02.
Only files in this directory were created/modified; `../independent_sat/` was **read only**
and not modified. No git commands, no PDFs/HTML, no executables or `__pycache__` left behind.

## Verdict (short)

1. **The lever as specified is a no-op, not a speedup.** `x_{p0} = 1` with `p0` = board
   point 0 is **already a unit clause in all 86 instances**, because `reps_m3.txt` consists
   of triples that all contain point 0 (`0 1 2`, `0 1 8`, `0 1 9`, …) and the encoding forces
   every extra point. Clause-level proof: forcing it adds exactly **one clause, a duplicate
   of the existing unit `[1]`**, in every orbit checked (`redundancy_check.py`).
2. **Point-transitivity itself is true and was verified from scratch** (coordinate model of
   W(3,7), all 2400 transvections tested as automorphisms of all 400 lines, BFS orbit of a
   point = 400/400). So "any blocking set can be moved to contain p0" is sound — it was just
   already exploited by the choice of representatives, implicitly and for free.
3. **The non-vacuous version (forcing one point of spread class 0, task 3) gives no
   speedup**: 12-orbit A/B at fixed wall, 6.88 M → 6.18 M conflicts, median per-orbit ratio
   **1.00** (range 0.69–1.19), i.e. inside the 100 k-conflict chunk quantization noise.
4. **The one place where a genuine p0 restriction could be measured, it was 17× slower**:
   the known 55-point double-pencil witness is SAT with and without `x_0 = 1` (8.05 s vs
   138.99 s). Forcing a specific point onto a tight transversal instance *hurts*.
5. Therefore the planned "86 orbits × 20–30 min with the unit clause" run was **not**
   launched as a proof attempt. A reduced 86-orbit sweep was run anyway to report per-orbit
   status (task 4): see the table below — all UNKNOWN, no witness, no refutation.
   **No bound on `tau` follows from this experiment** (neither `tau >= 54` nor `tau <= 53`).
6. **The stated group orders are wrong** (see §1): `|Sp(4,7)| = 276 595 200`,
   `|PSp(4,7)| = 138 297 600`, point stabiliser 691 488 (Sp) / 345 744 (PSp) — not
   9 360 000 / 23 400. The transitivity conclusion is unaffected; only the numbers are.

## 1. Symmetry verification (`verify_symmetry.py` → `verify_symmetry.json`)

Built from coordinates, independently of any existing line list:
`V = F_7^4`, `B(x,y) = x0y1 − x1y0 + x2y3 − x3y2`, points = 1-dim subspaces,
lines = 2-dim subspaces `W` with `B|_W = 0`.

| check | result |
|---|---|
| points / lines | **400 / 400** |
| points per line / lines per point | 8 / 8 |
| collinear pairs, each on how many lines | 11 200, **max 1** ⇒ srg(400,56,6,8) |
| GQ(7,7) perp axiom, all 160 000 (p,L) pairs with p ∉ L | **0 violations** |
| transvections `t_a(x)=x+B(x,a)a`, all 2400 `a ≠ 0`, image of **all 400 lines** | **all are automorphisms** |
| BFS orbit of a point under all transvections | **400 / 400 ⇒ point-transitive** |
| `Stab(p0)` orbits on the 400 points | **{p0}, N(p0) (56), non-neighbours (343)** — 3 orbits |
| board file cross-check (`w37_board.txt`) | same 400/400/8/8, perp axiom 0 violations, spread = partition of the 400 points ⇒ GQ(7,7) **with a spread** ⇒ W(3,7) and not Q(4,7) (Q(4,7) has no spread, Thas) |

Group orders (classical `|Sp(4,q)| = q^4(q^2−1)(q^4−1)`):

| group | order |
|---|---|
| Sp(4,7) | 276 595 200 |
| PSp(4,7) (the effective group on points) | 138 297 600 |
| point stabiliser in Sp / PSp | 691 488 / 345 744 |
| task statement claimed | 9 360 000 (= 400 · 23 400) — **not** the order of Sp(4,7) or PSp(4,7) |

The last line matters for planning: the residual group is ~30× larger than assumed, and it
has **3 orbits** on the points, not the transitive action the plan implicitly assumed.

## 2. Why the unit clause is vacuous (`redundancy_check.py` → `redundancy_check.json`)

* board point 0 lies in spread **class 0, position 0**, i.e. its variable is `x_{0,0} = 1`
  (variable 1 of the CNF);
* `x_p` for every `p ∈ E` is already emitted as a unit clause by `build(...)`;
* `reps_m3.txt`: **86 / 86 triples contain point 0**;
* forcing `x_0 = 1` therefore adds exactly **1 clause, a duplicate of `[1]`**, and no new
  variable: `max_clauses_added = min_clauses_added = 1`.
* empirical confirmation, orbits 0–2 with `--force-mode point0` (`results_p0_vacuous.jsonl`)
  vs the unforced baseline: o00 440 k vs 540 k conflicts — the difference is one 100 k
  chunk boundary, and per-orbit conflict counts are quantized to 100 k chunks, so this is
  noise, not signal. The two CNFs are identical up to a duplicated clause.

## 3. A/B: is *any* forced point worth it? (`results_ab_base.jsonl`, `results_ab_force.jsonl`)

Config identical to the parent sweep (`--mode exact --use-cap 1 --cap-k 4 --cover-card 1`,
CaDiCaL 1.5.3, `--wall 60 --conf-cap 2000000 --max-chunk 100000`), 12 orbits, 12 workers,
the broken variant adding **one** unit clause: the smallest non-extra point of spread
class 0 (`force_points: [8]` or `[9]`), i.e. a canonical representative of the class-0
coset — a 6–7× cut of the candidate space per orbit.

| orbit | conflicts base | conflicts forced | ratio |
|---:|---:|---:|---:|
| 0 | 540 000 | 440 000 | 0.81 |
| 3 | 640 000 | 540 000 | 0.84 |
| 8 | 640 000 | 440 000 | 0.69 |
| 13 | 540 000 | 540 000 | 1.00 |
| 20 | 540 000 | 640 000 | 1.19 |
| 27 | 540 000 | 540 000 | 1.00 |
| 34 | 540 000 | 440 000 | 0.81 |
| 41 | 440 000 | 440 000 | 1.00 |
| 48 | 540 000 | 540 000 | 1.00 |
| 55 | 640 000 | 440 000 | 0.69 |
| 62 | 640 000 | 640 000 | 1.00 |
| 75 | 640 000 | 540 000 | 0.84 |
| **sum** | **6 880 000** | **6 180 000** | **0.90**, median **1.00** |

All 24 runs UNKNOWN. Throughput on this (contended, load ≈ 57 %) box: 7.1–10.6 k
conflicts/s, versus 13.6 k/s recorded on the idle box in `../independent_sat/README.md`.

**Interpretation.** A 6–7× cut of the candidate set produced a ~0 (≤ 10 %) change in
conflicts-to-proof-attempt, well below the chunk quantization. This is consistent with the
parent's monitoring result: the cost is dominated by the 329–331 covering clauses × cap
clauses, not by the number of candidate transversals; the search is nowhere near exhausting
the candidate set at 0.6 M conflicts, so shrinking it does not help. There is no reason to
expect the full 400× (or 6×) reduction to buy the missing factor ~130 in conflict budget.

## 4. Soundness: why the unit clause must NOT be combined with the fixed-extras orbits

This is the main negative result and it constrains what such a run could ever prove.

* For a fixed extras triple `E` and the fixed spread `S0`, the model set `M(E)` of the
  encoding is invariant exactly under `K = Stab(E) ∩ Stab(S0)`, not under all of Sp(4,7).
* Adding `x_q = 1` for some point `q` is a **sound symmetry break for that instance** iff
  every model `C ∈ M(E)` contains a point of the `K`-orbit of `q` (then some `k ∈ K` maps
  `C` onto a model containing `q`, with `E` preserved). Since `K` fixes `E` pointwise-setwise
  and preserves the spread, `K` is far from transitive on the 400 points: even the much
  larger `Stab(p0)` has the three orbits `{p0} / 56 / 343` (§1). A single point's `K`-orbit
  is therefore easy for a model to avoid, and `x_q = 1` is in general **unsound**.
* Consequence, stated plainly:
  * **SAT** in such a run is **fully valid**: the extracted set is checked against all 400
    lines, so it is a genuine blocking set, and `tau <= |C|` (a witness).
  * **UNSAT** in such a run only says "this orbit has no model containing that point"; it
    does **not** refute the orbit, so **86/86 UNSAT would not prove `tau >= 54`**.
* The two sound ways to spend the transitivity, neither affordable in a 35-min budget:
  (i) re-enumerate the excess triples as **`Stab(p0)`-orbits** (≥ 86 instances; count not
  computed here, and `Stab(p0)` has 3 orbits on points so the count is strictly > 86);
  (ii) the family `{(orbit rep, forced point q) : q ∈ 400}` — 86 · 400 = 34 400 instances,
  whose union is the unconstrained problem again, so no worst-case saving.
* Note that the p0 break is *sound but trivial* for `E ∋ p0` (then `p0 ∈ C` is forced), and
  that is exactly the case for all 86 representatives — which is the same fact as §2.

## 5. Controls (`controls.py` → `controls.json`)

| control | expected | result |
|---|---|---|
| recorded 55-point double pencil, re-verified against all 400 lines | blocking, size 55 | **blocking: true**, 55 points, 0 uncovered, max line hit 6, extras `{71,78,85,92,99}` all in one spread class, **contains point 0: true** |
| same 55-set instance, `--exact --cap-k 6 --cover-card`, **unforced** | SAT | **SAT, 8.05 s** |
| same 55-set instance **with `x_0 = 1`** | SAT (0 ∈ the witness, so no transport by a transvection is needed) | **SAT, 138.99 s** (17× slower) |
| 0 extras (m = 0, `--cap-k 1 --cover-card`), **unforced** | UNSAT | **UNSAT, 29.2 s** |
| 0 extras **with `x_0 = 1`** | UNSAT | **UNSAT, 1.2 s** |

The 55-set already contains `p0 = 0`, so the task's instruction "transport it by a
transvection if it does not contain point 0" was not needed; it is recorded here explicitly
(`controls.json → known_55_set_direct_check.contains_point_0 = true`).

## 6. The 86-orbit sweep with the break (task 4, reduced budget)

`RESULTS_SWEEP_TABLE`

## 7. What I would do next (honest recommendation)

1. **Do not** spend 14 cores × 30 min on the unit clause: it is vacuous (§2) and unsound
   when non-vacuous (§4).
2. If the transitivity lever is to be used at all, the *orbit enumeration itself* must be
   redone under `Stab(p0)` (or `Stab(p0) ∩ Stab(S0)`), which needs the actual group action
   on the **board labels**. That is a well-defined, finite computation: (a) build the
   coordinate model (done here, `verify_symmetry.py`), (b) find an explicit isomorphism to
   `w37_board.txt` (both are GQ(7,7) with a spread, so it exists), (c) transport the
   transvection generators, (d) recompute orbits with a union-find over the 620 620 triples.
   Budget: a few hours, not minutes; it also fixes the outstanding question of whether
   `reps_m3.txt` is a set of `G`-orbits or `Stab(S0)`-orbits (the two differ, and the exact
   `--exact` encoding is only complete for the latter).
3. The real bottleneck is CDCL throughput on the 329–331 covering clauses + 19 600 cap
   clauses (≥ 97 M conflicts/orbit estimated by the monitoring report vs ~0.6 M/hour/core
   achieved here). Attacking that — a stronger capacity/cover cardinality, a cube-and-conquer
   split by spread class, or a bespoke DFS over the 50 classes with the waste bound — is
   worth more than any point symmetry break.

## Files

| file | role |
|---|---|
| `sat_common_p0.py` | copy of `../independent_sat/sat_common.py`; `build(..., force_points=())` adds unit clauses, returns `(clauses, nvars, info)` |
| `solve_one_p0.py` | copy of `solve_one.py` + `--force-points "p ..."`, records `force_points` / `conf_per_s`, verifies SAT models against all 400 lines |
| `run_sweep_p0.py` | copy of `run_sweep.py` + `--force-mode none\|point0\|class0rep\|class1rep`; resumable, one subprocess per orbit |
| `controls.py`, `controls.json` | the four controls of §5 |
| `verify_symmetry.py`, `verify_symmetry.json` | from-scratch W(3,7) build, transvection automorphism + transitivity proof, `Stab(p0)` orbit structure, board cross-check |
| `redundancy_check.py`, `redundancy_check.json` | clause-level proof that `x_0 = 1` is a duplicate unit in every orbit |
| `analyze.py` | status/conflict summary and pairwise A/B table |
| `results_ab_base.jsonl`, `results_ab_force.jsonl` | 12-orbit A/B (§3) |
| `results_p0_vacuous.jsonl` | orbits 0–2 with the vacuous `x_0 = 1` |
| `results_sweep_force.jsonl` | 86-orbit sweep with the class-0 representative forced (§6) |

Reproduce:

```sh
python verify_symmetry.py                 # 400/400 transitive, Stab(p0) orbits {1,56,343}
python redundancy_check.py "0 1 42 85"    # x_0 = 1 adds one duplicate unit clause
python controls.py                        # 55-set SAT (both), m=0 UNSAT (both)
python run_sweep_p0.py --job ab_base  --only "0 3 8 13 20 27 34 41 48 55 62 75" \
       --force-mode none      --wall 60 --conf-cap 2000000 --workers 12
python run_sweep_p0.py --job ab_force --only "0 3 8 13 20 27 34 41 48 55 62 75" \
       --force-mode class0rep --wall 60 --conf-cap 2000000 --workers 12
python run_sweep_p0.py --job sweep_force --force-mode class0rep --wall 35 --workers 12
python analyze.py results_ab_base.jsonl results_ab_force.jsonl
```
