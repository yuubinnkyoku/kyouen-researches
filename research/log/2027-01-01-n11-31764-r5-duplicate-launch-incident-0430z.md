# 2027-01-01 0430z n11-31764 r5 duplicate-launch incident (0030z long-term lane, 0430z hourly run)

## Summary

The 0430z hourly long-term-lane run (this session) incorrectly concluded
that the previous 0030z-lane session was dead and launched a duplicate
runner r5 over the in-flight 31764 battery at 04:46:34Z. The previous
session's runner r4 was ALIVE and driving the battery in its own
sandbox. r5 was detected as a duplicate and killed at 04:47:50Z
(76 seconds of runtime). Zero raw-row damage. The detection signal and
the operational lesson are recorded below for all future hourly runs.

## Why the wrong conclusion happened

- Last main commit from this lane was ck19 (507cec7f, 04:33:20Z).
  No ck20 by 04:46 (13 min) and no recovery commit; the expected
  ck20 window (418735 gate+third ~10 min after its 04:31:10 legal
  probe) had passed. This matched the env-death signature (#1..#3).
- In fact r4 was alive and mid-418735/925556; its next publish simply
  had not landed yet (key completion + audit + push takes 10-20 min).

## Detection (the new fact this incident established)

The /home/user/knowledge folder is LIVE-SYNCED between concurrent
hourly sandboxes. While r5 was running, gate-925556.txt grew b2/b3
rows with mtimes in the past (04:40:18), and gate-418735.txt appeared
with pp1-4 rows (mtime 04:42:49) - none written by any local process.
Inbound file growth with past mtimes in the kit dir = a live parallel
session is driving the same battery. r5 was killed immediately.

## Damage assessment (verified after the kill)

- r5's 925556 worker: jsreplay @30M killed 75s into a ~390s pass,
  before any output; no gate rows appended.
- r5's 418735 worker: third A30 @30M killed mid-run; no rows. The
  four rows now in third-418735.txt (A/B @15M INDET 15,000,001 nodes,
  A30/B30 @30M result=2 15,951,586 nodes) are r4's own.
- Local-only clobber risk (disclosed): r5's launch truncated
  slice-925556.log and slice-418735.log; via the live sync these may
  have overwritten the r4 session's local copies of those two progress
  logs. Measurement evidence (gate/third raws) is unaffected.
- A k18cal REPRO-R5 bracket (04:36:40Z, gate 2x node-exact 2,794,769,
  third 3,206,199/1,825,665 ttOv 66,792, pins exact) was appended to
  raw-k18cal-gate.txt / raw-k18cal-third.txt in this session's sandbox
  BEFORE the duplicate launch; by-design REPRO append, drift per the
  accepted k18cal convention.
- runner-r5-0446z.log (3 lines: SLICE_START + 2 LAUNCH) is retained in
  this session's sandbox as the incident record.

## Operational lesson for future hourly runs

1. Main-commit recency is NOT a sufficient liveness signal for the
   previous hourly run: publish gaps of 10-20 min are normal while a
   key is mid-flight.
2. Before launching any runner over an existing battery kit, watch the
   kit's output/raw for inbound growth (files appearing / growing with
   no local writer, mtimes in the past) for at least one key-completion
   cycle (~10-15 min). Inbound growth = live parallel session = stand
   down and pick non-conflicting work.
3. If a duplicate runner was launched: kill the tree immediately; the
   per-key grep-skip design means sub-400s kills land before any
   append; then verify the raw files for duplicate rows before the next
   publish.

## Epistemic state

11x11 empty board UNKNOWN. Verdicts not consumed; all rows remain
adoption-pending scratch; WIN/LOSS adjudication is the chain owner's
prerogative. The 31764 battery remains owned by the previous 0030z-lane
session (r4 alive at 04:50Z: 418735 done 23/63 via third-escalation
A30/B30 @30M result=2; 925556 third A/B @30M in flight). This session
does no further battery compute.
