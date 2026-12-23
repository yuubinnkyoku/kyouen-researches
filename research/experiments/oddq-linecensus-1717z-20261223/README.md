# oddq-linecensus-1717z-20261223: line-side class collapse and the line census

Fast lane session 1717z, 2026-12-23 (second work package of the
session; same model as oddq-span-1717z-20261223). Proves the dual of
K3067 Thm A for line-side m-covers (Theorem A' of
notes/line-collapse.md), derives the exact census formula
census = sum_y signcount(y), reduces the y-system to character form
via K3071, and verifies the classification conjecture CL at
q in {3,5,7,11,13,17,19,23}. Computes the q = 23 line-side census
(new cell): {1, 1, 44, 1, 1} = 2(q-1) as conjectured by K1822.

## Contents

- notes/line-collapse.md: Theorem A' (proof from D1/CC2), Corollary
  1.1 (census formula), section 2 (character-form reduction:
  (Sum) + (Eval_P), Prop 2.1 rank F = q-1 / kernel = constants,
  Prop 2.2 rank C = h, Prop 2.3 box cap ker C = constants),
  Conjecture CL (CL1/CL2/CL3, verified q <= 23), Corollary 3.1
  (CL implies the line-side closed form of K1822, with no sign
  conjecture needed), section 4 (verification), section 5 (status
  and next steps).
- scripts/oddq_norm_model.py: the model (verbatim from the 1400z kit
  oddq-norm-model-1400z-20261223 with the GF4._pow log-table patch of
  oddq_census_q19.py applied at runtime; identical copy to the span
  kit oddq-span-1717z-20261223).
- scripts/oddq_norm_model_fast.py: fast geometry builder (same copy
  as the span kit).
- scripts/oddq_census_q19.py: trimmed helper module (apply_patch,
  structure, census_counts) from the 1537z kit
  oddq19-pointside-1537z-20261223; census_counts(side='line') provides
  the direct cross-check at q <= 19.
- scripts/line_collapse.py: the dual collapse census: exact y-MITM
  over packed class-row vectors, sound bound-pruned DFS
  reconstruction, exact sign counting (free factor 2 per mixed twin
  by CC2, exact z-count over mixed asymmetric pairs), CL1/CL2/CL3
  checks, z-rank, direct-census cross-check at q <= 19.
- scripts/char_rank.py: the linear algebra of the character-form
  reduction: R1 rank C = h, R2 rank F = q-1 (kernel = constants),
  R3 {y in {0,1,2}^q : C y = 0} = the three constants (exact MITM,
  memory-light), R4 t_P set has h distinct values in GF(q), row sums
  vanish.
- outputs/line_collapse.json, outputs/line_collapse_run.log: the
  8-prime collapse run (ALL PASS; cross-check match at q <= 19, new
  cell at q = 23).
- outputs/char_rank.json, outputs/char_rank_run.log: the 10-prime
  rank/MITM run (ALL PASS; MITM at q <= 23).
- outputs/MANIFEST-sha256.

## How to reproduce

    cd <kit> && python3 scripts/line_collapse.py 3 5 7 11 13 17 19 23
    python3 scripts/char_rank.py 3 5 7 11 13 17 19 23 29 31

(Both expect the working directory to be the kit root. The full runs
take ~60 s and ~150 s respectively; char_rank.py skips the R3 MITM
above q = 23.)

## Status

- Theorem A' + census formula: proved for all odd q (this kit).
- q = 23 line-side census: computed (new cell) = {1, 1, 44, 1, 1},
  matching K1822; collapse = direct census at q <= 19 (triple match
  with the K1822 prediction there).
- CL1/CL2/CL3: conjecture, verified q <= 23; the rho = 0 backbone
  (Prop 2.3) verified q <= 23 by exact MITM; the linear-algebra
  skeleton (Prop 2.1/2.2, R4) verified q <= 31.
- If CL holds for all odd q, the line-side half of K1822 is closed
  unconditionally (Corollary 3.1; no C'-analog needed on the line
  side because mixed values sit on twin pairs only, where the signs
  are free).
