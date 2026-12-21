---
id: K2400
title: "D4G親のsuperlattice完全族掃引 LAT4-D4G-SUPER-SWEEP: index m∈{2,3}・55格子とcyclic diagonal族9格子（Z4+Z(1/m)(1,1,1,1)・D4+Z(1/m)(1,1,1,1)）のach(L)完全census——{11,13,14,15}は計64新格子でも不実現（K2395+K2399と併せ1528格子のnegative census拡大・rank-4 open不変）・D4G族のach union={2,3,4,5,6,8,12,16}で7/9/10は族内不実現・12を19格子・16を13格子が達成・アンカーD4Gi2-08≡D4d8（D4G+Z(1,1,1,1)/8とD4+Z(1,1,1,1)/8の2構成が同一格子）・diagonal族のm-parity 3分類（m odd→{2,3,4,5}・m≡2(4)→{2,3,4,5,6}・4|m→{2,3,4,6,8}）・D4+diag/2冪は一定{2,4,8,16}・K2395出版576行の第3独立実装照合（576/576一致）・K2393 repro12再現（D4G訂正行含む）"
kind: computation
status: computed
topics: [geometry, multiplayer, variants, verification]
aliases: [LAT4-D4G-SUPER-SWEEP, D4G-SUPERLATTICE-FAMILY, DIAGONAL-CYCLIC-FAMILY, R4-OPEN-NEGATIVE-CENSUS, K2395-THIRD-CHECK]
relations:
  - {type: extends, target: K2395, note: "K2395のsuperlattice族掃引（Z4/D4親・index m∈{2,3,4,5}）を残る小indexG族親D4Gへ拡張: 同一のS1対応・同一の列挙規約で index 2（15格子）・3（40格子）の全superlatticeのach(L)を完全census。併せてsweep範囲外のcyclic diagonal族 Z4+Z(1/m)(1,1,1,1)（m∈{6,7,8,9,10,12,16}）・D4+Z(1/m)(1,1,1,1)（m∈{8,16}）をcensus（計64新格子）"}
  - {type: verifies, target: K2395, note: "K2395出版CSV（lattices-m234.csv・lattices-m5.csv）のうち本kitのスコープと重なる576行（Z4 m∈{2,3,4,5}の366+D4 m∈{2,3,4}の210）を独立実装（machinery抽出再実装・窓修正済み・join keyは(親,m,(Z/m)^4部分群の元集合)で正準生成子規約に非依存）でper-lattice照合: ach・f_vector・rho2・detGram・relevant_count・cell_typesが576/576一致（K2399の732/732に次ぐ第3の独立確認）"}
  - {type: extends, target: K2399, note: "K2399次課題(a)『D4Gのような小indexのG族』候補を実施。K2399のA4/A4*族掃引と併せ、4古典親（Z4/D4/A4/A4*）+D4G親のsuperlattice negative censusは1528格子になる"}
  - {type: related, target: K2393, note: "K2393 repro12（修正窓c*=2D·num/den）を再現: 11/12行がK2393出版表と一致し、D4G行はK2395訂正マーカー後の真値ach={2,4,8,16}（16頂点4-cube×16のみ）と一致。本kitの窓中心はK2395訂正と同一修正（旧中心y/(2D)の被覆保証欠落がK2393 D4G行のtruncation artifactの原因）"}
  - {type: extended-by, target: K2405, note: "次課題(b)『diagonal族 m-parity 3分類の一般 m 定理化』を K2405 が決着: Z4d を guard 上限26値・D4d 4値に拡大し3分類を signature（ach・f・rel・胞型）単位で確定。4|m は Theorem B（ach={2,3,4,6,8}・rho2=5/16+1/m²・手証明）・odd/≡2(4) の rho2 閉形式も確定（2独立計算）"}
