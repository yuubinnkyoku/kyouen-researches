# Round24 y0-cover-round24 (task-111): capacity-2 exact-cover backtracking for fixed Y0

Scratch-only deliverable (`scratch/` is gitignored). No commits, no tracked edits.
All files in `scratch/y0-cover-round24/` (about 0.6 MB). Independent audit:
`validate_out.txt`, `known_check.txt`. Machine-readable aggregate:
`results_summary.json`.

## Headline

**No E0 witness found. No proof / no nonexistence claim.** Bounded only:
14 single-thread processes x 99 s wall = 1,386 CPU-s, 58,281,984 propagation-consistent
search states visited, max partial selection depth **40 of 100 lines**.
Fixed-Y0 residual (300 free lines choose 100, every point exactly twice) remains open.
No huge claim.

## What was tried

### 1. Algebraic probes (cheap, negative/reduction only)

* `gf2_probe.py` -> `gf2_probe.json`: incidence A (400 points x 300 free lines, each
  column 8 ones, each row 6 ones) over GF(2) has **rank 225, nullity 75**.
  Any residual cover x in {0,1}^300 satisfies A x = 0 mod 2, so x lies in a 75-dim
  binary kernel. Direct enumeration 2^75 impossible; random kernel vectors have
  weight range 114..188 (mean 150 over 20,000 samples), so no sparse-kernel shortcut.
  Enumeration branch in tool was deliberately not run (nullity > 26).
* `modp_probe.py` -> `modp_probe.json`: for tested primes **p = 2, 3, 5, 7, 11, 13,
  1009**, rank_p(A) = 225 and nullity = 75 for every one; Ax = 2*1 is consistent mod p.
  No full-rank prime gives a modular contradiction; nullity is never small enough for
  affine-coset enumeration. (Only this subset was run within the timebox; the script's
  default longer prime list was not executed.)
* Interpretation: rank 225 agrees with the tracked round23 eigen result for the full
  W(3,7) point-line incidence N; restricting to the 300 free columns does not raise
  rank. A reduced formulation with only 75 free binary variables (225 pivots rational
  functions of them) exists on paper, but was not implemented within the timebox.

### 2. Tracked known covers cannot supply residual witness

`known_check.py` -> `known_check.txt` and `validate_result.py` -> `validate_out.txt`:
all **10,080** tracked masks in
`research/experiments/w37-bfixed-normalizer-closure-round17-20261226/out/orbit_closure.json`
are valid original-line 2-covers (100 lines, all 400 loads exactly 2).
Their intersections with fixed Y0 range from **5 to 51 lines**; **0 are disjoint from Y0**
(equivalently 0 lie inside free300). Y0 itself is also a valid 100-line 2-cover and is
not one of those 10,080 masks. Therefore any residual solution Z would be a new 2-cover
outside the tracked orbit; checking known masks gives no witness.

### 3. Custom generalized Algorithm-X / capacity-2 exact-cover backtracking

Source `solve_cover.cpp` (g++ 15.2.0, `-O3 -march=native -std=c++17`), input
`input_free300.txt` (SHA-256 `c1fed7cc62b4c363c5a0dc399f84ecf1595e371e1519653fb433314c5ff1fabe`,
exported from tracked `geom.py` / frame incidence). 400 points, 300 free lines, each point
on 6 free lines, each line 8 points.

State per line: free / selected / forbidden. Per point p: `need[p]=2-sel[p]`, `avail[p]`
= count of free lines through p. Selected line decrements need and avail of its 8 points;
forbidden line decrements avail only.

Propagation to fixpoint (queue based, exact, no heuristic loss):
* `need[p] > avail[p]` -> contradiction;
* `need[p] == 0` -> forbid all remaining free lines through p;
* `0 < need[p] == avail[p]` -> select all remaining free lines through p.

Branching: pick a point p with `need[p] > 0`; let k=avail[p].
* need=1: exactly one of the k free lines through p must be selected -> k children,
  each selects one line and propagates (which forbids the other k-1 through p).
* need=2: exactly two distinct free lines through p must be selected -> C(k,2)
  children, each selects the pair and propagates (forbids the other k-2 through p).
At most C(6,2)=15 children. Branches partition all completions of the current state,
so each DFS subtree is exhaustive; stopping by wall time truncates subtrees and the
portfolio is **not** a complete search. Solution test: 100 selected lines and all needs 0
(the sum identity sum_p need[p] = 8*(100-selCount) makes these equivalent).

Heuristics choosing p (tie/child order randomized per restart; children sorted by number
of selected lines after propagation, randomized ties):
* h0 min branch factor, prefer need2 ties;
* h1 min remaining slack avail-need, then branch factor;
* h2 need2 points first, then min C(k,2);
* h3 widest point (max avail, most lines eliminated by branching);
* h4 min branch factor with need2 weight;
* h5 randomized restricted among near-minimum branch-factor points;
* h6 min slack, prefer wide k.

