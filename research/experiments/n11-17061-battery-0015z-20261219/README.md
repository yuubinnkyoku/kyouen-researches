# n11 class-17061 battery (0015z+1900z+2140z, 2026-12-19): COMPLETE — halted
# at the first WIN child (stop-at-first-WIN protocol): 10/56 unknown cost
# children measured, 9 LOSS(2) two-impl + WIN child 547154 two-impl -> class
# 17061 excluded_now candidate under measurement adoption (adoption-pending;
# verdicts NOT consumed)

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** All rows adoption-pending scratch; WIN/LOSS
  adjudication chain-owner only. Nothing here is a class-level closure yet.
- check.py / build.py not run (no repo checkout; n11-lane convention).
  PC unreachable (scheduled task).

## What this is

Direct measurement of the unknown cost children of class 17061 (viable_rank
12 under ifadopted_r6/r6w, unknown_now 56, groups_served 4) — the
highest-priority UNCLAIMED item of the r6 fail-closed queue after the
WIN-excluded 5343/13342/15601/5473/16957/11566/11602 (11566 at the FIRST
key, 2315z; 11602 at the 13th key, 2330z), 8816 (r6w-excluded), and the
in-flight 3392 (2050z+2335z) / 6547 (1915z+2230z) / 25487+26776 (2010z) /
9211 (2130z). Claim pushed before the battery
(`research/claims/2026-12-19-0015z-17061-battery-claim.md`, commit 40d17a1f).

Targets: the 56 worklist rows of
`n11-next-bracket-r6-worklist-1700z-20261218` (next-bracket-children-r6-u56.csv,
sha256 a32ab854c826b918f8f6d2c216ee929d56fcb7dd878a8556bc82e03e06458a38)
where serves_classes contains 17061. All 56 keys are serves_count 1 (no
dual-service keys); machine cross-checked at staging against the published
key files of every in-flight battery (3392/6547/9211/25487/26776): overlap 0.
Worklist priorities 721..1073, mean legal 93.3 (min 76, max 102).

## Snapshot-1 results (00:15-00:49Z, 5 keys, all LOSS(2) two-impl)

`output/costchild-verdict-17061.csv` (gate node-exact each; third A/B
pair-identical each; nodes gate/third):

- 511351 1170935903116329024:68 legal 95 @5,939,262 / @6,889,167
- 536316 1170935903116329024:72 legal 97 @5,913,796 / @7,033,932
- 550003 1170935903116329024:80 legal 96 @13,046,932 / third @15,174,709
  **at 30M** (see the protocol note below)
- 557007 1170935903116329024:96 legal 91 @5,434,501 / @6,341,116
- 507630 1170935903116329024:8256 legal 101 — 15M 4/4 INDET -> 30M 4/4 LOSS
  @22,772,136 / third @27,773,420

All legal probes matched the worklist legal (fail-closed, 0 mismatches).

## Protocol note: first lane occurrence of "third INDET at the gate's
resolving cap" (550003)

Key 550003: gate 4/4 fresh-cold passes @15M node-exact LOSS @13,046,932 —
but the pinned third implementation hit the 15M cap INDET
(`runlimit:cap`, 15,000,001 nodes, A/B node-identical). The third search
order needs ~16% more nodes than the gate on this key, exceeding the cap
the gate resolved under. Handling (disclosed, append-only raw keeps BOTH
pairs): the third A/B pair was re-run at 30M (`A30`/`B30` rows in
raw-third.txt), resolving LOSS @15,174,709 node-identical — two-impl
confirmed (gate@15M + third@30M). The verdict CSV records third_cap=30000000
for this key. The published drivers (9211/3392/6545/11602/17061) do not
escalate the third independently of the gate; later sessions resuming this
or other batteries should re-check third rows for `runlimit:cap` at the
resolving cap (build_verdict_17061.py does this mechanically and flags
such rows with a NOTE).

## Bank status (adoption-pending)

