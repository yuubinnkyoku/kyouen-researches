---
id: K1383
title: AG(2,3) (=Hesse配置 9₄12₃) の PG(2,q) 埋め込み: q≤13 全数・計数公式・q ≢ 2 mod 3 予想 (q=5,8,11 非存在)
kind: proposition
status: proved
topics: [steiner-triple-system, ag23-embedding, hesse-configuration, finite-geometry, general-q]
aliases: [AG(2,3) embeddings in projective planes, Hesse configuration realizability, STS(9) projective embedding]
relations:
- type: extends
  target: K1382
  note: K1382 型III (280軌道 = AG(2,3) 埋め込み) の一般q問題 (K1382 レジューム) への
    有限掃引と予想。q=4 の 280 は K1382 軌道と較正一致。
- type: related
  target: K1380
  note: q=7 の埋め込み総数 26,068 が K1380 の PG(2,7) 三角形数と偶然一致
    (q=4, 9 では不一致なので偶然として記録)。
artifacts:
- path: research/experiments/ag23-hesse-embedding-q-sweep-20261128/README.md
  role: document
- path: research/experiments/ag23-hesse-embedding-q-sweep-20261128/out/verification.json
  role: data
- path: research/experiments/ag23-hesse-embedding-q-sweep-20261128/scripts/ag23_embedding_search.js
  role: solver
scope: q ≤ 13 の8素体冪は有限全数 (機械)。一般q (q ≥ 16) の存在条件・計数公式は予想。
evidence: 宣言 (99c706f3・publish-then-execute・宣言前scratch開示) 後の fresh 機械検証
  (native Node・exit 0・design検査 fail-closed・q=4 で K1382 出版値 280 と較正一致)。
  一般q予想は m(q) の一様性 (全 (c,g) 対がちょうど m 個) と GF(q) の1の原始3乗根との
  整合に基づく heuristic であり、全称証明ではない。
---

# AG(2,3) (Hesse配置) の PG(2,q) 埋め込み

## 定義

S ⊆ PG(2,q) が AG(2,3) 埋め込みであるとは、9点からなり、12本の PG(2,q) 直線が S 内に
ちょうど3点をもち、それら12 triple が S の点対をちょうど1回覆う (STS(9)) こと。
全直線が S を {0,1,3} 点で刺す (非退化・K1382 型IIIの性質)。

## 主結果 (q ≤ 13・有限全数)

| q | 総数 | 備考 |
|---|---|---|
| 3 | 13 | m=1 |
| 4 | 280 | K1382 型III軌道と較正一致・m=2 |
| 5 | 0 | 非存在 |
| 7 | 26,068 | m=2 |
| 8 | 0 | 非存在 |
| 9 | 98,280 | m=1 |
| 11 | 0 | 非存在 |
| 13 | 3,752,476 | m=2 |

計数公式 (機械検証): **総数 = m(q)·(q−1)²·q²·(q²+q+1)·(q²+q)/432**、
m(q) = 2 (q ≡ 1 mod 3)・1 (q ≡ 0 mod 3)・非存在 (q ≡ 2 mod 3)。

一様性 (機械検証): 錨 (A,B,D)=(e1,e2,e3) を固定したとき、c ∈ line(A,B)∖{A,B}・
g ∈ line(A,D)∖{A,D} の各 (q−1)² 組に対し、有効な e ∈ line(c,g) は**ちょうど m(q) 個**で
ある (q=5,8,11 では0個)。導出 (f = line(B,g)∩line(D,e) 等の決定的交点) の後の
非退化検査に落ちる解 (退化解) は全 q で 0。

計数の導出: 錨付き解数 × N(N−1)(N−q−1)/432。AGL(2,3) は AG(2,3) の非共点順序3点対上で
sharply transitive (|AGL(2,3)| = 432 = 9·8·6) なので、各埋め込みは PG 非共点順序3点対を
ちょうど432個もつ (追加共線は「単一PG直線が S の4点を含む」形のみで、これは型検査で排除)。

## 一般q予想 (全称主張ではない)

**AG(2,3) は PG(2,q) に埋め込める ⟺ q ≢ 2 (mod 3) (q ≥ 3)。**
m=2 ⟺ GF(q)* が位数3の元をもつ (q ≡ 1 mod 3)、m=1 は標性3 (q ≡ 0 mod 3) での
方程式の退化に整合する。q ≡ 2 mod 3 では GF(q) が1の原始3乗根を含まず、
錨付き探索の全候補が失敗する (q=5,8,11 で機械確認)。
Hesse配置 (非特異3次曲面の9変曲点+12変曲線・9₄12₃) として古典的に既知の
可能性があるが、文献照合は本項の範囲外とする。

## 限界

- q=2 は自明に不可能 (PG(2,2) は7点 < 9)。
- q ≥ 16 (特に q=16,17,19 で予想の追加検証) は未実行。PG(2,16) は273点で
  掃引コストは構築 ~1-2分と見積もられる (長期レーン向き)。
- 「⟺ q ≢ 2 mod 3」は予想であり全称証明なし。退化解ゼロの一般q証明もなし。
- 標準11×11空盤・19 central-reply roots・二石root {60,27}・第三手 {100,108}・S2・
  全closure class は全時点 UNKNOWN・verdict 不消費。
