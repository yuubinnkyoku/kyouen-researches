# n11 session log: 16008 lane claim+launch, r1764 100M battery reclaim+completion, 225th kit — 2026-12-08 ~08:47Z long-term-lane session

Standard 11x11 empty board: **UNKNOWN** at all times. 19 roots,
two-stone root {60,27}, third move {100,108}, S2 and every closure
class are UNKNOWN. No verdict consumed anywhere; all rows
adoption-pending scratch; WIN/LOSS adjudication belongs to the chain
owner; nodes/wall_s are df-pn bookkeeping. check.py/build.py not run
(no repo checkout in sandbox; n11-lane convention).

## 1. class-16008 lane claim + launch (this session)

- Latest main + AGENTS.md + knowledge README checked at 08:47Z; no
  prior 16008 claim (only "left unclaimed" notes 94ebb3ce/ecb06b17).
  Claim pushed BEFORE launch: dc76fe31
  (research/log/2026-12-08-n11-lane-claim-16008.md) + mount claim
  file _claim-16008-20261208.md.
- Pins re-verified before launch (sha256): host_bin 36542394...,
  third_impl.js 08ea958f..., probe-worklist.csv 202992f5...,
  k18.input.csv 40a6aa78... (all fleet pins). Segment re-verified:
  55/55 rows class 16008 (rows 1616-1670), boundary rows
  1615=15453 / 1671=5535, dupkeys intra 0 / cross vs 1..1615 = 0
  (string-compared awk re-run).
- Launch 08:48:42Z (LANE16008_START pid=461, deadline
  1796730522 = 11:48:42Z, setsid nohup nice -n 19). k18cal PASS
  08:49:06 (gate 88,0,15000000,2,2794769; third prefix
  third,k18cal,5,88,88,2,3206199,1825665). Fleet total 3 CPU-bound
  drivers (14743 + 15453 owned and driven by the 08:44Z parallel
  session, untouched by this session), within the <= ~4 cap.
- Progress at 09:03Z: r1616-r1620 complete (r1618 WIN(1) gate
  @10,222,240 15M 4/4 node-exact + third pair node-identical; r1616,
  r1617, r1619, r1620 LOSS(2)), r1621 gate 15M 4/4 INDET -> 30M
  escalation in flight. Partial assembler run on completed rows:
  BAD=0 for all completed rows (the only BAD is the in-flight r1621
  30M-escalation, by design of the final assembler). Pace ~2-3
  min/row; ~50 rows remaining at log time; the lane will outlive
  this session's sandbox window — resume-safe relaunch procedure in
  the lane README (SKIP/replay_done guards verified in the log).

## 2. r1764 100M battery: reclaim, third-pair completion, 225th kit

- Background: the ~04:46Z session claimed the r1764 exploratory
  100M battery (class-6040 gate-indef-30m row; claim fcef6d43) and
  completed the gate battery 04:57:22Z (4/4 fresh-cold node-exact,
  result=2, nodes=32,167,265 @100M), then died before the claimed
  protocol's third A/B pair. Still incomplete/unpublished 4h later.
- This session reclaimed (65b0a395 pushed BEFORE relaunch; pins
  re-verified 08:53Z; stale third.A absence pre-verified per the
  r1508 lesson) and relaunched the pinned battery100m.sh 08:51:18Z
  (gate SKIP via r1764.done — resume-safe handoff recorded in the
  driver log).
- **Third A/B pair @100M completed 09:00:18Z: node-identical
  (fields 1-8,10-), result=2, nodes=38,728,057, status clean**
  (wallS A 266.69 / B 268.00; quads=95670, ttOverwrites=34,533,753,
  memoPower=22). Two-implementation agreement: gate result=2
  @32,167,265 vs third result=2 @38,728,057 (node counts differ
  across implementations as expected; agreement is on the result).
- **Kit published as the 225th host**
  (research/experiments/n11-indef100m-battery-class6040-r1764-two-
  hundred-twenty-fifth-host/, 19 files, commit dcb49c44; ordinal
  re-checked before push: highest published 224th, no 225th in
  latest main). Kit verify script V1-V8 ALL PASS (calibration
  exactness, gate node-exactness with key agreement, third A/B
  node-identity, two-implementation agreement, input CSV
  well-formedness, driver-log consistency across both generations
  joined by the SKIP line, lane 15M/30M INDET reference records).
  **Fetch-back 19/19 git blob sha1 exact** (banner SHA vs local
  printf 'blob %d\0' construction). MANIFEST-sha256 pins 18 files.
