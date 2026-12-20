# n11 class-22886 battery (0300z, 2026-12-20): direct df-pn
measurement of the 57 unknown cost children of class 22886 -
viable_rank 44 under ifadopted_r6/r6w, the next claim-only-stalled
class of the r6 fail-closed queue after 13397 (0150z+0230z, in
flight) - long-lane restart from scratch

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** Every row here is adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's only.
- "22886 excluded_now" would be a PROJECTION conditional on
  measurement adoption, not a class-level closure.
- check.py / build.py not run (no repo checkout; n11-lane
  convention). PC unreachable (scheduled task).

## Target and keys

Class 22886: viable_rank 44, unknown_now 57, u57 band. The 1255z
session (2026-12-19) claimed this battery
(`research/claims/2026-12-19-1255z-22886-battery-claim.md`)
but stalled with no published raw (claim-only; verified at this
session's start: no n11-22886 experiment dir, no 22886 raw on
main, no newer 22886 claim). This session (0300z long-lane)
restarts it from scratch under
`research/claims/2026-12-20-0300z-22886-battery-claim.md`.

Keys: the 57 class-22886 rows of the published u57 worklist
(`n11-next-bracket-r6-u57-worklist-0530z-20261219`,
`output/next-bracket-children-r6-u57.csv`; worklist priorities
6..2617). **56 rows are serves_count 1** (class-exclusive); **1
dual-service key disclosed: priority 6, s5_index 739093, key
`1152991942154387456:0`, serving 22886 (57) + 23426 (56)** -
23426 is already WIN-excluded (0115z, WIN child 753379), so
measuring this key cannot disturb any in-flight battery. No
1500z winchild key; 0 duplicate keys within the class
(machine-checked at staging). Mean legal 95.3 (min 83, max 104).

## Protocol (n11 lane convention, unchanged)

- k18cal bracket before and after; pins: gate
  `88,0,15000000,2,2794769` (2 passes node-exact), third
  `third,k18cal,5,88,88,2,3206199,1825665` (ttOverwrites=66792).
  END bracket run manually at a stop-at-first-WIN halt (known
  2315z/2330z stop-exit gap).
- gate: 4 fresh-cold passes @15M node budget, node-exact on
  replay fields; 4/4 INDET -> 30M battery (4 passes).
- third: pinned third_impl.js A/B pair at the resolving cap,
  node-identical on fields 1-8,10- (wallS excluded); third INDET
  at the gate's resolving cap -> A30/B30 escalation @30M
  (mechanized in-driver).
- STOP_AT_WIN=1 only. Engines: same pins as all prior batteries
  (jsreplay.js 845856175d3c793a..., third_impl.js
  08ea958ff59c3234...), staged from the published 13397 kit
  (0150z, 2026-12-20) and sha-verified in this session before any
  measurement.
- Resume-safe: per-key done markers, append-only raw transcripts,
  foreground slices with a wall budget; checkpoint commits pushed
  every few keys. Partial completion is publishable as-is.

## Status (COMPLETE - all 57 keys measured, ALL LOSS(2) two-impl, 0 WIN)

- k18cal START bracket: PASS (both pins node-exact: gate 2
  passes `88,0,15000000,2,2794769`, third
  `third,k18cal,5,88,88,2,3206199,1825665` ttOverwrites=66792).
- k18cal END bracket (after the last key): PASS (gate pp1/pp2
  node-exact `88,0,15000000,2,2794769`, third node-exact
  `third,k18cal,5,88,88,2,3206199,1825665` ttOverwrites=66792;
  k18cal-end.done written; no stop-first-win halt).
- **Post-env-reset re-calibration (04:06Z)**: sandbox reset lost the
  unpublished slice state (6 keys re-measured deterministically,
  identical verdicts); k18cal re-run PASS in the fresh environment
  (gate pp3/pp4 `88,0,15000000,2,2794769` node-exact, third
  `third,k18cal,5,88,88,2,3206199,1825665` ttOverwrites=66792;
  rows tagged pp3/pp4/third2 in the k18cal raws).
