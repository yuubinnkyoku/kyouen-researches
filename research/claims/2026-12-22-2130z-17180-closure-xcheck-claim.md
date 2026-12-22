# Claim: n11-17180 closure cross-host xcheck (2130z, 2026-12-22) — 81/81 PASS

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this claim changes that.
- **Verdicts are NOT consumed.** The WIN row for costchild 494939
  remains adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's alone. This is a reproduction claim, not an adjudication.
- check.py / build.py not run (no repo checkout; n11-lane convention).

## Claim

The published n11-17180 battery closure (kit
research/experiments/n11-17180-battery-1650z-20261222; staked 1650z,
resumed and closed by the 2200z session on a different host;
STOP_AT_WIN terminal 4/61, WIN child 494939, key
1153343854510866433:0, legal 84, dual-service 16635 + 17180) is
**reproduced fresh-cold on this host (2130z session, node v22.23.5)**:

1. All 10 published kit files sha256-verified against the battery
   MANIFEST pins before measurement (jsreplay.js 845856175d3c...,
   third_impl.js 08ea958ff59c..., k18.csv ece228430fce...).
2. k18cal START bracket PASS 23:01:05Z and END bracket PASS 23:13:46Z:
   gate pp1/pp2 node-exact 2,794,769 both brackets; third nodes
   3,206,199 / ttHits 1,825,665 / ttOverwrites 66,792 / quads 95,670 /
   memoPower 22, clean — every pin matches the published lineage.
3. All 5 closure keys re-measured fresh-cold in the published
   measurement order via the kit's own measure_one_17180.sh:
   **terminal 494939 gate 4/4 WIN node-exact 5,891,759 @15M, third
   A/B pair-identical WIN 6,848,751 (ttHits 3,814,559, ttOverwrites
   2,658,676)**; LOSS keys 563582 (4,811,243 / 5,611,512), 564289
   (7,205,893 / 8,408,340), 564991 (2,384,751 / 2,724,444), and
   post-stop 562780 (4,791,797 / 5,583,613) all LOSS(2) @15M,
   node-exact against the published raws.
4. compare_xcheck_17180.py: **81/81 checks PASS, 0 FAIL** (engine
   pins, per-key legal/gate/third/done field-exact comparisons
   excluding wall_s, third pair identity, k18cal bracket pins,
   verdict CSV equivalence for all 5 rows, stop-condition
   equivalence, no legal mismatch). 2-run byte-exact (outputs sha256
   cbdcc86fe06c33841a9debb02cf01881817b5d7952afa55e0be1757f2b1c7d70).
5. Disclosure: the fresh run used STOP_AT_WIN=0 for the terminal key
   so the post-stop key could also be reproduced; the stop condition
   input is compared instead (the only gate result=1 among the
   measured keys is 494939, matching the published STOP_FIRST_WIN
   row). No killed-slice resume events on the fresh side.

Kit: research/experiments/n11-17180-closure-xcheck-2130z-20261222/
(27 files, MANIFEST-sha256 pinned). Session log:
research/log/2026-12-22-17180-closure-xcheck-2130z.md.

## Status

- 494939 is the first WIN witness for both 17180 and 16635 (per the
  battery closure README) and now has **second-host reproduction**
  (the 889273/29828 pattern). Adoption remains the chain owner's
  alone; the registry row stays adoption-pending scratch.
- The 17180 battery's "cross-host xcheck pending" note is discharged
  by this kit (the battery kit files themselves are unchanged;
  coordination/registry updates are separate).
- 11x11 empty board: **UNKNOWN**.