Restarts: fresh RNG per restart, node budget starts 20,000 and grows x1.35+10,000 each
restart, wall-clock hard stop per process. Counters: `nodes` = propagation-consistent
DFS states visited (includes nodes later refuted); `deadends` = nodes where every
propagated child is already contradictory; `prop-fail` = individual child attempts whose
propagation immediately contradicted; `branch attempts` = all children tested
(including failed); `best depth` = maximum `selCount` over visited states
(full cover requires 100).

## Portfolio results (all found=false)

<!-- TABLE -->
|run|heur|seed|nodes|nodes/s|restarts|deadends|prop-fail|branch attempts|best depth|
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|h0_s101|0|101|4,925,440|49,739|13|1,823,927|6,621,844|11,547,732|38|
|h0_s202|0|202|5,468,160|55,224|13|2,049,466|7,462,891|12,931,538|38|
|h1_s303|1|303|6,062,080|61,227|13|2,326,819|8,346,600|14,409,263|38|
|h1_s404|1|404|5,881,856|59,397|13|2,235,602|8,006,903|13,889,336|39|
|h2_s505|2|505|3,649,536|36,849|12|1,755,702|7,564,581|11,214,650|40|
|h2_s606|2|606|3,819,520|38,572|12|1,849,541|7,956,008|11,776,065|40|
|h3_s707|3|707|1,007,616|10,177|8|680,879|14,105,931|15,114,120|33|
|h3_s808|3|808|1,107,968|11,190|8|749,145|15,510,826|16,619,400|34|
|h4_s909|4|909|4,902,912|49,519|13|1,836,926|6,680,773|11,584,168|38|
|h4_s1010|4|1010|5,103,616|51,546|13|1,906,721|6,945,163|12,049,253|37|
|h5_s1111|5|1111|4,040,704|40,811|12|1,476,350|5,565,311|9,606,463|37|
|h5_s1212|5|1212|4,642,816|46,894|13|1,713,911|6,453,026|11,096,332|39|
|h6_s1313|6|1313|3,807,232|38,451|12|1,887,727|8,052,090|11,859,877|38|
|h6_s1414|6|1414|3,862,528|39,003|12|1,890,947|8,093,054|11,956,139|39|
|**TOTAL (14)**|0..6|-|**58,281,984**|-|**167**|**24,183,663**|**117,365,001**|**175,654,336**|**max 40**|

Totals: **58,281,984 nodes**, **24,183,663 deadends**, **117,365,001 propagation
failures**, **175,654,336 branch attempts**, **167 restarts**. Best partial selection:
depth **40 / 100** lines, hit twice (h2_s505, h2_s606). Maximum deadend depth 40
(3 deadends at depth 40 across portfolio; merged deadend histogram peaks at 20-28,
mass beyond 32 is tiny). Learned: all runs explore to depth ~22-28 with dense
contradictions (most child subsets at deep nodes fail propagation immediately:
~117M prop failures vs 24M deadends), best progress from need2-first h2 and
slack/low-branch heuristics h1/h6; widest-point h3 was slowest by far.
No partial solution at depth40 is close to E0: 60 lines still unselected, so this is
not evidence about minima or trade weights.

## Honest limitations and next directions

* Timeboxed bounded portfolio only; hundreds of millions of branches is tiny compared
  with unknown search tree. No UNSAT proof, no nonexistence proof, no improvement of
  exact local floor16, no new E16/E24 mask, no E0.
* Wall-clock clock oversubscription: 14 processes on 16 logical CPUs, each received
  99 s limit (some rates differ by heuristic, h3 lower due to branching cost).
* Could strengthen: binary line branching with conflict learning/CDCL, probing /
  failed-literal detection, symmetry breaking under stabilizer(Y0) (free-line orbits),
  reduced 75-variable rational formulation over GF(p), hybrid CP-SAT with mod-p/XOR
  constraints, randomized backtracking from E16 seeds not attempted here.
  None of these completed within the 25-min timebox.

## Files / reproduce

```powershell
cd scratch/y0-cover-round24
python geom.py                       # geometry cross-check (read-only tracked input)
python gf2_probe.py                  # GF2 rank/nullity probe
python modp_probe.py 2 3 5 7 11 13 1009  # tested primes
python known_check.py                # tracked known10080 vs Y0
# compile: g++ -O3 -march=native -std=c++17 -o solve_cover.exe solve_cover.cpp
.\run_portfolio.ps1 -Seconds 99       # launches 14 bounded runs, summarizes, validates
# or single run: .\solve_cover.exe --time 99 --seed 1 --heur 0 --budget 20000 --out results/x.json
```

Deliverables: `REPORT.md`, `README.md`, `results_summary.json`, `results/*.json` (14),
`logs/*.log` (14), `table.md`, `summarize.py`, `gen_table.py`, `validate_result.py`,
`validate_out.txt`, `known_check.py`, `known_check.txt`, `gf2_probe.py/json`,
`modp_probe.py/json`, `solve_cover.cpp`, `solve_cover.exe`, `input_free300.txt`,
`geom.py`, `run_portfolio.ps1`, `smoke.json` (3 s smoke), `pids.txt` (launcher PIDs),
`summarize_out.txt`. None tracked; all under ignored `scratch/`; size under 1 MB.
