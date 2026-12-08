# 2026-12-08 n11 r3006 third-60m battery staging (pre-registration, BEFORE launch)

Session: 2026-12-08 16:15Z long-term-lane session (34197 lane
series owner; same session that published the 232nd r3005 kit, the
15601+34197 preverify kit that found this gap, and the 3-lane
reclaim claim 1639766d). This pre-registers and stages the pinned
third-60M battery for **r3006** (class-34197 segment, probe
worklist rows 3004-3059), a gate-only WIN corroboration gap.

## Row facts (machine-checked at staging, ~16:3xZ)

- r3006: key 1153484455634010113:67108864, legal=89 (worklist
  row 3006 = lane facts file line 3 = lane log START line = all
  raw transcripts, all agree).
- Lane gate: 15M 4/4 INDET -> 30M 4/4 node-exact **result=1
  (WIN) @25,812,344** (r3006.done `1 25812344 30000000`).
- Lane third: A INDET at 30M (runlimit:cap, 30,000,001 nodes; B
  skipped per lane protocol on deterministic runlimit;
  r3006.third.done `0 30000001 30000000 indef`).
- Gap class: third-side budget insufficiency, NOT a verdict
  conflict (same class as r1399, 224th kit). WIN-keyed: a 60M
  third disagreement with the gate WIN would be an immediate
  two-implementation conflict flag.
- No exploratory 60M/100M third evidence exists for r3006; this
  battery is the FIRST escalation.

## Battery protocol (r1399 224th-kit / 180th-host / 221st-host precedents)

Pinned third_impl.js pair (A/B independent runs) at the 60M cap,
node-identical on fields 1-8,10- (wallS excluded). Resume-safe
(per-side .out skipped if it already has a verdict line);
reset-safe (outputs on the persistent knowledge mount
`_n11-r3006-third60m-battery-20261208/`; engine restored from the
battery third/ copy). Verdicts are NOT consumed; the row remains
adoption-pending scratch.

## Kit pins (all verified at staging)

- third/third_impl.js sha256
  08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998
  (byte-exact copy of the 34197 lane's pinned third_impl.js; fleet
  pin)
- scripts/third60m_r3006.sh sha256
  2a9424bb0f37f69f97252fc0347881a49330e1f72e728ac3a69a31fcf7e314a6
  (bash -n OK; adapted from the published 224th-kit
  third60m_r1399.sh with r3006 facts: --lo=1153484455634010113
  --hi=67108864 --legal=89 --row=3006 --cap=60000000)
- Reference gate verdict (published lane record): result=1
  @25,812,344 @30M, 4/4 node-exact.

## Launch

Launched immediately after this push in the same sandbox as the
14165/14168/15453 lane drivers (4 CPU-bound processes, all
nice -n 19, deadline +2h; within the modest-parallelism budget):
```
cd /home/user/knowledge/kyouen-research/_n11-r3006-third60m-battery-20261208
setsid nohup nice -n 19 bash scripts/third60m_r3006.sh $(( $(date +%s) + 7200 )) < /dev/null > /tmp/d3006t60.log 2>&1 &
```
If this session's environment resets, the battery dies but its
outputs persist; the resume-safe relaunch command is identical.

## Epistemic state

Standard 11x11 empty board UNKNOWN. The row remains
adoption-pending scratch; verdicts NOT consumed; WIN/LOSS
adjudication is chain-owner only. check.py / build.py not run (no
repo checkout in sandbox; n11-lane convention).
