# Round10 near-defect study (task-44)

**Bottom line.** No exact minimum split defect was proven, and no new 2-cover was
found.  A bounded CP-SAT repair did produce one valid 2-cover, but a random
symplectic-transvection walk hit the reconstructed known-1428 set, so it is an
existing pseudo-involution orbit cover (profile H_A, overlap Y0 = 28), not new.
The most interesting remaining lead is four heuristic near-halves with defect
D = 32 (E = 16).

## 1. Split defect

For a 200-line m4 cover C, `D(C) = min_h sum_p |sum_{l in C, p in l} h_l - 2|`,
`h_l in {0,1}`.  A split of C into two 2-covers is exactly D(C)=0 with
`sum h=100` (then both halves have 100 lines and loads 2); the tracked round9
result already proves D(C)=0 is impossible for all 1670 covers.  For fixed
`|H|=100`, total deviation is zero, so `D = 2 E` with
`E = sum_p max(load_p-2,0) = n3 + 2 n4`; this was checked on every returned
heuristic solution.

### CP-SAT: weak bounds, no optimum

`defect_scan.py` (AddAbsEquality, 1 worker per solve, 8 covers x 2 variants,
10 s each) returned **16/16 FEASIBLE, 0 OPTIMAL**.  Fixed-100 incumbents were
D=80..104 with dual bounds only 1..7; free incumbents D=86..100, bounds 0..4.
Those incumbents are not minima and were superseded by local search.

`cpsat_v2.py` on canonical idx0 added the complement symmetry break
`h[C[0]]=0`, a planted SA hint, and explicit positive-excess indicators with
8 workers.  Positive-excess model, 20.26 s: FEASIBLE E=41 (D=82), bound E=4.
Abs model, 25.11 s: FEASIBLE D=82, bound D=8.  Neither improved the hint or
closed the gap, so these dual bounds are not tight.  RC2 MaxSAT probes were
unresponsive even on a tiny random weighted instance and were abandoned; no
MaxSAT evidence is used.

### Simulated annealing: strict upper bounds only

`local_defect.py` / `batch_sa.py` search the fixed-100 swap space (remove one
selected line, add one unselected line inside C), minimizing E exactly by
incremental updates.  Every reported value is an evaluated feasible coloring,
hence a valid upper bound on D(C), **not a proof of optimality**.

Intensive runs (16 restarts x 400,000 steps, T0=2.5, T1=0.08):

| canonical idx | D | E | load histogram |
|---:|---:|---:|---|
| 0 | 72 | 36 | {0:1, 1:34, 2:330, 3:34, 4:1} |
| 1 | 64 | 32 | {1:32, 2:336, 3:32} |
| 2 | 68 | 34 | {1:34, 2:332, 3:34} |
| 3 | 70 | 35 | {0:1, 1:33, 2:331, 3:35} |

Partial canonical835 scan (fixed100, 2 restarts x 120,000 steps,
T0=2.0/T1=0.05, 8 processes), **241 of 835 covers completed** (indices 0..240)
when stopped for wrap-up:

`D distribution = {32:4, 60:2, 64:10, 66:4, 68:7, 70:6, 72:20, 74:21, 76:28, 78:24, 80:35, 82:39, 84:19, 86:16, 88:2, 90:3, 96:1}`

min D=32, max D=96, mean 76.99, median 78.  The four lowest are canonical
indices **35, 128, 190, 229**, all with D=32, E=16 and loads
`{1:16, 2:368, 3:16}`.  They are the best near-split candidates observed, but
their optimality is unproven and repair was not attempted on them before wrap.
No D=0 (split witness) was found; this is consistent with the tracked UNSAT
proof, not a substitute for it.

Free-size SA on idx0..3 (2 restarts x 50,000 steps, weaker budget) found
D=64..78 at sizes 98..103; these are loose upper bounds, not unconstrained
minima, and cannot rule out a better non-100 coloring.

## 2. Repair toward a valid 2-cover

### CP-SAT exact-load repair: one valid cover, existing orbit

`repair_cpsat.py` uses all 400 isotropic lines: 400 booleans, `sum x=100`, and
exactly-two load equality at each of 400 points; objective = Hamming distance
to H0.  On canonical idx1, H0 = the near-half from `sa_long4.json` (D=64,E=32),
8 workers, 30 s: **FEASIBLE at Hamming distance 158 (bound 43)**.

The returned set H was independently verified: 100 distinct lines, 400/400
point loads exactly 2.  Its nonadjacent common-neighbour histogram is
`{0:2356, 1:1664, 2:456, 3:72, 4:2}` = known **H_A**.  Overlap with Y0 is
**28** (not disjoint).  It is not a split of C: `|H cap C| = 47` and
`|H cap H0| = 21`, so 53 added lines are outside C.  Therefore the discovery
does not contradict the UNSAT split result for C.

`H = [3,6,8,12,16,19,23,28,34,35,39,41,44,48,53,55,57,65,69,71,77,79,80,89,95,98,102,103,112,116,119,123,125,129,131,135,141,142,148,152,158,163,165,169,175,177,178,189,190,194,201,202,205,211,214,222,223,228,229,238,240,241,246,252,256,262,264,268,273,274,277,286,288,289,299,301,302,311,313,317,322,326,328,333,337,338,348,350,357,360,362,365,369,372,375,380,387,392,396,398]`

Membership checks (`membership_check.py`, `sp_membership.py`):

- Reconstructed the tracked `pseudo_full_240.log` known-1428 set in scratch
  with a path-adapted copy of anchored2 `pseudo1428.py` (no tracked writes):
  1428 unique masks, all verified; profiles H_A 586, H_B 428, Y0_type 414.
  H is **not** directly in known1428.
- H is **not** directly in any of the 65 round6 candidate JSON files.
- Seed-20261226 random walk of symplectic transvections on H hit a known1428
  mask at **step 251,226** (22.58 s, exact mask equality).  The transvection
  table is a byte-exact copy of `scratch/switch-closure-round10/transvections_2400x400.npy`.
  This is positive evidence that H is an Sp-transport of the known
  pseudo-involution orbit: **known-existing orbit, not a new 2-cover**.

### Local search repair over all 400 lines: bounded negative

`repair_ls.py` starts from the same idx1 H0 but swaps among all 400 lines,
minimizing `P=sum_p (load_p-2)^2`.  Four restarts x 250,000 steps (7.03 s)
reached best **P=48, D=48** and no P=0 hit.  Thus letting lines leave C lowers
the energy from H0's D=64 to D=48, but this bounded heuristic did not find a
2-cover and proves no infeasibility.

## 3. Limits and next steps

- All defect values here are heuristic upper bounds except the trivial known
  D>0; no exact minimum and no tight exact lower bound was obtained.  CP-SAT
  dual bounds were very weak (e.g. D bound 8 vs incumbent 82).
- The canonical835 scan is incomplete (241/835); the complement1670 members
  and full free-size objective were not scanned.
- Repair from the four D=32 covers (idx 35,128,190,229) is the obvious next
  attempt, with CP-SAT exact-load optimization and longer local search.
- Scratch directory is self-contained new material, about 2.24 MB; no tracked
  file was edited and no commit was made.  `sp_membership.py` needs the copied
  transvection table in this directory.
