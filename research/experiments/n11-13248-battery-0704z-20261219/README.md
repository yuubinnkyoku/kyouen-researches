# n11 class-13248 battery (0704z, 2026-12-19): direct df-pn measurement of
the 57 unknown cost children of class 13248 - viable_rank 27 under
ifadopted_r6/r6w, the next unclaimed r6 fail-closed queue item after 12359
(0648z, in flight) and 12549 (0715z claim, in flight) (long-lane)

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** Every row here is adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's only.
- "13248 excluded_now" would be a PROJECTION conditional on measurement
  adoption, not a class-level closure.
- check.py / build.py not run (no repo checkout; n11-lane convention).
  PC unreachable (scheduled task).

## Target and keys

Class 13248: viable_rank 27 in the u57 worklist kit
(`n11-next-bracket-r6-u57-worklist-0530z-20261219`), unknown_now 57,
groups_served 4. Keys: the 57 class-13248 rows of
`next-bracket-children-r6-u57.csv` (priorities 574..2569), **all
serves_count 1** (class-exclusive; no dual-service keys, no 1500z winchild
key). Machine cross-checked at staging: staged `input/keys-13248.txt`
matches the 57 CSV rows exactly in priority order; 0 key-level overlap
against the published u56 worklist and every other u57 row. Mean legal
96.4 (min 78, max 104).

Claim pushed before the battery:
`research/claims/2026-12-19-0704z-13248-battery-claim.md` (commit f0368e4).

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
  0648z 12359 kit 5ee0de3a, sha-verified in-session before any
  measurement): jsreplay.js sha256
  845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df,
  third_impl.js sha256
  08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998.

## Driver

`scripts/measure_13248.sh` - the 0315z 13080 driver (resume-safety
hardened, per-pass skip grep anchored on data rows) with the class id and
header replaced (K13248 markers, NKEYS=57, keys-13248.txt). Resume-safe:
per-key done markers + append-only raw transcripts. Per the 0625z lesson
(sandbox reset lost 3.5 keys of unpublished raw), a checkpoint commit is
pushed after every slice; the next session resumes from the published raw
state (claim continues, no re-claim needed).

## Status (checkpoint 2, pushed at 14/57 keys done)

- k18cal START: PASS (both pins byte-exact).
- **14/57 keys done, all LOSS(2) two-impl** (gate 4/4 fresh-cold
  node-exact @15M + third A/B pair-identical, clean; verdict CSV 14 rows,
  0 gate==third mismatches, 0 pair mismatches):
  - 222318 (`:128`, legal 80): gate @2,233,493, third @2,524,596.
  - 322333 (`:262144`, legal 94): gate @4,040,722, third @4,729,762.
  - 456497 (`:64`, legal 103): gate @9,013,003, third @10,588,363
    (slowest so far; resumed across slice boundaries, per-pass skip
    verified).
  - 456498 (`:16`, legal 94): gate @3,317,065, third @3,835,732.
  - 456499 (`:4`, legal 104): gate @2,703,794, third @3,100,325.
  - 456500 (`:16777216`, legal 104): gate @4,798,924, third @5,663,749.
  - 456501 (`:67108864`, legal 104): gate @3,389,613, third @3,896,987.
  - 456506 (`:32`, legal 92): gate @5,804,223, third @6,795,719.
  - 456511 (`:8`, legal 92): gate @2,894,910, third @3,314,795.
  - 456512 (`:16384`, legal 101): gate @5,413,359, third @6,322,556.
  - 456513 (`:32768`, legal 104): gate @4,520,409, third @5,298,385.
  - 456514 (`:65536`, legal 103): gate @6,601,772, third @7,771,370.
  - 456515 (`:8192`, legal 104): gate @5,118,523, third @6,012,044.
  - 456516 (`:131072`, legal 99): gate @6,513,293, third @7,671,000.
- Key 456502 (`:134217728`, legal 98) was in flight at checkpoint time
  (pp1/pp2 banked, LOSS result 2 per pass so far); the battery continues
  (stop-at-first-WIN armed). No WIN child yet.

## Files

- `scripts/measure_13248.sh` - driver (13080 template, class id replaced).
- `scripts/jsreplay.js`, `scripts/third_impl.js` - pinned engines
  (byte-identical to the lane pins, sha256 above).
- `scripts/build_verdict.py` - verdict CSV builder (13080 template).
- `input/keys-13248.txt` - the 57 keys in worklist priority order.
- `input/k18.csv` - k18cal input (written by the driver).
- `input/gate-*.csv` - per-key gate inputs (written by the driver).
- `output/raw/` - append-only raw transcripts (gate passes, third runs,
  legal probes, done markers, k18cal brackets).
- `output/costchild-verdict-13248.csv` - verdict CSV (published at
  checkpoints once >= 1 key done; rebuilt by `scripts/build_verdict.py`).

## Reproduce

```sh
# stage the pinned engines (byte-exact, sha256 above), then:
bash scripts/measure_13248.sh [budget_seconds]
```
