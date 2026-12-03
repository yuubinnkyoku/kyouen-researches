# n11 79th host: class-5830 lane wl360..wl375 = 16 WIN rows (10 new unique positions wl366..wl375; wl360..wl365 converged byte-identically with the parallel 80th host) + full 7,582-row chain state rebuilt logs-only (13 checkpoints byte-exact) + extension pins to 7,595 rows + cross-reset node-exact re-verification of all 16 rows + JSON.parse precision root-cause; 11x11 UNKNOWN (2026-12-03)

Standard 11x11 empty board: **UNKNOWN**. Every 19 central-reply root,
both second stones {60, 27}, both third replies {100, 108}, and all
closure classes (16930, 23964, 8811, 2634, 8785, 1518, 8106, 5830
included) remain UNKNOWN. Nothing in this log adopts a verdict,
flips a class status, or claims a board outcome. All rows below are
adoption-pending scratch; WIN-row adjudication belongs to the chain
owner. Node counts are df-pn bookkeeping, not distance or depth
claims.

## 0. Session shape (infrastructure reset mid-session; cross-reset determinism held at row level)

This host started from the 78th-host state (7,579 rows, pin
17ffd113...). The full 16-row battery wl360..wl375 was measured
first; an infrastructure reset then wiped the sandbox (~05:05Z,
~/k78 lost). The environment was rebuilt from published bytes only
(all pins re-verified, k18 calibration byte-exact again), and ALL
16 rows were re-measured post-reset: gate 4/4 fresh-cold node-exact
and third-impl pairs node-identical on every row, including both
escalation shapes (wl361: gate 15M cap INDET 4/4 + third 15M
runlimit:cap pair -> 30M decisive WIN; wl371: third 15M INDET ->
25M clean). 16/16 rows reproduced node-exact across the reset.

While this host worked, the parallel 80th host published
wl360..wl362 (62e31d27) and wl363..wl365 (0c49df01). This host's
independent measurements of those six rows agree byte-for-byte
(values, node counts, and extension pins; see section 5). The rows
published here as NEW are wl366..wl375 (10 positions,
machine-verified absent from the published head state and from
every published log).

This host also confirms the 80th-host root cause of the
78th/79th-host "GitHub 404 outage": the repo owner login is
`yuubinnkyoku` (with "i"); every failing diagnostic in this
session's earlier window used the misspelling `yuubnnkyoku`. With
the correct spelling all endpoints (api, raw, git trees, profile)
return 200. No GitHub incident occurred.

## 1. Environment (rebuilt twice from published bytes only; pins identical both times)

zig 0.13.0 tarball sha256 d45312e6... verified on download; trio
pinned via the tenthcost-k01k02 kit copies: kyouen_dfpn_root.cpp
9193f5b6..., kyouen_residual_micro.hpp 5976935d...,
n11_s5_quarantine.hpp 2e36d694... (all raw downloads sha-verified);
gate_runner.sh 9e483210... (k08 kit copy; disclosure: passes run as
direct binary invocations with the runner's exact flag set
`--n=11 --memo=22 --only=5 --exact-order=count
--exact-replay=<csv> --exact-replay-budget=<budget>`, one process
per pass, no raw output reused); third_impl.js 08ea958f... (k07 kit,
sha-verified). Fresh `zig c++ -std=c++20 -O2` build.

k18 calibration BYTE-EXACT before and after the reset: input csv
sha256 40a6aa78... (machine-generated
`target,0,5,1152921504606848033,268435456,88,0,0,0,0,0` + trailing
newline), gate 4 fresh-cold passes nodes 2,794,769 result 2,
node-exact 4/4, raw sha256 04975a19... x3 + de5c4ec8... x1 (the
known pair, matching the 73rd-host record); third pair 3,206,199 /
3,206,199 node-identical clean (ttOverwrites 66,792, quads=95670).
Gate trusted on this host.

## 2. Chain and worklist rebuilt logs-only (21st independent worklist regen; independent full-ladder rebuild)

