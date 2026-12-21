# 2026-12-09 n11 coverage census 0545Z session log

Session: 2026-12-09 ~05:31-06:1xZ long-term-lane session. Third
party for the census itself (owns no lane verdicts); the same
session performed the 14161 lane reclaim (claim 2512d795, relaunch
05:34Z) and the 4-lane reclaim (claim 1dd81a4d, relaunch 06:00Z)
disclosed in their own claim logs.

## Context

The 04:53Z session (claim c2afcfe4) recorded two bash-blocked
carried-over obligations: (1) the 14161 lane reclaim->relaunch and
(2) a census reflecting the machine-confirmed dup groups
r5755==r1272 and r5871==r1275 (preverify kit 09560f3b). This session
had bash and executed both. Obligation (1): claim 2512d795 published
BEFORE relaunch at 05:34Z; the lane queue completed 05:55:51Z
(LANE14161_DONE 05:58:04), 58/58 rows two-impl. Obligation (2): this
census. Disclosure: both dup groups were already closed in the
2345Z edition's snapshot (both sides' markers predate 23:45Z
Dec-8); this edition re-confirms them PASS node-exact, so the
obligation is satisfied without changing the closed-group count.

## What was done

1. Staged _coverage-census-20261209-0545z from the 2230Z staging
   (the 2345Z edition's working dir): scripts sha256-verified
   (dupkey 575dab80..., planner 9bff90bd..., gather 04c78056...
   pre-patch, integrity f8eebb91...), pinned inputs sha256-verified
   (worklist 202992f5..., ledger parts, results-170th/180th).
2. Extended the gather DIRS list +4 (r2809/r2770 indef-100M battery
   dirs with done markers; r3029 third-60M and 246th r5919-r5931
   replication battery dirs, no markers, for completeness). New
   gather sha256 79d7633f103c6cd0... (diff = 4 DIRS lines + header
   edition note). bash -n OK. Verified the other candidate lane
   dirs missing from DIRS carry 0 done markers (181st-188th/207th
   lanes: 0 markers each; no coverage gap).
3. Gather v3 to completion (67 DIRS, 57 sections with markers,
   11,880 snapshot lines, 3,960 marker headers: 2,055 gate + 1,905
   third; all 57 section headers unique). Snapshot split into 5
   parts (rejoin cmp byte-exact).
4. dupkey_ledger_v4.py + class_planner_v4.py over the pinned
   inputs. Determinism re-run: all five outputs byte-identical.
5. Snapshot integrity check (verify/snapshot-integrity.py,
   background invocation): see verify/integrity-run.log.

## Results

- measured keys 2,522 of 59,962 (+93 vs 2345Z's 2,429); measured
  rows 2,708 (raw 2,025 + ledger-only 683).
- row-secured classes 41 -> 42: class 14161 machine-confirmed
  58/58 (the 220th lane, queue complete this session).
- closed dup groups 28 -> 35, all PASS node-exact, 0 FAIL, 0
  verdict-only; 7 newly closed groups (r5786=r5902, r5793=r2771,
  r3054=r1174, r5889=r593, r5779=r636, r5896=r646, r2766=r638).
- csv-format markers 9 (r2809/r2770 @100M new via the DIRS
  extension).
- closeout queue head: 34197 remaining_keys=1 (55/56), 14168: 5,
  14171: 6, 15601: 14, 14170: 22, 5160: 22. 14161 left the queue.

## Incidents (disclosed)

- Three env-reset kills of this session's bash during staging: (a)
  a broad `ls */output` glob over the knowledge mount (the standing
  no-broad-globs lesson, violated once, paid for); (b) a 280s
  foreground gather run exceeding its cap; (c) a polling command
  over the default 120s cap. The gather resumed cleanly from the
  v3 .section files after each kill (no torn headers possible).
- The same resets killed this session's 14161 driver 3 times
  mid-pass (generations relaunched 05:39 / 05:46 / 05:57Z after the
  initial 05:34Z launch); every generation resumed from the
  per-pass/per-row guards, no data loss, queue completed under the
  05:57Z generation. A brief double-driver window (05:46:32-44) was
  checked and resolved: the prior generation died at the env
  restore before the new generation's first row write (only one
  driver ever held a row; /proc verified single instance).
- The 4-lane owner session's env-death (~05:41-05:43Z, 15-18 min
  all-stream silence) was detected, verified and reclaimed
  separately (claim 1dd81a4d, published BEFORE the 06:00Z
  relaunch); the census snapshot (gathered 05:46-06:01Z) therefore
  includes those lanes' state at death plus the first post-reclaim
  markers where the gather passed after 06:00Z (34197 r3058/r3059,
  15601 r2820/r2821 - mid-flight rows, parser counts markers only).

## Publication note

The census kit commit publishes README, MANIFEST-sha256 (28 pins),
the three output CSVs/TXTs, the gather v3 script, the determinism
check, and this log. The remaining staging files (raw snapshot
parts, pinned inputs, class-planner.csv, ledger-v2-report.txt,
byte-identical parser/integrity scripts, run logs, and the
still-executing integrity-run.log) are sha256-pinned in the
MANIFEST and staged in _coverage-census-20261209-0545z; they are
deferred to a follow-up commit to keep this commit's transport
small.

## Epistemic state

Standard 11x11 empty board UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class UNKNOWN
at all times. No verdict is consumed; every row remains
adoption-pending scratch; WIN/LOSS adjudication belongs to the
chain owner. nodes figures are df-pn bookkeeping, not win/loss
distance. check.py / build.py not run (no repo checkout on this
host; standing disclosure). User's computer unreachable
(scheduled task run).