17061: **5/56 banked, 0 WIN children so far**. If all 56 keys measure
LOSS, 17061 becomes a free-closure candidate under ifadopted_r6. Any WIN ->
excluded_now (stop-at-first-WIN halt).

## Resume

- (snapshot-1 era; superseded by snapshot 2 below) 51 unknown keys
  remained; next unmeasured: 533963 (key string/legal as corrected in the
  snapshot-2 disclosures). The driver
  `scripts/measure_17061.sh` is resume-safe (per-key done markers;
  per-pass skip); run in foreground slices with a wall budget. Partial
  snapshots are publishable as-is.
- k18cal START bracket reproduced both pins byte-exactly at 00:15Z (gate
  `88,0,15000000,2,2794769` 2 passes; third
  `third,k18cal,5,88,88,2,3206199,1825665`, ttOverwrites=66792). The END
  bracket runs when the battery completes (or manually at a
  stop-at-first-WIN halt — the 2315z/2330z lesson about the driver's
  END-block gap is recorded).
- Engine pins and keys file are in the kit; verify shas before resuming.
- Mid-session environment reset disclosed: the local staging of this
  battery was rebuilt from the published 2330z 11602 kit (8bc9fe8b) after
  the reset wiped /home/user/work; both engine pins re-verified byte-exact
  before any measurement. The 2315z/2330z kits were already published +
  fetch-back verified before the reset, so nothing was lost.

## Snapshot-2 results (1900z resume, 2 new keys, all LOSS(2) two-impl)

Resume claim pushed before any measurement
(`research/claims/2026-12-19-1900z-17061-resume-claim.md`, commit 99deda8b);
audit-first re-parse of the published raw (24 gate rows / 5 keys / 0 WIN)
done before the claim. Kit re-staged from the published kit itself, engine
sha pins verified, resume k18cal bracket re-run in the fresh environment
BEFORE measuring (raw-k18cal-resume-1900z.txt): gate pin
`88,0,15000000,2,2794769` 2 passes node-exact, third pin
`third,k18cal,5,88,88,2,3206199,1825665` node-exact (ttOverwrites=66792).
Checkpoint 1 (5dfab72c) published the 533963 result; checkpoint 2 publishes
556339 + this README/verdict-CSV update.

New rows in `output/costchild-verdict-17061.csv` (now 7 rows; gate 4/4
node-exact each; third A/B pair-identical each):

- 533963 1170935903116329024:16448 legal 100 — 15M 4/4 INDET (cap rows,
  81-82 wall_s/pass) -> 30M 4/4 LOSS @17,467,097 / third A/B @30M
  @20,056,139 pair-identical (ttOverwrites=15,861,835)
- 556339 1170935903116329024:65600 legal 94 — 15M 4/4 INDET -> 30M 4/4
  LOSS @16,972,924 / third A/B @30M @20,489,626 pair-identical

Both keys resolved via the 30M battery (the first 30M escalations of this
battery since 507630). STOP_AT_WIN never triggered.

