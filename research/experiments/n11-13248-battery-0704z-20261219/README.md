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

## Status (checkpoint 3, pushed at 25/57 keys done)

- k18cal START: PASS (both pins byte-exact).
- **Environment reset at 08:08Z** (sandbox reset between slices; the
  0625z lesson materialized once more). Local state lost at 22/57;
  last published state was checkpoint 2 (14/57, commit 7df559f5).
  Recovery: kit re-staged from the published checkpoint 2 (55 files,
  engine sha256 re-verified), battery resumed from the published raw
  state. The 8 un-published keys (456502/456503/456504/456505/416118/
  420460/424744/428950) were re-measured fresh-cold.
- **Cross-reset node-exact reproduction** (pre-reset vs post-reset, same
  engine pins): 456502 pp1/pp2 pre-reset @4,608,613 -> post-reset
  pp3/pp4 @4,608,613 (resume within key); 456504 @3,546,837; 416118
  @2,987,544 (all 4 passes); 428950 @3,868,315. All four observed
  pre-reset node counts reproduced exactly after the reset.
- **25/57 keys done, all LOSS(2) two-impl** (gate 4/4 fresh-cold
  node-exact @15M + third A/B pair-identical, clean; verdict CSV 25
  rows, 0 gate==third mismatches, 0 pair mismatches). Full per-key
  values in `output/costchild-verdict-13248.csv`; the hi-cohort
  (`lo:hi`, hi=4..68719476736, 18 keys) and the first 7 lo-cohort
  keys (416118/420460/424744/428950/433059/436721/440306-in-flight)
  are all LOSS.
- Key 440306 (`1152921506762723360:0`, legal 92) was in flight at
  checkpoint time (pp4 banked @4,906,039, LOSS result 2); the battery
  continues (stop-at-first-WIN armed). No WIN child yet.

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