- k314-end rebuilt one-shot from the k20 head (a6dfdd15..., 6,928
  data rows, sha-verified raw download) + the 294 published
  k21..k314 rows (55th-host kit increment json): **81bd431e...
  (7,222 data rows)**, with 30 published checkpoint pins matching
  along the sequential insert (k21 30db3ff3, k41 c49c0eb1, k50
  4b8af76b, k63 03ba1ce8, k64 fd840327, k69 d3181d36, k73 5f326b68,
  k74 fd96d6bb, k99-end 92c5232e, k102-end 60bdfff6, k104-end
  38d6f59e, k114-end e0259287, k124-end cba8481a, k129-end
  b77f5544, k134-end faaf2a81, k143-end ca59ec18, k161-end
  c524ec73, k182-end 89adac0d, k187-end 531708c1, k190-end 3e650a39,
  k197-end caeb422d, k205-end 2134fe1c, k213-end af3fc2c1, k283-end
  8f558d2e, k290-end 291b7659, k292-end 1df75202, k311-end
  8e49cc14, k312/k313/k314-end 239b018f/5a154b91/81bd431e).
- Full ladder k315..k651 + wl338..wl362 machine-extracted from 64
  published host logs (downloaded via the git trees API with the
  correct owner spelling): 326 annotated s5verdict labels + 36
  table-only labels (k315..k321, k607..k622, k639..k651), ZERO
  label or key conflicts across sources; k648/k649 verified as
  no-op inserts of the k489/k490 rows (byte-identical values).
  Sequential sorted-insert reproduced ALL 13 published checkpoints
  byte-exact: k540-end 855b680a (7,448), k552-end 307b3bf0 (7,460),
  k576-end 30a4f53a (7,484), k578-end eebd6258 (7,486), k606-end
  4210f208 (7,514), k622-end de938a48 (7,530), k638-end 51227b2f
  (7,546), k647-end fe49727d (7,555), wl339-end fb189f56 (7,559),
  wl350-end 3ad4190f (7,570), wl356-end dfcbd57d (7,576), wl359-end
  17ffd113 (7,579), **wl362-end 3914ece0... (7,582 rows)**, matching
  the 80th-host published state exactly. Row-count invariant checked
  at every checkpoint.
- Worklist regenerated byte-exactly (21st host, 55th-host script
  clone with the k314-end cache pin 81bd431e re-verified before the
  run): all 5 planning input pins verified (dependency-graph
  54f9c364... 16,001,318 bytes raw download, update8 b658290a...,
  board source 954d3a10..., evidence policy 78655e94..., quarantine
  81d23160...); 4 outputs byte-exact (probe-worklist 202992f5...
  63,758 data rows, closure-classes 96140035..., per-root-coverage
  b7ba6fc1..., refresh-summary 377f7600...). All session keys
  machine-extracted from this worklist (never hand-transcribed).

## 3. Measurements wl360..wl375 (16 class-5830 rows; every candidate key machine-checked against the rebuilt chain state: none present, none in any published log)

Standard battery protocol per row (unchanged): input csv
machine-generated as `target,0,5,<lo>,<hi>,<legal>,0,0,0,0,0`, gate
4 fresh-cold passes at budget 15,000,000 (one process per pass,
inline hard-fail on any mismatch) + third_impl pair r0/r1, cap = the
row's decision budget, wallcap 260, memo-power 22 (third re-derives
legal and fail-closes on mismatch; legal derived == advisory on
every row; quads=95670). 15M cap-INDET rows escalate 15M -> 30M
deterministically in both impls; k625-rule rows (gate decisive
within 15M, third INDET at 15M) escalate third-only to 25M.

