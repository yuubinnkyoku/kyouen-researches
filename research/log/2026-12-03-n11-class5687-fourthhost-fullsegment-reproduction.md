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

## Fetch-back verification (same day, post-push)

All five pushed kit outputs were re-fetched from main (commit
35519bbe) and verified byte-exact against the local published files by
git blob SHA-1:

- raw-passA-4thhost.txt `d4326069c262671824bb9e00c93acfab6002dfd5`
- raw-passB-4thhost.txt `de79cc229635dd0aa8b86c264dcbd2cfea55d836`
- raw-indet15M-4thhost.txt `31abdf386859401da24d20674ee88e6e9226c1d6`
- raw-row580-4thhost.txt `6e8bd16be62193db79ed2ea1db9a0e73f5bfc2f4`
- calibration-k18-4thhost.txt `693275c3283d8f720b01d54942535e23ae2367b5`

All five match. No push-time batch-read artifact (the leading-newline
class of defect seen elsewhere in the fast lane on 2026-12-03) is
present in this kit.