artifacts:
  - {path: research/experiments/lat4-d4g-super-sweep-1347z-20261215/scripts/superlat_census.js, role: verifier, note: "純JS・依存なし・全積2^52ガード・決定論的LCG・sha256自己検査・L1-L4認証（K2393と同一枠組）+superlattice掃引driver（repro12・Z4/D4タワー・D4Gタワー・diagonal族・pin照合）"}
  - {path: research/experiments/lat4-d4g-super-sweep-1347z-20261215/output/superlat-log.json, role: data, note: "run1正本（652格子・checks=2,978,225・failures=0・3回byte-identical・per-latticeにbasis・ach・onset_hist・cell_types等）"}
  - {path: research/experiments/lat4-d4g-super-sweep-1347z-20261215/output/lattices-d4g.csv, role: data, note: "新64格子のper-lattice行（K2395 CSVと同一カラム構成）"}
  - {path: research/experiments/lat4-d4g-super-sweep-1347z-20261215/output/crosscheck-k2395.txt, role: data, note: "K2395 576行照合結果（576/576一致・0差分）"}
  - {path: research/experiments/lat4-d4g-super-sweep-1347z-20261215/scripts/crosscheck_k2395.py, role: verifier, note: "照合スクリプト（join keyは部分群元集合・正準生成子規約に非依存）"}
  - {path: research/experiments/lat4-d4g-super-sweep-1347z-20261215/MANIFEST-sha256, role: manifest, note: "sha256 manifest"}
---

# D4G親のsuperlattice完全族掃引 (LAT4-D4G-SUPER-SWEEP)

K2395（Z4/D4親・732格子）・K2399（A4/A4*親・732格子）に続き、
K2399次課題(a)の候補「D4Gのような小indexのG族」を実施した。
**D4G = D4 + Z(1,1,1,1)/4**（det 1/2・Voronoi cellは4-cube・訂正後
ach={2,4,8,16}）を親とする index m∈{2,3} の**全** superlattice
（S1対応: m=2は15・m=3は40・計55格子。部分群数は閉形式でkit内ハードチェック）
と、掃引範囲外の cyclic diagonal 族
Z4+Z(1/m)(1,1,1,1)（m∈{6,7,8,9,10,12,16}）・
D4+Z(1/m)(1,1,1,1)（m∈{8,16}）の計**64新格子**をcensusした。
kit内ではK2393 repro12（修正窓）とZ4/D4タワー（K2395照合用576格子）も
同梱実行し、計652格子・checks=2,978,225・failures=0・3回byte-identical。

## census結果（各格子のach(L)はL1-L4認証付き・kit機械検証）

| 族 | m | 格子数 | 族内ach union | 特記事項 |
|---|---|---|---|---|
| D4G親 | 2 | 15 | {2,3,4,5,6,8,12,16} | 12は3格子（D4Gi2-09/11/15）・16は7格子 |
| D4G親 | 3 | 40 | {2,3,4,5,6,8,12,16} | 12は16格子・16は4格子 |
| Z4+diag | 6,7,8,9,10,12,16 | 7 | {2,3,4,5,6,8} | m-parity 3分類（下記） |
| D4+diag | 8,16 | 2 | {2,4,8,16} | D4G（m=4）と同じparallelotope署名 |

## 主要結果

1. **{11,13,14,15}は新64格子でも不実現**: K2395（Z4/D4・732）・
   K2399（A4/A4*・732）と併せると、**5親・計1528 superlatticeの
   有限完全censusでopen値{11,13,14,15}は一つも実現しない**。
   rank-4 openは{11,13,14,15}のまま（各格子のachは全称だが、族の掃引は
   有限censusでありrank-4全体の全称定理ではない）。
2. **D4G族のach union={2,3,4,5,6,8,12,16}（i2とi3で完全一致）・
   7/9/10は族内不実現**: Z4/D4族（7あり）・A4/A4*族（7・9・10あり）と
   の顕著な差異。12を19格子・16を13格子が達成。16の達成は親自身の
   4-cube Voronoi構造との連続性が示唆される（定理化は未実施・開示）。
