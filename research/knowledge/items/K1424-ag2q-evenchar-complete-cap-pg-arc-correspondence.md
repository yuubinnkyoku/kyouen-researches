---
id: K1424
title: "AG(2,q) 完全capとPG(2,q)完全arcの対応 (定理A/B) と 完全capの u∈{0,2} 構造"
kind: proposition
status: proved
topics: [grundy, geometry]
aliases:
- complete AG cap with u=2 extends by the two undecided points at infinity to a complete PG arc
- complete AG cap with u=0 iff S is a complete arc of PG(2,q)
- every complete cap of AG(2,4) and AG(2,8) has u in {0,2} (exhaustive); conjecture for all AG(2,2^h)
relations:
- type: related
  target: K1411
  note: K1411 D2 (AG完全cap+無限遠点→PG arc) を完全性込みで厳密化。対応は u=0/u=2 の2経路に限る。
- type: depends_on
  target: K1421
  note: u 語彙・方向決定の定義と q=8 サイズ8/10 の較正値を利用。
- type: related
  target: K1425
  note: 予想C1 の反例 (u=1 完全 cap の AG(2,16)/AG(2,32) 構成) と後継予想C1'。
- type: related
  target: K1419
  note: q=4 サイズ6・q=8 サイズ10 の u=0 完全 cap = hyperoval 外部切断との一致確認。
artifacts:
- path: research/experiments/ag2q-evenchar-complete-cap-pg-arc-correspondence-20261129/PROOF.md
  role: proof
  note: 定理A/B の証明・系・予想C1 (sha fda979fc)
- path: research/experiments/ag2q-evenchar-complete-cap-pg-arc-correspondence-20261129/out/completeu_q4.json
  role: data
- path: research/experiments/ag2q-evenchar-complete-cap-pg-arc-correspondence-20261129/out/completeu_q8.json
  role: data
- path: research/experiments/ag2q-evenchar-complete-cap-pg-arc-correspondence-20261129/out/q4_complete_u_brute.json
  role: data
  note: impl B 力ず (impl A と完全一致)
scope: AG(2,q) 任意素数幂 q (定理A/B は全称・偶奇不問)。q=4/8 は有限全数。予想C1 は AG(2,2^h)。
evidence: 定理A/B は自己完結な初等証明。q=4 は impl A (Node DFS 全列挙) と impl B (Python 2^16 力ず) の二重一致、q=8 は impl A 単独 (開示)。fetch-back 9/9 byte-exact。
---

# AG(2,q) 完全cap ↔ PG(2,q) 完全arc 対応

## 定理A [PROVEN・全称]

S を AG(2,q) の完全 cap、u=2 (未決定方向 ∞₁,∞₂) とすると
S∪{∞₁,∞₂} は PG(2,q) の完全 arc。
(arc 性: 未決定方向のアフィン直線は S と ≤1 点、ℓ_∞ はちょうど2点。
完全性: AG 点は AG-完全性、ℓ_∞ の他点は決定済み方向の secant、∞₁/∞₂ は ℓ_∞ 自身。)

## 定理B [PROVEN・全称]

S が AG(2,q) の完全 cap で u=0 ⟺ S は PG(2,q) の完全 arc。
(⟸: ∞_d を攻撃する secant はアフィンで方向 d → 全方向決定。⟹: u=0 なら全 ∞_d 攻撃済み。)

## 系

完全 cap のうち PG 完全 arc に対応するのは u∈{0,2} の2経路のみ
(u=0: S そのもの、u=2: S∪{∞₁,∞₂})。u=1・u≥3 の完全 cap が対応から外れる全て。

## [EXHAUSTIVE] q=4, q=8

完全 cap は常に u∈{0,2} (u=1・u≥3 の完全 cap は両者で 0 個)。
- q=4 (impl A+B 一致): {4: u2×120, 6: u0×48}
- q=8 (impl A): {6: u0×959616, 8: u2×20160, 10: u0×12544}
完全 cap サイズは偶数のみ (q=4,8)。奇数 q 側 AG(2,5) にはサイズ5の完全 cap あり。

## 予想C1 [REFUTED — K1425 で反例]

AG(2,2^h) の全ての完全 cap は u∈{0,2} — q=4,8 全数では成立するが、
**K1425 が AG(2,16)/AG(2,32) に u=1 の完全 cap の反例を構成**したため
一般命題としては偽。定理A/B・q=4,8 の全数観測は有限事実として無傷。
後継は予想C1' (u≤2) [OPEN]。なお副次的観測「完全 cap サイズ偶数」も
q=16 標本で反例あり (greedy 統計で奇数サイズ 9/11/13 の完全 cap を観測・K1425 参照)。

標準盤 (11×11 等) は全時点 UNKNOWN・verdict 不消費。
