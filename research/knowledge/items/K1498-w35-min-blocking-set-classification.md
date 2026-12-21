---
id: K1498
title: "W(3,5) 最小blocking setの完全分類: すべての最小blocking set（τ=29）はpencil族に属する"
kind: computation
status: computed
topics: [geometry, search-methods, verification, certificates]
aliases: []
relations:
  - {type: extends, target: K1489, note: "K1489のW(3,5)におけるK≤28の最小blocking set不存在censusをK=29まで拡張し、最小blocking setの完全分類を確定"}
  - {type: verifies, target: K1490, note: "K1490のpencil族（tau=29, q=5で9,425個の0含有族集合）がW(3,5)の最小blocking set全体と一致することを、群軌道分解による9枝の完全censusで独立に確認"}
  - {type: related, target: K1492, note: "K1492のSA/LNSヒューリスティック検証に対し、決定的で網羅的な枝刈り探索による裏付けを与える"}
  - {type: related, target: K1465, note: "q=3カナリア（W(3,3) K=11 forced{0}でちょうど99解、K1465/K1489の値と一致）が本census器censusEの健全性の独立anchor"}
artifacts:
  - {path: research/experiments/w38-w35-min-blocking-classification-20261201/censusE.js, role: solver, note: "除外分割分岐つき完全census器（censusSのP1/P2/P3/P4枝刈りを継承、q=5で約2,477倍の重複排除）"}
  - {path: research/experiments/w38-w35-min-blocking-classification-20261201/group_verify.js, role: verifier, note: "G0（15,000元）のペア軌道と族の不変性を検証する独立検証器"}
  - {path: research/experiments/w38-w35-min-blocking-classification-20261201/README.md, role: manifest, note: "再現手順・sha256・9枝のmeta"}
  - {path: research/experiments/w38-w35-min-blocking-classification-20261201/outputs/verify_summary.json, role: manifest, note: "全ブランチのcount/sha256/meta/checks、union 1701=1701、群検証、K28整合の機械可読サマリ"}
  - {path: research/experiments/w38-w35-min-blocking-classification-20261201/outputs/branch_0-1-2_K29.txt, role: data, note: "forced{0,1,2} K=29 census: 165解フルリスト、EXHAUSTED"}
  - {path: research/experiments/w38-w35-min-blocking-classification-20261201/outputs/branch_0-1-6_K29.txt, role: data, note: "forced{0,1,6} K=29 census: 0解、EXHAUSTED（{0,1,6}を含む最小blocking setは存在しない）"}
  - {path: research/experiments/w38-w35-min-blocking-classification-20261201/outputs/branch_0-1-31_K29.txt, role: data, note: "forced{0,1,31} K=29 census: 0解、EXHAUSTED"}
  - {path: research/experiments/w38-w35-min-blocking-classification-20261201/outputs/branch_0-1-2_K28.txt, role: data, note: "K=28整合チェック（0解、EXHAUSTED、K1489との整合）"}
  - {path: research/experiments/w38-w35-min-blocking-classification-20261201/outputs/census_q3_canary.txt, role: data, note: "q=3カナリア: 99解、EXHAUSTED"}
  - {path: research/experiments/w38-w35-min-blocking-classification-20261201/outputs/group_verify_q5.txt, role: data, note: "群検証フル出力（G0=15,000元、9ペア軌道、族不変性、点推移性）"}
---

# W(3,5) 最小blocking setの完全分類

## 命題

W(3,5)（AG(2,5)の156点上のblocking set問題、board.txtの点集合）において、サイズ29の最小blocking setで点0を含むものはすべてK1490のpencil族（0含有9,425集合）に属する。さらに群G0（点0を固定する生成群、15,000元）のペア軌道分解により、サイズ29の最小blocking setは（0を含むか否かにかかわらず）すべてpencil族に属する。

## 対象範囲

- 盤: W(3,5)、156点（board.txt、sha256 5f07cceccb9291d4a711fd0c4db18d74a8761854558f59bfa30669e7d0667675、出版盤とbyte一致）。
- K（blocking setのサイズ上限）: K=29（最小値。K=28以下の不存在はK1489と整合、censusE forced{0,1,2} K=28で0解・EXHAUSTED）。
- 0を含むblocking set全体を、G0の9つのペア軌道の代表三重組 forced{0,1,2},{0,1,6},{0,1,31},{0,1,56},{0,6,7},{0,6,8},{0,6,11},{0,6,12},{0,6,13} に分けて各枝を完全census。各枝はcensusE.jsによる除外分割分岐（枝iは候補c_iを選びc_0..c_{i-1}を部分木で禁止する完全分割で、各解をちょうど1回生成）によりEXHAUSTED。

## 現在の根拠（有限計算、EXHAUSTIVE）

- 9枝すべてSTATUS EXHAUSTED、解数 165/0/0/150/615/615/150/454/454（合計1,701、重複なし）。
- 各解はblockingかつサイズ29かつforced三重組を含むことを検証済み。全1,701解がpencil族（family_q5の0含有9,425集合）に含まれ、族側の代表三重組含有数（165/0/0/150/615/615/150/454/454、合計1,701）と完全一致。非pencil解は0。
- 群検証（group_verify.js）: 9代表ペアがG0の9ペア軌道（sizes 60,125,125,375,750,1500,3000,3000,3000、合計11,935）を全被覆。族の0含有9,425集合が31生成元すべてで不変（よってG0不変）。全transvectionが156点上推移的（0の軌道=156）。よって g(B)∈族 ⇒ B∈族 が閉じ、0を含まない最小blocking setもG0元で0を含む像に移せ、上のcensusが全ケースを被覆する。
- q=3カナリア: W(3,3) K=11 forced{0}でちょうど99解（重複なし・EXHAUSTED・族と一致）。K1465/K1489の値99と一致し、censusEの健全性の独立anchor。
- 副産物: {0,1,6}または{0,1,31}を含むblocking setはK=29でも存在しない（K1489のK≤28結果のK=29拡張）。
- 有限完全計算（EXHAUSTIVE）であり、W(3,q)の一般qへの全称主張ではない。q≠5への拡張はK1490・K1492・K1497の別枠。

## 限界・注意

- censusEの枝刈り数学（P1/P2/P3 Lagrangian双対/P4）はcensusS.jsと同一で、banned点は健全性保守側にのみ作用する。決定的で、各枝の再現コマンドとsha256はverify_summary.jsonとREADMEに記録済み。
- 615/454解の枝のフル出力はサイズ節約でキットに同梱せず、sha256と再現コマンドで照合する（READMEに明記）。
- 11×11標準空盤・19 roots・二石root {60,27}・第三手 {100,108}・全closure classは全時点UNKNOWNのままで、本項目はいかなるverdictも消費しない。
