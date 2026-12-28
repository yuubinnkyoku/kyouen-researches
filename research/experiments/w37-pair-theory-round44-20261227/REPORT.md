# Round44 pair-theory (task-213) — structural identities, sound cut test, projection negatives

Status: **INCOMPLETE / honest partial results.** No proof closing any of the five
remaining excluded orbits from this lane; no outside witness. New scratch only under
`scratch/pair-theory-round44/` (about 0.12 MB). No commits, no tracked edits.
Inputs read read-only: tracked round40 `cnf_meta.json`, round42 `structure.json`.
At the time of writing the lead reported (from another lane, not independently
re-verified here) that multi-seed CP-SAT closed idx5,14,32, leaving idx3 and idx15.
Our independent findings below apply to all five originally remaining orbits.

## 1. Geometry / colour-block dictionary (verified from tracked incidence)

The four anchors `[0,7,16,329]` form a quadrangle cycle 0-7-329-16-0 with D0 vertices
`[0,2,104,360]`. All 400 lines partition as:

| class | count | incidence signature |
|---|---:|---|
| anchors | 4 | meet D0 twice, D1 six times |
| excluded lines through one D0 vertex | 24 | one D0, zero D1, seven D2 |
| **neutral candidates** | 216 | miss all anchors, cover only D2 |
| **singleton candidates** | 144 | meet exactly one anchor at a D1 point; six per D1 point |
| **pair-lines A (pairs0..5)** | 6 | transversals meeting anchors L0 and L329 at D1 endpoints |
| **pair-lines B (pairs6..11)** | 6 | transversals meeting anchors L7 and L16 at D1 endpoints |

The twelve pair-lines are pairwise disjoint (partial spread). Each covers two D1
endpoints plus six D2 points; the 72 pair-D2 points are partitioned among them.
Every D2 point has one of four profiles (degree over residual candidates):
12 points `6N`; 144 points `5N+2S`; 144 points `4N+4S`; and on the pair-lines
72 points `1K+5N+2S`.

Class labels:
`A={0..5}`, `B={6..11}`, `X_A={0,3,5}`, `Y_A={1,2,4}`, `X_B={6,8,11}`,
`Y_B={7,9,10}`; `O6={(0,1),(2,5),(3,4),(6,9),(7,8),(10,11)}`;
`M` = within-block same-colour pairs (two triangles per block);
`E=X-Y` within-block cross-colour pairs; `E\O6` the 12 remaining cross-colour pairs.

Neutral meet patterns (reproduced from independent incidence computation):
- 72 neutrals meet no pair-line;
- for each of the 18 `E` cross-colour pairs, exactly 6 neutrals meet precisely that pair
  (so 108 E-neutrals: 6 lines per E pair, including O6 pairs);
- for each ordered `(M-pair in A, M-pair in B)` (6×6=36), exactly one neutral meets
  those four pair-lines (36 M×M neutrals).
Each neutral meets a pair-line at a D2 point; at each D2 point on pair q there are
exactly five neutrals meeting q and exactly two singleton lines targeting q (owned by
the two endpoints of some pair in the opposite block).

## 2. Sound aggregate equations / valid cuts (the main analytic output)

For a fixed selected pair subset `P` (k pair-lines; kA in A, kB in B; xq=1[q∈P]):

- Let `S_q` = number of selected singleton lines that target pair q
  (a singleton owned by an endpoint in the opposite block chooses one of six target
  pairs there).
- Let `E_{qr}` ∈ [0,6] = number of selected E-neutrals for the cross-colour pair {q,r}.
- Let `m_{ab}` ∈{0,1} = selection of the unique M×M neutral for (A M-pair a, B M-pair b).
- Let `E_A=Σ E_{qr}` over A pairs, `E_B` over B pairs, `MM=Σ m_{ab}`, and Z = selected
  zero-meet neutrals.

Summing point equations over the six D2 points of each pair-line q (each selected
pair-line contributes6 coverage, each targeting singleton hits exactly one of the six
points, each neutral meeting q hits exactly one) gives for every q:

    (1)  6*x_q + S_q + N_q = 12,
         N_q = Σ_{r cross-colour partner of q} E_{qr}
               + Σ_{M-pairs containing q} Σ_{opposite-block M pairs} m.

Summing (1) over each block and over colours yields exact integer identities valid for
**every** completion (not just known census):

    (2)  E_A + MM = 30 - 3*kA + kB
         E_B + MM = 30 - 3*kB + kA
    (3)  Z + E_A + E_B + MM = 72 + k          (neutral count)
    (4)  for block A, X=XA, Y=YA:
           S_X + E_A + 2*MM_XX = 36 - 6*xA,   xA=|P∩X|
           S_Y + E_A + 2*MM_YY = 36 - 6*yA,   yA=|P∩Y|
         and identically for block B with XB/YB; here MM_XX is the number of selected
         M×M neutrals whose A M-pair is within the X colour (and MM_YY within Y);
         for block B the analogous split is on the B M-pair.
    (5)  parity (from round43 F2 row space of the point equations, rank221; not re-derived
         here): E_A, E_B, Z are even; MM ≡ k (mod 2). Also number of singleton lines is
         24-2k, even. These were consistent with every model in the known census.

These identities are the basis of `cuts_cpsat.py`: CP-SAT model with all 372 booleans
and all 396 point equalities, pair variables fixed, plus explicit integer definitions
of S_q, E_{qr}, MM variables, Z and equations (2)-(5) (including even-variable lifts and
the colour equations (4)). They are redundant with the point equations over the reals
(so do not change LP feasibility) but provide integer aggregates, parity and colour
propagation. The parity cuts rely on the round43 F2 proof; the other identities are
elementary sums of point equations and were rechecked numerically.

