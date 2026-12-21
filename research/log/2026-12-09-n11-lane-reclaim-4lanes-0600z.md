# n11 lane reclaim x4 (BEFORE relaunch): 34197 / 15601 / 5160 / 14171 owner session env-death (~05:41-05:43Z)

Session: 2026-12-09 ~06:00Z long-term-lane session (third party to the
4-lane owner lineage bf55f70a / e6d64e85 / 6552ebd5 / b25f27ab /
53ea773e / 9e0bbc8b / a2e3c48c / c2afcfe4 (04:56:24Z reclaim+relaunch,
deadline 06:56Z); the same session already published the r2770 battery
closure kit 302e4d70 05:24:23Z, its last commit; this session does not
consume verdicts).

## Owner death evidence (all timestamps UTC, from on-disk logs)

- Owner last commit 302e4d70 05:24:23Z (r2770 host kit). No owner
  commit since; main re-fetched at ~05:59Z before this push (later
  commits 76422381..5e056331 05:25-05:30Z are the parallel s11 lane
  session's K-item publications, different file paths, no overlap).
- Per-stream last writes, then silence with each stream's NEXT
  expected artifact absent (historical per-pass cadence 3-8 min; 30M
  passes 7-10 min):
  - 34197 lane: 05:43:38 r3058.15000000.pp1.out (partial, no
    replay_done marker - mid-pass at death; log last line 05:43:23
    START r3058). pp2 never created (16+ min absent at claim time).
  - 14171 lane: 05:40:39 r2774.30000000.pp1.out (partial, mid-pass;
    log last line 05:36:46 "r2774 15M 4/4 INDET -> 30M escalation").
    pp2 never created (18+ min absent).
  - 15601 lane: 05:40:52 r2820.done + log (gate 4/4 LOSS(2)
    @9,749,448 @15M). The third pair starts immediately after;
    r2820.third.A.15000000 never created (18+ min absent).
  - 5160 lane: 05:41:26 log "r1429 15M 4/4 INDET -> 30M
    escalation". r1429.30000000.pp1.out never created (17+ min
    absent).
- At 05:58Z all 4 streams had been silent 15-18 min with every next
  obligated artifact absent. Deaths staggered 05:40:39-05:43:38,
  consistent with the fleet's recurring progressive env-death
  teardown pattern (waves documented at ~02:37, ~02:55, ~03:36,
  ~04:52Z today).

## In-flight states disclosed (resume-safe, no data loss)

- 34197: r3058 gate pp1 partial (no replay_done -> re-run fresh-cold;
  nothing else in flight).
- 14171: r2774 15M gate 4/4 INDET (pp1-4 complete with replay_done ->
  SKIP guards preserve; escalation re-derived from the complete .out
  files), 30M pp1 partial (re-run fresh-cold).
- 15601: r2820 gate closed @15M (r2820.done "2 9749448 15000000"),
  third pair pending (fresh).
- 5160: r1429 15M gate 4/4 INDET (pp1-4 complete with replay_done ->
  preserved), 30M escalation pending (fresh).

## Unpublished closed rows (on-disk machine-checked .done/.third.done
+ lane-log cross-check; to be picked up by the next owner kit
publication; the c2afcfe4 claim already disclosed r3053/r3054/r3055,
r2818, r1426/r1427, r2772; r2770/r2809 batteries are published kits)

- 34197: r3056 LOSS(2) two-impl @15M (gate 4/4 node-exact @5,233,868
  + third pair node-identical @6,071,8999, closed 05:33:20);
  r3057 WIN(1) two-impl @15M (gate 4/4 @8,282,404 + third pair
  @9,614,749, closed 05:43:21).
- 15601: r2819 LOSS(2) two-impl @15M (gate 4/4 @6,815,168 + third
  pair @7,936,014, closed 05:34:36).
- 5160: r1428 LOSS(2) two-impl @15M (gate 4/4 @9,360,677 + third
  pair @10,883,933, closed 05:31:18).
- 14171: r2773 gate-decided WIN(1) @30M (@25,271,613, r2773.done "1
  25271613 30000000") + third A runlimit:cap @30M (r2773.third.done
  "0 30000001 30000000 indef") - the "gate-decided, third-INDET"
  pending pattern; a third-only higher-cap pair battery is the
  closure candidate, protocol per chain owner.

## Pins (verified on all 4 lane mounts at 05:58-05:59Z, before relaunch)

- host_bin sha256 36542394eb3f7ab0, third_impl.js 08ea958ff59c3234,
  probe-worklist.csv 202992f5434aeaa, k18.input.csv 40a6aa78aa4eb769
  - 4/4 identical on all 4 lanes and identical to the fleet pins
  (same values as the c2afcfe4 claim and the 14161 reclaim claim
  2512d795).
- bash -n OK on lane34197.sh / lane14171.sh / lane15601.sh /
  lane5160.sh.

## Relaunch plan (immediately after this claim commit)

- 4 lane drivers relaunched nice -n 19 (setsid nohup, absolute
  paths), deadline epoch 1796805660 (08:41Z), DEADLINE_STOP
  resume-safe; per-pass replay_done SKIP guards and .done row skips
  preserve every completed pass listed above.
- The 14161 lane (this session's earlier reclaim, claim 2512d795,
  relaunched 05:34Z, deadline 08:41Z) keeps running under its own
  claim; fleet = 5 node streams, the historical concurrency.
- Progress after relaunch is to be collected by a later session;
  launching long jobs is not by themselves results.

Verdicts are NOT consumed here. All rows remain adoption-pending
scratch; WIN/LOSS above are df-pn bookkeeping on probe rows, not 11x11
results. Standard 11x11 empty board remains UNKNOWN.

(check.py/build.py not run; no repo checkout; computer unreachable.)
