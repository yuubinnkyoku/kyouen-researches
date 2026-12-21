# n11 staged-backpin discharges + fleet launches (1230z session second half; 2026-12-14 13:05-14:00Z)

Session: 2026-12-14 long-term-lane session (1230z slot). This log
covers the session's publications after the dup-horizon census kit
(e50c0849): five dup-pin side-measurement kits (r2464, r2558, and
the 3-row batch r3087/r6369/r6370), the lane4725 orphan reclaim,
and the lane6239/lane8247 launches. All claims were published
BEFORE measurement starts (0845z protocol): 2035e4d4 (reclaim),
ce0d115d (r2464), 6214c086 (6239 launch), c9ca912e (r2558),
b30c025a (8247 launch), 65dcc8d6 (batch).

## Side-measurement kits (all: gate 4/4 node-exact @15M + third
A/B pair node-identical @15M, identical to partner ledgers,
WIN/LOSS conflict 0, verifier run twice byte-identical, fetch-back
verified)

1. **r2464 == r1435-class5160 r1430** (kit c30db15b,
   R2464DUPPIN_OK 75 checks): gate `84,0,15000000,1,3826299`,
   third 1 @4,445,847 (sec 2,400,724, ttOw 526,125). Discharges the
   staged class-6239 lane's only backward pin BEFORE launch.
2. **r2558 == r1415** (kit 7840099d, R2558DUPPIN_OK 75 checks):
   gate `86,0,15000000,1,4318696`, third 1 @5,010,375 (sec
   2,788,918, ttOw 938,372). Discharges the staged class-8247
   lane's measured backward pin. (First run had a stale template
   banner in its log; driver fixed and re-run fresh-cold, both runs
   agree, clean run published.)
3. **Batch r3087 == r1515 / r6369 == r1843 / r6370 == r1315**
   (kit 351b84dd, BATCHDUPPIN_OK 199 checks): r3087 gate
   `78,0,15000000,2,6064545` third 2 @6,931,559 (class-10237 lane's
   only backward pin; partner 169th-class14743); r6369 gate
   `74,0,15000000,1,3648189` third 1 @4,152,176 and r6370 gate
   `84,0,15000000,2,4581245` third 2 @5,290,559 (class-8522 lane's
   two backward pins; partners 199th-class14295 /
   165th-class8956). Cache-sourced pins (11566-lane r5626==r189 /
   r5627==r230, 7948-lane r4535==r246) excluded as
   node-exact-impossible; recorded in the claim.

With these, EVERY staged-unstarted lane's backward pin that has a
full node-count ledger is now pre-verified before its lane runs:
6239 (r2464), 8247 (r2558), 10237 (r3087), 8522 (r6369, r6370).

## Fleet

- **lane4725 orphan reclaim** (claim 2035e4d4): the 1221z relaunch
  driver died with its container (last log 12:34:22Z, 30+ min
  silent). Relaunched setsid +7200s; r2347 third pair 1 @29,721,211
  @30M completed, r2348 gate-indef-30m + third INDET at 30M
  (esc-battery jurisdiction), r2349 done (gate 1 @17,645,353, third
  pair 1 @21,298,718 @30M), r2350 in progress.
- **lane6239 launch** (claim 6214c086, staged 2026-12-13 08:30Z,
  output empty): launched setsid +14400s. Rows 2444-2448 done
  (r2446 result=2 @1,599,077 / third 2 @1,804,966 etc.), r2449 in
  30M escalation.
- **lane8247 launch** (claim b30c025a): launched setsid +14400s.
  r2556 done, r2559 in 30M escalation. **r2499==r2560 mutual pair:
  both sides now being measured (pair closure expected).**
- CPU: 3 single-threaded nice-19 drivers (+1 foreground side
  measurement at a time) = at the ~4 guideline.

## Incident record (honest)

1. Batch driver v1 was not resume-safe; a 300s bash timeout killed
   it mid-r3087-third. Fixed with per-pass `# replay_done`,
   per-side third, per-row done guards (lane-driver guard set);
   completed across three foreground chunks.
2. **Environment reset wiped kwork and killed all three lane
   drivers** (~13:36Z). Banks on the knowledge mount survived
   (zero completed-work loss; r3087 gate raws intact). All three
   drivers relaunched immediately; SKIP scans re-verified done
   markers and resumed losslessly.
3. Environment lesson updated: setsid-detached children DO survive
   bash-call boundaries (verified with a probe process; plain
   `nohup &` does not) — but nothing survives an environment reset;
   lane-style resume guards are mandatory for every driver, and
   raws must go to the knowledge mount.

## Epistemic state

Standard 11x11 empty board UNKNOWN (unchanged). All results are
per-row df-pn gate results for specific probe positions, not board
verdicts; nodes are df-pn ledger counts, not distances; all rows
adoption-pending scratch; verdicts NOT consumed; WIN/LOSS
adjudication is chain-owner only. check.py / build.py not run (no
repo checkout in sandbox; n11-lane convention). User's computer
unreachable (scheduled task run).

## Next resume

- Collect the three drivers' states (deaths/timeouts are
  experimental facts; reclaim via claim then relaunch).
- r2499==r2560 mutual pair closure check when both rows are
  measured.
- Lane completion harvests belong to lane-owning sessions
  (start-time rule); LANE*_DONE -> complete one-shot -> kit.
- Forward pins arm as lanes measure their rows (r2468==r3627,
  r2580==r3646, r7038==r2380, r2504==r3550, r2549==r7149);
  each can then be side-discharged early by the same method.
- Next 176th lane class 5596 (rows 2388-2443) has zero dup pairs
  (census kit C4): no pincheck obligations at staging.
