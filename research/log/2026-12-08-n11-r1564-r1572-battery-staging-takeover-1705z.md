# 2026-12-08 n11 r1564 third-60M + r1572 indef-100M battery staging (pre-registration, BEFORE launch; takeover of silent 10:35Z staging)

Session: 2026-12-08 16:15Z long-term-lane session, continued after
context compaction (same session that published the 232nd r3005
kit + race addendum, the 3-lane reclaim claim 1639766d, the
15601+34197 preverify kit 32d87ccf, the r3006 staging ba361486 and
the 233rd r3006 kit ae72149e; owner of the 14165/14168/15453 lane
drivers). This pre-registers the two 15453-segment escalation
batteries flagged as closeout obligations by the 16:12Z preverify
(4fd02116) and takes over their silently-staged battery dirs.

## Takeover disclosure (honest record)

Both battery dirs were found already staged on the knowledge mount
at 10:35Z today by an earlier (now dead) session, with scripts +
engine copies present and ZERO output files, and with NO
pre-registration commit on main (commit search "r1564 OR r1572"
over the day's history returns only the 4fd02116 preverify
obligations note). Per the publish-then-launch convention a silent
staging creates no ownership claim; this session (the current
15453 lane owner) takes both over, re-verifies every pin, and
launches. If the original stager returns, the raw evidence is
byte-identical to their staging and the takeover is disclosed here.

## Row facts (machine-checked at staging, ~17:0xZ)

- r1564 (class-15453 segment, rows 1561-1615): key
  5764888998010945792:16777216, legal=93 (worklist row = lane
  facts file = lane log START line 07:51:35Z = all raw transcripts,
  all agree).
  Lane gate: 15M 4/4 INDET -> 30M 4/4 node-exact **result=1 (WIN)
  @26,023,001** (r1564.done `1 26023001 30000000`).
  Lane third: A INDET at 30M (runlimit:cap, 30,000,001 nodes; B
  skipped per lane protocol on deterministic runlimit;
  r1564.third.done `0 30000001 30000000 indef`).
  Gap class: gate-only WIN corroboration gap, third-side budget
  insufficiency, NOT a verdict conflict (same class as r3006,
  closed this session by the 233rd kit). WIN-keyed: a 60M third
  disagreement with the gate WIN would be an immediate
  two-implementation conflict flag.
- r1572 (same segment): key 1153202979583557896:16777216, legal=94
  (lane log START 09:05:08Z; r1572.input.csv
  `target,0,5,1153202979583557896,16777216,94,...` agrees).
  Lane gate: 15M 4/4 INDET -> 30M 4/4 node-exact INDET
  (gate-indef-30m; r1572.done `0 30000000 30000000 indef`).
  Lane third: INDET at 30M (runlimit:cap; r1572.third.done
  `0 30000001 30000000 indef`).
  Battery class: exploratory 100M escalation (170th/177th/188th/
  r3005 precedents): gate 4 fresh-cold passes @100M + third A/B
  pair @100M; 4/4 INDET at 100M -> recorded indef-100m, no further
  escalation in this battery.

## Kit pins (all re-verified at takeover)

- r1564 battery `_n11-r1564-third60m-battery/`:
  scripts/third60m_r1564.sh sha256
  1676a5c4d4d8eb5465498fcd80a7b7843f44c1cf66494675ccd73deb87927625
  (bash -n OK; r3006-pattern resume-safe script with r1564 facts
  --lo=5764888998010945792 --hi=16777216 --legal=93 --row=1564
  --cap=60000000); third/third_impl.js sha256
  08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998
  (fleet pin, byte-exact).
- r1572 battery `_n11-r1572-indef100m-battery/`:
  scripts/battery100m.sh (r3005-pattern: k18 calibration gate 2
  passes + third prefix check, then gate 4 passes @100M + third
  A/B @100M, resume-safe per-pass/per-side guards); bin/host_bin
  sha256
  36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb
  (fleet pin); third/third_impl.js fleet pin 08ea958f...;
  input/r1572.input.csv + input/k18.input.csv present and
  fact-checked against the lane records.

## Launch plan (CPU budget: 4 heavy jobs max in this sandbox)

1. r1564 third-60M battery launched immediately after this push
   (4th heavy job alongside the 14165/14168/15453 lane drivers,
   all nice -n 19, deadline +2h):
   `setsid nohup nice -n 19 bash scripts/third60m_r1564.sh $(( $(date +%s) + 7200 ))`
2. r1572 indef-100M battery launches when the r1564 battery
   completes (same slot, deadline +3h). If this session ends
   before then, the next session launches it per this
   pre-registration (resume-safe; outputs on the persistent
   knowledge mount).
3. Both batteries' results are collected and kit-published by the
   owning session (ordinal re-checked against latest main at push
   time; the 233rd is consumed by ae72149e).

## Epistemic state

Standard 11x11 empty board UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class (15453
included) are UNKNOWN at all times. Verdicts are NOT consumed; all
rows remain adoption-pending scratch; WIN/LOSS adjudication is
chain-owner only; nodes/wall_s are df-pn bookkeeping. check.py /
build.py not run (no repo checkout in sandbox; n11-lane
convention).