3. **アンカー（ハードチェック）**: D4Gi2-08（D4G+Z(1,1,1,1)/8・
   D4G親index-2掃引でgens=(1,0,0,0)）と D4d8（D4+Z(1,1,1,1)/8・
   diagonal族構成）は**同一格子**: 両者ともD4Gを含みindex 2で
   拡大するので等しく、ach・f_vector・rho2=49/64・detGram=1/16・
   胞型（16頂点4-cube×16）が完全一致。D4Gの係数空間で
   SB_D4G·(1,0,0,0)/2=(1,1,1,1)/8、D4の係数空間で
   SB_D4·(1,2,1,2)/8=(1,1,1,1)/8であることも手計算で確認。
4. **diagonal族のm-parity 3分類（有限観察・7点）**:
   Z4+Z(1/m)(1,1,1,1) の ach は m odd（7,9）→{2,3,4,5}・
   m≡2 (mod 4)（6,10）→{2,3,4,5,6}・4|m（8,12,16）→{2,3,4,6,8}。
   また D4+Z(1/m)(1,1,1,1) は 2冪 m∈{4,8,16} で一定{2,4,8,16}
   （m=4はD4G自身・訂正後値）。観察であり一般mへの全称主張ではない
   （構成要素格子のL-type解析による証明は次課題）。
5. **K2395 576行の第3独立実装照合（576/576一致）**: ach・f_vector・
   rho2・detGram・relevant_count・cell_typesの全項目一致。
   joinは(親,m,(Z/m)^4部分群の元集合)で行い、正準生成子の規約差に
   非依存。K2395本体・K2399の732/732に次ぐ3つ目の独立確認で、
   半出版状態のK2395データの再現性をさらに強化。
6. **K2393 repro12再現（修正窓）**: 11/12行がK2393出版表と一致し、
   D4G行は訂正値ach={2,4,8,16}と一致（kitは訂正値をpinとして課す）。
   7∈ach(4)はRND2行（7頂点胞）で維持され、ascent（K2391）・
   A4族160格子（K2399）と併せ3構造ルート。
7. **新Delaunay胞型なし**: 新64格子に出現する胞型は
   (5,10,10,5)・(6,13,13,6)・(8,16,14,6)・(12,24,19,7)・(16,32,24,8)
   の5種で、K2395の9型inventory内に留まる。

## スコープの区別（重要）

- 各格子のach(L)はL1-L4認証により**その格子上で全称**。
- 族の完全性はS1+部分群計数（閉形式・ハードチェック）により
  **各親×各mの族としては全称**（取りこぼしなし）。
- 「{11,13,14,15}∉族」は**有限census**でありrank-4全体の全称定理ではない。
  11×11空盤はUNKNOWN（不変）。
- verdicts不消費。check.py/build.py未実行（repo checkoutなし・
  fast-lane慣例・開示）。PC到達不可（scheduled task実行）。

## grade と次課題

- grade: L1-L4はK2393と同一の手証明枠組（本itemでは再証明しない）。
  census・照合・集計はkit機械検証（checks=2,978,225・failures=0・
  3回byte-identical・stderr空・決定論的LCG・全積2^52ガード・
  sha256自己検査・pin照合）。
- 次課題:
  (a) **index m=6の掃引**（(Z/6)^4の位数6部分群は全てcyclic・
      600/親・コストはm=5の約4倍）でnegative censusの拡大。
  (b) **diagonal族m-parity 3分類の定理化**: Z4+Z(1/m)(1,1,1,1)の
      ach決定を一般mで（L-type/Voronoi cellの明示計算で可能な見込み）。
  (c) **D4G族で7/9/10が不実現な構造的理由**（親の2-torsionと
      relevant vectorの配置）の解明。K2399の16不実現観察と対になる。
