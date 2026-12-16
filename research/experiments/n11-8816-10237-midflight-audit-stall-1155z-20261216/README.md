# n11 8816 + 10237 lanes: third-party mid-flight audit + stall observation (1155z, 2026-12-16)

Read-only third-party audit of the completed rows of the 8816
(184th host, class 8816, 1100z launch) and 10237 (223rd host,
class 10237, 1105z launch) lanes, plus a stall observation record
for three parallel lanes that went silent at ~11:50Z.

## Audit result: AUDITLANES1155Z_OK checks=422 BAD=0 (3 runs byte-identical)

- 8816 lane: 21/21 completed rows (r2612..r2632) fully verified —
  gate 4/4 node-exact on replay fields 4-8 at the done cap, .done
  consistency, third A/B pair node-identical on fields 1-8,10-
  (wallS excluded), .third.done consistency, key/legal echo vs the
  lane facts file, all .err files empty, audited rows form a
  prefix of the 56-row queue. Observational gate-result tally
  (NOT consumed, per-row engine results, not board verdicts):
  18 rows result=2, 3 rows result=1.
- 10237 lane: 17/17 completed rows (r3060..r3076) fully verified,
  same checks. Tally: 17 rows result=2. r3077 has a gate .done
  (4/4 node-exact at 11:50) but no third — the in-flight row at
  the stall point, correctly excluded from the audit set.

## Stall observation (recorded, not adjudicated)

Three parallel lanes went silent at ~11:50Z while both 1200z-
resumed lanes (4725, 6239) kept progressing at the same
observation time (control):

- 8816 lane: last log line "11:50:49 START r2633", zero r2633
  output files — mid-gate death signature, >55 min silence.
- 10237 lane: last write r3077.done at 11:50 (gate 4/4
  node-exact), no third files — mid-row death signature. No log
  file inside the lane output dir (the driver logs to its own
  workdir; observation).
- 8247 lane (222nd host, 1150z resume after a ~41.5h orphan):
  first resume row r2596 gate done 11:49 + third.A 11:50,
  third.B/third.done missing — mid-third death ~1 minute after
  the first resume row. No log file anywhere in the lane dir.

Reading: consistent with a shared environment reset that killed
the 1100z/1105z/1150z session containers between 11:50 and 12:06
(the 185th-lane death history shows the same per-session container
death pattern; a three-lane synchronized stop is new evidence that
the reset was shared). Recorded as observation only. Resume claims
and relaunches are for the next sessions; THIS session cannot
relaunch any gate lane: every host_bin copy on the mount is
dirent-only this turn (open() ENOENT, re-verified on 4 copies).

## Reproduction

scripts/audit_lanes_1155z.py runs against the knowledge mount lane
dirs (read-only). evidence/stall-evidence.txt holds the raw
observation record (log tails, file listings with mtimes).

## Epistemic state

- Verdicts are NOT consumed; all rows remain adoption-pending
  scratch; result=1/2 is a per-row engine result, not a board
  verdict. No WIN/LOSS claims are made.
- **The 11x11 empty board remains UNKNOWN.**
- check.py/build.py not run (no repo checkout; standing disclosure).
