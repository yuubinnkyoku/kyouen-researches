# 2026-12-09 n11 5746 closeout preverify session log

Session: 2026-12-09 ~14:00-16:0xZ long-term-lane session (reclaim
claim 66a0dd78; env-reset relaunch gen-3 15:06Z; LANE5746_DONE
15:42:28Z; closeout preverify + pinned cross-check completion +
kit publication).

## Context

The 5746 lane (216th lane, worklist rows 5390-5447, 58 rows) stalled
Dec-8 22:53Z mid-r5414-third. A sibling ~13:45Z session and this
session both reclaimed it (claims 84402257 14:09:07Z and 66a0dd78
14:10:58Z respectively, each unaware of the other) and both
relaunched drivers (14:09:10Z and ~14:11:04Z). The sibling disclosed
the duplicate-driver race (404ab828) and its driver stopped
contributing after 14:12:36Z; this session's driver (after one env
reset at ~15:00Z, gen-3 relaunch 15:06Z) carried the queue to
LANE5746_DONE 15:42:28Z.

## What was done

1. Monitored the dual-driver race: verified r5414 third ran in both
   generations with node-identical results (LOSS(2) @13,469,200
   pair-identical both), r5415's gate 4-pass set mixes passes from
   both sandboxes yet is node-exact (driver-verified), and detected
   the sync-race log loss (this generation's early log lines
   clobbered; raws unaffected).
2. Wrote preverify_5746.py (adapted from preverify_14171.py) with a
   new S8 dup-partner block (pinned predictions sha-checks, six
   dup-key key-equality + ledger-verdict checks, r5414 node-range
   prediction check) and a queue.txt sha pin; smoke-tested mid-lane
   (99 OK / 0 BAD at 29 gate-done), then ran it to completion:
   191 OK / 0 BAD, x2 byte-identical.
3. Fetched the sibling's pre-published second-implementation
   cross-check (verify_closeout_5746.sh, d4097ba8) and verified the
   transcription byte-exact against git blob SHA-1
   (d6fc50db64326887a3b235b8c45f113691e9a2f4) before any run; two
   transcription deviations were caught and fixed by that blob
   comparison (see README Incidents). Completion runs:
   CLOSEOUT5746_OK=574 BAD=0, x2 byte-identical.
4. Ran the lane's own assembler (BAD=0, 58/58, two_impl agree
   58/58, dup 6/6 ledger MATCH) and consolidator (raw transcripts
   included in this kit).
5. Published this closeout kit + a final edition appended to the
   sibling's crosscheck kit (README-final.md +
   closeout5746-final-run1/2.txt + MANIFEST-final-sha256) + the
   session log entry.

## Results

- 58/58 rows measured: gate 14W/44L/0I, third 14W/44L/0I, two-impl
  58/58, 0 INDET, 0 pending. Class 5746 fully measured, in-lane
  two-impl closure on every row.
- All 3 pinned dup predictions HIT: r5442==r487 LOSS(2) @4,064,038
  gate / @4,710,499 third; r5443==r491 WIN(1) @6,661,476 /
  @7,765,865; r5445==r384 WIN(1). The 3 already-measured anchors
  (r5390, r5391, r5412) re-confirmed. r5414's pinned node-range
  prediction HIT (13,469,200 in 13.4-13.7M).

## Incidents (disclosed)

- Duplicate reclaim/launch race with the sibling session (both
  claims on main ~2 min apart; disclosed by the sibling in
  404ab828; deterministic outputs made it harmless; the surviving
  lane log lost this generation's early lines to the mount sync
  race - disclosed in the kit README and in preverify_5746.py's
  header).
- Sandbox env reset ~15:00Z killed the driver right after START
  r5432 (no artifacts); gen-3 relaunch 15:06Z with re-verified pins
  (5/5 unchanged) and resume-safe SKIPs.
- Transcription erratum on the pinned cross-check script, caught by
  blob SHA-1 comparison before any run (two fixes; executed file
  byte-exact with the published blob).

## Epistemic state

Standard 11x11 empty board UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class UNKNOWN at
all times. Class 5746's verdicts are NOT consumed; every row remains
adoption-pending scratch; WIN/LOSS adjudication belongs to the
chain owner. nodes figures are df-pn bookkeeping, not win/loss
distance. check.py / build.py not run (no repo checkout on this
host; standing disclosure). User's computer unreachable (scheduled
task run).
