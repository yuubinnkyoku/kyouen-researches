---
id: K3012
title: "**W(E7) は rational**: 126 根 (E8 根の e7+e8 直交補) 上の置換群として 2,903,040 元を bytes.translate 合成で全数列挙 (14 s) し、生成元共役の union-find で 60 共役類・最大位数 30・位数集合 {1,2,3,4,5,6,7,8,9,10,12,14,15,18,30} を取得。全 60 類代表で gcd(m,|g|)=1 の全 m に対し a^m ~ a → **rational**。**W(B7) (645120 元, 110 類), W(D7) (322560 元, 55 類) も rational**。結晶的 Weyl 群で未判定は **W(E8) (696729600)** のみ。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "W(E7) is rational: 2903040 elements, 60 classes, exponent 30, all coprime powers conjugate"
- "W(B7) 110 classes and W(D7) 55 classes are rational"
- "all crystallographic Weyl groups except W(E8) are rational (conjecture); W(E8) untested"
relations:
- type: extends
  target: K3010
  note: "結晶的 Weyl 群 rational 予想: E7 を計算で rational と判定 (E8 のみ残る)"
- type: extends
  target: K3011
  note: "非結晶的 H4 非 rational と対照: 結晶的 E7 は rational"
- type: extends
  target: K3009
  note: "rationality criterion を W(E7), W(B7), W(D7) に適用"
- type: related
  target: K3008
  note: "Q5 の続き: 残りは W(E8) のみ"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/weyl_e7_rationality.py
  role: solver
  note: "E7: E8 根から e7+e8 直交補の 126 根を作り、乱択 7 反射 (seed 1) で BFS (bytes.translate 合成) → 2903040 元; union-find 共役類 60; 代表のみ rationality 検査。B7/D7 は 14 点置換: output/weyl_e7_rationality.json"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/weyl_e7_rationality.json
  role: data
  note: "W(E7) order 2903040, n_roots 126, n_classes 60, exponent 30, orders, rational true; W(B7) 645120/110; W(D7) 322560/55; W(E8) None; checks 9 個 all True; seconds_total 81.6"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/weyl_e7_rationality.log
  role: log
  note: "実行ログ: W(E7) 2903040 60 30 True; W(B7) 645120 110 True; W(D7) 322560 55 True; checks all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "E7RAT/* 2 ゲート"
---

## 設定

K3009: rationality (gcd(d,|g|) 依存性) criterion。K3010/K3011: 結晶的 Weyl 群
(S_n, W(B_n) n≤6, W(D_n) n≤6, W(F4), W(E6)) は rational、非結晶的 H2, H3, H4 は非 rational。
残り W(E7), W(E8)。

## 方法 (weyl_e7_rationality.py; 81.6 s, ~1 GB)

- E7 根: E8 の 240 根のうち e7+e8 に直交する 126 根。
- 乱択 7 反射 (random.seed(1)) が W(E7) を生成: 126 点置換を **bytes** (各元=126 バイト) で表し、
  合成は `q.translate(p+tail)` (C 実装) → BFS 14 s で **2,903,040 元** 全数列挙。
- 生成元共役の union-find (各元 × 7 生成元, translate 2 回) → **60 共役類**、最大位数 **30**,
  位数集合 {1,2,3,4,5,6,7,8,9,10,12,14,15,18,30}。
- rationality: 60 類の代表 a について gcd(m,|a|)=1 の全 m で a^m の所属類を検査
  → すべて自類 → **W(E7) は rational**。
- W(B7) (645120 元, 110 類), W(D7) (322560 元, 55 類): 14 点 (符号付き) 置換で同様に計算し、
  どちらも rational。
- **W(E8) (696,729,600 元) は全数法では不可能**: 唯一の未判定。

## 結果

| 群 | 位数 | 類数 | 最大位数 | rational |
|---|---|---|---|---|
| **W(E7)** | 2,903,040 | 60 | 30 | **YES** |
| W(B7) | 645,120 | 110 | — | YES |
| W(D7) | 322,560 | 55 | — | YES |
| W(E8) | 696,729,600 | — | — | 未判定 |

- これで**結晶的 Weyl 群 (A_n, B_n n≤7, D_n n≤7, E6, E7, F4, G2) のうち W(E8) 以外は
  すべて rational** と判明 (E8 のみ未判定)。非結晶的 I2(5), H3, H4 は非 rational。
- 整合性: 60 類・最大位数 30 (= Coxeter 数 h=30)・位数集合は W(E7) の既知データと整合;
  B7 の 110 類 = Σ_{k=0..7} p(k)p(7−k); D7 55 類。

## 検証

※ 用語訂正 (K3013): 本項目の表・本文の「指数」は実は**最大位数** (max element order) のことで、
群の exponent (= 位数の lcm, E7 では 2520, E6 では 360) ではない。

- ゲート `E7RAT/*` 2 個、テスト WeylE7RationalityTests 2 個; checks 9 個 all True。
- 全数計算の自己整合 (群の位数・類数・最大位数) で確認。
- 独立検証: 今回も subagent は起動せず (直前の PI_AI_ERROR 連続のため)。

## 限界

- W(E8) は未判定。結晶的 Weyl 群 rational は予想 (E8 で要確認)。
- 乱択生成元 (seed 1) は BFS の全数性で検証 (2,903,040 = |W(E7)|)。


## 追記 (round 71, K3019): 残る E8 は文献で決着

- W(E8) は文献定理「(結晶的) Weyl 群はすべて rational」により rational (K3019)。
  これで結晶的 Weyl 群の rationality は全て確定。
