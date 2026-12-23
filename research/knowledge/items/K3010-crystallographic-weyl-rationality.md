---
id: K3010
title: "結晶的 Weyl 群の rationality (gcd 依存性) の拡張: **W(F4) (1152 元, 25 類) は rational**、**W(B5), W(B6), W(D5), W(D6) も rational** (union-find 共役類法, 全数)。**W(H3) ≅ A5×C2 は非 rational** (A5 非 rational より, 計算不要)。W(E6) は K3003 で rational。→ テストした結晶的 Weyl 群 (S_n, W(B_n) n≤6, W(D_n) n≤6, W(F4), W(E6)) はすべて rational (予想: 全結晶的 Weyl 群は rational); 非結晶的 H2=D5 と H3 は非 rational。**W(E7), W(E8), W(H4) は未判定**。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "W(F4) is rational (1152 elements, 25 classes); W(B5),W(B6),W(D5),W(D6) rational"
- "W(H3) is non-rational because W(H3) = A5 x C2 and A5 is non-rational"
- "crystallographic Weyl groups tested so far are all rational; H2 and H3 are not"
relations:
- type: extends
  target: K3009
  note: "rationality = gcd(d,|g|) 依存性の criterion を用い、W(F4) と W(B5,B6,D5,D6) を計算; H3 を A5×C2 で判定"
- type: extends
  target: K3003
  note: "W(E6) の gcd 依存性 (= rational) の周辺: 結晶的 Weyl 群では rational が続く"
- type: related
  target: K3008
  note: "Q5 (一般化) の続き: 結晶的 Weyl 群 rational 予想、E7・E8・H4 は未判定"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/crystallographic_rationality.py
  role: solver
  note: "W(F4) は 48 根のルート系 (Fraction) から 1152 元を生成し union-find 共役類 (25 類) で判定; W(B5/B6/D5/D6) は符号付き置換; W(H3) は A5×C2 で非 rational を記録; E7/E8/H4 は未判定 (None)"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/crystallographic_rationality.json
  role: data
  note: "results (W(F4): 1152/25/True; W(B5): 3840/36/True; W(B6): 46080/65/True; W(D5): 1920/18/True; W(D6): 23040/37/True; W(H3): False; W(E6): True; E7/E8/H4: None), checks 8 個 all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/crystallographic_rationality.log
  role: log
  note: "実行ログ: 各群の order, n_classes, rational と checks all True (実行 4.2 s)"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "GCDRAT/* 2 ゲート"
- path: research/log/2026-12-22-cubic-crystallographic-rationality.md
  role: log
  note: "ラウンド記録: 計算内容・結果・独立検証なしの理由"
---

## 設定

K3009: 有限群 G について「class(g^d) が gcd(d,|g|) のみに依存」⇔ G が rational
(gcd(m,|g|)=1 ⇒ g^m ~ g)。W(E6) は rational (K3003)。
小群プローブ (K3009) で W(I2(5))=D5 が非 rational と判明。ここでは結晶的 Weyl 群の
さらに大きな例を全数計算した。

## 結果 (crystallographic_rationality.py; 全数 4.2 s)

共役類は「生成元による共役」の union-find (Inn(G) は生成元の共役で生成される) で全数計算。
W(F4) は 48 根 (R^4, Fraction) のルート系から BFS で 1152 元を生成。

| 群 | 位数 | クラス数 | 最大位数 | rational |
|---|---|---|---|---|
| W(F4) | 1152 | 25 | 12 | **YES** (新規) |
| W(B5) | 3840 | 36 | 12 | **YES** |
| W(B6) | 46080 | 65 | 12 | **YES** |
| W(D5) | 1920 | 18 | 12 | **YES** |
| W(D6) | 23040 | 37 | 12 | **YES** |
| W(H3) | 120 | 10 | — | **NO** (A5×C2 経由, 計算不要) |
| W(E6) | 51840 | 25 | 12 | YES (K3003) |
| W(E7) | 2903040 | ? | — | 未判定 |
| W(E8) | 696729600 | ? | — | 未判定 |
| W(H4) | 14400 | ? | — | 未判定 |

- W(H3) ≅ A5 × C2: A5 は非 rational (K3009: A5 は 5-サイクルの 2 類に分裂し g^2 が
  g に共役でない) → (g,1) が反例 → W(H3) も非 rational。
- これまでに rational と判明: S_n (n≤6), W(B_n) (n≤6), W(D_n) (n≤6), W(F4), W(E6)。
  非 rational: A_n (n=3..6), D_n (n∈{5,7,8,9,10,11,12}, W(I2(n))), W(H3)。
- **予想**: 結晶的 (crystallographic) Weyl 群はすべて rational; 非結晶的 H2=D5, H3 は非 rational。
  (H4, E7, E8 は未判定。E7/E8 は位数が大きくこの全数法では不可。)

## 検証

※ 用語訂正 (K3013): 本項目の表・本文の「指数」は実は**最大位数** (max element order) のことで、
群の exponent (= 位数の lcm) ではない (K3013 で max と lcm を再計算)。

- ゲート `GCDRAT/*` 2 個、テスト CrystallographicRationalityTests 2 個; checks 8 個 all True。
- クラス数の整合: W(B6) 65 = Σ_{k=0..6} p(k)p(6−k) (bipartition 公式) ✓; W(D4)=13, W(D5)=18, W(D6)=37。
- 独立検証: 直前ラウンドで subagent が 3 回連続 PI_AI_ERROR だったため、今回は新規 subagent を
  起動せず lead の全数計算 + class 数公式 (W(B6)=65=Σp(k)p(6−k)) の整合で正とした。

## 限界

- W(E7), W(E8), W(H4) は未計算 (位数が大きく全数法では不可)。
- 「結晶的 Weyl 群はすべて rational」は現時点では**予想** (既知定理かは未確認)。
- W(H3) の非 rational は A5×C2 の同型に依拠 (同型自体は標準的事実)。


## 追記 (round 62, K3011): W(H4) は非 rational

- W(H4): 120 根 (600-cell), 14400 元, 34 類, 最大位数 30 を構成 → **非 rational**
  (位数 30 の元 g で g^7 が非共役; gcd(7,30)=1)。
- よって非結晶的 Weyl 群 H2=D5, H3, H4 はすべて非 rational。
- 残る未判定: W(E7), W(E8) のみ。


## 追記 (round 63, K3012): W(E7) は rational、残りは W(E8) のみ

- W(E7) (2,903,040 元, 60 類, 最大位数 30) は rational (全 60 類代表で検査)。
- W(B7) (645,120, 110 類), W(D7) (322,560, 55 類) も rational。
- 結晶的 Weyl 群で未判定は **W(E8) (696,729,600)** のみ。非結晶的 H2,H3,H4 は非 rational。
