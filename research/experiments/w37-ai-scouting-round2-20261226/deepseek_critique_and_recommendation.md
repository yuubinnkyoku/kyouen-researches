# DeepSeek round-2 scout report (task-10) — 2026-12-26 04:xx JST

Scope: no tracked files touched, no commits, no heavy jobs. Everything below is under
`scratch/opencode-round2-deepseek/` (gitignored). Raw model output is primary; this
critique is the scout's, not the model's.

## 1. Model call actually made

| item | value |
|---|---|
| model | `opencode/deepseek-v4.1-flash-free#max` |
| command | `opencode.exe run --standalone --auto -m <model> --format default --title deepseek-round2-brainstorm <prompt>` (argv list, cwd = this scratch dir) |
| prompt | `prompt_brainstorm.md` (7,284 chars / 1,128 words; facts (A)–(D) inline; "do not read files/tools", <2500 words) |
| raw stdout | `brainstorm.stdout.txt`, 12,991 bytes, sha256 `99dd7b2f2ae1298bb58e32b52eb6fc6d32eae07576c9bf96b028eda5bc01032d` |
| stderr | `brainstorm.stderr.txt`, 94 bytes = only two `> orchestrator · deepseek-v4.1-flash-free` header lines; no tool trace, output begins directly with the answer |
| meta | `brainstorm.meta.json` (wrapper `run_opencode.py`): exit 0, wall **263.48 s**, timeout 300 s, not timed out |
| second model call | **not made**. Optional critique call skipped: the brainstorm already consumed 263 s, and the decisive defects below are recorded-closure collisions the no-tools model could not have checked. This critique is the scout's own. |

## 2. What DeepSeek returned

Four proposals, ranked by the model as 1 > 2 > 3 > 4:

1. **Free-complement spread packing.** Two disjoint spreads among the 300 lines outside Y0
   would give a decomposable 2-cover Z disjoint from Y0; four mutually disjoint spreads
   anywhere would give a decomposable 4-cover. Proposed cheap pilot: 2-colour exactly-one SAT
   on the 300 free lines.
2. **Subgroup-lattice enumeration of non-Singer m=4 covers.** Order-7 unipotent, then orders
   5, 3, 2: binary variable per line orbit, point-orbit equations = 4, enumerate solutions and
   test each for a split into two 2-covers.
3. **Nested point-side hemisystem decomposition.** A point-side 4-ovoid H containing a
   point-side 1-ovoid O would give S=H\O as a 3-ovoid. Proposed 200-var exactly-one SAT inside H.
4. **Four-variable scalar-invariant polynomial ideal (self-labelled moonshot).** Lift a
   3-ovoid to an F7*-invariant F:V=F7^4→F7 (401-dim algebra, monomial degrees 0,6,12,18,24),
   linear line sums plus F^2−F=0, test 1∈I / Gröbner basis.

## 3. Hostile critique (against recorded knowledge)

### Idea 1 — DEAD, both parts; this was the model's top-ranked "cheap pilot"

- Part (a): K2947 already proves fixed Y0 has **no** m=3 extension: the residual exactly-one
  CSP (equivalently, a spread disjoint from Y0) is UNSAT in 0.26 s for Y0 and for two other
  seeds, DRAT-verified. So the free complement contains **no single spread**, let alone two.
  The proposed pilot is UNSAT at the root by known computation.
- Part (b): no two disjoint spreads exist anywhere in W(3,7). K1820 exhaustively verified
  q=7: 1,176 spreads, all 690,900 pairs intersect (consistent with K1717/K1716 and the
  Ball–Govaerts–Storme theorem for prime q; K1663). Four mutually disjoint spreads are
  therefore impossible. The claim that this only "may be vacuous" understates it: both
  halves are already recorded closures.
- Attribution: the inline frontier I wrote for the model omitted K2947 (admitted: the prompt
  only stated the extension equivalence), K1820/K1716/K1717 and K1519. That is a prompt
  coverage defect on my side, but it does not make the idea less dead.

### Idea 2 — the only surviving idea, but incremental, partly mis-specified, and already covered by task-6

