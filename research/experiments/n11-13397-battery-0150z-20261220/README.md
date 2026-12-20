# n11 class-13397 battery (0150z, 2026-12-20): direct df-pn
measurement of the 57 unknown cost children of class 13397 -
viable_rank 28 under ifadopted_r6/r6w, the lowest viable_rank class
of the r6 fail-closed queue with an unclosed claim and no published
raw (long-lane restart from scratch)

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** Every row here is adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's only.
- "13397 excluded_now" would be a PROJECTION conditional on
  measurement adoption, not a class-level closure.
- check.py / build.py not run (no repo checkout; n11-lane
  convention). PC unreachable (scheduled task).

## Target and keys

Class 13397: viable_rank 28, unknown_now 57, u57 band,
groups_served 4, lo=1152921505177272352, hi=4. The 0730z session
(2026-12-19) claimed this battery
(`research/claims/2026-12-19-0730z-13397-battery-claim.md`) but
stalled with no published raw (claim-only; verified at this
session's start: no n11-13397 experiment dir, no 13397 raw on main,
no newer 13397 claim). This session (0150z long-lane) restarts it
from scratch under
`research/claims/2026-12-20-0150z-13397-battery-claim.md`.

Keys: the 57 class-13397 rows of the published u57 worklist
(`n11-next-bracket-r6-u57-worklist-0530z-20261219`,
`output/next-bracket-children-r6-u57.csv`; worklist priorities
512..2779). **All 57 keys are serves_count 1** (class-exclusive; no
dual-service keys, no 1500z winchild key; 0 duplicate keys within the
class, machine-checked at staging). Mean legal ~96.2 (min 84, max
104).

## Protocol (n11 lane convention, unchanged)

- k18cal bracket before and after; pins: gate
  `88,0,15000000,2,2794769` (2 passes node-exact), third
  `third,k18cal,5,88,88,2,3206199,1825665` (ttOverwrites=66792).
  END bracket run manually at a stop-at-first-WIN halt (known
  2315z/2330z stop-exit gap).
- gate: 4 fresh-cold passes @15M node budget, node-exact on replay
  fields; 4/4 INDET -> 30M battery (4 passes).
- third: pinned third_impl.js A/B pair at the resolving cap,
  node-identical on fields 1-8,10- (wallS excluded); third INDET at
  the gate's resolving cap -> A30/B30 escalation @30M (mechanized
  in-driver).
- STOP_AT_WIN=1 only. Engines: same pins as all prior batteries
  (jsreplay.js 845856175d3c793a..., third_impl.js 08ea958ff59c3234...),
  staged from the published 12549 kit (0100z, 2026-12-20), sha-verified
  in-session before any measurement.
- Resume-safe: per-key done markers, append-only raw transcripts,
  foreground slices with a wall budget; checkpoint commits pushed
  every few keys. Partial completion is publishable as-is.

## Status (IN PROGRESS - checkpoint 7: 47/57 banked, all LOSS(2) two-impl)

- k18cal START bracket: PASS at staging into
  `output/raw/raw-k18cal-gate.txt` / `raw-k18cal-third.txt` (both
  pins node-exact: gate 2 passes `88,0,15000000,2,2794769`, third
  `third,k18cal,5,88,88,2,3206199,1825665` ttOverwrites=66792).
  Post-environment-reset resume brackets (0230z session, rows
  k18cal,15000000,rs1/rs2/rsthird and rs3/rs4/rsthird2, one per
  sandbox reset): PASS, both pins node-exact each time (gate
  `88,0,15000000,2,2794769`, third
  `third,k18cal,5,88,88,2,3206199,1825665` ttOverwrites=66792).
