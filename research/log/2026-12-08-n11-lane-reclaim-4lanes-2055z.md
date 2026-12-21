# 2026-12-08 n11 lane reclaim x4 (BEFORE-launch ownership claim)

Session: 2026-12-08 ~20:55Z long-term-lane session. This session
reclaims four orphaned lanes and relaunches their drivers (4
CPU-bound lane drivers, all nice -n 19, within the modest-parallelism
guidance). Claim pushed BEFORE any relaunch; latest main re-fetched
immediately before this push (HEAD 6724fed2, 20:51:37Z; no competing
lane claim since 20:21:18Z).

## Why these lanes are orphans (checked 20:53-20:58Z)

All four drivers died with their hosting sessions' environment
resets; no process survives (checked). Last log line + last raw
mtime per lane:

- 15453: last log 20:27:01Z (START r1610), r1610 pp1 completed
  20:29Z (replay_done present). Reclaim lineage: 19:15Z claim
  (3b87cdb9) -> that session's driver died ~20:29Z with its env.
- 34912: last log 20:27:41Z (START r1389), r1389 pp1 completed
  20:29Z. Reclaim lineage: 19:49Z claim (1875b904) -> died ~20:29Z.
- 14171: last log 20:29:40Z (r2754 30M 4/4 node-exact result=2
  @17,466,028; r2754.done present). Reclaim lineage: 20:20Z claim
  (55d7412f) -> died ~20:30Z.
- 14161: last log 20:27:45Z (START r5768), r5768 pp1+pp2 completed
  20:28/20:29Z. Reclaim lineage: 20:21Z claim (7235f931) -> died
  ~20:30Z.

## Lane states at reclaim (from raw files only)

- 15453 (segment 1561-1615, 55 rows): 49 rows fully complete
  (r1561-r1609), r1610 gate in progress (pp1 done). 6 row-units
  remain. 98 .done markers (49 gate + 49 third).
- 34912 (segment 1342-1395, 54 rows): 47 rows fully complete
  (r1342-r1388), r1389 gate in progress (pp1 done). 7 row-units
  remain.
- 14171 (segment 2724-2779, 56 rows): 31 rows fully complete
  (r2724-r2754, including r2754 whose 30M gate finished 20:29:40Z
  LOSS(2) @17,466,028 4/4 node-exact; third pair pending). 25
  row-units remain.
- 14161 (segment 5738-5795, 58 rows): 30 rows fully complete
  (r5738-r5767), r5768 gate in progress (pp1+pp2 done). 28
  row-units remain.

All rows remain adoption-pending scratch; verdicts NOT consumed.

## Pre-relaunch checks (all machine-checked this session)

- Four sha256 pins identical across all four lanes and matching
  the published values:
  - bin/host_bin 36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb
  - third/third_impl.js 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998
  - input/probe-worklist.csv 202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa
  - input/k18.input.csv 40a6aa78aa4eb7696b06347057d89e6baea2181a60cc0391759234b88ffb2629
- bash -n OK on lane15453.sh / lane34912.sh / lane14171.sh /
  lane14161.sh; DONE labels correct (LANE15453_DONE etc.); no DONE
  line in any lane log; k18cal.gate.ok present in all four.
- Stale-guard scan: 0 undersized .out raws in all four lanes;
  every third.A field6 in {0,1,2} (60/49/38/38 files checked). One
  0-byte torn raw r5757.third.A.15000000 (14161, from a dead
  generation, 16:34Z) - the driver's `[ -s ]` guard re-runs it; no
  other torn raws (all in-progress rows' completed passes carry
  replay_done and are reused by the SKIP guards).
- Dupkey re-derived with the staging awk one-liner (string keys
  lo:hi:legal on the pinned worklist):
  - 15453: intra 0; backward (vs rows <1561) 0; forward 11
    (r1568=r9147, r1578=r22674, r1584=r17006, r1591=r19965,
    r1592=r35229, r1600=r48688, r1608=r22801, r1611=r22737,
    r1613=r9030, r1614=r20217, r1615=r15030) - all partners
    unmeasured on the mount, no current obligation (unchanged from
    the 19:15Z claim).
  - 34912: intra 0; backward 0; forward 2 (r1345=r7110,
    r1347=r7249) - both unmeasured, no current obligation
    (unchanged from the 19:49Z claim).
  - 14171: intra 0; backward 3 (r2742=r1280 ledger-measured and
    already node-exact matched; r2759=r585 and r2766=r638 are
    143rd-gate gate-only anchors -> node-exact pin obligations
    when r2759/r2766 are measured); forward 5 (r2759=r30315,
    r2771=r5793, r2775=r5851, r2777=r5911, r2779=r5969) all
    unmeasured.
  - 14161: intra 0; backward 4 (r5755=r1272 done and matched;
    r5772=r583 LOSS(2) and r5779=r636 WIN(1) anchors measured in
    143rd-gate -> pin obligations when reached; r5793=r2771 is the
    in-progress cross-segment partner in 14171); forward 3
    (r5786=r5902, r5791=r5844, r5794=r5960) all unmeasured.

## Relaunch (immediately after this claim push; resume-safe)

Deadline +4h (DEADLINE_STOP is resume-safe if reached):

```sh
cd /home/user/knowledge/kyouen-research/_n11-170th-class15453-lane
setsid nohup nice -n 19 bash scripts/lane15453.sh $(( $(date +%s) + 14400 )) < /dev/null > /tmp/d15453.log 2>&1 &
cd /home/user/knowledge/kyouen-research/_n11-166th-class34912-lane
setsid nohup nice -n 19 bash scripts/lane34912.sh $(( $(date +%s) + 14400 )) < /dev/null > /tmp/d34912.log 2>&1 &
cd /home/user/knowledge/kyouen-research/_n11-218th-class14171-lane
setsid nohup nice -n 19 bash scripts/lane14171.sh $(( $(date +%s) + 14400 )) < /dev/null > /tmp/d14171.log 2>&1 &
cd /home/user/knowledge/kyouen-research/_n11-220th-class14161-lane
setsid nohup nice -n 19 bash scripts/lane14161.sh $(( $(date +%s) + 14400 )) < /dev/null > /tmp/d14161.log 2>&1 &
```

On env reset of this session, a successor reclaims with the same
commands (SKIP guards re-scan; no completed pass is ever re-run).

## Session plan after relaunch

15453 (6 row-units) and 34912 (7 row-units) are expected to
complete within this session; on completion each lane gets the
standard closeout (assemble BAD=0, dupkey anchor node-exact
checks, consolidate, ordinal re-check via list_commits, kit
publish). 14171/14161 continue toward their deadlines for
successor sessions.

## Epistemic state

Standard 11x11 empty board UNKNOWN. All 19 roots, two-stone root
{60,27}, third move {100,108}, S2, and all closure classes
(including 15453, 34912, 14171, 14161) UNKNOWN at all times.
Verdicts NOT consumed; WIN/LOSS adjudication is chain-owner only.
check.py / build.py not run (no repo checkout; customary
disclosure). User's computer unreachable (scheduled task run).