| row | s5 | key lo:hi | legal | verdict | gate nodes (4/4) | third pair (clean) | csv sha |
|-----|----|-----------|-------|---------|------------------|--------------------|--------|
| wl360 | 167914 | 4035788216077451264:0 | 88 | **WIN(1)** | 4,696,491 | 5,381,814 / 5,381,814 (ttOv 1,249,062) | 7fdbe783 |
| wl361 | 171811 | 1729945211158659072:128 | 98 | **WIN(1) @30M** | 15,617,016 (15M: cap INDET 4/4) | 18,319,041 / 18,319,041 (ttOv 14,124,737) | ba486e7e |
| wl362 | 175418 | 1729945209011175424:128 | 90 | **WIN(1)** | 9,446,852 | 11,009,920 / 11,009,920 (ttOv 6,815,616) | 8932e6f9 |
| wl363 | 178520 | 4035788216094162944:0 | 89 | **WIN(1)** | 8,122,639 | 9,501,022 / 9,501,022 (ttOv 5,306,723) | 1a648a63 |
| wl364 | 178533 | 1729945207937433600:128 | 88 | **WIN(1)** | 7,339,200 | 8,515,088 / 8,515,088 (ttOv 4,320,822) | cbdcc081 |
| wl365 | 181624 | 4035788216110940160:0 | 79 | **WIN(1)** | 8,166,251 | 9,431,224 / 9,431,224 (ttOv 5,236,925) | dc14ee53 |
| wl366 | 181634 | 4035788250437124096:0 | 90 | **WIN(1)** | 11,215,649 | 13,078,416 / 13,078,416 (ttOv 8,884,112) | 409ff993 |
| wl367 | 181660 | 1729945207400562688:128 | 81 | **WIN(1)** | 8,326,728 | 9,671,477 / 9,671,477 (ttOv 5,477,177) | 76beb8cc |
| wl368 | 184670 | 4035788216144494592:0 | 89 | **WIN(1)** | 9,960,665 | 11,652,951 / 11,652,951 (ttOv 7,458,647) | 52d40cef |
| wl369 | 184682 | 4035858584821563392:0 | 85 | **WIN(1)** | 8,218,893 | 9,321,212 / 9,321,212 (ttOv 5,126,916) | 8bc2e841 |
| wl370 | 184706 | 4035788216077385728:16 | 94 | **WIN(1)** | 8,427,101 | 9,882,583 / 9,882,583 (ttOv 5,688,280) | d3905235 |
| wl371 | 187878 | 1729954002956713984:128 | 98 | **WIN(1)** | 13,095,675 (gate-decisive @15M) | 15,351,187 / 15,351,187 @25M (ttOv 11,156,883) | efab9cc2 |
| wl372 | 190447 | 1729949604910202880:128 | 99 | **WIN(1)** | 12,066,690 | 14,130,495 / 14,130,495 (ttOv 9,936,191) | 6bcfd094 |
| wl373 | 193077 | 1729947405886947328:128 | 88 | **WIN(1)** | 9,207,753 | 10,742,151 / 10,742,151 (ttOv 6,547,847) | 10dd1a5a |
| wl374 | 195399 | 4035788284796862464:0 | 88 | **WIN(1)** | 5,827,256 | 6,751,873 / 6,751,873 (ttOv 2,561,313) | a842ecff |
| wl375 | 195416 | 1729946306375319552:128 | 87 | **WIN(1)** | 8,404,772 | 9,804,056 / 9,804,056 (ttOv 5,609,754) | ee61a4fe |

Per-row escalation shapes (all node-identical pairs at every level,
pre- and post-reset):

- wl361 (15M->30M escalation): gate 15M cap INDET 4/4 (nodes = cap
  15,000,000) + third 15M runlimit:cap 15,000,001 / 15,000,001
  (ttOv 10,805,689) -> gate 30M decisive WIN(1) 15,617,016 4/4 and
  third 30M clean WIN(1) pair 18,319,041 / 18,319,041.
- wl371 (k625 rule, 8th application): gate decisive WIN(1) 13,095,675
  within 15M 4/4; third 15M runlimit:cap 15,000,001 / 15,000,001
  INDET (ttOv 10,805,687) -> third-only 25M clean WIN(1) pair
  15,351,187 / 15,351,187.
- All other 14 rows: both implementations decisive within 15M;
  two-impl agree.

