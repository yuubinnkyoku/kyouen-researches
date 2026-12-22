# n11 class-17180 closure cross-host xcheck (2130z, 2026-12-22): fresh-cold
reproduction of the published 17180 battery closure — 81/81 PASS

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** The WIN row for 494939 remains
  adoption-pending scratch; WIN/LOSS adjudication is the chain owner's
  alone. This kit is a reproduction (xcheck), not an adjudication.
- check.py / build.py not run (no repo checkout; n11-lane convention).
  PC unreachable (scheduled task).

## What this is

The published n11-17180 battery (kit
research/experiments/n11-17180-battery-1650z-20261222, staked 1650z,
resumed and closed by the 2200z session on a different host) closed at
**STOP_AT_WIN terminal 4/61 with WIN child 494939** (key
1153343854510866433:0, legal 84, dual-service 16635 + 17180, priority
105), with 3 pre-terminal LOSS keys (563582/564289/564991) and 1
post-stop LOSS key (562780) in the closure CSV. Its README records
"Cross-host xcheck of the terminal key: pending per the 1500z closure
convention (fresh-cold reproduction by a later session)". This kit is
that xcheck, performed by the 2130z long-lane session on a fresh host
(node v22.23.5), per the 29828/3984 closure-xcheck convention.

## Method

- All 10 kit files of the published battery fetched from main and
  sha256-verified against its MANIFEST pins before measurement
  (jsreplay.js 845856175d3c..., third_impl.js 08ea958ff59c..., k18.csv
  ece228430fce...; fail-closed engine pins also enforced in-script at
  every run). Published closure raws fetched to raw-pub/ (local compare
  input, not republished here).
- k18cal START bracket PASS 23:01:05Z (gate pp1/pp2 both node-exact
  `88,0,15000000,2,2794769`, third nodes 3,206,199 / ttHits 1,825,665 /
  ttOverwrites 66,792, clean, quads 95,670, memoPower 22 — every pin
  matches the published lineage).
- Fresh-cold measurement of all 5 closure keys in the published
  measurement order (563582, 564289, 564991, 494939, 562780) via the
  kit's own measure_one_17180.sh (gate 4 passes @15M + third A/B @15M,
  the resolving cap for every key).
- k18cal END bracket PASS 23:13:46Z (same pins, node-exact).
- compare_xcheck_17180.py compares every replay field of the fresh raws
  against the published closure raws byte-exact except wall_s (the one
  environment-sensitive field, per the 1450z lesson).

## Result — 81/81 checks PASS, 0 FAIL (2-run byte-exact)

- **Terminal 494939 (WIN): gate 4/4 fresh-cold WIN node-exact
  5,891,759 @15M** (result=1, identical on every replay field to the
  published passes); **third A/B pair-identical WIN 6,848,751** (ttHits
  3,814,559, ttOverwrites 2,658,676, quads 95,670, memoPower 22, clean).
  494939 is the first WIN witness for both 17180 and 16635 (per the
  closure README); this xcheck gives it second-host reproduction.
- LOSS keys reproduced node-exact: 563582 (gate 4,811,243 / third
  5,611,512), 564289 (7,205,893 / 8,408,340), 564991 (2,384,751 /
  2,724,444), post-stop 562780 (4,791,797 / 5,583,613) — all LOSS(2)
  @15M, verdict CSV rows byte-identical to the published
  costchild-verdict-17180.csv (5 rows, third_pair identical).
- Stop-marker disclosure: the fresh run used STOP_AT_WIN=0 for the
  terminal key so the post-stop key 562780 could also be reproduced, so
  no fresh stop-first-win marker was written; the stop condition input
  is compared instead (the only gate result=1 among the measured keys
  is 494939, matching the published STOP_FIRST_WIN row). No
  legal-mismatch log on the fresh side.
- Determinism: out-compare-run1.txt and out-compare-run2.txt
  byte-exact (sha256 cbdcc86fe06c33841a9debb02cf01881817b5d7952afa55e0be1757f2b1c7d70).
- No killed-slice resume events on the fresh side (all 5 keys completed
  inside single 290s bash windows).

## Files

- compare_xcheck_17180.py — the compare script (81 checks, fails
  closed; reads raw-pub/ published raws and raw/ fresh raws relative to
  its own kit root as staged locally; the published side is the
  published battery kit fetched at 23:00Z).
- raw/ — this host's fresh raws: gate/third/done/legal for the 5 keys
  (20 files) + raw-k18cal-gate.txt / raw-k18cal-third.txt (START +
  END brackets).
- outputs/out-compare-run1.txt, out-compare-run2.txt — full check
  listings, byte-exact pair.
- MANIFEST-sha256 — pins for every file in this kit.

## Session log / claim

research/log/2026-12-22-17180-closure-xcheck-2130z.md and
research/claims/2026-12-22-2130z-17180-closure-xcheck-claim.md
