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
dual-service keys, no 1500z winchild key; 0 duplicate keys within
the class, machine-checked at staging). Mean legal ~96.2 (min 84, max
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

## Status (COMPLETE - 57/57 banked, ALL LOSS(2) two-impl, 0 WIN)

- k18cal brackets: START PASS at staging (0150z); post-reset resume
  brackets PASS with both pins node-exact each time (0230z rows
  rs1/rs2/rsthird and rs3/rs4/rsthird2, one per sandbox reset; 0550z
  rows rs5/rs6/rsthird3); END PASS (0550z, driver-run after the 57th
  key, tags pp1/pp2/third appended after the resume rows).
- 57 keys measured, ALL LOSS(2) two-impl. 56 of 57 resolved @15M
  cap; 461610 is the battery's only INDET escalation: gate 4/4 INDET
  @15M -> 30M battery b1-b4 all LOSS(2) @19028179, third A/B
  pair-identical @22574983 @30M. Verdict CSV 57 rows, 0 gate==third
  verdict mismatches, 0 third pair mismatches, 0 legal mismatches,
  0 WIN (builder deterministic, run twice byte-identical).
- Resume history: 0150z session 18/57 (checkpoints 1-4); 0230z
  session +29 = 47/57 (checkpoints 5-7, incl. the 461610 escalation
  and one post-reset bracket pair; its final slice left one orphan
  gate pass 461624 pp1, unpublished legal/input, node-exact with the
  0550z fresh passes 10639698 - cross-session engine determinism);
  0550z session +10 = 57/57 (this closure).
- 0550z slice detail (all LOSS(2) two-impl @15M, third pair-identical):
  461624 gate 4/4 @10639698 / third pair-identical @12358422;
  461601 gate 4/4 @8289239 / third pair-identical @9805282;
  461606 gate 4/4 @2975954 / third pair-identical @3422434;
  461611 gate 4/4 @4492191 / third pair-identical @5209169;
  461625 gate 4/4 @3280030 / third pair-identical @3773483;
  389168 gate 4/4 @3520100 / third pair-identical @4026724;
  79148 gate 4/4 @3407510 / third pair-identical @3899759;
  295686 gate 4/4 @3787893 / third pair-identical @4361865;
  322977 gate 4/4 @4513595 / third pair-identical @5234216;
  114218 gate 4/4 @9805562 / third pair-identical @11375092.
- Outcome projection (adoption-pending): 0 WIN children -> class
  13397 becomes a free-closure candidate under ifadopted_r6
  (adjudication chain-owner only). NOT a class-level closure.
- 2 mid-slice tool-cap kills during the 0550z resume (461606 pp4,
  114218 pp4): both recovered losslessly via the skip-grep resume
  (append-only raws, no partial lines, tail-byte checked after each
  kill).
- Checkpoint 6 MANIFEST gap (fixed at ck7 by the 0230z session):
  legal-461603.txt and gate-461603.csv were referenced by the ck6
  MANIFEST but not pushed at ck6 (in-flight key at push time); both
  are deterministic regenerations and byte-match their ck6 MANIFEST
  sha256 entries (476cb5d9..., 9740a740...).
