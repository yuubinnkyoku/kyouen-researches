# n11 class-5343 battery (1730z, 2026-12-18): the r6 viable head 5343@46 has a
WIN cost child -- key 199719 (1152921504606846977:4228) is WIN(1) by the full
two-implementation protocol (gate 4/4 fresh-cold node-exact @14,097,048 nodes
15M cap; third A/B pair-identical WIN @16,784,271 nodes 30M cap, clean; k18cal
bracket pins reproduced byte-exactly before the battery) -- so under
measurement adoption class 5343 is excluded_now and the r6 fail-closed queue
head moves to 13342@50; battery halted 1/46 per stop-at-first-WIN (long-lane)

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** The row below is a measured engine fact
  (two independent implementations, node-exact). The CLASS-level statement
  ("5343 excluded_now") is a PROJECTION conditional on the chain owner
  adopting this measurement as a verdict source. WIN/LOSS adjudication is
  chain-owner only.
- `verdict` values are df-pn engine results at a cap; nodes are bookkeeping.
- check.py / build.py not run (no repo checkout; n11-lane convention).
  PC unreachable (scheduled task).

## Parallel-claim cross-reference (read before resuming anything)

- The 1800z session pushed `research/claims/2026-12-18-1800z-5343-battery-claim.md`
  (commit 7d674ced, 17:23:19Z) claiming the same 46-key battery. THIS
  battery was already in flight when that claim landed (k18cal START
  17:17Z, key 199719 done 17:24:41Z, third escalation 17:26-17:28Z; the
  last main check before starting was ~17:14Z, before the claim existed).
  The claim's own outcome semantics ("any WIN -> class 5343 is excluded.
  Stop-at-first-WIN.") are exactly what this kit delivers.
- Consequence for the 1800z battery if still in flight: the remaining 45
  keys cannot change the class determination (each serves only 5343).
  Their residual value is the node-exact cross-check of this kit's rows
  (same engines, same pins) -- in particular key 199719 gate
  `94,0,15000000,1,14097048` and third @30M
  `third,199719,5,94,94,1,16784271,8614598`. The claim is the 1800z
  session's to close.
- A parallel 1700z session log (commit 1babdf3d) independently
  field-verified this lane's r6 kit outputs (viable 619x14, 0 mismatches).

## What this is

Direct measurement of the unknown cost children of class 5343 (viable_rank 1
under ifadopted_r6, the head-annex projection's cheapest REAL closure at 46
measurements), targets published by
`n11-next-bracket-r6-worklist-1700z-20261218` (next-bracket-children-r6-u56.csv).
Protocol unchanged from the 1600z 20421 battery:

- gate: `jsreplay.js` (published node-exact replica of the cpp exact-replay
  path, sha256 845856175d3c793a...), 4 fresh-cold passes @15M node budget,
  node-exact on replay fields;
- third: `third_impl.js` (byte-identical to the lane pin, sha256
  08ea958ff59c3234...), A/B pair at the resolving cap, node-identical on
  fields 1-8,10- (wallS excluded);
- k18cal bracket before the battery: gate pin
  `88,0,15000000,2,2794769` (2 passes, node-exact, wall 13-14 s) and third pin
  `third,k18cal,5,88,88,2,3206199,1825665` (node-exact) -- BOTH reproduced
  byte-exactly (`output/raw/raw-k18cal-*.txt`).

## The result (row `output/costchild-verdict-5343.csv`)

- **key 199719 = 1152921504606846977:4228, legal 94 (probe-verified): WIN(1)**
  - gate: 4/4 fresh-cold passes WIN(1) @ **14,097,048** nodes, node-exact
    across passes, resolved under the 15M cap (wall ~75-78 s per pass);
  - third @15M: INDET (7,672,398 nodes, runlimit:cap) -- DISCLOSED, the third
    implementation needs more nodes than the gate on this key;
  - third escalation @30M: **A/B pair-identical WIN(1) @ 16,784,271 nodes,
    clean** (wall 47.74 / 47.72 s) -- the two-implementation WIN is complete
    at the 30M cap;
  - the key is unknown in every prior source (verified by the worklist kit's
    A5: cache / update8 receipts / 1015z ledger / 1300z residual-5 / November
    chain head), so this WIN is NEW evidence, independent of the annex
    question.
- **Class-level projection (adoption-pending)**: class 5343 has a WIN cost
  child -> excluded_now under measurement adoption. It cannot close as free
  regardless of the other 45 children (each serves only 5343), so the
  battery is halted at 1/46 per stop-at-first-WIN, the same rule the 1630z
  23963 claim declared. The r6 fail-closed queue head moves to **13342@50**
  (then 5473/16957@51, 15601@54, then the 56-band; 8816@55 only under r6,
  excluded under r6w).
- Partial state of key 199720 (1152921504606846978:4228, legal 96 probe-
  verified): gate pp1 INDET @15M (15,000,000 nodes, budget exhausted,
  wall 85 s); pp2-pp4 and third not run (halted). Disclosed as-is in
  `output/raw/`; the resume-safe driver continues from pp2 if ever resumed,
  though the class-level halt makes it moot for 5343.

## Integrity notes

- Engine sha pins enforced in-driver (fail-closed, `measure_5343.sh`).
- All raw transcripts are append-only and published in `output/raw/`:
  k18cal gate+third, gate passes (199719 pp1-pp4, 199720 pp1), third runs
  (199719 A/B @15M INDET, escalation A/B @30M WIN), legal probes, done
  marker. wallS fields are wall-clock and differ between passes by design.
- Resume-safe driver (`scripts/measure_5343.sh`): per-key done markers,
  slice wall budget, foreground invocation (this host kills background
  processes between tool calls).

## Files

- `scripts/measure_5343.sh` -- resume-safe battery driver (adapted from the
  published 1600z `measure_20421.sh`; same protocol and pins, 46 targets).
- `scripts/jsreplay.js`, `scripts/third_impl.js` -- the pinned engines
  (byte-identical to the lane pins, sha-checked in-driver).
- `input/keys-5343.txt` -- the 46 targets (s5_index, key, legal) from the
  published r6 worklist.
- `output/costchild-verdict-5343.csv` -- the measured row.
- `output/raw/` -- all transcripts (k18cal, gate passes, third runs,
  escalation, legal probes, done marker).

## Reproduce

```sh
bash scripts/measure_5343.sh [budget_seconds]   # resume-safe slices
node scripts/third_impl.js --lo=1152921504606846977 --hi=4228 --stones=5 \
  --legal=94 --row=199719 --cap=30000000 --memo-power=22   # the escalation
```
