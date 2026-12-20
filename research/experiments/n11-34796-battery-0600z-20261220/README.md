# n11 class-34796 battery (0600z, 2026-12-20): direct df-pn measurement of
# the 58 unknown cost children of class 34796 - viable_rank 53 under
# ifadopted_r6/r6w, the next unclaimed r6 fail-closed queue item after the
# 9330 battery went in flight (0520z) - long-lane, HALTED at first WIN

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** Every row here is adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's only.
- "34796 excluded_now" would be a PROJECTION conditional on
  measurement adoption, not a class-level closure.
- check.py / build.py not run (no repo checkout; n11-lane
  convention). PC unreachable (scheduled task).

## Target and keys

Class 34796: viable_rank 53, unknown_now 58, u58 band (groups_served
4), per the published u58 worklist kit (0040z,
`n11-next-bracket-r6-u58-worklist-0040z-20261220`, per-class-summary
row 53,34796,58,58,unknown,unknown,0,4). Claimed by this session under
`research/claims/2026-12-20-0600z-34796-battery-claim.md` (verified at
stake time: no prior n11-34796 experiment dir, raw, or claim on main;
commit cb2d3436).

Keys: the 58 class-34796 rows of
`output/next-bracket-children-r6-u58.csv` (worklist priorities
490..3400). Machine-checked at staging: all 58 rows serves_count 1
(class-exclusive; 34796 appears in NO dual-service pair of the
published u58 kit), 0 duplicate keys, 0 1500z winchild keys. Mean
legal 94.4 (min 78, max 105). Measuring these keys cannot disturb any
in-flight battery.

## Protocol (n11 lane convention, unchanged)

- k18cal bracket before and after; pins: gate
  `88,0,15000000,2,2794769` (node-exact), third
  `third,k18cal,5,88,88,2,3206199,1825665` (ttOverwrites=66792). The
  START bracket was run BEFORE the first key this time (the 0520z
  ordering deviation is not repeated); the END bracket was run
  manually at the stop-at-first-win halt (known 2315z/2330z
  stop-exit gap).
- gate: 4 fresh-cold passes @15M node budget, node-exact on replay
  fields; 4/4 INDET -> 30M battery (4 passes).
- third: pinned third_impl.js A/B pair at the resolving cap,
  node-identical on fields 1-8,10- (wallS excluded); third INDET at
  the gate's resolving cap -> A30/B30 escalation @30M (mechanized
  in-driver).
- STOP_AT_WIN=1 only. Engines: same pins as all prior batteries
  (jsreplay.js 845856175d3c793a..., third_impl.js 08ea958ff59c3234...),
  staged from the published 9330 kit (0520z) and sha-verified before
  any measurement (sha256 match confirmed at staging and re-pinned
  in-driver on every measure_one invocation).
- Resume-safe: per-key done markers, append-only per-key raw
  transcripts (`gate-<kid>.txt` / `third-<kid>.txt` are the
  append-only ground truth; the published `raw-gate-passes.txt` /
  `raw-third.txt` are deterministically rebuilt from them in
  published priority order by `merge_raw_34796.sh`). Foreground
  slices with a wall budget (maxpar=1: the host is cgroup-limited
  to 1 CPU, 0430z lesson). Mid-slice tool-cap kills (300 s shell
  cap) were recovered losslessly via the skip-grep resume (the
  0150z lesson); no partial-line corruption (append-only per-key
  files, killed workers restart the missing pass only).
- Stop-exit gap disclosure: key 949278 was already launched in
  flight when the STOP_FIRST_WIN marker for 850919 was written, so
  it ran to completion (LOSS(2) two-impl @15M) after the halt
  trigger. Same known gap as the 9274/2315z/2330z halts; disclosed
  rather than hidden.

## Status (HALTED at first WIN - 6/58 measured, 1 WIN child)

