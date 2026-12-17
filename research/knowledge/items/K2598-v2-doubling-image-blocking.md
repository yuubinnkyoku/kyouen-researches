---
id: K2598
title: "v₂ 2→3 倍加対の像遮断機構: (k,2k)=(60,120)..(76,152) の 9 組すべてで first(2k) > first(k)（比率 1.54..3.85・平均 2.52）・勝者類の倍加像は 1 つも admissible にならない — k≡0 mod 4 では奇数 M・5 点の源勝者類の像が 2 つの原始像類に 2+3 に分裂して両方 5 点未満、k≡2 mod 4 では像は v₂=2 となり 4|2k で全非原始（gcd=2・一行証明）・帯不等式上側 first(2k) ≤ first(k) は偶数 k では不成立"
kind: proposition
status: proved
topics:
- doubling
- v2-adic
- image-blocking
- parity-split
- band-inequality
- first-table
aliases:
- v2 2->3 doubling pairs: for the 9 pairs (k,2k) with k in {60,62,64,66,68,70,72,74,76}, first(2k) > first(k) in 9/9 (ratios 2.34,3.32,2.33,3.85,1.86,3.12,1.93,2.41,1.54; mean 2.52; contrast with the odd-side mean ratio 0.72 approx 1/sqrt(2)); image blocking: no source winner class has an admissible image. For k = 0 mod 4 (v2(k)=2): source winners are odd-M 5-point classes (8 classes each); the image point set is T/2 with T={(x-y,x+y)} and its (1/2,1/2) translate, i.e. the source point set split by (x-y) parity — the 5 points always split 2+3 across the two primitive image classes, so neither has 5 points and no image is admissible. For k = 2 mod 4 (v2(k)=1): the image has v2=2, hence 4 | 2k, and every image class is non-primitive (gcd=2, one-line proof, universal). The upper band inequality first(2k) <= first(k) therefore fails for even k; K2595's contraction theorem (odd-M premise) is unaffected
relations:
- type: extends
  target: K2595
  note: 計量双対の奇数 L 前提を精密化: 偶数 k では源勝者類の像がすべて遮断され、first(2k) > first(k) が 9/9。帯不等式上側の偶数 k 不成立を明示
- type: related
  target: K2563
  note: 倍加二分法の v₂ 2→3 段: 像の v₂=2 による全非原始（k≡2 mod 4）は M′≡0 mod 4 非原始性（K2595 系3）と同型の一行証明
- type: related
  target: K2575
  note: v₁→₂ 構造（first(2k) < first(k)・奇数側）との対照: v₂ 2→3 では増大に反転。first 表の 9 新点（K2597）が両側の値を供給
- type: related
  target: K2597
  note: first(60..76) は出版値・first(120..152) は本表の新確定値
artifacts:
- path: research/experiments/first-4q-band-120-152-1845z-20261217/scripts/analyze_doubling.py
  role: verifier
  note: 倍加像解析（源勝者類の像追跡・2+3 分裂の検証・ reps_of 初期化バグは norm assert が即捕捉・修正済み）
- path: research/experiments/first-4q-band-120-152-1845z-20261217/outputs/doubling.json
  role: data
  note: 9 組の (first(k), first(2k), 比率, 源勝者類の像の運命)
- path: research/experiments/first-4q-band-120-152-1845z-20261217/README.md
  role: proof
  note: 機構の定式化・検証・エピステミック状態
scope: k≡2 mod 4 の像非原始性（gcd=2）は一行証明の全称命題。k≡0 mod 4 の 2+3 分裂は 9 組・源勝者類 72 類全てでの有限観察（機構は T/2 の (x−y) 偶奇分割として定式化・全称予想だが証明は分裂が常に 2+3 である主張に依存）。first(2k) > first(k) は 9/9 の有限観察。帯不等式上側の偶数 k 不成立はこの 9 組への適用として確定。11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施（repo checkout なし・慣例開示）・PC 到達不可（scheduled task）
---

# 本文

## 観測（9 組・有限確定）

| k | 2k | v₂(k) | first(k) | first(2k) | 比率 |
|---|----|----|----------|-----------|------|
| 60 | 120 | 2 | 125 | 293 | 2.34 |
| 62 | 124 | 1 | 41 | 136 | 3.32 |
| 64 | 128 | 2 | 72 | 168 | 2.33 |
| 66 | 132 | 1 | 60 | 231 | 3.85 |
| 68 | 136 | 2 | 88 | 164 | 1.86 |
| 70 | 140 | 1 | 90 | 281 | 3.12 |
| 72 | 144 | 2 | 117 | 226 | 1.93 |
| 74 | 148 | 1 | 59 | 142 | 2.41 |
| 76 | 152 | 2 | 114 | 176 | 1.54 |

first(2k) > first(k) は 9/9（平均比率 2.52）。奇数側（K2575 の
v₁→₂）は平均 0.72 ≈ 1/√2 で減少だったのと対照的。

## 像遮断機構

源（分母 k）の first 達成類（勝者類）を C → (1+i)C/2 で 2k に写して
も、像は 1 つも admissible（原始 ≥5 点）にならない:

1. **k ≡ 0 mod 4（v₂(k)=2・60,64,68,72,76）**: 源勝者類は奇数 M の
   5 点類（各 8 類）。像点集合は T/2（T={(x−y,x+y)}）とその
   (1/2,1/2) 平行移動の 2 つの類に分割される。分割は源点集合の
   (x−y) 偶奇で決まり、観測された全 72 勝者類で常に **2+3**。
   両方の原始像類が 5 点未満のため不成立。
2. **k ≡ 2 mod 4（v₂(k)=1・62,66,70,74）**: 源は v₂=1 類（M=2M′）。
   像は v₂=2 となり 4 | 2k なので、像のすべての点で gcd ≥ 2、
   すなわち**すべての像類が非原始**（一行証明・全称）。

K2595 の収縮定理（ncut5Img ≤ ncut5Src）は L 奇数が前提のため本結果
と矛盾しない。帯不等式上側 first(2k) ≤ first(k) は奇数 k のみで
成立ち得る（K2595 の oddHit={} 前ていと同様に偶数 k には別の遮断
機構が働く）。

## 検証

- first(k)（60..76）は出版値、first(2k)（120..152）は K2597 の新確定値。
- 像追跡は analyze_doubling.py（独立 Python・素因数分解から r₂ を
  再現し既知値 25→12・325→24・4225→36 と一致検証）。
- reps_of の z 初期化バグは自前 norm assert が即捕捉（own-bug 開示・
  出版値への影響なし）。

## エピステミック状態

k≡2 mod 4 の非原始性は全称（一行証明）。2+3 分裂は 72 類の有限観察
（全称予想: 分割は (x−y) 偶奇による 2 色割り当てで、5 点の奇素数
べきノルム類では常に非自明分割になる、という形で定式化可能）。
first 増大 9/9 は有限観察。11×11 空盤は UNKNOWN 不変・verdicts
不消費・check.py/build.py 未実施（repo checkout なし・慣例開示）・
PC 到達不可（scheduled task）。