- Scoped bookkeeping: with r2023 (result=2) and r1816 (result=1),
  every gate-indef-30m row measured and published as of the 0600Z
  census now has a decisive 100M escalation. In-flight lanes may
  produce NEW gate-indef-30m rows; 15453's r1564 is a known
  corroboration-gap candidate (gate result=1 @26,023,001 @30M, third
  A INDET runlimit:cap @30M — records re-verified read-only this
  session; third-60M battery candidate at that lane's closeout,
  owner session's call, NOT covered by this kit).

## 3. Coordination notes for the next sessions

- 14743 (deadline 10:30:07Z) and 15453 (deadline 10:38:36Z) remain
  owned by the 08:44Z parallel session; both drivers alive and
  progressing at 09:03Z (14743 ~26/55 rows incl. 2 WIN; 15453
  ~11/55 incl. 4 WIN). Do not relaunch while their shared-log START
  lines are fresh.
- 16008 lane: after LANE16008_DONE, assemble (BAD must be 0) ->
  consolidate -> README -> MANIFEST -> log -> push -> fetch-back;
  host ordinal re-check via list_commits before push ("171st" is a
  nominal label only).
- Closeout queue (0600Z census, machine-verified): rank 27 next
  after 16008 = class 1016 (55 keys, 0 measured), then 6203, 9001.
  Their rows are OUTSIDE the staged active worklist window (empty
  next_rows_active_window), so a class-1016 lane needs a fresh
  staging derivation from the census class-planner before any
  launch; no pre-staged kit exists yet.

## Epistemic state (repeat)

11x11 UNKNOWN. Verdicts NOT consumed. All rows adoption-pending
scratch. WIN/LOSS adjudication is chain-owner only.

---

# n11 session log addendum: env-reset incident + 16008 relaunch, class-1016 lane staged (rank 27) — ~09:15Z

## 1. Environment reset incident (honest record) + recovery

- 09:06-09:07Z: a targeted-but-too-broad `grep -rl` over a legacy
  lane staging directory on the knowledge mount hit the 120s bash cap
  and reset this session's sandbox, killing the 16008 driver mid
  (r1621 third pair, after its 30M gate battery had completed:
  result=1 @20,329,998 4/4 node-exact, 09:06:15Z). This re-committed
  the KNOWN hazard ("no wide find/grep over lane outputs on the
  mount", 5535-lane lesson, 156th-session lesson). No measurement was
  lost: all raw outputs live on the persistent mount and the driver
  is resume-safe.
- 09:08:06Z: relaunch (LANE16008_START, deadline +3h). SKIP guards
  verified in the log: r1616-r1620 SKIP (done) lines, r1621 resumed
  (gate SKIP via .done, third pair re-running). Fleet: 3 drivers
  (this session's 16008 + the 08:44Z session's 14743/15453).
- Correction of the pre-addendum text: the class-1016 rows ARE in
  the pinned worklist (rows 2166-2220; the closeout queue's empty
  next_rows_active_window reflects the queue's active-window
  definition, not worklist absence). Section 3's "needs a fresh
  staging derivation" was completed by this session (below).

## 2. class-1016 lane staged (PREPARED, NOT STARTED)

- Closeout queue rank 27 (0600Z census, machine-verified
  class-planner: 55 rows, first_row 2166, last_row 2220, 0 measured).
  Staged at `_n11-172nd-class1016-lane/` (nominal 172nd; ordinal
  re-check at publish). Mount-prep only, no launch, no repo claim —
  the launch decision belongs to a future session per the claim
  protocol.
- Machine-checked at prep (09:05-09:10Z): pins identical to the fleet
  (host_bin 36542394..., third_impl 08ea958f..., worklist
  202992f5..., k18 40a6aa78..., all cmp-verified copies); 55/55 rows
  class 1016; boundary rows 2165=23966 / 2221=6203; dupkeys
  (string-compared, awk + independent python dict): intra 0,
  backward vs 1..2165 = 0, **forward vs 2221..63758 = 12**
  (r2173=r24342, r2175=r40913, r2183=r18695, r2186=r56685,
  r2188=r41116, r2191=r13027, r2197=r12655, r2198=r44971,
  r2199=r28821, r2201=r9555, r2207=r17434, r2209=r18064; all 12
  partners UNMEASURED per the 0600Z census ledger, so no current pin
  obligations); facts-vs-input 55/55; legal range 84..104; 28 rows
  with hi=0 keys (routine — the published 5535 lane has 25, verified
  at prep); scripts adapted by ordered replacement (bash -n OK, py
  syntax OK, stale-token sweep clean, dry-runs: assemble 55 pending
  BAD=0, consolidate 0 rows); dry-run artifacts removed, output/
  pristine.
- Full details in the lane README on the mount.

## Epistemic state

11x11 UNKNOWN. Verdicts NOT consumed. All rows adoption-pending
scratch. WIN/LOSS adjudication is chain-owner only.

---

# n11 session log addendum 2: class-6203 lane also staged (rank 28) — ~09:20Z

## class-6203 lane staged (PREPARED, NOT STARTED)

- Closeout queue rank 28 (0600Z census class-planner: 55 rows,
  first_row 2221, last_row 2275, 0 measured). Staged at
  `_n11-173rd-class6203-lane/` (nominal 173rd). Mount-prep only, no
  launch, no repo claim.
- Machine-checked at prep (~09:10-09:15Z): pins identical to the
  fleet (cmp-verified copies); 55/55 rows class 6203; boundary rows
  2220=1016 / 2276=4137; dupkeys (string-compared, awk + independent
  python dict): intra 0, backward vs 1..2220 = 0, **forward vs
  2276..63758 = 11** (r2224=r49758, r2228=r18382, r2231=r30513,
  r2234=r11371, r2241=r10856, r2244=r39868, r2245=r13404,
  r2255=r39956, r2260=r55470, r2262=r34849, r2275=r17691; all 11
  partners UNMEASURED per the 0600Z census ledger; partner classes
  3560/14497/4255/11941/5087/5258/9176/6037/6197/6200/11038);
  facts-vs-input 55/55; legal range 80..104; 0 hi=0 rows; scripts
  adapted (bash -n OK, py syntax OK, stale sweep clean, dry-runs:
  assemble 55 pending BAD=0, consolidate 0 rows); output/ pristine.
- The 1016 lane README additionally records the 12 forward-dup
  partner classes (919/1018/14767/1026/1030/7486/6503/1054/1044/
  4364/9463/12225) for coordination.
- 16008 lane progress at 09:10Z: 6 full rows (r1616-r1621; WIN
  r1618 @10,222,240 15M and r1621 @20,329,998 30M escalation, both
  with third-pair agreement; LOSS x4), r1622 in flight.

11x11 UNKNOWN. Verdicts NOT consumed. All rows adoption-pending
scratch. WIN/LOSS adjudication is chain-owner only.

---

# n11 session log addendum 3: forward-dup disclosure for the three active lanes — ~09:20Z

Same ~08:47Z session. Forward-dup sweep (string-compared, awk) of the
three active lane segments vs all later worklist rows, with each
partner checked against the 0600Z census measured-rows ledger:

- **16008 (rows 1616-1670, this session's lane)**: 11 forward dups —
  r1623=r21098, r1632=r8793, r1641=r16820, r1646=r16510,
  r1647=r43320, r1654=r57155, r1663=r8855, r1666=r21289,
  r1668=r21162, r1669=r8558, r1670=r15161. All 11 partners
  UNMEASURED -> no current pin obligations. Recorded in the lane
  README (mount).
- **15453 (rows 1561-1615, 08:44Z session's lane — recorded here for
  its owner, lane dir untouched)**: 11 forward dups —
  r1568=r9147, r1578=r22674, r1584=r17006, r1591=r19965,
  r1592=r35229, r1600=r48688, r1608=r22801, r1611=r22737,
  r1613=r9030, r1614=r20217, r1615=r15030. All UNMEASURED.
- **14743 (rows 1506-1560, 08:44Z session's lane — recorded here for
  its owner, lane dir untouched)**: 6 forward dups —
  r1511=r17382, r1512=r13013, r1514=r18015, r1515=r3087,
  r1519=r47880, r1536=r49025. All UNMEASURED.
- Mechanism: whichever side of a pair is measured first creates a
  node-exact reproduction obligation for the other at its own
  assembly (213th-kit r1717=r1895 precedent). No obligations exist
  now; closeout READMEs of these lanes should carry these lists.
- 16008 progress at 09:12Z: 6 full rows (WIN r1618 @10,222,240 15M,
  WIN r1621 @20,329,998 30M escalation + third @24,110,131; LOSS x4),
  r1622 gate done LOSS @12,585,645, third in flight.

11x11 UNKNOWN. Verdicts NOT consumed. All rows adoption-pending
scratch. WIN/LOSS adjudication is chain-owner only.
