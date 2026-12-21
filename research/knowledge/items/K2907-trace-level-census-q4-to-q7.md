---
id: K2907
title: "trace 分布 (t_1 のみ) は q≥4 でサイズ比例と矛盾しない — q=2,3 は棄却 (p≤0.036)。q=4 では t_1 は一致するが (t_1,t_2) 接頭辞は p=0.0005 で棄却のまま。F_5 (N=595)・F_7 (N=506) の新しい標本"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- the trace distribution of Frobenius classes matches the size-proportional prediction from q=4
- trace-level census over F_5 and F_7
relations:
- type: extends
  target: K2906
  note: "F_5 の (t_1,t_2) 接頭辞 census (N=223) を、t_1 のみの安い点数で q=5 (N=595)・q=7 (N=506) に拡張。q=5 の 2 標本は均質 (chi^2 5.03, df 8)"
- type: depends_on
  target: K2904
  note: "q=4 の (t_1,t_2) 接頭辞 census は p=0.0005 で棄却。本項では t_1 だけなら q=4 で一致することを示す"
- type: depends_on
  target: K2902
  note: "q=3 の接頭辞 census。trace へ集計すると p=0.0020/0.0362 で棄却"
- type: depends_on
  target: K2900
  note: "q=2 の census。trace へ集計すると p=0.0088/0.0288 で棄却"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/census_trace.py
  role: solver
  note: "F_5 800 標本→595 滑らか、F_7 600→506。t_1 は #X(F_q) 1 回の点数から（156 点/400 点）"
- path: research/experiments/w3q-sixer-stabilizer-20261218/trace_compare.py
  role: verifier
  note: "q=2..5,7 の trace 分布とサイズ比例との比較、モンテカルロ p 値。output/census_trace.json"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/census_trace_raw.json
  role: data
  note: "F_5・F_7 の trace カウント（生データ）"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/census_trace.json
  role: data
  note: "q=2..5,7 の obs/exp/ratio・TV・chi^2・p 値"
---

## 方法

`t_1 = tr(Frob | NS)` だけを見るなら `#X(F_q)` の 1 回の点数で済む
（`#X(F_q) = 1 + q^2 + q t_1`）。`F_5` は 156 点、`F_7` は 400 点なので、
(t_1,t_2) 接頭辞の census よりずっと安く大きな標本が取れる。

- `census_trace.py`: `F_5` 800 標本 → **595 滑らか**、`F_7` 600 → **506 滑らか**。
- `q=2,3,4` は既存の接頭辞 census（`K2900`,`K2902`,`K2904`）を `t_1` で集計。
- 期待値: 25 類のうち trace `t` の類のサイズ合計 / 51840
  （`-2:80, -1:3465, 0:11664, 1:20820, 2:13104, 3:2430, 4:240, 5:36, 7:1`）。
- 帰無仮説（trace 比例）の下で N と 9 つの trace 確率を固定した多項標本を 4,000 回引き、
  TV・χ²（df 8）の p 値をモンテカルロで求めた（seed 321）。

## 結果

| q | N | TV | χ² (df 8) | p(TV) | p(χ²) |
|---|---|---|---|---|---|
| 2 | 654 | 0.0619 | 18.78 | 0.0088 | 0.0288 |
| 3 | 674 | 0.0662 | 17.68 | 0.0020 | 0.0362 |
| **4** | 406 | 0.0416 | 4.50 | **0.3688** | **0.6795** |
| **5** | 595 | 0.0190 | 7.98 | **0.8570** | **0.3125** |
| **7** | 506 | 0.0379 | 7.03 | **0.3553** | **0.3875** |

- **trace 分布は q=4 以降サイズ比例と矛盾しない**。q=2,3 は棄却（p ≤ 0.036）。
- `q=4` は **接頭辞 (19 分割) では p=0.0005 で棄却**された（`K2904`）が、**9 分割の trace では
  一致**する。つまり q=4 の残差は「t_1 の分布」ではなく「t_1 を与えたときの t_2 の条件付き
  分布」にある。q=5 では両方の分割で一致（`K2906`）。
- q=2,3 の逸脱の中身: q=2 は `t=-1` が ×0.50、`t=4` が ×1.65、`t=0` ×1.09、`t=2` ×1.15。
  q=3 は `t=0` ×1.25、`t=1` ×0.85、`t=3` ×1.20。q≥4 では主要な trace はほぼ 1 倍。
- `t=3`（サイズ 2430）の比は 0.88, 1.20, 0.95, **0.75**, **0.59** と減ってきている
  （q=5 は 21 対 27.9、q=7 は 14 対 23.7）。個別には有意でないが気になる系列。
- `t=5`（36）と `t=7`（1）はどの q でも 0 観測（期待が 1 未満）。
- `t=-2` は q=5 で 3 対 0.9（×3.27）と揺れる（小さい期待値）。

## 検証

- **同じ F_5 の 2 標本（接頭辞 census の N=223 と trace census の N=595）は均質**
  （χ² = 5.03, df 8）。
- ゲート `TRACE/*`、テスト `TraceCensusTests`。

## 限界

- trace は 9 分割なので検出力は 19 接頭辞より低い。「一致」は「有意差がない」。
- `F_7` は新奇の体だが、標本は一様ランダムな三次形式からのもの。
- `t_2` は q=7 では取っていない（`F_49` の点数は 1 形式あたり分単位）。
- `t=3` の低下傾向、`t=2` などは偶然の可能性がある。

## 追記（q=4 trace の統合再計算, K2909）

F_4 の第2標本を足した N=831 で trace レベルを再計算: TV 0.0383, χ² 8.4 (df 8),
p(TV)=0.1373, p(χ²)=0.2875。**trace は一致のまま**（第1標本 N=406 では p=.37）。
一方で接頭辞 19 分割のほうは N=831 で p(TV)≈0 と更に強く棄却される（`K2909`）。
