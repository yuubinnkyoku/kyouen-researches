---
id: K2596
title: "同一e軌道のDP分割木共有: canon-slice65（runCaseCanon forcePrefix）のslice→(c0,c1)写像は同一eクラスタ内の軌道間で完全一致する。機械検証3例: cluster 3（269466 vs 269468・e=1,343,022,689,364・461/461 slice・c0/c1 byte-identical）・cluster 5（269412 vs 269414・e=1,961,960,668,680・thresh 1e10で1,203/1,203）・cluster 5レーン横断（269410・1645zレーン公刊recordから独立再現・1,203/1,203・不一致0・片側のみ0）。leaves/closed会計は軌道固有のまま（分割木のみ共有）。含意: (1) same-eクラスタのpending葉分割基盤は軌道間で再利用可能 (2) phase A（純split展開・DPのみ）は同一e軌道で1回計算すればよい (3) 269416（cluster 5最後の未主張whale）は分割木流用の有力候補（要検証）。機構は未証明（eとc0/c1がともに(k, t-structure)の関数というK2564アドエンダムの構造と整合するが、同一e⟹同一t-structureの形式的証明は未実施）"
kind: observation
status: machine-verified
topics:
- symmetry-reduction
- curve-size-census
- counting-bound
- dp-split-tree
- whale-grind
aliases:
- same-e orbits share the canon-slice65 DP split tree (slice prefix -> (c0,c1) map), machine-verified on 2 clusters / 5 orbits / 3 independent record sources
- cluster 3: 269466 vs 269468 (e=1,343,022,689,364), 461/461 slices byte-identical (kit circle-65-whale-record-audit-1840z-20261217)
- cluster 5: 269412 vs 269414 (e=1,961,960,668,680), full expansion at thresh 1e10 gives 1,203 splits each, 1,203/1,203 c0/c1 byte-identical, 0 one-sided (kit circle-65-slice-parallel-1840z-20261217 addendum)
- cluster 5 cross-lane: 269410 (1645z lane published record, 51 done / 475 partial splits) phase-A-expanded independently, 1,203/1,203 vs 269412, 0 mismatch / 0 missing / 0 extra
- orbit-specific despite shared tree: leaves / closed / closedMultSum / nodes differ per orbit (kit B cluster-3 finding, reconfirmed on cluster 5: 269410 closed=254,080,725 vs 269412 closed=319,555,963 at comparable expansion); done coverage is NOT transferable, each orbit still needs its own grind
- method: phase A pure split expansion (canon65par.js canon-slice65 --thresh T --only <empty file>, DP only, seconds) on each record, then per-slice map comparison; fully regenerable from published records
relations:
- type: extends
  target: K2564
  note: K2564アドエンダム「e は (k, t-structure) のみの関数」と整合。同一eクラスタ＝同一(k, t-structure)ならばDP分割値も一致するという観察の機械検証。同一e⟹同一t-structureの形式的証明は未実施（open）
- type: related
  target: K2565
  note: D4軌道圧縮と直交する削減: 軌道圧縮は「割当→軌道代表」の削減、本項は「同一e軌道間でのDP分割木の共有」。両者の併用でsame-eクラスタのphase Aは代表1回で済む
- type: related
  target: K2595
  note: 並列化（slice-parallel kit）の分割基盤生成に直接活用。critical path rep 269329のN分割も同一e軌道があれば分割木を共有できる
artifacts:
- path: research/experiments/circle-65-slice-parallel-1840z-20261217/output/phaseA-whale-summary.json
  role: data
  note: cluster 5の3軌道検証まとめ（verifiedOrbits・method・result・priorEvidence）。269416は未検証と明記
- path: research/experiments/circle-65-slice-parallel-1840z-20261217/README.md
  role: verifier-note
  note: phase Aのrecipeと269410レーン横断検証の再現手順（公刊record→phase A→写像比較）
- path: research/experiments/circle-65-whale-record-audit-1840z-20261217/README.md
  role: verifier-note
  note: cluster 3（269466 vs 269468・461/461）の交叉検証・leaves/closed軌道固有性の元証拠
---

# 同一e軌道のDP分割木共有（K2596）

## 観察

canon-slice65（runCaseCanon forcePrefix）のDP分割木は、slice prefix（最初の一手の
列）から子スライスのDP計数 (c0, c1) への写像としてrecordに残る。同一eの軌道
クラスタ内では、この写像が軌道間で完全に一致する。

## 機械検証3例（2026-12-17 1840z長期レーン）

1. **cluster 3**: 269466 vs 269468（e=1,343,022,689,364）— 461/461 sliceで
   c0/c1がbyte-identical（kit circle-65-whale-record-audit-1840z-20261217）。
2. **cluster 5**: 269412 vs 269414（e=1,961,960,668,680・thresh 1e10全展開）—
   1,203/1,203でbyte-identical・不一致0・片側のみ0。
3. **cluster 5・レーン横断**: 269410（1645zレーン公刊record・51 done・475部分split
   から独立にphase A全展開）vs 269412 — 1,203/1,203・不一致0・missing 0・extra 0。

3例目は別レーン・別recordソースからの再現で、偶然やローカル状態の混入では
説明しにくい。

## 軌道固有のままの量

leaves・closed・closedMultSum・nodesは軌道ごとに異なる（cluster 3で確定、cluster 5
でも再確認: 269410 closed=254,080,725 vs 269412 closed=319,555,963）。**done被覆は
転移しない**: 各軌道のcは各軌道でgrindする必要がある。共有されるのは分割木
（DP計数の木構造）のみ。

## 含意

- same-eクラスタのpending葉分割基盤（phase A出力）は軌道間で再利用できる。
- 269416（cluster 5最後の未主張whale・同一e）は269412/269414の分割木流用の
  有力候補。ただし流用前に269416自身のrecordで同一性を検証すること。
- critical path（rep 269329・~91日/N並列）にも、同一e軌道が見つかれば分割木の
  計算と検証を共有できる。

## 未解決

- 同一e ⟹ 同一(k, t-structure) の形式的証明（K2564アドエンダムとの演繹関係）。
- 269416での同一性検証（record未取得）。
- maxCircle(65)<=64 は open・11×11空盤は **UNKNOWN 不変**・verdicts不消費。
