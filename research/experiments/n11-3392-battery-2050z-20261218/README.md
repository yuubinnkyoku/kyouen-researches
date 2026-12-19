# n11 class-3392 battery (2050z-1900z, 2026-12-18/19): direct df-pn measurement of
the 55 unknown cost children of class 3392 - viable_rank 7 under
ifadopted_r6/r6w - COMPLETE: 55/55 keys, all LOSS(2) two-impl, no WIN
child (long-lane)

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** Every row here is adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's only.
- "3392 excluded_now" would be a PROJECTION conditional on measurement
  adoption, not a class-level closure.
- check.py / build.py not run (no repo checkout; n11-lane convention).
  PC unreachable (scheduled task).

## Target and keys

Class 3392: viable_rank 7 in the r6 fail-closed queue, unknown_now 56,
groups_served 4. Keys: the 56 worklist rows of
`n11-next-bracket-r6-worklist-1700z-20261218`
(next-bracket-children-r6-u56.csv, sha256
a32ab854c826b918f8f6d2c216ee929d56fcb7dd878a8556bc82e03e06458a38)
where serves_classes contains 3392, MINUS the dual key 116023 already
measured LOSS(2) two-impl by the 1745z battery (gate @5,362,059 / third
@6,266,158; banks 1/56 toward 3392 AND 6547). The 55 battery keys are
all serves_count 1 (class-exclusive), priorities 519..1072, mean legal
97.6.

Claims (claim-before-battery, chronological): 2050z (0e882257), 2335z
resume (5ce93893), 1600z resume (26ec4b32), 1900z resume
(`research/claims/2026-12-19-1900z-3392-resume-claim.md`, commit
1869ff4d).

## Protocol (n11 lane convention, unchanged)

- k18cal bracket before and after the battery; pins: gate
  `88,0,15000000,2,2794769` (node-exact), third
  `third,k18cal,5,88,88,2,3206199,1825665` (ttOverwrites=66792).
  START bracket (2050z), resume brackets (2335z, 0040z post-reset,
  1600z, 1705z post-reset, 1900z) and END bracket (1900z): all PASS,
  both pins byte-exact (see `output/raw/raw-k18cal-gate.txt`,
  `output/raw/raw-k18cal-third.txt`, `output/raw/raw-k18cal-resume-*.txt`,
  `output/raw/raw-k18cal-postreset-*.txt`,
  `output/raw/raw-k18cal-end-1900z.txt`).
- gate: 4 fresh-cold passes @15M node budget, node-exact on replay fields
  (legal,is_or,budget,result,nodes); 4/4 INDET -> 30M battery (4 passes).
  **Never needed in this battery: every key resolved decisively at 15M**
  (0 INDET rows at 15M across all 55 keys).
- third: pinned third_impl.js A/B pair at the resolving cap,
  node-identical on fields 1-8,10- (wallS excluded).
- STOP_AT_WIN=1 only: halt once a key fully resolves WIN (gate 4/4
  node-exact result 1 at the resolving cap AND third A/B pair-identical).
  **Never triggered: no WIN child exists in this battery.**
- Engines (same pins as all prior batteries, staged from this kit's own
  published copies, sha-verified in-session before any measurement):
  jsreplay.js sha256
  845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df,
  third_impl.js sha256
  08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998.

## Status: COMPLETE (55/55 keys done, all LOSS(2) two-impl)

- **55/55 keys done, all LOSS(2), all two-impl**: gate 4/4 fresh-cold
  node-exact passes at 15M (the resolving cap for every key), third A/B
  pair-identical at the same cap. Verdict CSV: 55 rows, 0 gate==third
  verdict mismatches, 0 pair mismatches, regenerated twice
  byte-identical (md5 2568ec9b67a99d3e4bb2da0ea9ee5fd7).
- **0 WIN children** (no result=1 data row in any gate pass, no third
  verdict 1; full-raw audit: 220 gate replay rows / 55 distinct keys /
  0 WIN). STOP_AT_WIN never triggered.
- k18cal START (2050z), resume (2335z/0040z/1600z/1705z/1900z) and END
  (1900z) brackets: all pins byte-exact.
- Session history: 2050z snapshot 1 (9 keys), 2335z resume snapshot 2
  (10 keys), 0040z post-reset snapshot 3 (4 keys + re-measures), the
  1600z session banked checkpoints 1-7 to 49/55 (24 -> 49 keys; raw +
  done markers only, verdict CSV regeneration deferred to this
  completion kit as disclosed in the 1900z claim), and the 1900z
  session completed the final 6 keys (116013/116009/116010/116011/
  116034/116012 - the 6 lowest-priority rows) after an audit-first
  read-only re-parse of the published raw (196 gate rows / 49 keys /
  0 WIN confirmed before the resume claim).
- 1900z slice detail: one host-timeout kill mid-key on the heavy key
  116013 (gate 4/4 + third A already appended; third B re-run cleanly
  via the per-pass skip grep - no partial rows, disclosed here); all
  other keys measured in single foreground slices. Resume k18cal
  bracket re-run in the fresh environment BEFORE measuring (both pins
  node-exact); END bracket run manually at completion (driver auto-END
  requires all 55 local done markers; known gap, same as prior kits).
- **Projection (adoption-pending)**: with the dual key 116023 (1745z)
  plus all 55 battery keys LOSS(2) two-impl under measurement, class
  3392's 56/56 unknown cost children are all LOSS -> 3392 becomes a
  **free-closure candidate** under ifadopted_r6 - i.e. 3392
  excluded_now IF the chain owner adopts these measurements. Verdicts
  NOT consumed.

## Files

- `scripts/measure_3392.sh` - driver (resume-safe: per-key done markers,
  per-pass skip grep, append-only raw transcripts).
- `scripts/jsreplay.js`, `scripts/third_impl.js` - pinned engines
  (byte-identical to the lane pins, sha256 above).
- `scripts/build_verdict.py` - protocol verifier + verdict CSV builder
  (added 1900z; regenerates the 55-row CSV from the raw transcripts and
  checks gate 4/4 node-exactness, third A/B pair-identity (wallS and
  tag excluded), legal-probe fail-closed vs the worklist, gate==third
  verdicts, key-string match, and 0 WIN rows).
- `input/keys-3392.txt` - the 55 keys in worklist priority order.
- `input/k18.csv` - k18cal input (written by the driver).
- `input/gate-*.csv` - per-key gate inputs (written by the driver).
- `output/raw/` - append-only raw transcripts (gate passes, third runs,
  legal probes, done markers, k18cal brackets, resume/end brackets).
- `output/costchild-verdict-3392.csv` - final verdict CSV (55 rows,
  keyid-ascending; rebuilt and machine-verified by
  `scripts/build_verdict.py`; the 23 snapshot-3-era published rows are
  contained byte-exact).

## Reproduce

```sh
# stage the pinned engines (byte-exact, sha256 above), then:
bash scripts/measure_3392.sh [budget_seconds]
python3 scripts/build_verdict.py
```
