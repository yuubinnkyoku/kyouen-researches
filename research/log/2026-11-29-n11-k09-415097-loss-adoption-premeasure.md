# k09 415097 LOSS-row canonical adoption premeasure (2026-11-29)

Standing on the completed 25th-selection k09 415097 15M
reescalation (declaration `ab038dd2`, kit `86d329b2`, completion
log `48407641`: k09 = s5 415097, key
`1152921504606864417:0`, legal 87, **LOSS(2) nodes 2,373,383**,
the FIRST worklist-head LOSS of the k01-k09 chain), this note
pre-measures the canonical adoption effects of the k09 LOSS row
at the current head of record `420644be...` (6,916 rows WIN 234
/ LOSS 6,682, k08 958143 15M adoption kit `33d7f16d`, reaudit
`5762112e`, completion `690d3a1f`).

## Environment reconstruction (all pins verified byte-exact)

Graph `54f9c364`, update8 `b658290a`, Board `954d3a10`, policy
`78655e94`, quarantine `81d23160`, head cache `420644be...` all
fetched from main and sha-verified.  Standing anchor: the
published k08 reaudit refresh script (kit `5762112e`) run
UNMODIFIED reproduces all four published SCEN outputs
byte-identically (refresh-summary `b74df42d`, closure
`4a345d68`, per-root `d9668bab`, worklist `0fdb7d03` 3,713,714 B
64,239 lines) - the reconstruction is exact.

## k09 owner structure (graph-level, from `54f9c364`)

s5 415097 is a cost child of exactly 4 classes:
[12264, 12271, 12272, 32179].  Of these, only the serving class
12264 is in the active 796-row closure ladder (rank 1,
unknown_now 33); 12271, 12272 and 32179 are already non-unknown
classes at the head, so the k09 LOSS row cannot flip them
(MEASURED below: it does not).

## SCEN scratch (unpublished, sha-disclosed)

SCEN cache = head `420644be` + the single k09 LOSS row
(`s5verdict,1152921504606864417,0,5,2,2373383`, inserted in
sorted row order): 6,916 rows WIN 234 / LOSS 6,683, sha256
`f532e6ed40b3983d1e0bed9942f975bdd05849c28a680b46696cd60204aaafcb`.
SCEN refresh = byte-clone of the published k08 reaudit refresh
differing in EXACTLY the three regions (docstring, CACHE path,
expected sha).  Outputs: refresh-summary `91883a6f`, closure
`ea99f7c7`, per-root `46f14f84`, worklist `bfaee1c7`
(3,713,661 B).  A full leaf-level JSON diff of the BASE vs SCEN
refresh summaries yields exactly 12 differing leaves, ALL
accounted for below; every other leaf is byte-identical.

## Measured deltas (BASE `420644be` -> SCEN scratch `f532e6ed`)

- **Class-status census: ZERO flips** (unknown 34,334 /
  excluded_now 186 / free_now 39 / excluded 390 unchanged).  The
  naive graph-derived prediction for a LOSS row holds: a LOSS
  child is not a win-hit and excludes no owner class, and no
  class's full canonical child boundary is completed by this
  single row (no new free_now).
- **Closure ladder: 796 -> 796, NO entry, NO exit, rank 1
  unchanged**; serving class 12264 stays rank 1, unknown_now
  33 -> 32 (exactly the k09 row itself), groups_served_count 6,
  first_group_third 5 unchanged.
- **Worklist 64,238 -> 64,237 (exactly -1 = the k09 row)**; new
  worklist head = s5 415098 (key `1152921504606880801:0`, legal
  85, serving class 12264, class_unknown_now 32, probe_order 1).
  The 33-probe block under 12264 simply shifts to 32 rows.
- **update8 resolved_count 302 -> 303**; k09 (s5 415097) enters
  `resolved_among_baseline_requirement` strictly inside the
  frozen baseline requirement (between 415096 and 423887) - no
  new baseline violation.  per_root_remaining unchanged on all
  roots; groups_free_now 131 unchanged.
- **Joint greedy 43,175 -> 43,174 (-1)**; per-root greedy:
  exactly ONE reroute (individual_greedy_union 2,865 -> 2,864 on
  the affected root); all other roots byte-identical.
- **Win-hit groups: unchanged** (a LOSS row cannot win-hit).
- inputs: cache_rows 6,916 -> 6,917, cache verdicts LOSS
  6,682 -> 6,683, known_universe_indices 1,095 -> 1,096.

## Adoption-Part expectations (SSOT = the fresh adoption runs)

If the head has not moved when the adoption Part runs, the
canonical k09 LOSS adoption is expected to produce: new head =
6,917 rows WIN 234 / LOSS 6,683; census zero flips; ladder 796
stay with 12264 rank 1 unknown_now 32; worklist 64,237 with head
s5 415098; update8 resolved 303.  Statuses MUST be re-measured
fresh at the then-current head before any adoption declaration
(single-owner publish-then-execute; the adoption maker/merger
machinery has only ever processed WIN rows, so the LOSS-row
increment path must be re-verified against the merger's
conflict rules before the adoption kit is built).

All quantities are scheduling/census bookkeeping derived from
pinned inputs; no verdict is consumed and no coverage claim is
made.  k09's LOSS(2) is a measured experiment fact about one s5
position.  Class 12264, classes 12271/12272/32179, and every
other class stay UNKNOWN; the standard 11x11 empty board and all
19 central-reply roots remain UNKNOWN; 11x11 is unsolved.
