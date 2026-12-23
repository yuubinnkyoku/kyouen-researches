---
id: K3108
title: "**trace が説明する configuration counts の分散**: 25 類の trace t ごとに E[X_S|t] を計算し、相関比 **η²=Var(E[X|t])/Var(X)** を Haar と q=2 で評価。Haar η² = lines .7729, ds .3127, tri .3654, sixers .5027, int/flags .6628, skew .6737, pairs .7396, sixerline/dsline .8853; q=2 η² = lines .8331, ds .4943, tri .4120, sixers .7370, int/flags .6303, skew .8719, pairs .8289, sixerline/dsline .9672。線形 R²=Cov²/(VarX Vart) はずっと小さく (ds/tri の Haar は R²=0; lines 1/2; sixers 1/4; sixerline 4/25 等) ⇒ trace との関係は強く非線形。conditional mean E[X_S|t] は全 trace 値で保存; flags135=int135, sixerline432=dsline432。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "correlation ratio eta^2 of X_S with the Frobenius trace t: Haar 0.31..0.89, q=2 0.41..0.97 for the 10 natural sets"
- "trace explains 88.5% (Haar) / 96.7% (q=2) of the variance of sixerline432 fixed counts, 77.3%/83.3% for lines27"
- "linear R^2 is much smaller than eta^2: ds36 and tri45 have R^2=0 at Haar despite eta^2>0.31"
- "conditional means E[X_S | trace=t] for all trace values, Haar and q=2"
relations:
- type: extends
  target: K3070
  note: "E[X], E[X²], Cov(X,t) の2次モーメントから線形 R² と η² を比較"
- type: related
  target: K3065
  note: "π_S(C) の平均・2次モーメント (Haar) と整合"
- type: related
  target: K3085
  note: "分布多項式 P(X_S=k;q) と trace 条件付き平均の関係"
- type: related
  target: K3069
  note: "10 集合の 25 類 fixed counts / char 分解"
- type: related
  target: K3073
  note: "Haar 重み / 類分布の基礎データ"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/trace_conditional_variance.py
  role: solver
  note: "Haar と q=2 重みで E[X_S|t], Var(E[X|t])/Var(X)=η², Cov, 線形 R² を exact Fraction で計算"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/trace_conditional_variance.json
  role: data
  note: "per_scheme (Haar/q2: mean,var_X,var_trace,cov,linear_R2,eta2,conditional_mean,trace_bucket_weight), checks all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/trace_conditional_variance.log
  role: log
  note: "実行ログ: eta2 表, checks"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "ETATRACE/* ゲート (追加予定)"
---

## 設定

25 類 C (size |C|, trace t(C), fixed count π_S(C)) を用い、S ごとに

- Haar 重み `|C|/|W|` (W=51840),
- q=2 重み `|C|·P_C(2)/(16|W|)`

で、条件付き平均 `E[X_S | t]` と分散分解

    Var(X_S) = Var(E[X_S|t]) + E[Var(X_S|t)]
    η² = Var(E[X_S|t]) / Var(X_S)   (相関比; 非線形)
    R²_lin = Cov(X_S,t)² / (Var(X_S) Var(t))   (線形; K3070 の Cov)

を exact Fraction で計算。Haar / q=2 の両方。

## 結果 (trace_conditional_variance.py)

| S | Haar η² | q=2 η² | Haar R²_lin |
|---|---:|---:|---:|
| lines27 | .7729 | .8331 | 1/2 |
| ds36 | .3127 | .4943 | 0 |
| tri45 | .3654 | .4120 | 0 |
| sixers72 | .5027 | .7370 | 1/4 |
| int135 | .6628 | .6303 | 1/7 |
| skew216 | .6737 | .8719 | 1/9 |
| pairs351 | .7396 | .8289 | 1/7 |
| flags135 | .6628 | .6303 | 1/7 |
| sixerline432 | **.8853** | **.9672** | 4/25 |
| dsline432 | .8853 | .9672 | 4/25 |

(exact values: e.g. sixerline Haar 2014/2275, q2 47077/48675; lines Haar
86984375/112540428, q2 2117862323/2542130640; ds Haar 8798102/28135107;
tri Haar 41123105/112540428; sixers Haar 15874/31577。)

- **trace は X_S の分散の大きな部分を説明** (Haar 31–89%, q=2 41–97%)。
  sixerline/dsline が最大 (.885/.967)、ds36 が最小 (.313/.494)。
- **線形 R² はずっと小さい**: ds/tri の Haar は R²=0 なのに η²>0.31;
  lines 1/2, sixers1/4, sixerline4/25 — trace との関係は強く非線形。
- q=2 は int135/flags135 を除き Haar より η² 大 (e.g. sixers .503→.737,
  skew .674→.872)。
- conditional mean E[X_S|t] を全 trace 値で保存 (JSON); flags=int,
  sixerline=dsline が全 regime で一致。
- 検証: eta2 expected (Haar/q2), eta2≥R², flags=int, sixerline=dsline,
  ds/tri Haar R²=0 — checks all True。
- 独立 DSH subagent 再計算は未依頼 (lead exact integer; K3070/K3065 と整合)。

## 検証

- ゲート `ETATRACE/*` (run.py)、テスト `TraceConditionalVarianceTests`。

## 限界

- trace による条件付けのみ; 他の class 不変量 (order 等) による分散分解は未計算。
- q=2 は P_C(2) が0の類を除く; 各 trace bucket の sample 数 (class 数) は小さい。
- 独立検証は未依頼。