- Freshness: K1708 covers only the order-25 Singer subgroup; K1749 shows m=2 line side has
  0 invariant solutions for orders 3/5/7; K1746 finds line-side m=3 invariant solutions
  (order 5). I found no recorded census of **m=4 line covers invariant under order 7/5/3**.
  So as a narrow symmetry-lattice census it is unexplored; as a source of generic
  (trivial-stabiliser) covers it is weak, and the model itself concedes it is a scale-up of
  K3291, not new theory.
- Class list is incomplete: order 7 has **six** Sp(4,7) classes (three unipotent Jordan types
  [4], [2,2], [2,1,1], each split into two; K1734/K1735), and order 3 has **two** classes. One
  unipotent is not representative of "order 7". Order-2 classes also need care (K1749's
  central-involution difficulty).
- **Decomposition procedure is wrong as written.** "Use the same orbit aggregation if C has
  symmetry" is only valid for a half H that is itself G-invariant. K1749 proves no line-side
  2-cover is invariant under order 3/5/7, so any split of a G-invariant 4-cover necessarily
  has non-invariant halves; a whole-orbit binary MILP would return false "non-split". Correct
  tests: raw 200-of-C binary MILP, or the integer orbit-count system M u=50·1 used in K3291
  (integrality of u is valid without invariance of H).
- Non-Singer label: a cover invariant under order 7/5/3 is non-Singer-invariant only if not
  also invariant under a Singer group; that is automatic unless C happens to be one of the
  12. But it is still a symmetric object; all failure signals are invariant-subclass only.
- Overlap with team: task-6 (`nonsinger-m4`, in_progress, already has untracked
  `research/experiments/w37-nonsinger-m4-20261226/`) is generating non-Singer m=4 covers.
  If its unfixed SAT stalls, the symmetry-lattice variant is a sensible fallback, but it is
  not an unassigned fresh direction.

### Idea 3 — VACUOUS on a classical theorem

- W(3,7) has **no point-side 1-ovoid**. Thas 1981: W(2n+1,q) has a 1-ovoid only for n=1,
  q even; recorded in K1519, K1610, K1663, K1695 (mechanical re-confirmation q=7 m=1,7).
- Hence "H a 4-ovoid containing a 1-ovoid O" is empty. Equivalently, if a 3-ovoid S were
  contained in a 4-ovoid H, then H\S would be a 1-ovoid, impossible. The route is not merely
  risky; its opening premise does not exist. (Point-side 4-ovoids/hemisystems do exist,
  K1515/K1782, but contain no 3-ovoid.)
- The model's instruction "First verify a point-side 1-ovoid exists" shows it did not know
  this standard fact; the inline prompt omitted it (my responsibility).

### Idea 4 — genuine exact encoding, but a moonshot, and one existence claim is unjustified

- Correct: the F7*-invariant subspace of R=F7[x1..x4]/(x_i^7−x_i) has dimension 401 (1 + 400;
  I checked the monomial counts by degree mod 6). Scalar-invariant F with F^2=F in the reduced
  ring is exactly a union of projective points; the 400 line-sum equations are linear over
  those 401 coefficients. So 1∈I would be a sound nonexistence certificate.
- Flaw: a proper ideal / a solution in R⊗F7bar does **not** imply an F7-rational point (finite
  fields are not algebraically closed; cf. x^2−2 over F3). "A feasible class would give F and
  hence x∈{0,1}^400" needs F∈R over F7, not just an algebraic solution. Only the
  infeasibility direction is automatic; existence needs an explicit F7 solution or a
  proven F7-rational feasibility argument.
- Cost: 401 dense quadratic equations (F has degree up to 24, F^2−F up to 48 in 2,401 reduced
  monomials) plus 400 linear equations in 401 unknowns over F7. Generic F4/Gröbner fill-in is
  expected to explode; the Hilbert function of the linear quotient alone gives no useful
  obstruction. Worst case it is exhaustive solving in a different basis. It is distinct from
  the degree-≤2 Boolean Macaulay gate-test (task-8) in grading, but belongs to the same
  algebraic lane; "minutes if the ideal collapses" is unfounded optimism. Keep as background
  moonshot only; not a cheap experiment, not a recommendation.

