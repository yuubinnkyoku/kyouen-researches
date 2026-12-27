# Round26 / task-119 report — sound orbital-branching exact cover for the fixed-Y0 residual under H=D16

Scratch-only deliverable (`scratch/y0-orbital-round26`, ~1.9 MB). No commits, no tracked edits, no edits outside this new scratch directory.

## Headline

**No E0 witness found. No unsatisfiability / nonexistence proof. Bounded only.**
18 single-thread runs (10 x 360 s + 8 x 240 s = 5,520 CPU-run-s) visited **422,805,504 propagation-consistent search nodes** (plus orbital-evaluation propagations), all ended **TIMEOUT** with `found=false`; none exhausted its subtree. Best partial selection reached **50 / 100 lines** (p1 `m6_o0_c48_p1_s808`; p2 best 45). Fixed-Y0 residual (300 free lines choose 100, every point load exactly 2, equivalently a 100-line 2-cover Z disjoint from Y0) remains open.

The requested symmetry machinery is implemented and validated: an exact orbital-branching search under the real H=Aut_geom(Y0)=D16 (order 16; free300 orbits 16:16, 8:5, 4:1) with sound stabilizer reduction and capacity-2 propagation. Validation: every H-orbit of every synthetic brute-force instance is covered, C++ leaves/orbits equal brute force on a SAT instance and C++ proves a synthetic UNSAT instance, and on the real H action all eight E16 masks are reached as orbital-tree leaves in their own H-orbits. The symmetry is, however, weak as a pruning device for this DFS: only **85 orbital nodes** occurred out of 422.8M nodes, because 256 of the 300 free lines lie in size-16 orbits with trivial stabilizer, so selecting any such representative immediately reduces G to 1 and the remaining subtree is ordinary exact cover. No E16/E24 improvement, no new 2-cover, no bound.

## 1. What was implemented (`orbital_cover.cpp`)

Inputs exported from tracked round25/round24 data by `export_data.py` (read-only):
`input_free300.txt` (300 lines x 8 points, 400 points x 6 free lines; copied from tracked round24),
`group_perms.txt` (16 x 300 free-line permutations from tracked round25 `stab_results.json` `group.free_perms`),
`free_orbits.txt` (verified free300 orbits: sixteen size16, five size8, one size4),
`e16_orbit_assign.txt` / `e16_masks.txt` (8 E16 masks in two H-orbits of 4, local free ids), `e24_masks.txt` (48 E24 images).

State and propagation are exactly the round24 capacity-2 rules (`need[p]=2-sel[p]`, `avail[p]=#free lines through p`; `need>avail` contradiction; `need==0` forbid all free lines through p; `0<need==avail` select all free lines through p), queue-based to fixpoint.

**Search.**

* Node parameters: propagated state (selected set S, forbidden set F) and subgroup G <= H represented by a 16-bit mask; identity is permutation 0.
* Root: S=F=empty, G=H (all 16 elements).
* **Orbital node** (|G| >= `--ming`, default 2): compute G-orbits of the currently free lines. Choose one orbit O and its smallest element r=min(O) as fixed representative. Branch A: forbid every line of O, G unchanged. Branch B: select r, then G <- G & FIXMASK[r] = Stab_G(r) = {g in G : g(r)=r}.
  Orbit choice by simulating both children for candidate orbits and scoring new decisions (`--mode` 0..6; e.g. mode4 prefers large max(gainA,gainB), mode6 favors large orbits). `--cap` caps how many top-static-pressure orbits are evaluated; `--order` chooses branch A/B order or larger-gain first. Random tie-breaks per `--seed`.
* **Point node** (G=1, or |G| < `--ming`): ordinary capacity-2 branching on a positive-need point p (choose min branch factor / slack etc. via `--pmode` 0..6), selecting each need[p]-subset of free lines through p; children carry G=1. This is complete by itself and is exactly the round24 branching family, so writing off residual symmetry here is sound.
* `--enum` (validation only) continues after a leaf and records all leaves; production stops at first leaf with FOUND.

### Soundness argument (why no feasible residual is lost)

