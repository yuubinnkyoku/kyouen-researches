# audit-exchange-round33 — adversarial audit of K3553 (task-157)

**Verdict: VALID.** K3553's theorem "restricted nonempty `S0`-contained partial-spread
trades have volume exactly `a∈{42,49}`" passed line-by-line proof review, exhaustive
independent geometry/census recomputation, tracked `common.verify` rerun of the explicit
`a=49` witness, and audit of the fixed-`R` all-solutions evidence. No mathematical gap or
counterexample was found. The theorem is conditional on K3536's global 1176-spread census,
as K3553 itself states.

## Key independent results

| check | result |
|---|---|
| pack / geometry | 1176 packed spreads all valid in clean-room `wplane`; `wplane` and verifier `quotient` line lists identical; pack SHA-256 `1a9720d0…f11d9` |
| all spread pairs | 690,900 unordered pairs, intersection histogram `{1:176400, 8:514500}`, no other sizes |
| a=42 exchanges | 1,029,000 ordered = distinct oriented trades; 514,500 unordered; 411,600 distinct 42-line sides; fixed-S0 D classes 350 with partner multiplicities `{2:175, 3:175}` |
| a=49 exchanges | 352,800 ordered = distinct oriented trades; 176,400 unordered; 58,800 distinct 49-line sides; fixed-S0 D classes 50 each with 6 partners |
| every exchange validated | all 1,029,000 + 352,800 constructed `(R,A)` checked directly: disjoint, partial spread on both sides, equal point support of size `8a`, support = complement of `D`-points |
| explicit a=49 | `U=spread[0]`, `V=spread[25]`, shared line0; tracked `common.verify` rerun: `ok=true`, `partial_spread=true`, `equal_incidence=true`, hist `{0:8,1:392}`, edges392, component `[49,49]`, indecomposable |
| tracked fixed-`y=T` CP-SAT | artifact `OPTIMAL`, complete, exactly3, 0 extras; seeds1..8 same; fresh seed-37 rerun of verbatim tracked script (staged at scratch depth) same3; own F49 revalidation of all 384 equations/direction passes |
| canonical fixed `R=T42`, model-free | direct geometry exact cover over all 126 candidate isotropic lines wholly inside the 336-point support: exactly **3** solutions in 150 DFS nodes, equal to tracked `V\S0` for `V=2,4,13`; common.verify valid; no histogram assumptions |
| canonical fixed `R=T42`, second engine | direct point-line-incidence CP-SAT: `OPTIMAL`, exactly same **3** line sets |
| extra multiplicity classes | direct-geometry CP-SAT: a42 class m=2 → exactly2 predicted tracked sides; a49 explicit R → exactly6 predicted tracked sides; extras0 |

See [REPORT.md](REPORT.md) for the line-by-line proof audit, full tables, attempted
counterexamples, and two non-mathematical caveats:

1. The tracked round32 CP-SAT artifact enumerates only the `k6 all-one` direct
   model histogram at fixed `y=T`; it should not be read alone as an all-histogram or
   partial-spread-constrained enumeration. The structural proof is independent of it,
   and the direct geometry enumeration here confirms the canonical fixed-R all-solution
   claim without that restriction.
2. Tracked `scripts/cpsat_enum.py` (and similarly `independent_enum.py` and the copied
   worker `common.py`) fail when invoked directly from tracked depth because
   `ROOT=SCRATCH.parents[1]` assumes original scratch depth. A verbatim copy staged at
   `scripts/cpsat_enum.py` in this scratch dir reran successfully and reproduced the
   result. Root's census script path is correct. This is packaging only.

## Files

- `REPORT.md` — full audit report.
- `audit_census.py` → `census_results.json`, `census_run.log` (~106 s).
- `audit_direct_fixedR.py` → `direct_fixedR_results.json`, `direct_fixedR_run.log`.
- `audit_cpsat_evidence.py` → `cpsat_evidence_results.json`, `cpsat_evidence_run.log`.
- `scripts/cpsat_enum.py` — verbatim SHA-256-identical copy of tracked round32 script
  (staged only to correct its relative root); `cpsat_rerun_seed37.json`, `.log`.
- `audit_boundary_a42_m2.py` → `boundary_a42_m2_results.json`, run log.
- `audit_boundary_a49.py` → `boundary_a49_results.json`, run log.

No tracked edits, no commits, no pre-existing scratch touched. All inputs read-only.
