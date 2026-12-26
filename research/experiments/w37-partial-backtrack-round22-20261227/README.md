# partial-backtrack-round22 (task-99)

Scratch-only bounded study for Round22. No tracked edits, no commits.
See `REPORT.md` for full evidence and honest status.

Main result: **all inconclusive**. Partial-spread a=20 n2=0 remains UNKNOWN;
signed integer kernel support<=40 feasibility remains UNKNOWN. No proof of
a>=21 was completed. The only positive "SAT" ever printed by an early CNF
prototype was an encoding bug (unsound totalizer output comparison) and its
artifacts were deleted; it is NOT a witness.

Files:

- `common.py` — read-only geometry wrapper copy (canonical W(3,7)).
- `ranks.py` — F2,F3,F5,F7,F11,F13 rank of incidence M =225, nullity175.
- `signed_kernel.py`, JSON — signed kernel CP-SAT v1, S<=40, 120 s UNKNOWN.
- `signed_kernel_v2.py`, JSON — with k_p and implied line bounds, 240 s UNKNOWN.
- `highs_signed.py`, JSON — SciPy/HiGHS MILP, 210 s time limit, no primal.
- `sat_signed_fixed.py` — fixed pure-CNF encoding with reverse threshold
  clauses (157,326 clauses); 150 s run did not finish in timebox, no output.
- `code_minweight.py`, JSON — CP-SAT binary parity code min weight, hint a24:
  FEASIBLE obj48, bound16 in60 s; known a24 support recovered, no new object.
- `code_weight_feas.py`, JSON — binary parity weight exactly40, 45 s UNKNOWN.
- `smallq.py` — q=2,3,5 rank calibration; CP-SAT min signed support q2=6,q3=10.
- `debug_tot*.py`, `test_tot*.py` — totalizer threshold/indexing debug only.
- `REPORT.md` — model statements, statuses, invalid-row quarantine and
  analytic reductions for future backtracking.