- **All 57 keys LOSS(2) two-impl @15M cap** (verdict CSV 57 rows,
  0 gate==third verdict mismatches, 0 third pair mismatches,
  0 legal mismatches, 0 INDET escalations to 30M - every key
  resolved LOSS at the 15M gate cap; builder deterministic,
  md5 039e1a568cf0598bc200d82ee5fd15e9 twice):
  63434 gate 4/4 @1252122 / third pair-identical @1403601;
  106706 gate 4/4 @2838514 / third pair-identical @3233845;
  176021 gate 4/4 @2621984 / third pair-identical @2944936;
  215764 gate 4/4 @2095382 / third pair-identical @2379262;
  316125 gate 4/4 @2079982 / third pair-identical @2361048;
  406878 gate 4/4 @4422253 / third pair-identical @5078771;
  458995 gate 4/4 @2079982 / third pair-identical @2361048;
  486486 gate 4/4 @2078227 / third pair-identical @2356450;
  562139 gate 4/4 @4046405 / third pair-identical @4613379;
  633332 gate 4/4 @2290443 / third pair-identical @2579670;
  639853 gate 4/4 @2599407 / third pair-identical @2939708;
  670619 gate 4/4 @2537139 / third pair-identical @2863149;
  671529 gate 4/4 @3554310 / third pair-identical @4064721;
  682776 gate 4/4 @2268221 / third pair-identical @2611802;
  686013 gate 4/4 @3221681 / third pair-identical @3691162;
  689398 gate 4/4 @4626581 / third pair-identical @5362571;
  692710 gate 4/4 @3728505 / third pair-identical @4312897;
  695948 gate 4/4 @2643258 / third pair-identical @3003770;
  698918 gate 4/4 @2582907 / third pair-identical @2926720;
  701947 gate 4/4 @5985728 / third pair-identical @6981415;
  704873 gate 4/4 @4519715 / third pair-identical @5266217;
  707668 gate 4/4 @6848420 / third pair-identical @7945308;
  710440 gate 4/4 @4270618 / third pair-identical @4928460;
  715421 gate 4/4 @3321433 / third pair-identical @3806521;
  717848 gate 4/4 @2268221 / third pair-identical @2611802;
  722489 gate 4/4 @2990003 / third pair-identical @3414352;
  724716 gate 4/4 @2524923 / third pair-identical @2870853;
  726948 gate 4/4 @4722905 / third pair-identical @5532615;
  728970 gate 4/4 @3322440 / third pair-identical @3764997;
  731064 gate 4/4 @3245355 / third pair-identical @3720891;
  732964 gate 4/4 @4809227 / third pair-identical @5618573;
  738479 gate 4/4 @3662250 / third pair-identical @4175434;
  738594 gate 4/4 @2792051 / third pair-identical @3146512;
  738688 gate 4/4 @1437777 / third pair-identical @1607135;
  738735 gate 4/4 @2083334 / third pair-identical @2373162;
  738776 gate 4/4 @4302888 / third pair-identical @4943851;
  738894 gate 4/4 @3399006 / third pair-identical @3890806;
  738946 gate 4/4 @1806040 / third pair-identical @2038656;
  739048 gate 4/4 @2974976 / third pair-identical @3416468;
  739093 gate 4/4 @4499541 / third pair-identical @5170019;
  739136 gate 4/4 @1639007 / third pair-identical @1855421;
  739198 gate 4/4 @2390847 / third pair-identical @2719466;
  739288 gate 4/4 @4940262 / third pair-identical @5721886;
  739692 gate 4/4 @3888840 / third pair-identical @4481178;
  739693 gate 4/4 @1198312 / third pair-identical @1336682;
  739694 gate 4/4 @6353064 / third pair-identical @7390131;
  739695 gate 4/4 @2150002 / third pair-identical @2433976;
  739696 gate 4/4 @2283237 / third pair-identical @2584052;
  739697 gate 4/4 @2578261 / third pair-identical @2929558;
  739698 gate 4/4 @2498454 / third pair-identical @2867068;
  739699 gate 4/4 @2830771 / third pair-identical @3187004;
  739700 gate 4/4 @3389611 / third pair-identical @3877916;
  739701 gate 4/4 @6767117 / third pair-identical @7902511;
  739702 gate 4/4 @3752028 / third pair-identical @4317179;
  739703 gate 4/4 @5034125 / third pair-identical @5813316;
  739704 gate 4/4 @4114893 / third pair-identical @4759733;
  739705 gate 4/4 @1720230 / third pair-identical @1934886;
- **0 WIN children.** Under the claimed projection semantics,
  class 22886 becomes a free-closure candidate under ifadopted_r6
  (adjudication chain-owner only; NOT a class-level closure by
  this kit). The dual-service key 739093 (serving 22886 + the
  already WIN-excluded 23426) measured LOSS(2) for 22886.
- Gate node range: min 1198312, max 6848420.
