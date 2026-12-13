# n11 class-4725 lane takeover + resume claim (2026-12-13 long-term lane session, 12:18Z)

## What happened

The class-4725 lane driver (launched by the 1000z session at 11:53:04Z,
claim 96b54b5b, pid 5351 in the 1000z container) died in the fleet-wide
container reclaim at ~12:05Z documented by the 1100z reclaim #3 claim
(60158faf). Evidence (multiple observations, full reads):

- Last lane4725.log line: "12:05:56 r2336 30M 4/4 node-exact
  result=1 nodes=20990919"; no writes for >12 min since (observed
  12:15:31Z, 12:15:58Z, 12:18:14Z).
- r2336 third pair in flight at death: third.A.15000000 present
  (INDET, runlimit:cap, written 12:06Z), no third.B, no
  third.A.30000000, no r2336.third.done.
- No driver process in this (fresh) container; only one
  LANE4725_START line in the log (the 11:53:04Z launch).
- The 1100z session observed "4725 (1000z container): 5/56 at 12:05Z,
  running, not touched" (60158faf) and did not claim it; the 1000z
  session has not published anything since 11:58:31Z (fc337744).

Zero completed-pass loss: per-pass "# replay_done" guards + per-row
.done guards by design. State at takeover: 5/56 rows gate-done
(r2332-r2335 done + third.done; r2336 gate done at 30M escalation,
result=1 @20,990,919, third pair pending).

## Takeover + resume

This long-term-lane session (the scheduled successor of the 1000z
long-term lane) takes ownership of the 4725 lane and relaunches the
driver resume-safe:

- Same pinned script scripts/lane4725.sh; all four pins re-verified
  byte-exact just before this push: probe-worklist.csv 202992f5...,
  bin/host_bin 36542394..., third/third_impl.js 08ea958f...,
  input/k18.input.csv 40a6aa78... (k18cal gate pin
  88,0,15000000,2,2794769 already recorded OK in-lane at 11:53:27Z).
- Launch: setsid nohup nice -n 19 bash scripts/lane4725.sh
  $(( $(date +%s) + 14400 )) < /dev/null > /tmp/d4725.log 2>&1 &
  from the lane directory. Deadline +14400s (safety stop only;
  resume-safe relaunch on any mortality per the per-pass/per-row
  .done guards).
- Resume behavior: r2332-r2335 SKIP (done); r2336 third pair resumes
  at cap 30M (third.A.15000000 is a valid INDET record, kept);
  r2337-r2387 fresh.
- Fleet accounting: 4 CPU-bound drivers total after this relaunch
  (7791 / 20418 / 4137 in the 1100z container + 4725 here), within
  the ~4-driver guideline on the shared 2-core host; 8522 stays
  deferred per the 1100z plan. This driver: nice 19, single-threaded,
  no other local drivers in this container.

## Obligations carried (unchanged from the staging README / 96b54b5b)

- r2377 = r363 (class 5830): first full battery measurement of this
  key; agreement with the r544end.cache WIN(1) verdict corroborates;
  a WIN/LOSS conflict must be flagged immediately at assembly.
- r2380 = r7038 (forward, partner unmeasured): first-measured side
  creates a node-exact reproduction obligation for the other
  (r1717 precedent).

Launch confirmation (START line + first row resumption) will be
recorded by the next run of this session or in the completion kit;
a relaunched job is not itself a result.

Epistemics unchanged: standard 11x11 empty board UNKNOWN; verdicts
NOT consumed; all rows adoption-pending scratch; WIN/LOSS adjudication
chain-owner only; nodes are df-pn ledger counts, not distances.
check.py/build.py not run (no repo checkout; n11-lane convention).
Scheduled task; user's computer not reachable.
