# W(3,7), k = 53: complete CDCL SAT sweep over the 86 triple orbits

`research/experiments/w37-k53-20261202/independent_sat/`, 2026-12-02.
No git commands were run. Everything written here is inside this directory.

## Verdict (short)

**k = 53 is NOT decided by this run.** All **86 / 86** triple orbits were run under the
final encoding with a 45 s / 1 M-conflict budget: **0 SAT, 0 UNSAT, 86 UNKNOWN**
(25.74 M conflicts, 4842 s CPU, 411 s wall at 13 workers). No 53-point blocking set was
found, and no orbit was refuted, so the 86-orbit argument yields **no proof in either
direction**. Both controls pass, so the encoding is validated; the binding limit is
CDCL throughput on these instances (≈ 13.6 k conflicts/s, and 1.6 M conflicts is still not
enough for a single orbit — see `results_*`, `summary_full1.json`).

## Inputs verified (read-only)

`verify_inputs.py` → `input_check.json`:

| check | result |
|---|---|
| board | `400 400`, then 400 lines of 8 point ids; 400 lines, points/line = 8, lines/point = 8 |
| collinear pairs | 11 200 = 400·56/2, **each on exactly 1 line** ⇒ srg(400,56,6,8) |
| spread (`spread_w37.txt`) | 50 distinct lines, 400 points covered, **all distinct = partition** ✓ |
| non-spread lines | 350, each meeting **8 distinct spread classes** (so every covering clause is over 8 distinct variables) |
| `reps_m3.txt` | 86 triples, all valid and pairwise distinct |
| required lines M per orbit (350 − #lines hit by E) | M = 329 for 61 orbits, 330 for 20, 331 for 5 ⇒ waste budget 350−M ∈ {21,20,19} |
| orbit class-multiplicity pattern of E | (1,1,1): 65 orbits, (1,2): 16, (3,): 5 |

## Encoding (`sat_common.build`, 400 original vars)

Classes = the 50 spread lines, 8 positions each; `x[c,pos] ⇔ point (c,pos) ∈ C`.

1. **at-least-one** per class (50 clauses of 8).
2. **exact 53** (`--exact`, used for the sweep): every class without an extra has exactly one
   point (AL1 + pairwise AMO); every class holding extras gets its forced extras plus
   **exactly one** further point (one clause over the 8−mult non-extra points + AMO over them).
   Then |C| = 50 + 3 = 53 exactly. WLOG: any 53-set has |C ∩ class| = 1 + multiplicity.
3. **units** for e1,e2,e3.
4. **covering clause** (8 literals) for each non-spread line not hit by E (329–331 clauses).
5. **CAP LEMMA** (`--cap --cap-k 4`): at most 4 points of C on every non-spread line
   (56 quinary clauses per line, 19 600 clauses). Valid for |C| ≤ 53 by the cap lemma;
   spread lines are already ≤ 4 by (2).
6. **CAPACITY / WASTE as one global cardinality** (`--cover-card`): with
   z_L ⇔ (|C ∩ L| ≥ 1) for the 350 non-spread lines (8 binaries each, plus one 8-ary clause
   for the ≤ 21 lines already covered by E), add `Σ z_L ≥ M`. Valid because a line missed by C
   must be covered by E. This is the same capacity argument the DFS used (each transversal
   point covers 7 non-spread lines, 50·7 = 350 markers for 350 lines ⇒ waste = #missed lines
   ≤ 350 − M), but as a single cardinality constraint CDCL can propagate.

Clause counts (final config): 7 350–7 659 vars, 37 743–38 359 clauses.

## Controls

**(a) known 55-point double pencil must be SAT — PASSES.**
Extras `E = {71,78,85,92,99}`; all five lie on the same spread line (`spread_w37.txt` class 1,
board line 9 = {1,57,64,71,78,85,92,99}), i.e. this is the pencil witness whose 6 points on
that line attain the k=55 cap bound 6. `solve_one.py --exact --cover-card --cap-k 6`:
**SAT in 6.06 s / 140 k conflicts**, extracted 55-set re-verified against all 400 lines
(`blocking: true`, `n_uncovered: 0`, `extras_subset: true`, `MAX_LINE_HIT 6`):

```
0 2 3 4 5 6 7 15 36 50 60 61 62 64 67 68 69 71 74 75 76 78 81 82 83 85 88 89 90 92 95 96 97
99 102 103 104 113 134 148 162 169 190 225 232 239 267 274 281 316 337 344 358 372 393
```

Same instance **without** `--cover-card` is UNKNOWN at 440 k conflicts / 45 s (`c5_exact`),
and the plain (non-exact, no cap) encoding is UNKNOWN at 640 k / 60 s (`c5_plain`) — the
coverage cardinality is what makes it findable.

**(b) 0 extras (no ovoid for odd q) must be UNSAT — PASSES.**
`solve_one.py --extras "" --cap --cap-k 1 --cover-card` → **UNSAT in 13.51 s / 240 k conflicts**.
Without `--cover-card`, `--cap --cap-k 1` → **UNSAT in 10.06 s / 300 k conflicts**.
(For m = 0 the cap bound is really 1 per line, |C| = 50 ⇒ |C∩L| ≤ 1.)

Counter-controls worth recording: the *base* encoding of the task spec (`plain`, no cap, no
cardinality) is **UNKNOWN at 1.64 M conflicts / 122 s** on this same m = 0 instance, and
`cap-k 4` (the bound that is valid for k = 53, not tight for k = 50) is **UNKNOWN at
2.54 M conflicts / 212 s**. So both strengthenings are load-bearing, and a weak cap does not
refute even the ovoid-free case.

## Strengthener test (task's OPTIONAL overlap ≤ 21)

`--overlap 21` (350 indicator vars `y_L ⇔ |C∩L| ≥ 2`, 36 clauses each, then
`Σ y_L ≤ 21` by seqcounter) on orbits 0–5 at 45 s: **0/6 resolved and ~2.5× slower per
conflict** (240 k conflicts in 60 s vs 440–640 k in 45–55 s without it) — no speedup, because
`Σ_L max(0,t_L−1) = 21` holds *with equality* for every 53-set, so the indicator version is
strictly weaker than the coverage cardinality already present. Not used in the final sweep.

`Glucose4` was tried for the same 6 orbits: it ignores the chunked `conf_budget` and had to be
killed by the driver (135 s each) — excluded; all reported runs are CaDiCaL 1.5.3.

## The 86-orbit sweep

Config: `--mode exact --use-cap 1 --cap-k 4 --cover-card 1 --solver cadical153`,
`--wall 45 --conf-cap 1000000 --max-chunk 100000`, 13 workers.
`run_sweep.py --job full1` → `results_full1.jsonl`, `summarize.py` → `summary_full1.json`.

| status | orbits |
|---|---:|
| SAT (53-point blocking set found) | **0** |
| UNSAT (orbit refuted) | **0** |
| UNKNOWN (45 s wall) | **86** |
| total | 86 |

Totals: **25 740 000 conflicts**, 4842 s CPU, **411 s wall**. Max conflicts on any orbit
740 000 (the 1 M cap was never reached; the wall was binding).

Throughput measurement: 3 orbits re-run with a single 1.6 M-conflict chunk took
**116–121 s and were still UNKNOWN** (`o00_single`, `o01_single`, `o02_single`), i.e.
**13.6 k conflicts/s** — the same rate as the chunked runs, which confirms that repeated
`conf_budget`/`solve_limited` calls **resume** CaDiCaL rather than restarting it, so the
chunked conflict accounting is sound. It also shows the instances need **> 1.6 M conflicts**
each; the k = 53 sweep at 740 k conflicts touched < half of that.

Concrete extrapolation for a continuation: 86 orbits × ~10 M conflicts ≈ 860 M conflicts;
at 13.6 k conflicts/s/core on 14 cores that is ≈ **75 min wall** (≈ 17.5 CPU-hours), and
nothing guarantees 10 M conflicts suffices — the SAT control needed only 0.14 M, so the
k = 53 instances are already > 11× harder than the nearest known witness search.

## Files

| file | role |
|---|---|
| `sat_common.py` | parsing + geometry checks + CNF builder (exact-53, cap, cover cardinality, overlap) |
| `solve_one.py` | one instance: build, chunked budgeted CDCL, model extraction, direct verification against all 400 lines |
| `run_sweep.py` | parallel sweep driver (one subprocess per orbit, per-instance wall/conflict cut) |
| `verify_inputs.py`, `input_check.json` | input verification, M / multiplicity statistics |
| `summarize.py`, `summary_full1.json` | exact status counts and independent re-verification of SAT witnesses |
| `results_full1.jsonl` | the 86-orbit sweep, one JSON record per orbit |
| `results_cA.jsonl` | orbits 0–5 with the final encoding at 50 s (cover cardinality alone does not crack k = 53) |
| `results_nA/nB/nC.jsonl` | variant matrix on orbits 0–5 (nA: exact+cap4; nB: +overlap 21; nC: Glucose4, killed by driver) |
| `results_single_chunk.jsonl` | 3 orbits, one 1.6 M-conflict chunk, 116–121 s, all UNKNOWN (throughput / resume test) |

Reproduce:

```sh
python verify_inputs.py
python solve_one.py --tag c0 --extras "" --cap --cap-k 1 --cover-card          # UNSAT ~13 s
python solve_one.py --tag c5 --extras "71 78 85 92 99" --exact --cap --cap-k 6 --cover-card  # SAT ~6 s
python run_sweep.py --job full1 --mode exact --use-cap 1 --cap-k 4 --cover-card 1 \
                    --solver cadical153 --wall 45 --conf-cap 1000000 --workers 13
python summarize.py results_full1.jsonl
```
