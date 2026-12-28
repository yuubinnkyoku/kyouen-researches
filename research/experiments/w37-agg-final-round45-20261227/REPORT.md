# Round45 aggregate cuts / structural analysis for final idx3 and idx15 (task-218)

Status: **INCOMPLETE — honest partial negative.** No UNSAT/closure and no model
was obtained for idx3 or idx15 in this lane. One new sound global cut (`E0=12`)
was derived from the twelve degree-6 off-pair D2 points, verified on all 37,296
known census masks, added to the round44 cut model, and tested with CP-SAT
4 workers total (2 per target) for 420 s each; both runs returned UNKNOWN.

Files are all NEW under gitignored `scratch/agg-final-round45/`. No commits or
tracked edits. Inputs read-only: round40 `cnf_meta.json`, round41
`generated_raw_masks.tsv`, round42 `structure.json`.

## 1. New structural facts (computed from tracked incidence)

The 300 D2 points not lying on any of the 12 pair-lines split by residual
candidate degree into exactly three classes:

| class | count | residual candidates at each point |
|---|---:|---|
| degree 6 | 12 | six E-neutrals, one for each of the six `O6` pairs |
| degree 7 | 144 | 2 E-neutrals (both `E\\O6` pairs), 1 MM-neutral, 2 zero-meet neutrals, 2 singletons |
| degree 8 | 144 | 1 E-neutral of an `O6` pair + 1 E-neutral of an `E\\O6` pair, 2 zero-meet neutrals, 4 singletons |

Weight patterns of each residual candidate over the off-pair classes
`(n6,n7,n8)` (all computed, no exceptions):

| candidate type | weight (n6,n7,n8) | count |
|---|---|---:|
| E-neutral, `O6` pair | (2,0,4) | 36 |
| E-neutral, `E\\O6` pair | (0,4,2) | 72 |
| MM-neutral | (0,4,0) | 36 |
| singleton | (0,2,4) | 144 |
| zero-meet neutral | (0,4,4) | 72 |

Every one of the 12 degree-6 points lies on exactly one E-neutral from each of
the six O6 pairs `(0,1),(2,5),(3,4),(6,9),(7,8),(10,11)` and on no other
candidate; demand 2 at each point means exactly two of those six E-neutrals are
selected at each such point. Each O6 E-neutral line passes through exactly two
of the 12 points. Summing the 12 point equations gives the sound identity:

    E0 := sum_{pr in O6} E_{pr} = 12.

Equivalently, for every completion the six O6-pair E-neutral matchings on the
12 degree-6 points select a spanning 2-regular (degree exactly 2 at each vertex)
edge subset. E0=12 was not present in round44's aggregate identities/cuts.

From E0=12 together with the round44 global identities one also gets the
equivalent explicit forms `Z-MM = 12+3k` and `Eo+2Z = 72+4k`, where
`Eo = sum_{E\\O6} E_{pr}`. Summing over the degree-7 or degree-8 classes gives
only combinations already implied by round44's identities once E0=12 is used.

## 2. Validation of the new cuts (soundness checks)

- `validate_identities.py/.out`: over all **37,296** tracked census masks,
  each with 96 residual selections, E0=12 holds for every mask (all k=0..4;
  distribution `{(0,12):15552,(1,12):16128,(2,12):4536,(3,12):1008,(4,12):72}`),
  and Z-MM=12+3k and Eo+2Z=72+4k also hold with **zero failures** (12.77 s).
- `cuts2_cpsat.py`: builds the full 372-variable exact-cover model + all
  round44 cuts plus `E0=12`, `Z-MM=12+3k`, and explicit `Eo+2Z=72+4k`.
  With all 372 booleans fixed to one actual known census mask for each of
  P=(0,1),(1,2),(0,6),(1,2,6),(0,1,7,8), CP-SAT returns OPTIMAL for all five.
  Known infeasible control P=(0,1,2,3,4) returns INFEASIBLE in 0.89 s.
- Short unhinted controls P=(0,1) and P=(1,2,6) at 4 s, 4 workers, return
  UNKNOWN as expected (known feasible but not found without hints).

## 3. Cut-enhanced CP-SAT runs on the two remaining targets

`python scratch/agg-final-round45/cuts2_cpsat.py target <idx> 420 2 <seed>`
OR-Tools CP-SAT 9.15, linearization_level=1, presolve on; two jobs in parallel
= 4 search workers total, alongside the other Round45 lanes.

| target | P | workers | seed | limit | status | time | branches | conflicts |
|---|---|---:|---:|---:|---|---:|---:|---:|
| idx3 (k2) | [0,2] | 2 | 1 | 420 s | **UNKNOWN** | 420.20 s | 181,989 | 19,587 |
| idx15 (k3) | [0,2,6] | 2 | 2 | 420 s | **UNKNOWN** | 420.24 s | 206,772 | 20,678 |

Logs: `cuts2_idx3.log`, `cuts2_idx15.log`. No SAT model, no INFEASIBLE, no
proof certificate. UNKNOWN is a bounded negative and is not evidence about
truth. Compared with round44's single-worker 140 s UNKNOWN runs, these are
longer multi-worker cut-enhanced runs, but they do not isolate any speed-up
from `E0=12`; no claim of quantitative improvement is made. The new identity
does cut off aggregate states with E0!=12 that round44's aggregate-only model
allowed, so it is a genuine strengthening of that aggregate relaxation, while
remaining a redundant consequence of the full point-equation model.

## 4. What is established / not

Established soundly:
- Off-pair D2 degree/type classification and candidate weight table (§1).
- The identity E0=12 and derived explicit balances, checked exhaustively on the
  known census and accepted by the full cut model on fixed known models.
Not established:
- Any UNSAT proof, closure, or model for idx3 or idx15.
- That idx3/idx15 are infeasible (inherited expectations only); no outside
  witness was searched for or found here.
- Any quantitative speed-up attributable to the new cuts.

## 5. Reproduction files

- `explore_local.py`: loads tracked incidence/pair decomposition; builds
  D1 + pair-D2 subsystem relaxations (both idx3/idx15 feasible in <0.1 s,
  expected: it is a relaxation) and metadata.
- `inspect_struct.py/.out`: pair-D2 point candidate lists, singleton
  owner/endpoint/target maps.
- `offpair.py/.out`: off-pair degree/type/weight/signature enumeration.
- `cuts_cpsat_base.py`: read-only working copy of round44 cut model.
- `cuts2_cpsat.py`: enhanced cut model used for the reported runs.
- `validate_identities.py/.out`: census and fixed-model acceptance checks.
- `cuts2_idx3.log`, `cuts2_idx15.log`: CP-SAT result lines.