- k18cal START bracket: PASS (both pins node-exact: gate
  `88,0,15000000,2,2794769`, third
  `third,k18cal,5,88,88,2,3206199,1825665` ttOverwrites=66792) into
  `output/raw/raw-k18cal-gate.txt` / `raw-k18cal-third.txt`, run
  BEFORE the first key.
- k18cal END bracket: PASS (both pins node-exact; gate pe1 pass and
  thirdend run appended to the same k18cal raw files).
- 6 keys measured (verdict CSV 6 rows, 0 gate==third verdict
  mismatches, 0 pair mismatches, 0 legal mismatches; node counts
  machine-generated from the verdict CSV, builder deterministic
  md5 5a99b4221aa0985e8c9bdec5d64d3271 twice):
  - 961446 LOSS(2) two-impl @15M: gate 4/4 @7,282,861 / third
    pair-identical @8,576,901 (4,622,660);
  - 961618 LOSS(2) two-impl @15M: gate 4/4 @6,535,847 / third
    pair-identical @7,733,258;
  - 948301 LOSS(2) two-impl @15M: gate 4/4 @4,274,949 / third
    pair-identical @5,009,434;
  - 843906 LOSS(2) two-impl @15M: gate 4/4 @6,099,984 / third
    pair-identical @7,266,399;
  - **850919 WIN(1) two-impl @30M**: gate 4/4 INDET @15M (cap) ->
    30M battery b1-b4 all WIN(1) node-exact @20,909,358; third A/B
    pair WIN(1) node-identical @25,042,153 (13,021,133),
    ttOverwrites=20,847,849. **First WIN child -> STOP_AT_WIN halt.**
  - 949278 LOSS(2) two-impl @15M (in-flight at halt; see the
    stop-exit gap disclosure): gate 4/4 @3,829,490 / third
    pair-identical @4,470,180.
- 0 legal mismatches (6/6 legal probes match the worklist legal
  column), 0 INDET escalations other than 850919's gate 15M->30M.
- **Class 34796 WIN-excluded projection**: under measurement
  adoption (adoption-pending, chain owner's adjudication only),
  class 34796 has a WIN cost child, so it leaves the fail-closed
  bracket the same way 9274 did (0430z). This is NOT a class-level
  closure and NOT a verdict consumption.
- Remaining 52 keys unmeasured; the battery is halted, not
  complete. A future session may resume the remaining keys only
  after removing the stop marker (the claim is CLOSED for the
  WIN-exclusion purpose; resumption would need a fresh claim).

## Files

- `scripts/measure_one_34796.sh` -- per-key driver (gate 4 passes,
  30M battery on 4/4 INDET, third A/B pair, A30/B30 escalation,
  STOP_AT_WIN marker).
- `scripts/parallel_slice_34796.sh` -- foreground slice launcher
  (budget, maxpar=1, skip-grep resume over done markers).
- `scripts/merge_raw_34796.sh` -- deterministic per-key raw merge
  into the lane-canonical shared raw files.
- `scripts/build_verdict_34796.py` -- verdict CSV builder
  (deterministic, md5-verified twice).
- `scripts/jsreplay.js`, `scripts/third_impl.js` -- pinned engines
  (sha256 in MANIFEST, identical to all prior batteries).
- `input/keys-34796.txt` -- 58 keys in published priority order.
- `input/k18.csv` -- k18cal pin input.
- `input/gate-<kid>.csv` -- per-key gate replay inputs (6 measured
  keys).
- `output/costchild-verdict-34796.csv` -- 6-row verdict CSV.
- `output/raw/` -- append-only ground truth: per-key
  gate/third/legal/done files, k18cal bracket raw, merged
  raw-gate-passes.txt / raw-third.txt, stop-first-win.txt.

## Reproduce

Stage the engines (sha-verified), then:

```sh
python3 scripts/build_verdict_34796.py   # rebuild + check verdict CSV
bash scripts/merge_raw_34796.sh          # rebuild shared raw files
```