Disclosures:
- Mid-session environment reset (Koyeb remote failure) wiped the local
  staging AFTER the first 533963 measurement but BEFORE its publication:
  the pre-reset 533963 run (gate 4/4 @15M INDET + 30M b1/b2 LOSS
  @17,467,097 + third A @20,056,139) is recorded as LOST, not as a
  result. Recovery per the 13248 convention: kit re-staged from the
  published state (byte-length + git-blob verified), engine pins
  re-verified, 533963 re-measured fresh-cold — **node-exact cross-reset
  reproduction** (gate @17,467,097 and third @20,056,139 identical
  pre/post reset; the lane's 6th such observation).
- Snapshot-1 README typo (this file, Resume section): the next-unmeasured
  key was listed as "533963 (1170935903116329024:128, legal 97)"; the
  authoritative input/keys-17061.txt row is 533963
  1170935903116329024:16448 legal 100, and the legal probe matched 100
  fail-closed. (Transcription slip only; the keys file was always
  authoritative.)

## Bank status (adoption-pending, snapshot 2)

17061: **7/56 banked, 0 WIN children so far**. 49 unknown keys remain;
next unmeasured in priority order: 503673 (1170935903116329024:16777280,
legal 100). If all 56 keys measure LOSS, 17061 becomes a free-closure
candidate under ifadopted_r6. Any WIN -> excluded_now (stop-at-first-WIN
halt).


## Snapshot-3 results (2140z resume, halt at the WIN child)

Resume claim pushed before any measurement
(`research/claims/2026-12-19-2140z-17061-resume-claim.md`, commit f8a6580b);
audit-first re-parse of the published raw (160 gate rows / 7 keys / 0 WIN)
done before the claim. Kit re-staged from the published kit itself (all 34
files git-blob-SHA verified against main; the CRLF verdict CSV corrected to
the published blob b1317f4d before any run), engine sha pins re-verified,
resume k18cal bracket run in the fresh environment BEFORE measuring
(raw-k18cal-resume-2140z.txt): gate pin `88,0,15000000,2,2794769` 2 passes
node-exact, third pin `third,k18cal,5,88,88,2,3206199,1825665` node-exact
(ttOverwrites=66792).

New rows in `output/costchild-verdict-17061.csv` (now 10 rows; gate 4/4
node-exact each; third A/B pair-identical each):

- 503673 1170935903116329024:16777280 legal 100 — LOSS(2) two-impl @15M
  (gate 4/4 @6,266,404 / third A/B @7,440,046)
- 531376 1170935903116329024:33554496 legal 101 — 15M 4/4 INDET -> 30M
  battery 4/4 LOSS @28,925,107; third A/B @30M hit the cap INDET
  (runlimit:cap, 30,000,001) -> **first lane occurrence of a third-INDET at
  a 30M resolving cap**: manual A60/B60 escalation at 60M, both LOSS(2)
  @34,879,096 pair-identical (both pairs kept append-only; verdict CSV
  records third_cap=60000000, NOTE third-INDET-at-gate-cap-escalated-60M;
  build_verdict_17061.py extended with the 60M tier this session)
- **547154 1170935903116329024:67108928 legal 94 — WIN(1) two-impl**
  (gate 4/4 fresh-cold node-exact WIN @4,027,999 @15M; third A/B
  pair-identical WIN @4,656,077, ttOverwrites=664,198) ->
  STOP_FIRST_WIN halt at 10/56 (22:20:54Z)

STOP_AT_WIN halt handling (2315z/2330z lesson): the driver's exit bypasses
its k18cal END block, so the END bracket was run manually at halt
(raw-k18cal-gate.txt / raw-k18cal-third.txt): gate pin
`88,0,15000000,2,2794769` 2 passes node-exact, third pin
`third,k18cal,5,88,88,2,3206199,1825665` node-exact. The WIN child was
independently re-verified fresh-cold (raw-reverify-547154-2140z.txt):
gate rv1 WIN @4,027,999 node-exact, third rvA/rvB WIN @4,656,077
pair-identical node-exact (wallS excluded).

All legal probes matched the worklist legal (fail-closed, 0 mismatches).
Verdict CSV 10 rows, 0 gate-vs-third verdict mismatches, 0 pair mismatches,
deterministic (two runs byte-identical, md5 a238ff951fa3b1ad75795cc49e51a247).

## Bank status (adoption-pending, final)

17061: **10/56 measured, 9 LOSS(2) two-impl + 1 WIN child (547154)
two-impl -> excluded_now candidate under measurement adoption**. The
remaining 46 keys are unmeasured (stop-at-first-WIN halt; they are
serves_count 1 class-exclusive per the u56 worklist, so no other class's
battery is affected). WIN/LOSS adjudication is chain-owner only; verdicts
are NOT consumed.