At a node let S,F be the selected/forbidden lines and G<=H the setwise stabilizer of (S,F): g(S)=S and g(F)=F for all g in G. Invariant at entry: the state is propagation-closed and G stabilises it setwise. Initially G=H and S=F=empty.
Propagation is H-equivariant: incidence and load constraints are preserved by H, so the closure of a G-invariant partial assignment is again G-invariant (S and F remain unions/pointwise-invariant sets under G).
Branch A adds the whole G-orbit O to F, which is G-invariant, so G still stabilises the child; propagation keeps it so.
Branch B adds r to S. Since r is free (r not in S) and S is G-invariant, the orbit O is disjoint from S. For g in G, g(S union {r}) = S union {g(r)}; this equals S union {r} iff g(r)=r. Hence G' = Stab_G(r) is precisely the setwise stabiliser of the new S, F remains G'-invariant, and propagation keeps the invariant.
Coverage: let F_N = {Z feasible : S subset Z, Z cap F = empty}, a G-invariant family. For any Z in F_N, either Z cap O = empty (Z in branch A), or pick x in Z cap O. G acts transitively on its orbit O, so some g in G maps x to r; then g(Z) is in F_N (G-invariance) and contains r, so g(Z) is in branch B. Thus every G-orbit in F_N has a representative in branch A or branch B. Induction on remaining undecided lines (ordinary point branching partitions every completion at G=1) shows every H-orbit of feasible residual sets contains at least one leaf of the tree. Contradiction propagation only discards children with no feasible completion. Therefore FOUND => valid 100-line exact 2-cover; EXHAUSTED_UNSAT => no residual exists; no feasible solution can be excluded by the symmetry reduction and no invalid leaf is produced.
Empirical invariant audit: all runs used `--check`, verifying at every visited node that every g in G maps the selected set to itself and the forbidden set to itself. **Zero invariant violations over all 422,805,504 nodes** (`logs/*.err` all empty).

Caveat / honest limitation: orbital branching is not a lex-leader on 300-bit solution vectors. It chooses orbit representatives (min of O) rather than the lex-min solution. See E16 note in section 3.

## 2. Portfolio results (all TIMEOUT, found=false, no proof)

Full per-run table in `table.md`; machine-readable aggregate `results_summary.json`. Totals: **422,805,504 nodes**, 85 orbital nodes, 422,805,401 point-fallback nodes, 1,622 evaluated orbit-child pairs (`orb_evals`), 163,068,017 deadends, 662,025,616 propagation failures, 1,084,853,105 branch attempts. Node counts include nodes later refuted. Nodes by popcount(G): G=1: 422,805,401; G=2: 3; G=4/8: 0; G=16: 82.

Launch: p1 at ~15:44:44–15:50:50, 10 processes x 360 s (binary `orbital_cover.exe`, --check). p2 at ~15:54:52–15:58:52, 8 processes x 240 s (binary `orbital_cover_new.exe`, same source, --check), focused on the two deepest p1 heuristics (mode4 max-gain, mode6 large-orbit + pmode1 slack).
Portfolio nodes: p1 248,110,080 (47 orbital nodes); p2 174,695,424 (38 orbital nodes).

|portfolio|runs x s|nodes|orbital nodes|best depth|found|
|---|---:|---:|---:|---:|---:|
|p1 broad modes 0..6, order 0/1/2, point modes 0/1/2/3|10 x 360|248,110,080|47|50|0|
|p2 focus mode4/mode6/mode0 + pmode1|8 x 240|174,695,424|38|45|0|
|**total**|**18 runs, 5,520 s**|**422,805,504**|**85**|**50**|**0**|

p1 depth by run: mode0/order0/pmode0 38; mode0/order0/pmode3 35; mode0/order1 38; mode0/order2 40; mode1 38; mode2 39; mode3 39; **mode4 49**; mode5 38; **mode6/pmode1 50**. p2: mode4 c32 pmode1 order0 45, others 38–42; mode6 variants 39–42. Deeper modes explored more nodes bearing expensive failed branches (mode4: 10.05M deadends; mode6: 11.05M deadends) rather than lower node rate; p2 depth did not exceed p1 within 240 s.

Interpretation: the orbital reduction is correct but structurally weak here. Only orbits of size 8 (five) and 4 (one), 44 lines total, have nontrivial stabilizers; selecting one of their representatives can leave G of order 2 or 4, but this happened rarely (3 nodes at G=2, none at G=4/8). The other 256 lines lie in 16 regular orbits with trivial line stabilizer: the first selected line from such an orbit fixes G to identity. Hence along any root-to-leaf path the useful symmetry work happens only on the exclusion chain at the top (1–8 orbital nodes per run), and the search is essentially ordinary exact cover once a line is selected. This matches the observed node totals being the same order as round24's plain solver (58M in 1,386 CPU-s; here 423M in 5,520 CPU-s) rather than a dramatic collapse. Symmetry still removes up to the 16-fold duplication of solution orbits and exclusion branches are sound; it is not enough to close E0 in this budget.

