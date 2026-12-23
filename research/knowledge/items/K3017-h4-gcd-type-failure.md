---
id: K3017
title: "非 rational な W(H4) での gcd 型性の定量的失敗: W(H4) (14400 元, 34 類, 指数 60) の class map signature (34 類代表の g^d の類のタプル) を d=1..120 で計算すると **18 種** (τ(60)=12 より多い)。**sig(d)=sig(gcd(d,60)) が 48 個の d で失敗**; 最小の明示反例は **d=1 と d=7 (gcd(1,60)=gcd(7,60)=1 だが signature が異なる)**。これは K3009 の同値「gcd 型性 ⇔ rational」の非 rational 側の具体的現れ (位数 30 の元 g で g^7≁g)。対照: rational な W(E6) では d=1..360 で 24 型 = τ(360)。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "W(H4) class maps are not gcd-type: 18 distinct signatures for d=1..120 vs tau(60)=12; failure for 48 d"
- "explicit same-gcd different-signature pair for W(H4): d=1 vs d=7 (gcd 1)"
relations:
- type: extends
  target: K3011
  note: "H4 非 rational の class-map レベルでの定量化 (gcd 型性の失敗)"
- type: extends
  target: K3009
  note: "gcd 型性 ⇔ rationality の非 rational 側の具体的失敗 (d=1 vs 7)"
- type: related
  target: K3003
  note: "対照: rational な W(E6) は d=1..360 で 24 型 = τ(360) ちょうど"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/h4_gcd_failure.py
  role: solver
  note: "W(H4) 再構成 (120 根, 14400 元, 34 類) し d=1..120 の class map signature を計算; gcd(d,60) 依存の失敗 48 個、18 signature、明示ペア [1,7,1]"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/h4_gcd_failure.json
  role: data
  note: "n_elements 14400, n_classes 34, n_distinct_signatures 18, tau_60 12, n_failure_d 48, d_with_gcd60_dependence_failure (先頭 20), first_pair [1,7,1], checks 5 all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/h4_gcd_failure.log
  role: log
  note: "実行ログ: 14400 元, 34 類, 18 sigs, 48 failing d, pair [1,7,1], checks all True (2.4 s)"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "H4FAIL/* 2 ゲート"
---

## 設定

K3009: 「全 g で class(g^d) が gcd(d,|g|) のみに依存」⇔ G が rational。
K3011: W(H4) は非 rational (位数 30 の元 g で g^7 が非共役)。
K3003: W(E6) は rational で d=1..360 → 24 型 = τ(360) (gcd(d,360) 型)。

## 結果 (h4_gcd_failure.py; 2.4 s)

W(H4) を再構成 (120 根, 14400 元, 34 共役類)。34 類代表について
`signature(d) = (class(g^d))_{g in reps}` を d=1..120 で計算:

- **distinct signature 数 = 18** (τ(60)=12 より多い; 60=指数=Coxeter 数 h)。
- **gcd(d,60) 依存の失敗 d が 48 個**: sig(d) ≠ sig(gcd(d,60))。
  失敗 d (先頭): 7,8,9,13,14,17,18,21,23,24,26,28,32,34,36,37,39,42,43,46,...
- **最小の明示反例: d=1 と d=7** — gcd(1,60)=gcd(7,60)=1 だが signature が異なる
  (d=1 は恒等 map、d=7 は順序 30 の元 g の 7 乗で非共役 → K3011 の witness と一致)。
- 対照: rational な W(E6) では d=1..360 で **24 型 = τ(360)** ちょうど (K3003)。

## 検証

- ゲート `H4FAIL/*` 2 個、テスト H4GcdFailureTests 2 個; checks 5 個 all True。
- lead 計算 (subagent なし)。

## 限界

- signature の計算は d=1..120 の範囲 (指数 60 の 2 倍)。全 d で確認したわけではない。
- 「signature」は 34 類代表の行き先類のタプル (class map の完全な情報)。


## 追記 (round 69, K3018): small groups での同種の統計

- rational 12 群は failure 0 かつ #sigs=τ(exp)。非 rational 12 群 (A3..A6, D5,D7..D12,
  W(H3)) は failure>0 (A5: 12 vs 8; A6: 18 vs 12; W(H3): 12 vs 8)。
  W(H4) の 18 vs 12 (K3017) と同じパターン。
