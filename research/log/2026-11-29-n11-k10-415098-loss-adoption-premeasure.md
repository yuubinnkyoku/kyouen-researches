# k10 415098 LOSS-row canonical adoption premeasure (2026-11-29)

Standing on the completed 25th-selection second-probe k10 415098
15M reescalation (declaration `d2dabdeb`, kit `759a839e`, completion
log `680f59db`: k10 = s5 415098, key
`1152921504606880801:0`, legal 85, **LOSS(2) nodes 3,787,250**,
the SECOND consecutive worklist-head LOSS of the k01-k10 chain),
this note pre-measures the canonical adoption effects of the k10
LOSS row at the current head of record `f532e6ed...` (6,917 rows
WIN 234 / LOSS 6,683, k09 415097 15M adoption kit `97390d06`,
reaudit `2fb0350c`, completion `9e49f34a`).

## Environment reconstruction (all pins verified byte-exact)

Graph `54f9c364`, update8 `b658290a`, Board `954d3a10`, policy
`78655e94`, quarantine `81d23160`, merger `90711961`, head cache
`f532e6ed...` all fetched from main and sha-verified.  Standing
anchor: the published k09 reaudit refresh script (kit `2fb0350c`)
run UNMODIFIED reproduces all four published SCEN outputs
byte-identically (refresh-summary `6af24350`, closure
`ea99f7c7`, per-root `46f14f84`, worklist `bfaee1c7` 3,713,661 B
(64,238 lines)) - the reconstruction is exact.

## k10 owner structure (graph-level, from `54f9c364`)

s5 415098 is a cost child of exactly 4 classes:
[12264, 12273, 12274, 24674].  Of these, only the serving class
12264 is in the active 796-row closure ladder (rank 1,
unknown_now 32); 12273, 12274 and 24674 are already non-unknown
classes at the head, so the k10 LOSS row cannot flip them
(MEASURED below: it does not).

## SCEN scratch (unpublished, sha-disclosed)

SCEN cache = head `f532e6ed` + the single k10 LOSS row
(`s5verdict,1152921504606880801,0,5,2,3787250`, inserted in
sorted row order by the pinned fail-closed merger `90711961`):
6,918 rows WIN 234 / LOSS 6,684, sha256
`4dced10906a0600546cc83d351d87718f9237cd62efb4b08100378cf02afa37f`.
SCEN refresh = byte-clone of the published k09 reaudit refresh
differing in EXACTLY the three regions (docstring, CACHE path,
expected sha); run fresh twice, outputs byte-identical both runs.
Outputs: refresh-summary `d8b4c688`, closure `09ded2c5`,
per-root `a8f0397e`, worklist `bb8d274c`.  A full leaf-level
JSON diff of the BASE vs SCEN refresh summaries yields exactly
364 differing leaves; the bulk is the one-position insertions
below, and every other leaf is byte-identical.

## Measured deltas (BASE `f532e6ed` -> SCEN scratch `4dced109`)

- **Class-status census: ZERO flips** (unknown 34,334 /
  excluded_now 186 / free_now 39 / excluded 390 unchanged).  The
  naive graph-derived prediction for a LOSS row holds: a LOSS
  child is not a win-hit and excludes no owner class, and no
  class's full canonical child boundary is completed by this
  single row (no new free_now).
- **Closure ladder: 796 -> 796 (797 CSV rows), NO entry, NO
  exit, rank churn exactly 0**; the ONLY changed ladder cell is
  rank 1 / class 12264 unknown_now 32 -> 31 (exactly the k10 row
  itself); groups_served_count 6, first_group_third 5 unchanged.
- **Worklist 64,237 -> 64,236 (exactly -1 = the k10 row,
  key-verified: SCEN keys == BASE keys minus
  `1152921504606880801:0`)**; the 12264 block shifts from 32 to
  31 rows; new worklist head = s5 415099 (key
  `1152921504606856225:0`, legal 91, serving class 12264,
  class_unknown_now 31, probe_order 1; second 415100 legal 78).
- **update8 resolved_count 303 -> 304**; k10 (s5 415098) enters
  `resolved_among_baseline_requirement` at index 119, strictly
  inside the frozen baseline requirement (between 415097 and
  423887), prefix and suffix lists byte-identical - no new
  baseline violation.  per_root_remaining unchanged on all
  roots; groups_free_now 131 unchanged.
- **Joint greedy 43,174 -> 43,173 (-1)**; per-root greedy:
  exactly ONE reroute (root 5: individual_greedy_union
  2,864 -> 2,863); all other roots byte-identical.
- **Win-hit groups: unchanged** (40 groups, list identical;
  a LOSS row cannot win-hit).
- inputs: cache_rows 6,917 -> 6,918, cache verdicts LOSS
  6,683 -> 6,684, known_universe_indices 1,096 -> 1,097.

## Adoption-Part expectations (SSOT = the fresh adoption runs)

If the head has not moved when the adoption Part runs, the
canonical k10 LOSS adoption is expected to produce: new head =
6,918 rows WIN 234 / LOSS 6,684, sha256
`4dced10906a0600546cc83d351d87718f9237cd62efb4b08100378cf02afa37f`;
census zero flips; ladder 796 stay with 12264 rank 1
unknown_now 31; worklist 64,236 with head s5 415099 legal 91;
update8 resolved 304.  Statuses MUST be re-measured fresh at the
then-current head before any adoption declaration (single-owner
publish-then-execute; the k09 adoption already exercised the
LOSS-row increment path through the merger's conflict rules, so
the k10 increment path is the second instance of that verified
mechanism).

All quantities are scheduling/census bookkeeping derived from
pinned inputs; no verdict is consumed and no coverage claim is
made.  k10's LOSS(2) is a measured experiment fact about one s5
position.  Class 12264, classes 12273/12274/24674, and every
other class stay UNKNOWN; the standard 11x11 empty board and all
19 central-reply roots remain UNKNOWN; 11x11 is unsolved.