## 4. Scout's own tiny pilot (27 s; read-only on tracked files): Stab16 orbit-count relaxation

Question: K3291 excluded the 12 Singer 4-covers by a half-integer orbit-count obstruction.
K3290 discovered Stab_GSp(Y0)=H of order 16. Does the analogous integer orbit-count relaxation
for the 300 free lines already exclude a disjoint Z?

Method (`pilot_orbit_count_stab.py`): rebuild geometry via read-only import of
`w37-frame-pgl-orbit-20261225/tools/verify_independent.py` (PYTHONDONTWRITEBYTECODE=1); load
the 16 H maps from K3290's `gsp_orbit_histogram.txt.small`; check H is faithful on lines and
closed; H-orbits on 400 points and on the 300 free lines; M[i,j]=points in point-orbit i on
one line of free-line orbit j; solve MILP `M u = 2|O_i|`, 0≤u_j≤|O_j|, u_j∈Z (HiGHS).
Any disjoint 2-cover Z would give such integers u_j=|Z∩O_j|, so infeasibility would have
proved nonexistence for arbitrary Z.

Result (`pilot_orbit_count_stab_result.json`, `.log`):

- point orbits: 25, all size 16; free-line orbits: 22, sizes {4:1, 8:5, 16:16}.
- Full H relaxation: **FEASIBLE**, status 0 Optimum 0.107 s; integer
  u = [1,7,3,1,8,4,0,7,1,11,5,5,3,0,3,8,7,10,3,6,3,4], sum 100, M u = 32·1 exactly.
  Fractional uniform residual also feasible (residual ~3.6e-15). ⇒ Orbit-count integrality
  under Stab16 is **blind**; the K3291 mechanism does not transfer.
- H-invariant 2-cover restriction (u_j∈{0,|O_j|}, solved as M diag(ub) v = 32·1, v binary):
  **INFEASIBLE** (HiGHS status 2). So no H-invariant disjoint Z; expected, weak.
- Subgroups generated by 1–2 non-identity elements: order 8 (3 encountered) feasible; order 4
  3 feasible and 3 hit a 5 s limit; order 2 (9 coarse systems) skipped after stalling at 20 s.
  Inconclusive for those, no obstruction found.

This is a negative relaxation result plus a small false-lead kill, not a proof of existence or
nonexistence. It does not duplicate task-6/7/8.

## 5. Recommendation

1. **Do not fund Idea 1 or Idea 3**; they are dead on K2947 + K1820/K1716/K1717 and on
   Thas/K1519 respectively. If another round is ever prompted, inline those closures.
2. **Idea 2 is the only implementable survivor, but it is already in task-6's territory.**
   Do not launch it as a new lane now. If task-6's unfixed SAT/MILP stalls, add the narrow
   fallback: test incidence feasibility of m=4 under one regular order-7 unipotent first
   (total 6 order-7 classes, 2 order-3 classes, 1 order-5 class); enumerate with no-good cuts
   only if counts are manageable; test splitting with raw 200-binary MILP (or integer M u=50·1),
   never orbit-binary aggregation; verify {4:400} and overlap with Y0 directly. Negative
   outcome = invariant non-existence only.
3. **Idea 4: background moonshot only**, by someone with F4/FLINT capacity; not the cheap
   experiment. My own pilot does not change the main open questions; it only tells the
   log that the obvious Stab16 orbit-count relaxation is feasible and should not be tried
   again as a "cheap proof".
4. **Net assessment:** DeepSeek round 2 produced no live, high-leverage, non-duplicative
   direction for fixed-Y0 m=4 or Q9.1. Two of four proposals are vacuous, one is an
   incremental symmetry census overlapping task-6, and one is a labelled moonshot with an
   existence-logic gap. The task-6/7/8 lanes plus the team's own audits remain the real
   frontier; model brainstorming here is saturated with recorded closures unless the prompt
   is expanded and steered at global disjoint-2-cover search beyond Hamming ≤44 (the model
   offered no concrete idea for that target at all).
