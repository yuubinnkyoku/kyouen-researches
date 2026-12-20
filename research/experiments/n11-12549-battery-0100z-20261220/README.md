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

## Status (IN PROGRESS - checkpoint 2: 9/57 banked, all LOSS(2) two-impl)

- k18cal START bracket: run at staging into
  `output/raw/raw-k18cal-gate.txt` / `raw-k18cal-third.txt` (pins
  node-exact).
- 9 keys measured, all LOSS(2) two-impl @15M cap (verdict CSV 9
  rows, 0 gate==third mismatches, 0 pair mismatches):
  427902 gate 4/4 @5,834,455 / third pair-identical @7,020,648;
  427924 gate 4/4 @2,831,709 / third pair-identical @3,238,233;
  427917 gate 4/4 @3,186,225 / third pair-identical @3,651,105;
  427918 gate 4/4 @2,242,817 / third pair-identical @2,542,358;
  427919 gate 4/4 @10,934,750 / third pair-identical @12,722,550;
  223961 gate 4/4 @6,289,253 / third pair-identical @7,292,839;
  427901 gate 4/4 @8,505,652 / third pair-identical @10,005,789;
  427894 gate 4/4 @6,542,877 / third pair-identical @7,721,394;
  427897 gate 4/4 @3,096,352 / third pair-identical @3,551,608.
- Battery continues in foreground slices (resume-safe: per-key done
  markers + append-only raw transcripts; every-checkpoint publication).
  Next unmeasured (priority order): 427895 onward per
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
