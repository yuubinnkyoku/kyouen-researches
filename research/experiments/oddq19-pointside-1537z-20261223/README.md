# oddq19-pointside-1537z-20261223

Fast-lane session 1537z (2026-12-23), continuing the odd-q norm-model
line (K3051/K3052/K3053, kit research/experiments/
oddq-norm-model-1400z-20261223/). Two independent results:

## 1. The complete sigma-invariant census at q = 19 (both sides, all m)

The int-packed MITM census of the 1400z kit, extended by one prime.
Point side: C(10, m/2) for even m, 0 otherwise (K1822 closed form,
MATCH). Line side: m in {0,1,10,19,20} with counts 1,1,36,1,1 (MATCH).
Structure re-verified at q = 19: d = 17, 9 twin + 10 asymmetric
M-pairs, B1-B5 PASS; line-side Conjecture C PASS (36 solutions,
18 signatures, forced rest unique); CC0-CC3 PASS. This extends the
K3051/K3052/K3053 finite verification range (q <= 17) to q = 19.
Status: computed (finite enumeration), NOT a universal claim.

## 2. Point-side class collapse (new theorem, proved for all odd q)

notes/pointside-collapse.md (addendum 3): substituting
x = ((y+z)/2, (y-z)/2) per quadric class, the point-side census system
factors into

  (a) a {0,1,2}-valued y-system on the q+1 classes (2 spread rows +
      q profile rows, one per non-spread M-pair),
  (b) a sign system z (one row per asymmetric M-pair; twins give
      Delta = 0 identically),
  (c) a per-class coupling (y,z) in {(0,0),(1,1),(1,-1),(2,0)}.

Proved for every odd prime q: Theorem A (the collapse itself, from
CC1 + Cor 6.5 + CC2), Lemma 15.1 (1·y = 2m by double counting),
Theorem B(i) (the t-family y_i = y_{d-i} solves (a), from the
2-ovoid theorem in profile form), Lemma 16.1 (r-_j = r_j - 1),
Theorem B(iii) diag (Gram diagonal 4(q-1) via the 2-ovoid case
analysis + tangent bijection) and the offdiag parity.

Open (stated as conjectures, verified q <= 19):
  - (Span): the antisymmetric profile parts r-_j span the
    antisymmetric class space A; equivalent to kernel(H~) = t-subspace
    and to rank(G) = (q+1)/2. Verified T4/T5 at q = 3,5,7,11,13,17,19.
  - Conjecture C' (z-kill): every mixed t (some t_P = 1) is killed by
    the z-system; equivalent to point-side census completeness
    C((q+1)/2, m/2) for all odd q (under (Span)). Verified C1-C3.

The collapsed census (class-level {0,1,2} MITM + sign counting)
re-derives the point-side census by a completely different algorithm
and matches the direct orbit-level MITM at every q tested
(q = 3..19, per m), a two-way cross-validation.

## Contents

    notes/pointside-collapse.md     proofs + conjectures + status table
    scripts/oddq_norm_model.py       model code (verbatim from the 1400z kit)
    scripts/oddq_census_q19.py       q=19 census + structure + Conjecture C
    scripts/pointside_collapse.py    collapse census vs direct MITM
    scripts/y_structure_analysis.py  t-family / kernel / Gram / z-rank (T1-T6)
    outputs/census_q19.json          q=19 census + structure + C tables
    outputs/run_q19.log              q=19 run log (ALL PASS)
    outputs/pointside_collapse.json  collapse vs direct census, q = 17, 19
    outputs/collapse_1719.log        collapse run log (ALL MATCH)
    outputs/y_structure.json        T1-T6 results, q = 11, 13, 17, 19
    outputs/ystruct_run.log          y-structure run log
    outputs/MANIFEST-sha256          SHA-256 of all files above

## Reproduce

From the kit root (scripts import via ./scripts, outputs land in
./outputs):

    python3 scripts/oddq_census_q19.py 19            # ~110 s
    python3 scripts/pointside_collapse.py 17 19      # ~40 s
    python3 scripts/y_structure_analysis.py 11 13 17 19   # ~15 min

Pure Python 3, no third-party packages. q = 3,5,7 (and 11) runs of the
same scripts reproduce the remaining rows of the verification tables;
the q <= 17 direct census baselines are in the 1400z kit
(outputs/census_pairing.json).

## Scope and limits

- Everything at q = 19 is finite computation (computed/verified); the
  universal statements are exactly those marked proved in
  notes/pointside-collapse.md §Status summary.
- The universal census claims remain conditional on (Span) + C'.
- The line-side m = (q+1)/2 closed form for (par(s), t) -> (F, FA)
  (K3053 open problem) is extended with the q = 19 table
  (outputs/census_q19.json: forced_rest_table, twin_supports,
  asym_profiles) but no closed form is proposed.