Every row: gate 4/4 fresh-cold node-exact, third pair
node-identical clean at the decision budget, legal derived ==
advisory, two-impl agree, quads=95670, and pre-reset == post-reset
node-exact on every run. wl370 shares lo 4035788216077385728 with
wl347 (hi=4) and wl359 (hi=8); hi=16 is a distinct key.

## 4. Cross-host convergence with the 80th host (wl360..wl365)

The 80th host independently measured and published wl360..wl365
while this host's battery was in progress. All six rows agree
byte-for-byte with this host's measurements (keys, legal, verdicts,
gate node counts, third pair nodes). The extension pins computed
here for those rows are byte-identical to the 80th-host published
pins: wl363-end 6e53435a... (7,583), wl364-end c95146ed... (7,584),
wl365-end 114b3dcd97d83de66833db2612ad94b1437010fbf997c33cf277327acd4c6d3b
(7,585 rows, current published head of record). Per the
68th/74th/76th/78th-host precedent these six rows are recorded here
as convergence only (no re-publication of the rows themselves).

## 5. New rows wl366..wl375 and extension pins (owner-pending; wl365-end remains head of record until adoption; base = the verified 7,585-row state 114b3dcd...)

All 10 keys machine-verified absent from the 7,585-row published
head state AND from every published log (repo-wide code search on
each lo key: matches only in probe-universe/experiment-input files;
no verdict rows; wl370's lo appears in the 77th/78th-host logs only
at hi=4/8). No new k number is assigned on this host (per the
owner-pending k-label dispute, rows are keyed by content only).
Each pin after sorted-insert of the row, row-count invariant
checked at every step (7,586 = 7,585 + 1 etc.):

- +row 4035788250437124096,0,5,1,11215649 (wl366, WIN):
  e7735c7b65d4c4ad627a30970f3dc8b18a95f99539bf59934e7551947dd39adc (7,586 rows)
- +row 1729945207400562688,128,5,1,8326728 (wl367, WIN):
  87c3b31ee14b871e540f5d25898ae9fe3d4b1bb9c895ff9a336933eeabb70de8 (7,587)
- +row 4035788216144494592,0,5,1,9960665 (wl368, WIN):
  f6a57d3c928af85489bcde3c1b7fd6256da69cb17ae6cebbcf64b1187784a6e4 (7,588)
- +row 4035858584821563392,0,5,1,8218893 (wl369, WIN):
  3908b8b8ff35c58cf170d75bcff368fe3474894451436b9cd24ecd56e0c74892 (7,589)
- +row 4035788216077385728,16,5,1,8427101 (wl370, WIN):
  d3a2b006bdaa41deb064a4e1b9c2887886b112062e2d79d36690b682b6660bf1 (7,590)
- +row 1729954002956713984,128,5,1,13095675 (wl371, WIN):
  72b9062644764d92be890d521c825d2ede2ced30aa9ca0900df7a322d0689cdf (7,591)
- +row 1729949604910202880,128,5,1,12066690 (wl372, WIN):
  90b3e7e5358676aaa709233e59aad14b01efd3f6107563f6b76862edc6531697 (7,592)
- +row 1729947405886947328,128,5,1,9207753 (wl373, WIN):
  48b1d0b71efe31564163b6f476a791f8ce3bc61a501c8abc29a2a73b549477ea (7,593)
- +row 4035788284796862464,0,5,1,5827256 (wl374, WIN):
  cd11e408f641063a826f8830f08a592e029b89d09ed5a4dc72a0a950aeed8816 (7,594)
- **+row 1729946306375319552,128,5,1,8404772 (wl375, WIN):
  8bb4a93da70a221402f503cc2be032a032eb59a47a7503e4e908fe8565fe0085
  (7,595 rows)**

