# n11 lane resume (30565 queue-top, 6040) and closeout-census session log

Session: 2026-12-08 ~02:55-03:00Z long-term-lane session (scheduled,
parallel-run aware). Baseline main at session start: fc66689e
(02:55:09Z). Standard 11x11 empty board UNKNOWN; 19 roots, two-stone
root {60,27}, third move {100,108}, S2 and every closure class UNKNOWN
at all times. Verdicts NOT consumed; all rows adoption-pending
scratch; WIN/LOSS adjudication is chain-owner only; nodes/wall_s are
df-pn bookkeeping.

## 1. Ownership claim (published BEFORE any lane work, per the 219th-kit closeout-race lesson)

This session resumes and owns the following lane drivers (relaunched
03:00Z, setsid nohup nice -n 19, deadline +3h, pins re-verified:
bin/host_bin 36542394eb3f7ab0..., third/third_impl.js
08ea958ff59c3234..., probe worklist 202992f5434aeeaa...):

- class-30565 lane (160th, queue-top, r1071-r1074 remaining at
  relaunch, 4 rows to closeout)
- class-6040 lane (173rd, rank 2, r1769-r1780 remaining at relaunch,
  12 rows; r1769 was mid-30M-escalation and re-escalated)

It will assemble/consolidate/publish these lanes' kits when they
complete (host ordinal re-checked against main immediately before
each push). Other sessions should treat these two lanes as owned and
not relaunch their drivers.

NOT owned by this session (left to their current owners):
- class-11490 lane (168th): a parallel session's driver was alive and
  progressing at 02:57Z (r1493).
- class-22637 lane (210th): found dead at r2027 (last write 02:55:12Z,
  killed by the ~02:55Z reset wave); NOT relaunched by this session to
  avoid colliding with the fc66689e session's stated monitoring plan.
  Any session may claim it via a repo commit.
- class-25835 (156th), class-11641 (174th), class-16513 (209th):
  dead, unclaimed by this session.

## 2. State found at session start (02:55-02:59Z)

- All drivers from the previous session generation were dead (loadavg
  0.10; no lane processes in /proc). 22637 died mid-r2027 pass 3
  (pp1/pp2 complete), 6040 died mid-r1769 30M pass 3, 30565 died
  mid-r1071, 25835 died after r1002 (r1002.done exists), 11641 died
  mid-r1822.
- 219th host kit (class-23960 segment 2056-2110) already published and
  independently re-parsed (ALL PASS) by the previous session;
  LANE23960_DONE 02:39:20Z. Class 23960 closeout is expected to be
  confirmed by the next coverage census (row-secured 29th).
