---
id: K1380
title: PG(2,5) 最小2重ブロッキング集合の完全鏡像構造分類 (全13軌道・size 15..18) + 三角形3辺和と conic exterior の一般q系
kind: proposition
status: proved
topics: [blocking-sets, double-blocking, finite-geometry, pg25, mirror-duality]
aliases: [minimal double blocking PG(2,5) classification, triangle side-union double blocking, conic exterior double blocking]
relations:
- type: depends_on
  target: K1365
  note: 補集合双対 (t = q+1−s)。本項の鏡像分類の前提。
- type: depends_on
  target: K1370
  note: t≥2 双対の6盤スイープ・PG(2,5) s=4 の両側census (1,587,975) が鏡像計数の前提。
- type: depends_on
  target: K1375
  note: 13軌道census・出版 orbits25s4.json の rep・安定化群。
- type: depends_on
  target: K1378
  note: 全13軌道の構造パラメータ化 (束グリッド・AGブロッキング・3+3束・族A/B・frame)。
    鏡像構造の記述はこれを反転したもの。
- type: extends
  target: K1378
  note: K1378 レジューム (a)(iii)「最小DB族15..18への構造転写」を完了。
- type: related
  target: K1372
  note: PG(2,3) minDB 9:234 は三角形3辺和の全体であることが本項の一般q系から従う
    (234 = C(13,3) − 13·C(4,3) も一致)。
- type: related
  target: K1373
  note: PG(2,9) の min ∈ [19,26] に対し三角形系は 3q = 27 を与える (既知上界と整合)。
artifacts:
- path: research/experiments/pg25-min-double-blocking-mirror-20261128/README.md
  role: document
- path: research/experiments/pg25-min-double-blocking-mirror-20261128/out/results.json
  role: data
- path: research/experiments/pg25-min-double-blocking-mirror-20261128/out/verify_log.txt
  role: data
- path: research/experiments/pg25-min-double-blocking-mirror-20261128/scripts/verify.js
  role: solver
scope: PG(2,q) の t=2 (2重ブロッキング) と s = q−1 safe の補集合双対。PG(2,5) は有限全数、一般q系は証明つき命題。
evidence: 機械検証 (Node.js 単一実装・PGL(3,5) 372,000 全群・fail-closed 位数 assert・2走 byte-identical) と
  数学証明の両方。PG(2,5) の分類は K1370 の全数census からの演繹 + 13 rep・両族の構成の直接照合。
  一般q系は本項の証明により全称成立、q=3,5,7 が較正。
---

# PG(2,5) 最小2重ブロッキングの完全鏡像分類と一般q系

## 補題1 (双対・一般q・証明)

PG(2,q) で S の補集合を C とすると、各直線 ℓ (|ℓ| = q+1) で
|ℓ∩C| ≥ t ⟺ |ℓ∩S| ≤ q+1−t なので、C が t 重ブロッキング ⟺ S が s = q+1−t safe。
包含反転により C 極小 ⟺ S 極大 (K1365 の t≥2 版)。

## 補題2 (極小判定・一般q・証明)

C を t 重ブロッキング集合とする。C∖{p} が t 重ブロッキングでない
⟺ p を含む直線で |ℓ∩C| = t のものが存在する。
よって **C が極小 ⟺ C の各点が「C とちょうど t 点で交わる直線」を少なくとも1本もつ**。

## 主定理 (PG(2,5)・有限全数)

PG(2,5) の最小2重ブロッキング集合 (t=2) は size 15: 595,975 / 16: 604,500 /
17: 372,000 / 18: 15,500 の計 1,587,975 個で、PGL(3,5) 作用下にちょうど13軌道あり、
いずれも K1378 の極大 4-safe 13軌道の補集合として明示構造をもつ (対応表は
experiment README)。構造の骨子:

- size 15 (6軌道): ①C∪ℓ0 型 (C = 9点affine blocking・2型) ②**conic exterior 15点**
  (3,100個) ③束グリッド鏡像 {v}∪ℓ1∪ℓ2∪{除外4点} (arc型/3共線型) ④**三角形3辺和**
  (3,875個・3q=15)。
- size 16 (5軌道): C∪ℓ0 (|C|=10)・3+3束鏡像 {v}∪E∪(単点線残り×3) 2型・
  族B鏡像・S(ℓ,v,X) 鏡像 (X と ℓ∖X の役割交換型 {v}∪(ℓ∖X)∪⋃_{x∈X}(vx∖{v,x}))。
