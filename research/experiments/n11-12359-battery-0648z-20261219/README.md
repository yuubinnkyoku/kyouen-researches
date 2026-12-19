# n11 class-12359 battery (0648z, 2026-12-19): direct df-pn measurement of
the 57 unknown cost children of class 12359 - viable_rank 25 under
ifadopted_r6/r6w, the next unclaimed r6 fail-closed queue item after 10056
(0530z, WIN-excluded) and 11598 (0625z, in flight) (long-lane)

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** Every row here is adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's only.
- "12359 excluded_now" would be a PROJECTION conditional on measurement
  adoption, not a class-level closure.
- check.py / build.py not run (no repo checkout; n11-lane convention).
  PC unreachable (scheduled task).

## Target and keys

Class 12359: viable_rank 25 in the u57 worklist kit
(`n11-next-bracket-r6-u57-worklist-0530z-20261219`), unknown_now 57,
groups_served 4. Keys: the 57 class-12359 rows of
`next-bracket-children-r6-u57.csv` (priorities 53..2558), **all
serves_count 1** (class-exclusive; no dual-service keys, no 1500z winchild
key). Machine cross-checked at staging: staged `input/keys-12359.txt`
matches the 57 CSV rows exactly in priority order; 0 key-level overlap
against the published u56 worklist and every other u57 row.

Claim pushed before the battery:
`research/claims/2026-12-19-0648z-12359-battery-claim.md` (commit 8145d3f9).

## Protocol (n11 lane convention, unchanged)

- k18cal bracket before and after the battery; pins: gate
  `88,0,15000000,2,2794769` (2 passes node-exact), third
  `third,k18cal,5,88,88,2,3206199,1825665` (ttOverwrites=66792).
  START bracket: PASS (both pins byte-exact, see
  `output/raw/raw-k18cal-gate.txt`, `output/raw/raw-k18cal-third.txt`).
- gate: 4 fresh-cold passes @15M node budget, node-exact on replay fields
  (legal,is_or,budget,result,nodes); 4/4 INDET -> 30M battery (4 passes).
- third: pinned third_impl.js A/B pair at the resolving cap,
  node-identical on fields 1-8,10- (wallS excluded); third INDET at the
  gate's resolving cap -> A30/B30 escalation @30M (mechanized in the
  driver, 0015z protocol note).
- STOP_AT_WIN=1 only: halt once a key fully resolves WIN (gate 4/4
  node-exact result 1 at the resolving cap AND third A/B pair-identical).
- Engines (same pins as all prior batteries, staged from the published
  0315z 13080 kit 3c7631a4, sha-verified in-session before any
  measurement): jsreplay.js sha256
  845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df,
  third_impl.js sha256
  08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998.

## Driver

`scripts/measure_12359.sh` - the 0315z 13080 driver (resume-safety
hardened, per-pass skip grep anchored on data rows) with the class id and
header replaced (K12359 markers, NKEYS=57, keys-12359.txt). Resume-safe:
per-key done markers + append-only raw transcripts; foreground slices with
a wall budget (this host kills background processes between tool calls).
Per the 0625z lesson (sandbox reset lost 3.5 keys of unpublished raw), a
checkpoint commit is pushed after every slice; the next session resumes
from the published raw state (claim continues, no re-claim needed).

## Status (checkpoint 3, pushed after slice 11)

- k18cal START: PASS (both pins byte-exact).
- **10/57 keys done, all LOSS(2) two-impl** (gate node-exact at the
  resolving cap + third A/B pair-identical, clean; verdict CSV 10 rows,
  0 gate==third mismatches, 0 pair mismatches). Resolving-cap profile:
  8 keys resolved @15M, 2 keys needed the 30M lane:
  - 419367 (`...7522:32`): gate 4/4 LOSS @13,577,341 @15M, third A/B
    INDET (runlimit:cap, pair-identical) @15M -> A30/B30 @30M both
    LOSS(2) @16,099,838 (mechanized 0015z escalation).
  - 419356 (`...7522:32768`): gate 4/4 INDET @15M -> 30M battery 4/4
    LOSS(2) @18,522,031, third A/B @22,019,527 (ttOverwrites=17,825,223).
  - Other 8: gate @4,267,311..8,311,178 nodes, third pair-identical
    (see `output/costchild-verdict-12359.csv` for the full table).
- No WIN child yet; battery continues (stop-at-first-WIN armed).

## Files

- `scripts/measure_12359.sh` - driver (13080 template, class id replaced).
- `scripts/jsreplay.js`, `scripts/third_impl.js` - pinned engines
  (byte-identical to the lane pins, sha256 above).
- `scripts/build_verdict.py` - verdict CSV builder (13080 template).
- `input/keys-12359.txt` - the 57 keys in worklist priority order.
- `input/k18.csv` - k18cal input (written by the driver).
- `input/gate-*.csv` - per-key gate inputs (written by the driver).
- `output/raw/` - append-only raw transcripts (gate passes, third runs,
  legal probes, done markers, k18cal brackets).
- `output/costchild-verdict-12359.csv` - verdict CSV (published at
  checkpoints once >= 1 key done; rebuilt by `scripts/build_verdict.py`).

## Reproduce

```sh
# stage the pinned engines (byte-exact, sha256 above), then:
bash scripts/measure_12359.sh [budget_seconds]
```