- Dup group [968, 2099] is expected to close in the next ledger run
  (r2099 measured node-exact vs the 154th lane's r968).

## 3. Plan

1. Monitor 30565 to closeout (4 rows), then assemble -> consolidate ->
   kit -> publish (ordinal re-check; expected 220th).
2. Fresh coverage census gather after the 30565 closeout; ledger v2 +
   class-planner re-run (pinned scripts); publish census kit
   (no host ordinal, per census precedent).
3. Continue 6040 as far as the session lifetime allows; leave
   resumable state for the next session.

Incidents, corrections and final numbers will be appended below as
they happen.

## 4. Census kit published (61283d51) + concurrent-rewrite incident (repair in progress)

The 23960-closeout coverage census kit was published at
`research/experiments/n11-coverage-census-23960-closeout-20261208/`
(61283d51, 14 files): class 23960 row+key-secured (29th), dup group
[968,2099] closed node-exact (12th closed group, FAIL 0), row-secured
29 == key-secured 29, free cross-class completions 0, measured keys
1,747/59,962, fresh closeout queue.

**Incident (honest record, repair in progress):** between this
session's snapshot split (~03:15Z) and its push (~03:16Z), a parallel
session rewrote the kit's working directory twice (a fresh re-gather
+ re-split of the snapshot, and earlier a mid-gather revert of the
snapshot/progress files that destroyed this session's first complete
gather). The shared knowledge volume's cross-sandbox replication is
eventually consistent: the parallel session's 03:16Z snapshot is
MISSING this session's own 30565 r1071/r1072 done markers (written
03:10-03:12Z, present in this session's 03:13-03:15Z gather) while
carrying newer 22637 rows. Consequence: the published parts (6,988
lines, the parallel session's snapshot) do not match the published
MANIFEST pins (this session's 6,984-line split) nor the published
outputs (computed from the 6,984-line snapshot) — the same
stale-pin defect class as the 213th kit (ad42cc24). Repair: after the
30565 closeout (imminent: r1073 third in flight, r1074 last), this
session will do one final clean gather from its own (most current)
view, re-run both scripts, and push a fully consistent repair of
README/MANIFEST/parts/outputs, disclosing the incident in the kit
README.

## 5. Ownership claim: class-11490 lane (168th) — this session

The 11490 lane's driver (relaunched by an earlier session at 02:13Z)
has been silent since 03:09:04Z (r1503 START, no further writes; ~10
min) and is presumed dead with the session that owned it. The lane is
UNCLAIMED (the fc66689e and 218kit-reparse sessions did not claim it)
and is the closeout queue's #2 with only 3 rows remaining
(r1503-r1505). THIS SESSION CLAIMS the 11490 lane and will relaunch
its driver (setsid, resume-safe, pins re-verified) as soon as its own
30565 driver completes (core budget: 2). Other sessions should not
relaunch 11490.

## 6. Final results and publications (this session, closeout edition)

- **30565 closeout + 220th host kit**: LANE30565_DONE 03:25:20Z;
  53/53 rows, WIN 47 / LOSS 6 [1024,1029,1032,1041,1065,1067] /
  INDET 0, two-impl 53/53, BAD=0, gate 30M escalations 12 rows, gate
  node sum 572,021,099 / third 674,105,991, k18cal exact. Kit
  published in 3 commits (f077d036 core / 05186f40 inputs / b7f95b0a
  outputs), 69 files, fetch-back 69/69 git blob sha1 exact.
- **Census repair (444e6e2a)**: consistent edition of 61283d51 after
  the concurrent-rewrite incident (section 4); one final clean gather,
  both scripts re-run, all PASS node-exact, FAIL 0. Class 23960
  row+key-secured (29th), class 30565 row+key-secured (30th), dup
  groups [968,2099] and [945,2040] closed (13 closed groups total),
  row-secured 30 == key-secured 30, free cross-class completions 0,
  measured keys 1,762/59,962. Closeout queue after the census:
  11490(2) > 6040(10) > 22637(12) > 11641(15) > 25835(19) > 34912(48).
- **11490 closeout + 222nd host kit**: this session relaunched the
  dead lane's final driver generation 03:26:16Z (SKIP guards verified;
  6 generations total in the lane log, 76 SKIP lines, no
  duplicate-driver incident). LANE11490_DONE 03:37:02Z; 55/55 rows,
  WIN 4 [1452,1480,1485,1502] / LOSS 51 / INDET 0, two-impl 55/55,
  BAD=0; gate 30M escalation 1 row (r1485 WIN(1) @21,067,372); third
  pairs at 30M cap 2 rows (r1462 LOSS(2) @16,566,437; r1485 WIN(1)
  @25,139,066); gate node sum 301,874,962 / third 350,321,177; k18cal
  exact. Kit published in 3 commits (61f25723 core / 1b52a07a inputs /
  22be74c7 outputs), 71 files, fetch-back 71/71 git blob sha1 exact.
  Class 11490 becomes the 31st secured class pending the next
  census machine-confirmation (bookkeeping only; verdicts NOT
  consumed).
- **Ordinal record (honest)**: at the 222nd push (03:40:48-03:41:08Z)
  the published ordinals were the 219th, this session's 220th, and two
  parallel kits both labeled 221st (9a700df3 third-60M battery,
  32e8738d r2023 100M battery); 222nd was the next free number above
  the highest published. AFTER the 222nd push the parallel session
  published a THIRD kit labeled 221st (e28de25b, r1816 100M battery,
  03:43:17Z) - that ordinal collision is on the parallel side and is
  disclosed here; this session's 222nd remains valid.
- **11641 lane**: claimed and relaunched by the parallel session
  (d5a651b5, 03:44:30Z); this session does not touch it.
- **6040 lane (this session, ongoing)**: r1771 WIN(1) gate @17,242,513
  (30M) / third @20,555,951; r1772 LOSS(2) @6,283,616 / third
  @7,262,990; r1773 LOSS(2) @20,213,965 (30M) / third @23,992,052;
  r1774 in flight (30M escalation) at 03:50Z. Driver alive and
  resume-safe; left running for the next session generation.
- Standard 11x11 empty board: **UNKNOWN** at session end. 19 roots,
  two-stone root {60,27}, third move {100,108}, S2 and every closure
  class UNKNOWN. No verdict consumed anywhere in this session.

## 7. Ownership claim: class-34912 lane (166th prep, nominal) — this session

After the 11490 closeout, the closeout queue's next UNOWNED item is
class 34912 (48 rows remaining; 22637 is parallel-owned, 11641 and
25835 were claimed+relaunched by the parallel session at 03:44Z,
6040 is this session's and still running). The 34912 lane
(rows 1342-1395, 54 total, 6 fully done r1342-r1347) has been dead
since 2026-12-07 ~21:03Z (r1348 START logged, no completion; killed
by an environment-reset wave) and is UNCLAIMED by any session (repo
log + latest main checked 03:52Z). THIS SESSION CLAIMS the 34912 lane
and relaunches its driver (setsid nohup nice -n 19, deadline +3h,
pins re-verified: bin/host_bin 36542394eb3f7ab0..., third_impl.js
08ea958ff59c3234..., probe worklist 202992f5434aeeaa...;
resume-safe SKIP guard on .done/.third.done and per-pass
"# replay_done"). Other sessions should not relaunch 34912.
Standard 11x11 remains UNKNOWN; verdicts NOT consumed.

## 8. Coverage census 11490-closeout published (aa6fd033) + reset incident

- Fresh union census re-run (byte-identical scripts, new 7,212-line
  snapshot over 29 dirs, taken 03:54-04:03Z after the 11490
  closeout): **class 11490 machine-confirmed as the 31st
  row+key-secured class** (55/55 rows, 55/55 keys; previous census:
  30 secured, 11490 at 2 remaining). row-secured 31 == key-secured
  31; free cross-class coverage 0; measured keys 1,782/59,962;
  same-row gate true conflicts 0; closed dup groups 14 (new: [2047,
  2086], class 22637, measured by the parallel-owned lane), all PASS
  node-exact, FAIL 0. Closeout queue: 22637(1) > 6040(6) > 11641(13)
  > 25835(19) > 34912(47) > 5160(50) > 23966(51). Kit published as
  research/experiments/n11-coverage-census-11490-closeout-20261208/
  (aa6fd033, 14 files, fetch-back 14/14 git blob sha1 exact,
  determinism re-run all 5 outputs byte-identical).
- Gather incident (honest record): first gather invocation died in
  a remote-command infrastructure failure after 6 dirs (resumable
  script, writes persisted); the resumed invocation hit the 290s
  wall limit at 22/29 dirs, which reset the sandbox and killed BOTH
  lane drivers (6040 mid r1774 third pair, 34912 mid r1348 third
  pair). Both relaunched 04:01:28Z resume-safe (SKIP guards
  confirmed, partial passes restart from scratch by design, no
  measurement loss). Final 7 dirs gathered under a timeout-140
  wrapper with no further reset. Lesson: long knowledge-mount
  passes must run under an explicit inner 'timeout' so the outer
  bash call returns before the environment reset kills drivers.
- Lane state at 04:05Z: 6040 driver alive (r1774 WIN(1) gate
  @16,696,491 30M resolved before the reset; third pair re-running),
  34912 driver alive (r1348 gate WIN(1) @10,087,660 before the
  reset; third pair re-running). 11x11 UNKNOWN; verdicts NOT
  consumed.

## 9. 6040 closeout + 223rd host kit (LANE6040_DONE 04:37:58Z)

- The 6040 lane completed its full segment r1726-r1780 under this
  session's ownership (final rows r1771-r1780 driven across two
  generations, including the 04:01:28Z post-reset relaunch).
  55/55 rows measured: **33 WIN / 21 LOSS / 1 INDET [r1764]**.
  r1764 is gate-indef-30m (gate 4/4 node-exact INDET at 30M, third
  A/B INDET at 30M) - the r2023/r1816 100M-battery class; left for a
  future battery, verdict NOT consumed. Two-implementation agreement
  54/54 on the decisive rows; assembler BAD=0; 14 gate-30M
  escalations; 21 third pairs at the 30M cap, all node-identical;
  gate node sum 630,041,861 / third 707,993,243; k18cal exact
  (gate 88,0,15000000,2,2794769; third prefix
  third,k18cal,5,88,88,2,3206199,1825665). Cross-segment duplicate
  r1751=r1703 (the only one) is already a closed PASS node-exact
  group in the aa6fd033 census. 16 driver generations, 483 SKIP
  lines, one resolved duplicate-driver incident (02:55-03:05Z,
  recorded 07a80f3b/0decb581).
- Kit published as the **223rd host**
  (research/experiments/n11-class6040-segment-1726-1780-battery-
  two-hundred-twenty-third-host/): 688b60a1 core / c59a091c inputs
  / 8af87a6e outputs, 71 files, fetch-back 71/71 git blob sha1
  exact. Ordinal re-checked before push (highest published: this
  session's 222nd; the parallel 221st triple collision is
  disclosed; 223rd next free).
- Class 6040 becomes the 32nd secured class pending the next
  census machine-confirmation (bookkeeping only; verdicts NOT
  consumed). r1764 remains the lane's only open measurement
  question.
- 34912 lane (this session's, claimed b4915a30): alive and
  progressing at 04:40Z (r1348-r1355 measured, all WIN(1) so far;
  ~40 rows remaining; left running for the next session
  generation, deadline +3h from 04:01Z relaunch).
- Corroboration: a parallel session independently re-parsed the
  aa6fd033 census kit - all 5 outputs byte-identical (9c461712).
- Standard 11x11 empty board: **UNKNOWN**. 19 roots, two-stone root
  {60,27}, third move {100,108}, S2 and every closure class
  UNKNOWN. No verdict consumed anywhere in this session.

## 10. Claim: r1764 100M battery (class-6040 gate-indef-30m row) — this session

The 6040 closeout (section 9) leaves exactly one open measurement
question: r1764 (key 1155314059088756736:128, legal 96), gate 4/4
node-exact INDET at 30M and third A/B INDET at 30M - the same
gate-indef-30m class resolved by the r2023/r1816 100M batteries
(parallel session). No session has claimed an r1764 battery (latest
main checked). THIS SESSION CLAIMS the r1764 exploratory 100M
battery (gate 4 fresh-cold passes @100M node-exact, then third A/B
pair @100M node-identical; 4/4 INDET at 100M -> recorded
indef-100m, no further escalation; resume-safe replay_done/skip
guards; verdicts NOT consumed) and launches it now. Other sessions
should not start an r1764 battery.
