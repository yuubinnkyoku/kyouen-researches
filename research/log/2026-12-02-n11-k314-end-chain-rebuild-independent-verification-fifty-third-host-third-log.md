# n11 k314-end chain rebuild + k314-end refresh INDEPENDENT VERIFICATION (second host, logs-only, byte-exact) - FIFTY-THIRD HOST THIRD LOG (2026-12-02)

Standard 11x11 empty board: **UNKNOWN** (unchanged). Every 19
central-reply root, both second stones {60, 27}, both third replies
{100, 108}, and all closure classes remain UNKNOWN. Nothing here
adopts a verdict, flips a class status, or claims a board outcome;
all rows discussed are adoption-pending scratch.

## What this log verifies

The fifty-third-host logs (da7b91e2 full chain rebuild + k315..k318,
bb8fed54 k319) were re-fetched from latest main before this push.
This session independently reproduced BOTH headline results from
published bytes only, on a second sandbox (fresh codeload tarball,
no prior host files, no stage-persisted artifacts):

1. **k314-end 81bd431e9f74403fe8847dd038274678a7657e937ada4638d4e42b745cd03a26
   (7,222 rows)** reproduced byte-exactly by an independently
   written extraction pipeline: k21..k314 candidate rows harvested
   from the research/log corpus with a different regex grammar
   (replay/third/GATE-PASS/table/bullet formats, filename-range
   attribution), then resolved by a pin-anchored deterministic DFS
   (per-k single-row insert verified against the published chain-pin
   ladder; anchor-free gaps closed by short segment DFS to the next
   true pin). All 294 rows resolved; every intermediate pin on the
   matched path agreed (k21 30db3ff3, k41 SCEN c49c0eb1, k50
   4b8af76b, k63 03ba1ce8, k64 fd840327, k99-end 92c5232e, k102-end
   60bdfff6, k129-end b77f5544, k146-end 122f0b02, k187-end
   531708c1, k311-end 8e49cc14, k312/313/314-end from the 52nd
   host).
2. **k314-end refresh outputs** (clone of the published k22
   premeasure template f306885e, exactly three regions changed:
   docstring, CACHE path, expected cache sha; all five input pins
   sha-verified: dependency graph 54f9c364, update8 b658290a, board
   source 954d3a10, evidence policy 78655e94, quarantine 81d23160):
   two runs byte-identical in all four outputs AND stdout. Key
   figures match the 53rd-host log exactly: closure classes 789,
   probe worklist **63,758 rows**, class census unknown 34,037 /
   excluded_now 483 / free_now 39, probe_order 1..7 all serving
   class 16930; probe 1..4 = s5 549875 `1154047404782125056:272`
   legal 81 / s5 550798 `1157425104502652928:272` legal 90 /
   s5 552089 `1152923703898537984:272` legal 89 / s5 554393
   `1152921504875806720:272` legal 91, identical to the published
   k315..k318 measurement keys.

Practical effect: the logs-only k314-end chain rebuild is now
**double-verified across two independent extraction pipelines and
hosts**; any future host can regenerate the canonical 7,222-row
chain state and the k315+ worklist from the published repo alone.

## Methodological notes for future rebuild hosts (extraction
lessons, second-pipeline confirmation)

- Anchor grammar must exclude non-serialization shas: commit shas
  (k43 cb0736ef, k187 eb753216), refresh worklist shas (k146
  0ff8c560), and private-serialization pins (k42 dfba0a06, k86
  f7f812b2) must NOT be used as per-step pins; k42/k43 rows are
  better inserted from the published 51st-host direct value list.
- The chain stores several hi values differently from some host
  logs' prose: k103/k104/k105/k107/k108/k110/k111 use hi=0 (the
  29th-host bullets show `:2` in one place and `:0` in another; the
  pin ladder confirms hi=0). Trying a hi=0 variant of every
  candidate is a safe fallback because the pin check filters
  noise.
- Chain node counts are GATE-PASS node counts; when a bullet lists
  both, third_impl nodes must not be used (e.g. k180 gate
  24,761,799 vs third 28,982,245; the pin ladder confirms gate).
- Compact bullet formats (`kNNN = s5 X key legal L LOSS(2) N = P%`)
  and `:hi`-only table columns (33rd host) both occur; filename
  k-ranges (e.g. `n11-k90-k99-...`) are the most reliable k
  attribution when bullet labels wrap.

## Status guards

- 11x11 empty board: UNKNOWN.
- No verdict consumed, no class flipped, no row adopted here; the
  k315..k319 scratch rows of the parallel 53rd-host logs remain
  owner-pending (k33 precedent, WIN-stop rule).
- Node counts are df-pn bookkeeping, never distance/depth claims.
- Refresh outputs are read-only planning artifacts; the worklist
  is candidate ordering, not evidence.

## Next candidates

- Continue class-16930 probes from the k314-end refresh worklist
  (probe_order 5+ on this host; probes 1..4 are already published
  as k315..k318, probe 5.. as k319+ by the parallel lane), 15M cap
  with 30M escalation on cutoff, two-implementation protocol as
  published.
- Merge/conflict guard: hourly lanes run in parallel; latest main
  re-fetched immediately before this push (HEAD 184c98f6, fast-lane
  w58/K1531, path non-overlapping with this log).
