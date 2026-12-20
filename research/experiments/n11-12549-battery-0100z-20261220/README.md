# n11 class-12549 battery (0100z, 2026-12-20): direct df-pn
measurement of the 57 unknown cost children of class 12549 -
viable_rank 26 under ifadopted_r6/r6w, the lowest viable_rank class
of the r6 fail-closed queue with an unclosed claim and no published
raw (long-lane restart from scratch)

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** Every row here is adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's only.
- "12549 excluded_now" would be a PROJECTION conditional on
  measurement adoption, not a class-level closure.
- check.py / build.py not run (no repo checkout; n11-lane
  convention). PC unreachable (scheduled task).

## Target and keys

Class 12549: viable_rank 26, unknown_now 57, u57 band. The 0715z
session (2026-12-19) claimed this battery
(`research/claims/2026-12-19-0715z-12549-battery-claim.md`) but
stalled with no published raw (claim-only; verified at this
session's start: no n11-12549 experiment dir, no 12549 raw on main,
no newer 12549 claim). This session (the same 0000z long-lane session
that closed 13469, second battery, slot label 0100z) restarts it from
scratch under `research/claims/2026-12-20-0100z-12549-battery-claim.md`.

Keys: the 57 class-12549 rows of the published u57 worklist
(`n11-next-bracket-r6-u57-worklist-0530z-20261219`,
`output/next-bracket-children-r6-u57.csv`; worklist priorities
37..2778). **All 57 keys are serves_count 1** (class-exclusive; no
dual-service keys, no 1500z winchild key; 0 duplicate keys within the
class, machine-checked at staging). Mean legal 97.5 (min 84, max 105).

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
  staged from the published 13469 kit (byte-exact, sha-verified
  in-session before any measurement).
- Resume-safe: per-key done markers, append-only raw transcripts,
  foreground slices with a wall budget; checkpoint commits pushed
  every few keys. Partial completion is publishable as-is.

## Status (IN PROGRESS - checkpoint 6: 32/57 banked, all LOSS(2) two-impl)

- k18cal START bracket: run at staging into
  `output/raw/raw-k18cal-gate.txt` / `raw-k18cal-third.txt` (pins
  node-exact). 0730z takeover resume re-calibrated in a fresh
  environment before measuring (post-reset convention): gate rows
  appended under tags rp1/rp2, third row under tag third2 - both
  pins node-exact again.
- 32 keys measured, all LOSS(2) two-impl @15M cap (verdict CSV 32
  rows, 0 gate==third mismatches, 0 pair mismatches). 0100z (9
  keys, gate nodes; third pair-identical in all): 427902
  @5,834,455; 427924 @2,831,709; 427917 @3,186,225; 427918
  @2,242,817; 427919 @10,934,750; 223961 @6,289,253; 427901
  @8,505,652; 427894 @6,542,877; 427897 @3,096,352. 0730z takeover
  resume (claim
  `research/claims/2026-12-20-0730z-12549-resume-claim.md`; the
  0300z second-task stake was claim-only) +23 keys (gate nodes /
  third nodes; all LOSS(2), third pair-identical): 427898
  @3,974,679/@4,620,581; 427895 @3,350,311/@3,871,810; 427896
  @2,809,278/@3,239,219; 339125 @3,578,737/@4,172,884; 427899
  @3,690,874/@4,247,347; 427908 @3,635,359/@4,219,945; 427909
  @7,569,891/@8,813,271; 427910 @3,419,656/@3,979,515; 427911
  @3,997,684/@4,672,682; 18007 @3,244,183/@3,737,329; 427912
  @7,951,540/@9,346,793; 427913 @3,408,881/@3,973,960; 427914
  @3,200,501/@3,692,532; 427915 @2,846,562/@3,242,533; 427893
  @3,830,399/@4,442,653; 240092 @7,440,723/@8,890,931; 427892
  @7,793,256/@9,190,584; 427916 @3,456,039/@3,992,644; 427884
  @3,088,339/@3,558,139; 427885 @3,564,458/@4,113,387; 427886
  @6,870,424/@8,071,888; 132397 @4,186,861/@4,882,456; 427887
  @3,808,958/@4,375,742. Three mid-slice tool-cap kills occurred
  (295s cap; keys 427908/427910/427886 in flight) - recovered for
  free by the driver's skip-grep resume, 0 lost rows, 0 partial
  lines.
- Battery continues in foreground slices (resume-safe: per-key done
  markers + append-only raw transcripts; every-checkpoint
  publication). Next unmeasured (priority order): 414415 onward per
  input/keys-12549.txt.

## Files

- `scripts/measure_12549.sh` - driver (13469-lineage template, class
  id replaced, header rewritten for the 12549 context; K12549
  markers, NKEYS=57).
- `scripts/jsreplay.js`, `scripts/third_impl.js` - pinned engines
  (byte-identical to the lane pins).
- `scripts/build_verdict_12549.py` - verdict CSV builder.
- `input/keys-12549.txt` - the 57 keys in worklist priority order
  (LF line endings; the worklist CSV is CRLF - 28604 lesson).
- `output/costchild-verdict-12549.csv` - verdict CSV.
- `output/raw/` - append-only raw transcripts.

## Reproduce

```sh
# stage the pinned engines (byte-exact, sha256 above), then:
bash scripts/measure_12549.sh [budget_seconds]
```
