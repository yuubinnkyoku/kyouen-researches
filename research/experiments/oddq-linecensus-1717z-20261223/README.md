# oddq-linecensus-1717z-20261223: line-side class collapse and the line census

Fast lane session 1717z, 2026-12-23 (second work package of the
session; same model as oddq-span-1717z-20261223). Proves the dual of
K3067 Thm A for line-side m-covers (Theorem A' of
notes/line-collapse.md), derives the exact census formula
census = sum_y signcount(y), reduces the y-system to character form
via K3071, and verifies the classification conjecture CL at
q in {3,5,7,11,13,17,19,23}. Computes the q = 23 line-side census
(new cell): {1, 1, 44, 1, 1} = 2(q-1) as conjectured by K1822.

Part 2 of the session (2100z, notes/cl-explicit.md): the constant-rho
lemma, the explicit m = h family (Theorem E), the explicit kernel and
coset structure of the evaluation matrix C, the reduction of CL to
two box-rigidity statements (P23) and (U'), (K)-counterexamples, and
-- the main result -- a polynomial/character PROOF of (P23) and (U')
for every odd prime q. Hence CL is proved and the line-side half of
K1822 is closed unconditionally: the line-side census is
{1, 1, 2(q-1), 1, 1} at m = 0, 1, h, q, q+1 for every odd prime q.

## Contents

- notes/line-collapse.md: Theorem A' (proof from D1/CC2), Corollary
  1.1 (census formula), section 2 (character-form reduction:
  (Sum) + (Eval_P), Prop 2.1 rank F = q-1 / kernel = constants,
  Prop 2.2 rank C = h, Prop 2.3 box cap ker C = constants), section 2
  convention note: the transform there is S(t) = sum y(t') chi(t-t');
  the closed forms of part 2 use S~(t) = sum y(t') chi(t'-t)
  (factor chi(-1); see notes/cl-explicit.md Sec. 0), Conjecture CL
  (CL1/CL2/CL3, verified q <= 23), Corollary 3.1 (CL implies the
  line-side closed form of K1822, with no sign conjecture needed),
  section 4 (verification), section 5 (status and next steps).
- notes/cl-explicit.md (part 2): convention fix (Sec. 0), the
  Jacobi-sum engine and universal proofs of the rank skeleton
  (Lemma J, Prop 1.1 F^2 = chi(-1)(qI-J), Prop 1.2 any proper row
  subset of F independent, Cor 1.3 rank C = h for all odd q)
  (Sec. 1), Lemma R (closed forms eps_i = chi(2)(-1)^(i+h), constant
  rho per spread) (Sec. 2), Theorem E (the explicit m = h family,
  unconditional census[h] >= 2(q-1)) (Sec. 3), the explicit kernel /
  coset structure of C (Sec. 4), the reduction theorem
  CL <=> (P23) + (U') (Sec. 5), the (K)-counterexamples (Sec. 6),
  verification (Sec. 7), status (Sec. 8).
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
- scripts/mh_structure.py (part 2): discovery script for the m = h
  solution structure: enumerates the m = h valid y per (twin, spread)
  combination and records the near-miss structure (residue-half
  best diffs 0) that led to the explicit family.
- scripts/cl_explicit.py (part 2): checks A (eps closed form),
  B (rho constant + closed form), C (the explicit family satisfies
  the class-level (Sy_i) for ALL q+1 classes directly against the
  geometry, no character reduction), D (enumerated m = h valid y ==
  explicit family), E (Jacobi identity for all a, b), K-info
  ({-2..2}^q cap ker C census; the naive conjecture (K) fails for
  q >= 5).
- scripts/cl_verify.py (part 2): exact verification of (P23) and
  (U') by an echelon meet-in-the-middle: exact RREF of C over Q,
  free-coordinate MITM in two halves with signatures matched modulo
  the RREF denominator D, pivot condition D z_pivot in {-D, 0, D},
  every solution re-verified exactly against C (an independent
  integer-level confirmation of the proved Theorem 8.1).
- scripts/cl_close.py (part 2): model-free validation of the proof
  engines: Lucas nonzero-ness of binom((q-1)/2, k) mod q, the
  character sums sum_{y in GF(q)*} y^m, the necessary direction, and
  the classification itself (complete box enumeration at
  q <= 13, GF(q)-signature MITM at q in {17,19,23}): the mod-q
  power-sum conditions alone force the box to be the constants resp.
  {+-u_tau}.
- outputs/line_collapse.json, outputs/line_collapse_run.log: the
  8-prime collapse run (ALL PASS; cross-check match at q <= 19, new
  cell at q = 23).
- outputs/char_rank.json, outputs/char_rank_run.log: the 10-prime
  rank/MITM run (ALL PASS; MITM at q <= 23).
- outputs/mh_structure.json (part 2): the m = h structure scan at
  q in {3,5,7}.
- outputs/cl_explicit.json, outputs/cl_explicit_run.log (part 2):
  the A/B/C/D/E/K-info run at q in {3,5,7,11,13,17,19} (ALL PASS).
- outputs/cl_verify.json, outputs/cl_verify_run.log (part 2): the
  (P23)+(U') run (ALL PASS at the listed primes).
- outputs/cl_close.json, outputs/cl_close_run.log (part 2): the
  proof-engine validation run (ALL PASS).
- outputs/MANIFEST-sha256.

## How to reproduce

    cd <kit> && python3 scripts/line_collapse.py 3 5 7 11 13 17 19 23
    python3 scripts/char_rank.py 3 5 7 11 13 17 19 23 29 31
    python3 scripts/cl_explicit.py 3 5 7 --qk=7
    python3 scripts/cl_explicit.py 11 13 17 19 --qk=13
    python3 scripts/cl_verify.py 23 29 31 37 41 43
    python3 scripts/cl_close.py 3 5 7 11 13 17 19 23

(All expect the working directory to be the kit root. The first two
runs take ~60 s and ~150 s respectively; char_rank.py skips the R3
MITM above q = 23. cl_verify.py costs ~3^((q-1)/4) per half with
small RREF denominators: q = 43 takes ~10 min.)

## Status

- Theorem A' + census formula: proved for all odd q (this kit).
- q = 23 line-side census: computed (new cell) = {1, 1, 44, 1, 1},
  matching K1822; collapse = direct census at q <= 19 (triple match
  with the K1822 prediction there).
- Part 2, proved for all odd q: the rank skeleton (rank F = q-1 with
  kernel the constants; rank C = h; any proper row subset of F
  independent), Lemma R (closed forms of eps and rho; rho constant
  per spread pattern), Theorem E (the explicit m = h family; hence
  census[h] >= 2(q-1) unconditionally, i.e. the existence half of
  CL1/CL2), the explicit kernel and coset structure of C, and the
  reduction CL <=> (P23) + (U').
- Part 2, PROVED for all odd q: (P23) and (U') by the
  polynomial/character method (notes/cl-explicit.md Sec. 7), hence
  CL (the valid y are exactly the four trivial constants plus the
  Theorem E family) and the line-side closed form of K1822 for every
  odd prime q. The naive stronger kernel conjecture (K) is FALSE
  (counterexamples at q in {5,7,11,13}; the proof explains the
  box-size criticality). Machine-confirmed: (P23)+(U') by exact
  integer echelon MITM at q in {23,29,31,37,41} (cl_verify.py), the
  proof engines model-free up to q = 29 (cl_close.py).
- The point-side half of K1822 still needs Conjecture C' (z-kill,
  K3071).