**Validation:** fixing all 372 booleans to an actual known census mask for each of
`P=(),(0,1),(1,2),(0,6),(1,2,6),(0,1,7,8)` returns OPTIMAL/FEASIBLE (0 conflicts),
so the implemented cuts do not reject known feasible models. Aggregate-only models
(`agg.py`, dropping individual point equations) are feasible for all five targets and
all controls; e.g. idx3 `Z=22` etc. Hence equations (1)-(5) alone cannot prove the
exclusions; they are only strengthening/cut lemmas, not an infeasibility proof.

## 3. Ball-projection / projection-core attacks (all sound attempts, all negative)

Muse round44 suggested interior-ball projection UNSAT. We tested the literal versions:

- **d=1 point interior** (`ball.py`): points on the selected pair-lines
  (16 pts idx3; 24 pts idx5/14/15; 32 pts idx32). Subsystem = all residual candidates
  meeting interior, pair variables fixed, equations only at interior points:
  `104/147/143/143/176` variables. CP-SAT returns **OPTIMAL/FEASIBLE in 0.01–0.02 s**
  for all five. No UNSAT.
- **d>=2 point closure**: closed GQ incidence expansion reaches **all 400 points**
  already at the second line-layer (every point off a line is collinear with a unique
  point of that line), so it is the whole instance, not a projection.
- **One-sided strengthened d=1 relaxation** (`solve_ub`): interior equalities plus
  capacity constraints `Σ≤demand` at all outer points (sound because omitted distant
  lines can only reduce outer coverage). idx3 OPTIMAL in 0.46s, idx5 OPTIMAL in 0.44s;
  no UNSAT found.
- **Greedy point-projection core, idx3** (`core.py`, log `core3b.log`): start from the
  d1 interior points, repeatedly add the outer point introducing the fewest new
  candidate variables, solve the restricted equalities with CP-SAT (0.5s, 1 worker).
  Reached |S|=266 points /349 variables in 85s. Statuses: 95 OPTIMAL, 156 UNKNOWN,
  **0 INFEASIBLE**; first UNKNOWN appeared at |S|=73, last OPTIMAL at |S|=121, beyond
  |S|=121 all subsequent solved calls were UNKNOWN at 0.5s. No small projection UNSAT
  certificate was found; this is a bounded heuristic search, not a proof about larger
  subsets or the full model.

## 4. CP-SAT with cuts — actual target runs

`cuts_cpsat.py target <idx> <seconds> <workers> <seed>` uses exact model + cuts (1)-(5),
single worker, lin=1, presolve on, default seed1, time limit 140s on idx3 and idx15.
Results (see `cuts_idx3.log`, `cuts_idx15.log`; completed):

- idx3 (P={0,2}, k2, orbit12): **UNKNOWN at 140.09s**, 82,476 branches, 8,786 conflicts.
- idx15 (P={0,2,6}, k3, orbit72): **UNKNOWN at 140.10s**, 79,232 branches, 8,589 conflicts.
- Controls P=(0,1),(1,2),(0,6),(1,2,6) without cuts/hints at10s were UNKNOWN as expected
  (known completions exist; plain CP-SAT cannot find them from scratch). With a known
  full mask fixed, all accepted.

No closure/claim is made from UNKNOWN. These short runs are only bounded tests of the
cut strengthening; round43 lin1 without our cuts took 540s per orbit without closing
the five, and the lead's other lane ran longer multi-seed portfolios. We make no claim
that the cuts improve the hard-core solve time beyond the recorded statuses.

## 5. What is established / not

Established here:
- Verified incidence/meet-pattern dictionary (§1).
- Sound aggregate identities (1)-(5), rechecked on known models; cuts implemented,
  validated against known feasible models, aggregate-only feasibility for all five.
- Literal ball-projection d1 subsystems and one-sided d1 relaxations are feasible;
  d>=2 is full; greedy projection-core on idx3 found no UNSAT up to 266 points.
Not established:
- Any UNSAT proof for idx3, idx5, idx14, idx15, idx32 from this lane.
- Any structural partial theorem such as "no three pair-lines all in one block" or
  "no two E\\O6 pairs": we derived necessary identities but they remain satisfiable
  for those patterns. No outside witness either.

## 6. Files (all new, scratch only)
`explore.py` (initial geometry/missing-lines check), `analyze1.py/.out` (neutral/
singleton/D2 profiles), `analyze2.py` (early G/colour check, interrupted by debug bug; not relied on),
`analyze3.py` (G-invariance check showing all 144 elements preserve O6, M, E\O6 and
cross-block classes; its later orbit-assignment debug section is not relied on),
`knownstats.py/.out` (aggregate distributions over all 37,296 known masks),
`agg.py` + `aggregate_models.out` (aggregate necessary model feasibility),
`ball.py` (literal/one-sided ball projection), `core.py` + `core3b.log` (corrected greedy
projection core; `core3.log` is the first run with a point-selection unpacking bug, ignored),
`cuts_cpsat.py` + `cuts_idx3.log`/`cuts_idx15.log` (valid cuts CP-SAT),
`debug_cuts.py` (early debug of E-pair summation bug; superseded, not used for results).
No committed or tracked file was modified. Scratch total size ~0.12 MB.