- size 17 (1軌道): 族A鏡像 {v}∪(除外点 1+3×5)。
- size 18 (1軌道): frame構成 S(F) の補集合。

検証: 13 rep の補集合は全て2重ブロッキングかつ極小 (各点除去全数)・13鏡像軌道は
正準形で相互分離・鏡像censusは K1370 の出版値と一致・三角形族・conic exterior 族は
全数 (3,875 / 3,100) で minDB かつそれぞれ 16-5 / 16-2 の鏡像軌道と一致。
_PG(2,5) における全称は K1370 の有限全数census からの演繹である。_

## 系1 (三角形定理・全 q≥3・証明)

3本の非共点直線 (三角形の辺) の和集合は常に最小2重ブロッキング集合でサイズ 3q。
個数は C(q²+q+1, 3) − (q²+q+1)·C(q+1, 3)。
証明: 2重ブロッキング性は直線と3辺の交差点の一致の分析 (頂点通過でちょうど2点)。
極小性は補題2: 辺上の非頂点 p に対し m = p と対頂点 v23 を結ぶ直線は
|m∩(C∖p)| = 1、頂点 v12 に対し v12 を通る非辺直線 m は |m∩(C∖v12)| = 1。
機械確認: q=3 (234個 = PG(2,3) size-9 minDB の全体・K1372 と一致)・
q=5 (3,875個)・q=7 (26,068個) すべて全数で minDB。

## 系2 (conic exterior の三段階・q奇・証明)

conic の exterior 点 (2本の接線を含む点・q(q+1)/2 個) の集合 E について:

1. **q=3**: 2重ブロッキングでない (secant 上の exterior 点は (q−1)/2 = 1個)。
2. **q=5**: 最小2重ブロッキング (15点)。PG(2,5) では 3,100個 = 16-2
   「conic∪内部点」の鏡像軌道。
3. **q≥7 奇**: 2重ブロッキングだが極小でない。tangent に q 点・secant に (q−1)/2 点・
   exterior線 (conic と無関係な直線) に (q+1)/2 点の exterior 点をもち、t=2 の
   直線が存在しないため補題2の対偶で非極小。

証明: q奇では各点の接線本数は 0/1/2 本 (conic 点で1)。tangent t_p ∖ {p} の各点は
他の接線との交点 (2点の接線の交点は対ごとに一意) なので tangent 上の exterior は
ちょうど q 個。secant・exterior線の exterior 点数 (q−1)/2・(q+1)/2 は分点計数
(個数は機械で q=5: 5/2/3・q=7: 7/3/4 と確認)。q=5 の極小性: 各 exterior 点は
(q−1)/2 = 2 本の secant をもち、その secant の exterior 点はちょうど2点なので
補題2が成立。q=3 は secant が1点で不成立、q≥7 は全直線で ≥3 点のため非極小。
機械確認: q=3 全数 (234 conic すべて非2重ブロッキング)・q=5 全数 (3,100 すべて
minDB)・q=7 サンプル200 (すべて2重ブロッキング・非極小・全28点の除去でブロッキング
維持)・q=9 サンプル200 (GF(9)・線型 10/45/36・tangent 9/secant 4/exterior線 5・
すべて2重ブロッキングかつ非極小・全45点の除去でブロッキング維持)。

## 系3 (三角形定理の偶数q・q=4・機械)

q=4 でも成立: GF(4) で三角形3辺和 1,120個 (C(21,3)−21·C(5,3)) はすべて size 12 の
minDB で、PGL(3,4) (60,480・全群) に対する安定化群 54 (= S3 × (q−1)² = 6·9)・
軌道 1,120 は K1372 の出版した 12点 minDB 3軌道のうちの 1,120軌道と一致する。
よって **PG(2,4) の 1,120軌道 = 三角形3辺和の族** という構造同定が得られる。

## 限界

- PG(2,5) の主定理は K1370 census (2^31 全列挙) への依存を含む有限結果。
- 系1 (三角形) は証明が q≥2 で機能、機械確認は q=3,4,5,7。q≥8 は証明のみ。
- 系2 (conic exterior) は q奇で証明、機械確認は q=3 (全数)・q=5 (全数)・
  q=7・q=9 (各200サンプル)。q≥11 は証明のみ。
- min = 3q の下界 (PG(2,9) の [19,26] など) には触れない。
- 標準11×11空盤・19 central-reply roots・二石root・第三手・S2・全closure class は
  全時点 UNKNOWN・verdict 不消費 (bookkeeping のみ)。
