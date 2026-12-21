---
id: K1376
title: PG(2,5) s=4 size-13軌道のframe明示構成・orbit15-4の完全特徴付け・hist同値対のconic数による分離
kind: proposition
status: proved
topics: [blocking-sets, finite-geometry, orbit-classification, pg25]
aliases: [PG(2,5) s=4 orbit structure, frame construction maximal safe, orbit15-4 characterization]
relations:
- type: extends
  target: K1375
  note: K1375 構造addendum の未解決3点 (size-13 の 6点軌道の幾何学的特定と frame からの
    明示構成・orbit15-4 の特徴付け・line_hist 同値対 15-2/15-3 の分離不変量) を解決。
- type: depends_on
  target: K1370
  note: 全列挙 dump (sha256 9af9a06a...) の size-13/15 全 mask および個数・軌道構造を
    前提に、構成の全数一致を双方向で検証した。
- type: depends_on
  target: K1365
  note: 補集合双対性により size-18/16 最小DB族に明示構成が転写される。
artifacts:
- path: research/experiments/pg25-s4-orbit-structure-20261128/README.md
- path: research/experiments/pg25-s4-orbit-structure-20261128/out/results.json
- path: research/experiments/pg25-s4-orbit-structure-20261128/out/verify_log.txt
---

## 主張 (PG(2,5) 有限全数・一般 q への外挿なし)

1. **frame 明示構成**: 任意の frame (4-arc) F に対し、S(F) := F ∪ {F の3対角点}
   ∪ {F の各辺 (6辺) 上の、その辺の対角点の辺の2 frame点に対する調和共役}
   は 13点の 4-safe 極大集合。F ↦ S(F) は 15,500 frame と size-13 軌道 (K1375) の
   全単射で、各 S 内で S(F')=S を満たす frame F'⊆S はちょうど1個。
   S の 9 本の 4-secant は 6辺と 3対角線。
2. **orbit15-4 の特徴付け**: orbit15-4 (15,500個・安定化群 24) は
   S(ℓ,v,X) := X ∪ ⋃_{y∈ℓ∖X}(vy∖{v,y}) (ℓ: 直線・v∉ℓ・X⊂ℓ, |X|=3) の形の集合
   ちょうど全体。parametrization (ℓ,v,X) ↔ S は全単射で 15,500 = 31·25·C(6,3)。
   ℓ = S の唯一の 3-secant・X = S∩ℓ・v = stab(S) の不動点。
3. **分離不変量**: line_hist [0,5,6,7,13] を共有する size-15 の2軌道 (K1375 id2:
   93,000個・id3: 186,000個) は「S に含まれる conic (6-arc) の個数」で分離される
   (id2 = 20・id3 = 22)。5-arc 個数 (346/345) も分離する。

## 証明構造と証拠

- 1と2: 正準代表での有限直線検査 (機械) + PGL(3,5) の推移性 (frame / (ℓ,v,X)) +
  構成の PGL 同変性 (対角点・調和共役は射影不変) により全 frame/triple に拡大。
  さらに 15,500 frame 全件・15,500 (ℓ,v,X) 全件の直接機械検査 (safe+maximal
  0失敗・distinct 15,500・出版 dump の当該 size 全 mask と双方向一致・
  一意性 15,500/15,500・表現多重数すべて1)。
- 3: 軌道内定数性は PGL 同変性 (conic→conic) による。機械: 各軌道 300 成員
  サンプル (全て 20/22)・rep で 5-arc 個数と per-point profile も分離確認。
- 独立実装: Python アフィンモデル (独立ラベリング・直線像 fail-closed 検査
  31/31 PASS) で 1/2 を全件再検証、3 を rep で再現 (20 vs 22)。map 済み正準
  frame から出版 rep mask 0x000739e7 を再現。
- 較正: enum.c 再生成 dump sha256 = K1375 出版 pin と byte一致。orbits.js 再分類
  は出版 orbits25s4.json と rep・サイズ・安定化群位数まで同一。

## 有限観察 (全称主張ではない)

- size-13 rep は conic 10個、orbit15-4 rep は conic 20個を含む。
- orbit15-4 の 15,500 = #4-arcs (K1375 で未解釈だった一致) は偶然: 31·25·20 と
  4-arc 側とは独立な分解。
- 13軌道のうち特徴付け済みは size-13・15-4・16-2・16-5 の4つ。

## 備考

- 仮番号 K1376 (items dir は contents API 1000件 cap で衝突 check が不完全なため、統合時再採番判定)。
- 標準 11×11 空盤・19 central-reply roots・二石 root {60,27}・第三手 {100,108}・S2・
  全 closure class は全時点 UNKNOWN・verdict 不消費。

## 追記 (2026-11-28 conic-invariant addendum・同日第2commit)

- **(line_hist, conic数) の組は13軌道の完全不変量**: 全13 rep で組が相異なる
  (hist 同値は 15-2/15-3 のみ・conic 数 20/22 で分離。他は hist で分離済み)。
  conic 数単独では不十分 (15-1=15-3=22・15-2=15-4=20)。
  軌道内定数性は PGL 同変性。JS/Python 独立実装で全13値一致
  (research/experiments/pg25-s4-orbit-structure-20261128/out/conic-invariant-addendum.md)。