## 3. Validation

All artifacts in scratch; reproduce in `scratch/y0-orbital-round26`.

### 3.1 Pure-Python reference vs brute force on small synthetic D16 instances (`validate.py`, `validation_python.json`)

12 synthetic exact-cover instances: points and lines are both regular 16-element D16-sets; line g covers points {g*a : a in A} for a 4-subset A of D16. Each point lies on 4 lines, each line has 4 points; choose 8 of 16 lines so every point has load 2. Brute force = all C(16,8)=12,870 subsets; reference orbital solver = complete DFS of the same orbital rule + full propagation, enumerating all leaves.

|A|brute solutions|brute H-orbits|orbital leaves|orbital leaf orbits|nodes (orbital,point)|
|---|---:|---:|---:|---:|---:|
|[0,1,2,3]|36|8|18|8|24 (1,4)|
|[2,9,11,12]|6|2|3|2|12 (1,4)|
|[1,6,13,14]|18|5|9|5|20 (1,8)|
|[2,4,7,12]|6|2|3|2|6 (1,1)|
|[3,7,8,9]|2|1|1|1|6 (1,1)|
|[0,4,6,11]|36|5|18|5|24 (1,4)|
|[0,11,13,14]|6|2|3|2|12 (1,4)|
|[2,3,7,10]|18|3|9|3|18 (1,7)|
|[0,8,12,13]|18|3|9|3|18 (1,7)|
|[0,1,6,15]|6|2|3|2|12 (1,4)|
|[3,6,7,15]|18|3|9|3|18 (1,7)|
|[8,9,13,15]|0|0|0|0|6 (1,1)|

All rows are machine-readable in `validation_python.json`. In every instance: every orbital leaf is a valid brute-force solution; the set of H-orbit canonical representatives of orbital leaves equals the brute-force orbit set exactly (all orbits covered); an H-orbit may contain several leaves (reference keeps all valid leaves, solver only needs one). No missing orbit and no invalid leaf.

### 3.2 Parameterised C++ solver cross-check (`orbital_cover.cpp` compiled with `-DORB_NL=16 -DORB_NP=16 -DORB_DEG=4 -DORB_LSZ=4 -DORB_TARGET_SEL=8 -DORB_TARGET_CAP=2`; `crosscheck_cpp_synth.py`, `cpp_synth_crosscheck.json`)

* SAT instance A=[0,1,2,3]: `--enum` => status ENUMERATED, complete_exhausted=true, **18 distinct leaves** from 23 nodes, all 18 valid, covering **8 distinct H-orbits = brute-force 36 solutions / 8 orbits** (matches Python reference leaf count 18 exactly).
* UNSAT instance A=[8,9,13,15]: status **EXHAUSTED_UNSAT**, complete_exhausted=true, 2 nodes, 0 leaves; brute force has 0 solutions. This exercises the full refutation path including both orbital branches being contradictory.
This validates the actual C++ propagation, orbit collection, representative branching, stabilizer intersection and leaf checking against brute force.

### 3.3 Real H=D16 action: E16 reachability trace (`validate.py` e16_trace; `validation_python.json`)

The 8 E16 masks are the tracked four seeds' H-closure: two H-orbits of size 4 (as in round25). Also verified here directly from `group_perms.txt`. A pure orbital-variable branching trace (no capacity propagation; the pure variable branching tree) was run from all 8 masks; at each orbital node with stabilizer G, choose a G-orbit O of undecided lines, rep=min(O); if target T misses O follow branch A (forbid O); otherwise follow branch B (select rep) after translating T by g in G with g(x)=rep for some x in T cap O; after |G|=1 ordinary binary branching. Target stays in its H-orbit and consistent with every decision.

