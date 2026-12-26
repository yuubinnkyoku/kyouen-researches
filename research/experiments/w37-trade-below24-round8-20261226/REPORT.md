# trade-below24-round8 — CP-SAT status for trades below a=24 (task-29)

Scratch-only, no commits and no tracked edits. All line indices use the
canonical `wplane.build(7)` ordering, and the a24 hint is the read-only
normalized trade from `research/experiments/w37-trades25-20261226/output/a24_normalized_hint.json`.

## Bottom line

**No trade with a<24 was found by this teammate.** The two planned long
CP-SAT runs at fixed `a=23` both ended **UNKNOWN** (not UNSAT, no witness):

| run | model | a | workers | limit | status | wall_s | solve_s | conflicts | branches | witness |
|---|---|---:|---:|---:|---|---:|---:|---:|---:|---|
| `partial_a23_asis` | partial-spread, fixed a, a24 hint | 23 | 8 | 600 s | UNKNOWN | not captured (~601.5 inferred) | 600.316 (logged walltime) | 967,755 | 2,180,215 | none |
| `general_a23_asis` | general (`k_p` unrestricted), fixed a, a24 hint | 23 | 8 | 600 s | UNKNOWN | 601.616 | 600.281 | 11,222 | 2,827,889 | none |

The partial run covered 173,021,205 propagations and 1,496 restarts. Neither
log contains a `Solution found` line or any feasible solution. The solver
logs are `runs/partial_a23_asis.json.log` and `runs/general_a23_asis.json.log`.
No a=15..22 run was launched; no general a=14..23 trade was found here.

## Models actually run (`trade_search.py`)

800 Boolean variables `P_l,N_l` (l=0..399):

- disjointness `P_l+N_l<=1` for every line;
- normalization `P_0=1, N_0=0` (any nonzero trade has a positive line moved
  to line 0 by line-transitivity of Aut(W(3,7)));
- incidence equality `sum_{l through p}(P_l-N_l)=0` for all 400 points;
- fixed size `sum P = sum N = a`;
- partial-spread mode additionally imposes `sum_{l through p} P_l<=1` and
  (redundantly) `sum N_l<=1` at every point, excluding all `k_p>=2`;
- general mode omits those two inequalities.

The complete a24 hint was supplied in both runs. OR-Tools reported that the
complete hint is infeasible for `a=23` and attempted repair; no repaired
feasible solution was found. CP-SAT automatic symmetry detection was enabled
by default (the partial log reports 4 generators on the symmetry graph).
OR-Tools 9.15.6755, 16 logical cores, two concurrent processes with 8 workers
each. Seeds 1 (partial) and 2 (general).

## Honest status of the wrapper artifact

The partial process finished its 600 s solve normally (log ends with
`status: UNKNOWN`, walltime 600.316 s), but the wrapper then called
`solver.Value` on a model without an incumbent, raised, and exited before
writing its JSON. The table entry for `partial_a23_asis` is therefore
reconstructed exactly from the solver log into
`runs/partial_a23_asis.reconstructed.json`; the script was fixed to extract
values only for FEASIBLE/OPTIMAL. This is a reporting-bug artifact, not a
solver failure or evidence of any witness.

## Other bounded checks performed

- Read the round7 small-trades report and round6 spread-pack report. The
  tracked round6 full enumeration (1,176 spreads) reports pairwise spread
  intersections only 1 or 8, so differences of two spreads give only
  partial-spread trades of sizes a=49 or a=42, not below24. This is a
  derived observation from tracked data, not an independently rerun search.
- Scanned the 65 distinct 100-line 2-cover records in tracked
  `w37-new2covers-round6-20261226/summary.json`. Pairwise intersections have
  maximum 56 (one pair), next 50/49; hence differences of two of these
  2-covers give trades of size a=100-c >= 44, never below24. This scan does
  not cover uninspected or future 2-covers.
- No anchored or symmetry-invariant CP-SAT run, no SAT run, and no
  multiplicity-pattern enumeration completed; these remain unimplemented
  ideas, not negative results. The root's a24 (first and second) and the
  a28 non-partial example remain the only explicit trades considered here.

## Limits

UNKNOWN is a time-limited solver status only. These runs do not prove that
a=23 (partial-spread or general) is impossible, and say nothing about
a=15..22 or a=14. No positive smaller trade, no new cover and no bound
improvement is claimed.
