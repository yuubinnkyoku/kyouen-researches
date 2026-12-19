# n11 class-13248 battery (0704z-1830z, 2026-12-19): direct df-pn measurement of
the 57 unknown cost children of class 13248 - viable_rank 27 under
ifadopted_r6/r6w - COMPLETE: 57/57 keys, all LOSS(2) two-impl, no WIN
child (long-lane)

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
Resume claim (1630z session):
`research/claims/2026-12-19-1630z-13248-resume-claim.md` (commit ccff71a8).

## Protocol (n11 lane convention, unchanged)

- k18cal bracket before and after the battery; pins: gate
  `88,0,15000000,2,2794769` (2 passes node-exact), third
  `third,k18cal,5,88,88,2,3206199,1825665` (ttOverwrites=66792).
  START bracket (0704z), resume bracket (1630z) and END bracket: all
  PASS, both pins byte-exact (see `output/raw/raw-k18cal-gate.txt`,
  `output/raw/raw-k18cal-third.txt`,
  `output/raw/raw-k18cal-resume-1630z.txt`).
- gate: 4 fresh-cold passes @15M node budget, node-exact on replay fields
  (legal,is_or,budget,result,nodes); 4/4 INDET -> 30M battery (4 passes).
- third: pinned third_impl.js A/B pair at the resolving cap,
  node-identical on fields 1-8,10- (wallS excluded); third INDET at the
  gate's resolving cap -> A30/B30 escalation @30M (mechanized in the
  driver, 0015z protocol note).
- STOP_AT_WIN=1 only: halt once a key fully resolves WIN (gate 4/4
  node-exact result 1 at the resolving cap AND third A/B pair-identical).
  **Never triggered: no WIN child exists in this battery.**
- Engines (same pins as all prior batteries, staged from the published
  0648z 12359 kit 5ee0de3a, sha-verified in-session before any
  measurement, re-verified after each re-staging): jsreplay.js sha256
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

## Status: COMPLETE (57/57 keys done, all LOSS(2) two-impl)

- **57/57 keys done, all LOSS(2), all two-impl**: gate 4/4 fresh-cold
  node-exact passes at the resolving cap (15M; key 456510 via the
  mechanized A30/B30 30M escalation, pair-identical @16,144,379), third
  A/B pair-identical at the same cap. Verdict CSV: 57 rows, 0 gate==third
  verdict mismatches, 0 pair mismatches.
- **0 WIN children** (no result=1 data row in any gate pass at any cap,
  no third verdict 1). STOP_AT_WIN never triggered.
- k18cal START (0704z), resume (1630z) and END brackets: all pins
  byte-exact.
- Session history: 0704z ran to checkpoint 4 (40/57) with one env-reset
  recovery (disclosed in-kit; 8 keys re-measured fresh-cold, cross-reset
  node-exact reproduction observed on 4 keys). The 1630z session resumed
  the remaining 17 keys (claim ccff71a8), pushed checkpoints 1-3
  (e5992aee 43/57, a4f70c90 44/57 with the 456510 heavy-key close and 2
  disclosed mid-key host-timeout kills, 9f655de3 49/57), then hit a
  **second environment reset at ~17:4xZ** which wiped all unpushed local
  progress (completed keys 456485/456490/456491/360456/263276 and
  partials of 456486/42981/156784 - recorded as lost, not as results).
  Recovery: kit re-staged from the published checkpoint 3 (byte-length
  and git-blob verified per file; raw-gate-passes.txt 69,936 bytes in
  full), engine pins re-verified, remaining 8 keys measured fresh-cold
  from the published raw state. Cross-reset within-key node-exact
  reproduction observed on 456485 (published pre-reset pp1
  @4,024,751 -> post-reset pp2/pp3/pp4 @4,024,751). Checkpoint 4
  6577fd0d (51/57), then final slices to 57/57; k18cal END run by the
  driver at completion (K18CAL_END 18:09:07Z).
- **Projection (adoption-pending)**: with all 57 cost children LOSS(2)
  under measurement, class 13248 becomes a **free-closure candidate**
  under ifadopted_r6 - i.e. 13248 excluded_now IF the chain owner adopts
  these measurements. Verdicts NOT consumed.

## Files

- `scripts/measure_13248.sh` - driver (13080 template, class id replaced).
- `scripts/jsreplay.js`, `scripts/third_impl.js` - pinned engines
  (byte-identical to the lane pins, sha256 above).
- `scripts/build_verdict.py` - verdict CSV builder (13080 template).
- `input/keys-13248.txt` - the 57 keys in worklist priority order.
- `input/k18.csv` - k18cal input (written by the driver).
- `input/gate-*.csv` - per-key gate inputs (written by the driver).
- `output/raw/` - append-only raw transcripts (gate passes, third runs,
  legal probes, done markers, k18cal brackets, resume bracket).
- `output/costchild-verdict-13248.csv` - final verdict CSV (57 rows;
  rebuilt by `scripts/build_verdict.py`).

## Reproduce

```sh
# stage the pinned engines (byte-exact, sha256 above), then:
bash scripts/measure_13248.sh [budget_seconds]
```
