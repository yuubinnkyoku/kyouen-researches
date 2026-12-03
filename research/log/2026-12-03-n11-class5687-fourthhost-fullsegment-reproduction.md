# n11 class-5687 fourth-host full-segment reproduction (2026-12-03, long-term lane)

## What was done

Fourth independent host (Vibe sandbox, Node v22.23.5, single core, no
compilers) reproduced the entire 93rd-host class-5687 third-impl
premeasure:

1. `third_impl.js` fetched via the GitHub contents API base64 route and
   verified byte-exact against the published pin
   (`08ea958ff59c3234...`); syntax-checked under the local Node.
2. All five published 93rd-host output pins re-downloaded and verified
   byte-exact from this host (results csv `33acc990...`, raw-passA
   `443183e7...`, raw-passB `fff37af1...`, raw-row580 `8a15a056...`,
   stream2.sh `0ef0cefd...`).
3. k18 calibration run twice: both runs byte-exact with the published
   calibration (3,206,199 / ttOv 66,792 / result 2).
4. All 44 class-5687 worklist rows re-measured with pass A + pass B
   (caps matching the published protocol: 15M, 30M for the escalated
   483/470), plus row 580 pair, plus both 15M INDET raws (483/470).

## Findings

- **All 44 rows + row 580 node-identical to the published 93rd-host
  raws** (all fields except wallS), and all 45 A/B pairs node-identical
  on this host. Tally unchanged: 39 LOSS + 5 WIN (483/485/486/490/491),
  row 580=628 LOSS(2) 2,511,005.
- The two retained 15M INDET raws also reproduce exactly (483:
  ttOverwrites 10,805,686; 470: ttOverwrites 10,805,688), confirming the
  escalation thresholds were not host artifacts.
- Consequence: the 93rd-host scratch now has two-host third-impl
  agreement (plus the 94th-host gate measurements progressing in
  parallel for the early rows). Zig gate confirmation is still pending;
  no verdict is adopted here.

## Artifacts

Kit: `research/experiments/n11-class5687-fourthhost-fullsegment-reproduction-20261203/`
(raw pass A/B, INDET-15M raws, row-580 raws, calibration; all sha256-pinned
in the kit README).

11x11 empty board: UNKNOWN. No verdict consumed; all rows
adoption-pending scratch; WIN-row adjudication belongs to the chain
owner; nodes/wall_s are bookkeeping.
