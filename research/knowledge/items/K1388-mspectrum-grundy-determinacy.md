---
id: K1388
title: "AG(2,q) s=2 の Grundy の M(S) 決定性 — q=5,7 は完全決定、q=9 は単一例外、q=11 で崩壊"
kind: proposition
status: proved
topics: [grundy, geometry]
aliases:
- Grundy determinacy by size and maximal-extension spectrum
- M(S)-signature determines G(S) for q<=7, fails at q=11
relations:
- type: related
  target: K1298
  note: 一様パリティ則（M 一様なら G=(t-k) mod 2）。本実験の全 4 盤で違反 0
- type: related
  target: K1336
  note: G=2 の機構（子に G=0/G=1 混在）。混合シグネチャでも single-M では G は (k,M) で決まる
- type: related
  target: K1338
  note: AG(2,7) の完全分解（本実験の q7 スペクトラと全数一致）
- type: related
  target: K1353
  note: 錐＋枠二重数え上げ法
- type: related
  target: K1354
  note: AG(2,9) スペクトラ（q9 の G=3 は本項目の例外シグネチャにすべて含まれる）
- type: related
  target: K1389
  note: AG(2,11) 完全スペクトル・シグネチャ表（決定性崩壊の全容）
artifacts:
- path: research/experiments/ag2q-mspectrum-determinacy-20261128/out/cone_ag2q9_py.json
  role: data
  note: q9 の完全シグネチャ表（例外 5|7.8.9 = 15 G1 + 60 G3）
- path: research/experiments/ag2q-mspectrum-determinacy-20261128/out/cone_ag2q11_py.json
  role: data
  note: q11 の完全シグネチャ表（混合 7 シグネチャ、うち 2 つは 3 値）
- path: research/experiments/ag2q-mspectrum-determinacy-20261128/out/witnesses_q9.json
  role: data
  note: q9 例外の分岐プロファイルと witness
- path: research/experiments/ag2q-mspectrum-determinacy-20261128/out/witnesses_q11.json
  role: data
  note: q11 全混合シグネチャの witness
scope: AG(2,q)（q=5,7,9,11）の s=2 キャップゲームにおける「G(S) は (k, M(S)) で決まるか」という問い。
evidence: 各盤で三角形 F の錐の完全 Grundy DP と M(S) メモ、AGL(2,q) 三角形推移性による
---
全盤二重数え上げ（N3・錐/C(k,3)、全項目整数）で全シグネチャ (k, M(S)) の G 分布を決定。
4 独立実装（py 再帰 / py2 BFS / node BigInt / c u128, zig cc）が全盤で完全一致、
錐不変性（各盤 3 三角形）、q=5 全キャップ直接列挙（16,426）一致、
K1386/K1338/K1354/K1358 との全数一致、事前登録値（宣言 0928873）との完全一致を確認。
結果: q=5,7 は混合シグネチャ 0（G は (k,M) で完全決定）。
q=9 は唯一の混合 `5|7.8.9`（錐内 75 = G1 15 + G3 60、全盤 G1 116,640 / G3 466,560。
q9 の G=3 はすべてここ）で、分岐は「S を含む極大キャップのサイズ別個数プロファイル」で
完全分離: G=1 ⟺ {7:8, 8:120, 9:24}、G=3 ⟺ {7:14, 8:84, 9:24}
（「M={9} の 6-子を持つ」は 75 局面すべてで偽。Q: 決定性は個数プロファイルまで拡張すれば回復するか？）。
q=11 は決定性崩壊: 混合シグネチャ 7 個 `5|8.9.10` {G1:60,G2:66}, `5|8.9.10.12` {G1:90,G2:270},
`6|7.8.9` {G1:1440,G3:1360}, `6|8.9` {G0:2892,G1:3840,G3:5740}, `6|8.9.10` {G0:4870,G3:13920},
`6|8.9.11` {G0:144,G1:120,G3:60}, `6|8.9.12` {G0:1420,G3:1800}（錐内カウント）。
うち `6|8.9` と `6|8.9.11` は 3 値混合。witness（`6|8.9`, いずれも M={8,9}）:
[0,1,11,16,23,24] G=0 / [0,1,11,15,23,24] G=1 / [0,1,11,21,23,24] G=3。
最大 Grundy は q=9,11 とも 3 のまま。
---

# M(S) 決定性定理

## 定理（有限全計算による）

AG(2,q) s=2（q=5,7,9,11）で、シグネチャ (k, M(S))（k=|S|、M(S)=S を含む極大キャップのサイズ集合）ごとの Grundy 分布:

| q | 混合シグネチャ | 備考 |
|---:|---:|---|
| 5 | 0 個 | G は (k, M) で完全決定 |
| 7 | 0 個 | 同上 |
| 9 | 1 個（`5|7.8.9`） | 分岐は極大キャップ個数プロファイルで完全分離 |
| 11 | 7 個 | うち 2 つは G∈{0,1,3} の 3 値混合。決定性崩壊 |

## q=9 の唯一の例外

- 例外は 5-キャップで M={7,8,9} のものだけ（錐内 75、全盤 583,200）。
- G との関係: 全盤 G=1 116,640 個と G=3 466,560 個（AG(2,9) の G=3 は全てここ、K1354 一致）。
- 分岐の完全特徴付け（S を含む極大キャップのサイズ別個数）:
  G=1 ⟺ {7:8, 8:120, 9:24}、G=3 ⟺ {7:14, 8:84, 9:24}。75 局面すべてで分離する。
- 「M={9} の 6-子を持つ」は 75 局面すべてで偽（分岐条件ではない、と確定）。

## q=11 の決定性崩壊

- 混合 7 シグネチャ（全数値は evidence と実験キットの `cone_ag2q11_py.json`）。
- `6|8.9`（全盤 166,002,320 局面）は G∈{0,1,3}: 同じ (k, M(S)) であっても
  G が 0 にも 1 にも 3 にもなりうる witness あり。
- それでも maxG=3（K1300 系列の「AG(2,q) は q≤9 で maxG≤3」を q=11 に拡張する形）。

## 注意

- 有限盤（4 盤）の完全計算による主張であり、一般 q への外挿ではない。
  q=13 以降は未調査（レジューム課題: 錐法でそのまま到達可能）。
- single-M シグネチャでは K1298 の一様パリティ則が全 4 盤で違反なく成立
  （viol = 0）。多値 M でも (k, M) で G が決まるシグネチャが大多数。