- 47 keys measured, all LOSS(2) two-impl (verdict CSV 47 rows, 0
  gate==third mismatches, 0 pair mismatches; machine-generated
  from the verdict CSV). 46 of 47 resolved @15M cap; 461610 is the
  battery's first INDET escalation: gate 4/4 INDET @15M -> 30M
  battery b1-b4 all LOSS(2) @19028179, third A/B pair-identical
  @22574983 @30M (0015z mechanical escalation protocol):
  29334 gate 4/4 @4790228 / third pair-identical @5535285;
  222945 gate 4/4 @2727259 / third pair-identical @3114049;
  250554 gate 4/4 @4998391 / third pair-identical @5817369;
  348751 gate 4/4 @2319264 / third pair-identical @2630131;
  413496 gate 4/4 @7828547 / third pair-identical @9079120;
  416392 gate 4/4 @3903475 / third pair-identical @4555793;
  420732 gate 4/4 @5591452 / third pair-identical @6544680;
  425076 gate 4/4 @5049163 / third pair-identical @5880142;
  429289 gate 4/4 @3651227 / third pair-identical @4238137;
  436995 gate 4/4 @3214854 / third pair-identical @3705083;
  440589 gate 4/4 @4988496 / third pair-identical @5794154;
  443975 gate 4/4 @6799520 / third pair-identical @7958971;
  447323 gate 4/4 @2207681 / third pair-identical @2490136;
  450425 gate 4/4 @5625137 / third pair-identical @6557151;
  453216 gate 4/4 @3535784 / third pair-identical @4084803;
  456169 gate 4/4 @2402336 / third pair-identical @2745157;
  461527 gate 4/4 @6544778 / third pair-identical @7645113;
  461600 gate 4/4 @5070349 / third pair-identical @5922569;
  461602 gate 4/4 @5942969 / third pair-identical @6870743;
  461603 gate 4/4 @6147204 / third pair-identical @7254653;
  461604 gate 4/4 @3792191 / third pair-identical @4356130;
  461605 gate 4/4 @5284789 / third pair-identical @6124082;
  461607 gate 4/4 @3243717 / third pair-identical @3740942;
  461608 gate 4/4 @4761645 / third pair-identical @5603380;
  461609 gate 4/4 @3587622 / third pair-identical @4152468;
  461610 gate 4/4 @19028179 / third pair-identical @22574983;
  461612 gate 4/4 @4016760 / third pair-identical @4662200;
  461613 gate 4/4 @4000098 / third pair-identical @4606499;
  461614 gate 4/4 @5335082 / third pair-identical @6275065;
  461615 gate 4/4 @3046739 / third pair-identical @3500716;
  461616 gate 4/4 @2639022 / third pair-identical @3012788;
  461617 gate 4/4 @3663867 / third pair-identical @4214327;
  461618 gate 4/4 @2536752 / third pair-identical @2879007;
  461619 gate 4/4 @7053888 / third pair-identical @8223556;
  461620 gate 4/4 @4818118 / third pair-identical @5645006;
  461621 gate 4/4 @3284684 / third pair-identical @3793696;
  461622 gate 4/4 @6557416 / third pair-identical @7760159;
  461623 gate 4/4 @5194327 / third pair-identical @6101575;
  461626 gate 4/4 @4768370 / third pair-identical @5501567;
  461627 gate 4/4 @4923968 / third pair-identical @5766573;
  461628 gate 4/4 @7828836 / third pair-identical @9038503;
  461629 gate 4/4 @6495249 / third pair-identical @7592426;
  461630 gate 4/4 @5487126 / third pair-identical @6385542;
  461631 gate 4/4 @5750752 / third pair-identical @6685179;
  461632 gate 4/4 @5298469 / third pair-identical @6191341;
  461633 gate 4/4 @2765395 / third pair-identical @3173346;
  461634 gate 4/4 @4851725 / third pair-identical @5694083;
- 0 WIN children so far. Next unmeasured key: 461624 per
  keys-13397.txt priority order. Claim continues (no re-claim
  needed); resume from published raw state. 10 keys remain.
- Checkpoint 6 MANIFEST gap fixed here: legal-461603.txt and
  gate-461603.csv were referenced by the ck6 MANIFEST but not
  pushed at ck6 (in-flight key at push time); both are
  deterministic regenerations and byte-match their ck6 MANIFEST
  sha256 entries (476cb5d9..., 9740a740...), and are pushed now.