* Two rules audited: `heuristic` (largest orbit, ties min) and `lexorb` (orbit containing smallest undecided line). Under **both**, every one of the 8 starts lands on an E16 mask in **its own H-orbit**; both orbits are covered. Distinct reached leaves = 3 (1 in orbit A, 2 in orbit B); several starts collapse to the same orbit representative, as expected for an orbit search.
* **E16 canonical representatives — honest nuance.** The two lex-min E16 reps (natural order 0..299) are orbit A `410541205102a089049014430214832102206118428209405090a2120285420a1104a00e48024128a0420b4108a1814a4430` and orbit B/global min `8404620065241110882410d2050242228440aa00c402189488208a01c03050904908448661001150028a89042e0c09282860` (hex from tracked round25 data). Standard orbital branching chooses min-orbit representatives and is **not** a lex-leader: under either orbit-choice rule the reached leaf in orbit A is a different H-image, and in orbit B one of two non-lex-min images; the lex-min reps are **not direct leaves** (`lexmin_starts_reached_as_lexmin=0`). What is verified is orbit coverage: the H-orbit containing each canonical E16 is not excluded and has a reached representative. E16 masks are in any case not feasible exact covers (loads {1:8,2:384,3:8}, E=16); they are only near-solutions/warm hints in the relaxed CP-SAT objective. If a future implementation requires the lex-min representative itself to be a leaf, that needs lex-leader constraints integrated with branching (round25 CP-SAT model), not plain orbital branching; not claimed here. Every feasible E0 solution has trivial stabilizer and its H-orbit is covered by the proof above.
* Real-run invariant audit (3.3 recapped): 422,805,504 nodes `--check`, zero violations.

## 4. Files / reproduce

```powershell
cd scratch/y0-orbital-round26
python export_data.py            # read tracked inputs, write local copies + E16/E24 masks
python validate.py               # Python brute-force/reference + E16 trace + synthetic instance files
python crosscheck_cpp_synth.py   # compare C++ enum leaves with brute force
g++ -O3 -march=native -std=c++17 -o orbital_cover.exe orbital_cover.cpp
.\run_portfolio.ps1 -Seconds 360 -Tag p1
g++ -O3 -march=native -std=c++17 -o orbital_cover_new.exe orbital_cover.cpp
.\run_portfolio2.ps1 -Seconds 240   # uses orbital_cover_new.exe
python summarize.py              # verify any found solution, results_summary.json, table.md
```

Single run example: `.\orbital_cover.exe --time 60 --seed 1 --mode 4 --order 0 --cap 32 --ming 2 --pmode 1 --check --out runs/test.json`.
Files: `orbital_cover.cpp` (parameterisable via `ORB_NP/NL/DEG/LSZ/TARGET_CAP/TARGET_SEL`), `export_data.py`, `validate.py`, `crosscheck_cpp_synth.py`, `summarize.py`, `run_portfolio.ps1`, `run_portfolio2.ps1`, `results_summary.json`, `table.md`, `validation_python.json`, `cpp_synth_crosscheck.json`, `runs/*.json` (18 production + smokes), `logs/*.log`, `synth/*`, `orbital_cover.exe`, `orbital_cover_new.exe`, `orbital_cover_synth.exe`, copied `geom.py`, `stab_results.json`, `tracked_hints.json`, `solve_cover_round24_reference.cpp`, `input_free300.txt`, `group_perms.txt`, `free_orbits.txt`, `e16_*.txt`, `e24_masks.txt`. Total ~1.9 MB.

## 5. Honest limitations / next directions

* Bounded timebox only: 18 single-thread runs, 5,520 CPU-run-s, 422.8M nodes. All TIMEOUT; no UNSAT proof, no E0 witness, no improvement of E16/E24, no new 2-cover/profile. Do not cite as negative result about existence of a fixed-Y0 extension.
* Symmetry pruning is sound but weak on this action because most line stabilizers are trivial. Only 85 orbital nodes occurred; 422.8M nodes were ordinary point-fallback. The 16-fold orbit reduction is far below what is needed for an exhaustive E0 decision at this scale.
* Improvement avenues left untested here: branch first on the five size-8 / one size-4 orbits so more of the tree keeps nontrivial stabilizers; integrate lex-leader prefix propagation with capacity-2 propagation (so canonical reps like lex-min E16 remain leaves); add failed-literal probing or CDCL learning on the 300 free-line exact-cover encoding with lex-leader clauses; exploit the 75-dim GF(2) kernel reduction. None claimed.
* `--check` invariant verification adds overhead to every node; rates (16k–92k nodes/s) are real wall-clock rates including checking, not pure solver peaks. p1 and p2 ran on shared 16-CPU host with OS noise.
