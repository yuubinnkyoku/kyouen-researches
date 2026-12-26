# a24 extension — replacement LNS / constrained local-search report

Task: task-32. Scratch only; no tracked edits or commits. All files in `scratch/a24-ext2-round8/` (~0.3 MB).

## Bottom line

**No exact m4 cover compatible with the explicit a24 trade was found.** No candidate, so no switch/split analysis applies.
All positive claims below are independently re-verified by `verify_summary.py` using `wplane.build(7)`.

- Geometry: 400 points, 400 isotropic lines, 8 points/line. Trade sides `A`,`R` (24 lines each, partial spreads, equal incidence `{0:208,1:192}`) re-verified.
- Repaired seeds re-derived and verified:
  - `C0_A = (p3_01 idx2024 \ R) ∪ (A \ seed)` satisfies `A⊂C0_A`, `R∩C0_A=∅`, size 200, loads `{3:19, 4:362, 5:19}`, energy `E=Σ(load−4)²=38`.
    Seed p3_01 idx2024: missing A `[267,290,343]`, forbidden R present `[50,69,372]`.
  - `C0_R = (p5 idx116 \ A) ∪ (R \ seed)` satisfies `R⊂C0_R`, `A∩C0_R=∅`, size 201, loads `{3:18, 4:356, 5:26}`, `E=44`.
    Seed p5 idx116: missing R `[13,20,48,354]`, forbidden A present `[191,373,390]`.
    All 177 possible single removals to reach size 200 give `E=48` (`{3:24,4:352,5:24}`); e.g. removing line 8 gives `C0_R200`.

## 1. Exact CP-SAT LNS (small fixed-variable neighborhoods)

`lns_cpsat.py`: starting from C0, lines not in a freed neighborhood stay fixed; target side is fixed 1, forbidden side fixed 0. Free old lines have `z=1` (kept), free new lines `y=1` (added). Per-point residual equalities `4−load_fixed(p)=Σ_{free∋p} z/y` were solved as a feasibility model; these equalities automatically force final size 200 (also from the 201-line C0_R, where they imply `Σz+Σy=175`).

A-orientation (`A` forced selected, `R` forced excluded), CP-SAT 4 workers:

| old_free | new_free | meaning | trials | status |
|---|---|---|---|---|
| 69 | 66 | every movable selected line through a load-5 point; every allowed unselected line through a load-3 point | 4 | **INFEASIBLE** each, wall 0.00–0.01 s |
| 98 | 85 | every movable selected / allowed unselected line touching any of the 38 defect points | 3 | **INFEASIBLE** each, wall 0.00 s |
| 176 | 176 | all movable lines (only forced A/R fixed; equivalent to root's forced-side model) | 1 | **UNKNOWN**, wall 45.04 s, no incumbent |

Interpretation (limited): **no repair exists that only removes and adds lines incident with the defect points of C0_A** — in particular not only load-5/load-3 lines (69+66) and not even all defect-touching lines (98+85). Any compatible cover would have to differ from C0_A on at least one line avoiding all 38 defect points (or on a line currently touching only load-4 points). This is an exact infeasibility statement for those restricted neighborhoods, not a global infeasibility of the a24 extension.

## 2. Constrained tabu / simulated-annealing local search

`ls_repair.c` (compiled `ls_repair.exe`, gcc -O3). Hard constraints maintained for the whole run:
`C = target ∪ S`, `|S|=176`, `target⊂C`, `forbid∩C=∅`, `S⊂[400]\(target∪forbid)`. Move = swap one line of S with one allowed outside line. Exact incremental delta from line rank + intersection; energy `E=Σ_p(load_p−4)²=2·(#intersecting selected pairs)−4800`; exact m4 cover iff `E=0`. Initial energy A:38, R:48.

| run | orientation | mode | iters | best E | best loads | final E |
|---|---|---|---:|---:|---|---:|
| `ls_A_sa1` | A target | SA T0=6→0.02 | 3,000,000 | 38 | `{3:19,4:362,5:19}` | 48 |
| `ls_A_tabu1` | A target | tabu | 30,000 | 38 | same as C0_A | 74 |
| `ls_A_tabu11` | A target | tabu | 250,000 | **34** | `{3:17,4:366,5:17}` | 72 |
| `ls_A_tabu12` | A target | tabu | 250,000 | **36** | `{3:18,4:364,5:18}` | 74 |
| `ls_R_tabu21` | R target | tabu | 250,000 | **36** | `{3:18,4:364,5:18}` | 62 |
| `ls_R_sa31` | R target | SA T0=8→0.02 | 4,000,000 | **32** | `{3:16,4:368,5:16}` | 32 |

Every saved output was re-verified: 200 distinct lines, target 24/24 included, forbidden 0/24 present. Best energies 32–36 leave 16–18 under- and over-covered points (`E=32 ⇔ 16 load-3 and 16 load-5`). The search never reached `E=0`; tabu escaped C0_A's local minimum only to plateau at E=32–36. SA on A never improved the initial E=38 in 3M moves.

## Artifacts / reproduction

- `setup.py`, `setup_data.json`: geometry, trade re-check, nearest-seed scores, C0 construction.
- `export_inputs.py`, `geom.txt`, `target_A.txt`, `target_R.txt`, `forbid_A.txt`, `forbid_R.txt`, `C0_A.txt`, `C0_R200.txt`: local-search inputs.
- `lns_cpsat.py`, `lns_A_full.log`, `lns_A_98_85.log`, `lns_A_full352.log` (+ `*.runs.json`): CP-SAT LNS logs.
- `ls_repair.c`, `ls_repair.exe`, `ls_*.out`: constrained local-search sources/logs/best states.
- `verify_summary.py`: re-verifies C0s and every `ls_*.out`; prints LNS status lines.

```
python scratch/a24-ext2-round8/setup.py
python scratch/a24-ext2-round8/export_inputs.py
gcc -O3 -march=native -o scratch/a24-ext2-round8/ls_repair.exe scratch/a24-ext2-round8/ls_repair.c -lm
python scratch/a24-ext2-round8/lns_cpsat.py --orient A --kold 176 --knew 176 --trials 1 --time 45 --workers 4 --log scratch/a24-ext2-round8/lns_A_full352.log --out scratch/a24-ext2-round8/lns_A_full352.solution.json
python scratch/a24-ext2-round8/verify_summary.py
```

Honest limits: 4-worker CP-SAT on the full movable system was time-boxed at 45 s (UNKNOWN, no incumbent; root's 300 s 16-worker run was also UNKNOWN). Local search is stochastic, not exhaustive. INFEASIBLE applies only to the explicitly enumerated free neighborhoods. No claim is made that the a24 extension does not exist.
