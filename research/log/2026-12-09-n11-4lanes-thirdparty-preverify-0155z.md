# 2026-12-09 n11 long-term-lane session (~01:38-02:0xZ): 4-lane third-party preverify (153 rows BAD=0) + 34197/15601 orphan reclaim

Session plan per the standing resume points: (1) check latest main /
fleet state, (2) highest-value third-party work, (3) do not touch live
owner assets.

## Fleet state at session start (01:38Z, machine-checked)

- HEAD 402dfa23 (00:51:43Z, owner 4-lane preverify kit fix). No commits
  for ~47 min.
- The 4-lane owner lineage (04f5c9e1) is LIVE: drivers writing
  01:26-01:40Z (14161 r5783, 14168 r5887 third, 14170 r5939 third,
  14171 r2770 30M), and the r5778 third-60M battery (prereg e34920cf)
  completed its A side at 01:38:06Z: WIN(1) @34,961,532 @60M clean
  (attempt-1 had hit runlimit:wall @6,029,312 after the 00:41Z env
  reset; owner battery log discloses both). B side in flight. Not
  touched by this session; the 247th host kit is the owner's.
- Orphan lanes (all silent since the ~22:5xZ Dec-8 env-death wave,
  machine-checked): 34197 (41/56 rows, r3045 in flight), 15601 (32/56,
  r2811 in flight), 14165 (26/58), 5160 (28/55), 5746 (25/58),
  1016 (10/55), 8583 (14/58, orphan since 18:28Z).

## Work 1: 34197 + 15601 reclaim + relaunch (claim pushed BEFORE relaunch)

`research/log/2026-12-09-n11-lane-reclaim-34197-15601-0145z.md`
(commit bf55f70a, fetch-back byte-exact 3704/3704). Pre-checks: pins
4/4 fleet-identical x2 (host_bin 36542394eb..., third_impl 08ea958ff...,
worklist 202992f5434aeeaa..., k18 40a6aa78...), bash -n OK, stale raws
disclosed (r3045 15M pp1-3 replay_done + pp4 pending; r2811 gate done +
third A@15M complete result=2 @8,508,091, B pending), third-INDET status
machine-checked (34197: r3005/r3006 resolved by published batteries,
r3024 battery dir staged-but-empty, r3029 no battery; 15601: r2795/
r2802/r2809 pending), dupkey obligations listed (34197: r3054=r1174,
r3058=r1175 LOSS(2) expected; 15601: r2810=r408 measured LOSS(2)
@4,792,945, r2834=r409 pending).

Relaunched 01:41:55Z (nice 19, deadline epoch 1796794860 = 05:41Z,
DEADLINE_STOP resume-safe): 34197 resumed at r3045 (pp4 only re-run),
15601 resumed at r2811 (third B only). Progress by 01:49Z: r3045 gate
30M 4/4 WIN(1) @19,511,061 (15M was INDET -> 30M escalation, decisive);
15601 closed r2811 (LOSS(2) third @5,184,987... see lane log), r2812,
r2813 (LOSS(2) @4,471,227 + third @5,184,987), r2814 started.

## Work 2: 4-lane third-party inflight preverify kit (main work)

`research/experiments/n11-4lanes-thirdparty-preverify-0150z-20261209/`
(README + preverify_4lanes.py + 3 output files). From-scratch parser
(no code shared with the owner kit's parsers or any lane assembler),
read-only, snapshot-bounded, two full runs byte-identical (diff exit 0)
with identical 1235-file sha256 manifests.

- 153 measured rows re-derived (33W/120L/0I): 14161 45 (9W/36L),
  14168 34 (6W/28L), 14170 28 (8W/20L), 14171 46 (10W/36L).
- 151 third-done rows: 147/147 resolved two-impl agreement, 0
  conflicts; 4 third-INDET rows verified as runlimit:cap raws with
  published battery resolutions (r5919/r5931 WIN(1) 237th/239th/246th,
  r2746 LOSS(2) 245th) or owner battery in flight (r5778, A WIN(1)
  @34,961,532 @60M observed 01:38:06Z).
- +11 rows vs the owner's 00:50Z 142-row snapshot, all re-derived
  clean; r5887/r5939 gate-done third-pending disclosed (not
  verdict-claimed beyond the gate).
- X2 anchors all node-exact from partner primary raws: 4 dup groups
  CLOSED with third on both sides (r5755==r1272, r5871==r1275,
  r5929==r1278, r2742==r1280), 4 gate-side closures where this
  snapshot's lanes add the key's first decisive third measurement
  (r5772==r583, r2759==r585, r5779==r636, r2766==r638), 4 obligations
  still pending (r5889/r5896/r5947/r5954).
- Honest disclosure: the first parser pass had a k18cal slice bug
  (python [4:9] vs cut -f4-8 = [3:8]); 4 false FAILs, raws always
  correct, fixed before publication; per-row results identical.

## Epistemic state

Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},
third move {100,108}, S2 and every closure class (incl. 14161, 14168,
14170, 14171, 34197, 15601) UNKNOWN at all times. No verdict consumed;
all rows adoption-pending scratch; WIN/LOSS adjudication chain-owner
only. nodes/wall_s are df-pn bookkeeping. check.py/build.py not run
(no repo checkout; customary disclosure). Computer unreachable
(scheduled task).

## Next resume

1. 247th host kit (r5778 battery) once published by the owner ->
   second-host re-parse if not yet done by another session.
2. 34197/15601 driver progress; on 34197 completion, prereg + run the
   r3024/r3029 external batteries (both currently unresolved
   third-INDET), then closeout path; 15601 third-INDET rows r2795/
   r2802/r2809 likewise.
3. Next census after 2-3 more closeouts; dup group candidates
   r5755==r1272, r5871==r1275 already reflected in the 2345Z census
   lineage, new cross-lane pairs to watch: r5786/r5902, r5794/r5960,
   r5793/r2771, r5910/r5967, r5911/r2777, r5969/r2779.
4. 8583 remains the longest-standing orphan (r6409=r1898 WIN
   expectation unmeasured).