Chain rows appended this log (adoption-pending, gate-node count at
the row's decision budget):

```
s5verdict,4035788250437124096,0,5,1,11215649 (wl366, WIN row)
s5verdict,1729945207400562688,128,5,1,8326728 (wl367, WIN row)
s5verdict,4035788216144494592,0,5,1,9960665 (wl368, WIN row)
s5verdict,4035858584821563392,0,5,1,8218893 (wl369, WIN row)
s5verdict,4035788216077385728,16,5,1,8427101 (wl370, WIN row)
s5verdict,1729954002956713984,128,5,1,13095675 (wl371, WIN row)
s5verdict,1729949604910202880,128,5,1,12066690 (wl372, WIN row)
s5verdict,1729947405886947328,128,5,1,9207753 (wl373, WIN row)
s5verdict,4035788284796862464,0,5,1,5827256 (wl374, WIN row)
s5verdict,1729946306375319552,128,5,1,8404772 (wl375, WIN row)
```

## 6. Lane tally (adoption-pending scratch; machine-verified on this host)

- class 5830: the wl-lane now spans wl334..wl375 = **42 worklist
  rows, 42 unique keys (machine-verified distinct), 0 LOSS vs
  42 WIN**. Of these, wl334..wl337 coincide with the
  earlier-published ladder rows k489/k490/k650/k651 and wl338..wl375
  are 38 positions first published as content-keyed wl rows; this
  host adds wl366..wl375 = 10 new unique WIN positions
  (machine-verified absent from the 7,585-row head state and from
  every published log). All owner-pending; class 5830 remains
  UNKNOWN. No WIN row has been adjudicated by any host.
- Other classes unchanged: 8106 44 LOSS vs 8 WIN (k596..k647),
  1518 49L/2W, 8785 55L/1W, 2634 41L/5W, 8811 51L/1W, 23964 49L/1W,
  16930 21L/4W.

## 7. Next worklist entries (machine-extracted from the regenerated worklist 202992f5; not yet measured on any host)

376 = s5 197666 `4035928953565741056:0` legal 86, 377 = s5 197687
`4035788216077385728:32` legal 77, 378 = s5 198652
`4035788490955292672:0` legal 88, 379 = s5 200898
`1747959605373173760:128` legal 96, 380 = s5 202883
`1738952406118432768:128` legal 92, 381 = s5 204660
`1734448806491062272:128` legal 91, 382 = s5 208173
`4035788216077385728:64` legal 93, 383 = s5 209583
`3495356260792926208:128` legal 80 (all class 5830; wl377/wl382
share lo 4035788216077385728 with wl347/wl359/wl370 at hi=32/64,
distinct keys; none of these keys is in the current 7,595-row
extended state or in any published log, machine-checked).

## 8. Lessons

1. **JSON.parse silently corrupts chain keys**: the increment json
   and any file whose integers exceed 2^53 (all lo keys are 19-digit)
   MUST NOT be parsed with stock JSON.parse; Number precision loss
   changed key digits and produced wrong pins that no amount of
   serialization tweaking could fix. Extract such integers as
   strings (regex over the raw text) or use a BigInt-aware parser.
   This host lost one rebuild attempt to it before the root cause
   was found; the fixed extraction reproduced all 30 k314-end
   checkpoints and all 13 ladder checkpoints first try.
2. The 78th/79th-host "account-wide GitHub 404" was an owner-login
   spelling regression (`yuubnnkyoku` vs `yuubinnkyoku`), as the
   80th host established; this host's earlier diagnostics used the
   misspelling too and confirm the resolution (all endpoints 200
   with the correct spelling, including the git trees API used for
   the log-corpus enumeration in section 2).
3. The class-5830 cost profile continues: of 16 rows this session,
   1 escalated 15M->30M, 1 was a k625-rule third-only-25M row, and
   14 closed within 15M. All WIN; no LOSS in 42 unique lane
   positions. Observation only, adoption-pending.

## Status guards

- 11x11 empty board: UNKNOWN (unchanged). No verdict adopted, no
  class flipped. WIN-row adjudication (the whole class-5830 WIN
  stretch wl334..wl375 and the class-8106 WIN rows) belongs to the
  chain owner.
- All rows are adoption-pending scratch; nodes/wall_s are df-pn
  bookkeeping, not distance or depth claims.
- check.py/build.py were not run on this host (the full repo working
  tree is not present in this sandbox; conventional disclosure).

