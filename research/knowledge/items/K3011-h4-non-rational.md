---
id: K3011
title: "**W(H4) は非 rational**: 600-cell の 120 根 (Q(φ) で厳密計算) から単純系 (Dynkin 5–3–3–3) を探索し、14400 元・34 共役類・最大位数 30 を構成。位数 30 の元 g と m=7 (gcd(7,30)=1) で **g^7 が g に共役でない**反例を得た。→ **非結晶的 Weyl 群 H2=D5, H3, H4 はすべて非 rational**。結晶的 Weyl 群 (S_n, W(B_n) n≤6, W(D_n) n≤6, W(F4), W(E6)) はすべて rational のまま (予想)。**W(E7), W(E8) は未判定**。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "W(H4) is non-rational: 14400 elements, 34 classes, exponent 30, counterexample g^7 not conjugate to g (order 30)"
- "all non-crystallographic Weyl groups H2, H3, H4 are non-rational"
- "H4 root system 120 roots constructed in Q(sqrt5); simple system 5-3-3-3"
relations:
- type: extends
  target: K3010
  note: "結晶的 Weyl 群 rational 予想の周辺: 非結晶的 H4 を計算で非 rational と判定"
- type: extends
  target: K3009
  note: "rationality criterion (gcd(d,|g|) 依存性) を W(H4) に適用"
- type: related
  target: K3008
  note: "Q5 の続き: E7, E8 以外の Weyl 群の判定が完了 (H2,H3,H4 非 rational)"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/h4_rationality.py
  role: solver
  note: "Q(φ) の厳密演算で 120 根 H4 を構成 (216 候補から単純系を内積探索), 生成元共役の union-find で 34 類, 位数・rationality 判定: output/h4_rationality.json"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/h4_rationality.json
  role: data
  note: "order 14400, n_roots 120, n_classes 34, exponent 30, simple_roots, counterexample {order:30, m:7}, checks 5 個 all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/h4_rationality.log
  role: log
  note: "実行ログ: order 14400, roots 120, classes 34, exp 30, rational False, ce {order 30, m 7}, checks all True (2.3 s)"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "H4RAT/* 2 ゲート"
---

## 設定

K3009: class(g^d) が gcd(d,|g|) のみに依存 ⇔ G が rational。
K3010: 結晶的 Weyl 群 (S_n, W(B_n) n≤6, W(D_n) n≤6, W(F4), W(E6)) は rational;
非結晶的 H2=D5, H3 は非 rational。残り W(H4), W(E7), W(E8)。

## 構成 (h4_rationality.py; Q(φ), φ=(1+√5)/2)

- 候補根 216 個: (±1,0,0,0) 8, (±½)^4 16, (0,±½,±φ/2,±1/(2φ)) の全置換 192。
  内積探索で **単純系** (Dynkin 5–3–3–3) を発見:
  2⟨α1,α2⟩ = −φ, 2⟨α2,α3⟩ = −1, 2⟨α3,α4⟩ = −1, 他は 0。
- 4 つの単純根での反射から **120 根** のルート系と **14400 元** の群を生成
  (|W(H4)| = 14400 に一致)。
- 生成元による共役の union-find で **34 共役類**; 位数集合 {1,2,3,4,5,6,10,12,15,20,30},
  **最大位数 30**。
- rationality: 位数 30 の元 g で **g^7 が g に非共役** (gcd(7,30)=1) → **W(H4) は非 rational**。
  (実行ごとに最初に見つかる反例は変わりうるが、常に gcd(m,order)=1 の witness が出る。)

## 帰結

- **非結晶的 Weyl 群 H2=D5, H3 (≅A5×C2), H4 はすべて非 rational**。
- 結晶的 Weyl 群で判定済みのもの (S_n n≤6, W(B_n) n≤6, W(D_n) n≤6, W(F4), W(E6)) は
  すべて rational → 「結晶的 Weyl 群はすべて rational」予想を支持。
- **残り: W(E7) (位数 2903040), W(E8) (696729600)** — 全数法では大きすぎ、未判定。

## 検証

※ 用語訂正 (K3013): 本項目の表・本文の「指数」は実は**最大位数** (max element order) のことで、
群の exponent (= 位数の lcm) ではない (K3013 で max と lcm を再計算)。

- ゲート `H4RAT/*` 2 個、テスト H4RationalityTests 2 個; checks 5 個 all True。
- 整合: 群の位数 14400 = |W(H4)|, 根 120 = 600-cell 頂点数, 最大位数 30 は H4 の Coxeter 数の
  h=30 と一致, 類数 34 (H4 の既知の共役類数) と整合。
- 独立検証: subagent は直前ラウンドで連続 PI_AI_ERROR のため今回は起動せず (lead 計算 + 整合)。

## 限界

- 反例の witness は実行ごとに異なり得る (最初に見つかったもの)。order 30, m=7 は代表例。
- W(E7), W(E8) は未判定。結晶的 Weyl 群 rational は予想 (未証明)。


## 追記 (round 63, K3012): 対照として W(E7) は rational

- W(E7) (2,903,040 元, 60 類) は rational。結晶的で残るは W(E8) のみ。


## 追記 (round 68, K3017): gcd 型性の失敗の定量化

- W(H4) の class map signature (34 類代表) を d=1..120 で計算: **18 種** (τ(60)=12 より多い)。
  sig(d)=sig(gcd(d,60)) が 48 個の d で失敗; 最小反例 d=1 vs d=7 (gcd=1 で異なる)。
  対照: rational な W(E6) は d=1..360 で 24 型 = τ(360)。
