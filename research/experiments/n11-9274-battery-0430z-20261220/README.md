# n11 class-9274 battery (0430z, 2026-12-20): direct df-pn measurement of
# the 58 unknown cost children of class 9274 - viable_rank 51 under
# ifadopted_r6/r6w, the u58 band head and the next unclaimed r6 fail-closed
# queue item after the stalled set (13397 in flight 0230z, 22886 in flight
# 0300z) - long-lane start from scratch

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** Every row here is adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's only.
- "9274 excluded_now" would be a PROJECTION conditional on
  measurement adoption, not a class-level closure.
- check.py / build.py not run (no repo checkout; n11-lane
  convention). PC unreachable (scheduled task).

## Target and keys

Class 9274: viable_rank 51, unknown_now 58, u58 band head (groups_served
4), per the published u58 worklist kit (0040z,
`n11-next-bracket-r6-u58-worklist-0040z-20261220`). Claimed by this
session under `research/claims/2026-12-20-0430z-9274-battery-claim.md`
(verified at session start: no prior n11-9274 experiment dir, raw, or
claim on main).

Keys: the 58 class-9274 rows of
`output/next-bracket-children-r6-u58.csv` (worklist priorities
890..3401). Machine-checked at staging: all 58 rows serves_count 1
(class-exclusive; 9274 appears in NO dual-service pair of the published
u58 kit), 0 duplicate keys, 0 1500z winchild keys. Mean legal 96.6
(min 68, max 104). Measuring these keys cannot disturb any in-flight
battery.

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
  staged from the published 22886 kit (0300z, 2026-12-20) and
  sha-verified in this session before any measurement.
- Resume-safe: per-key done markers, append-only per-key raw
  transcripts (`gate-<kid>.txt` / `third-<kid>.txt` are the append-only
  ground truth; the published `raw-gate-passes.txt` /
  `raw-third.txt` are deterministically rebuilt from them in published
  priority order at each checkpoint by `merge_raw_9274.sh`).
  Foreground slices with a wall budget; checkpoint commits pushed
  every few keys. Partial completion is publishable as-is.
- Parallelism disclosure: the first 5 keys were measured with up to
  2 single-key workers concurrent (`parallel_slice_9274.sh`); each
  key's 4 gate passes + third pair stay sequential inside its worker,
  so the per-key protocol is unchanged. Mid-battery the host was
  found to be cgroup-limited to 1 CPU (cpu.max 100000/100000,
  memory.max 1 GiB), so the 2-worker overlap gave no throughput gain
  and inflated wall_s on contended passes (node counts and verdicts
  unaffected: node-exactness, not wall time, is the protocol
  anchor); all subsequent slices run maxpar=1. A stop-at-first-WIN
  halt stops new launches; already-launched workers run to
  completion within the slice.

## Status (HALTED at first WIN - 5/58 banked: 2 WIN children, 3 LOSS)

- k18cal START bracket: PASS (both pins node-exact: gate 2 passes
  `88,0,15000000,2,2794769`, third
  `third,k18cal,5,88,88,2,3206199,1825665` ttOverwrites=66792) into
  `output/raw/raw-k18cal-gate.txt` / `raw-k18cal-third.txt`.
- **2 WIN children found (two-impl @15M cap), stop-at-first-WIN halt
  as claimed** (the two workers of the pilot slice resolved within
  62 s of each other, so both are banked; `output/raw/stop-first-win.txt`):
  - 309408 (worklist priority 893, key 1152921508906008576:262208,
    legal 88): gate 4/4 node-exact WIN(1) @11299892 / third A/B
    pair-identical WIN(1) @13508240 (ttOverwrites=9313936).
  - 198774 (worklist priority 894, key 1152921508906008576:262272,
    legal 94): gate 4/4 node-exact WIN(1) @7477481 / third A/B
    pair-identical WIN(1) @8847753 (ttOverwrites=4653461).
- 3 LOSS(2) two-impl @15M cap (verdict CSV 5 rows, 0 gate==third
  verdict mismatches, 0 pair mismatches; node counts machine-generated
  from the verdict CSV):
  302514 gate 4/4 @3855029 / third pair-identical @4456169;
  304471 gate 4/4 @10277605 / third pair-identical @12264298;
  307901 gate 4/4 @3544029 / third pair-identical @4074145.
- k18cal END bracket (run manually at the halt, per the known
  2315z/2330z stop-exit gap): PASS (gate pp3/pp4 both
  `88,0,15000000,2,2794769` node-exact, third2
  `third,k18cal,5,88,88,2,3206199,1825665` ttOverwrites=66792).
- 0 legal mismatches, 0 INDET escalations, 0 WIN/LOSS conflicts.
- **Projection (adoption-pending, chain owner adjudicates only):
  class 9274 (u58 band head, viable_rank 51) has WIN cost children,
  so under measurement adoption it is WIN-excluded** and drops out
  of the r6 fail-closed bracket; the next unclaimed queue item
  becomes 9330@58 (viable_rank 52). Verdicts NOT consumed.
- Battery complete per the claimed stop-at-first-WIN protocol; the
  remaining 53 keys stay unmeasured (r6-unknown) by design.
- **11x11 empty board: UNKNOWN (unchanged).**
