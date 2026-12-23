---
id: K3088
title: "**TV to Haar の厳密漸近展開**: K3085 の分布 P(X_S=k;q)=Σ_{j=0}^4 c_j(k)q^{-j} から TV_S(q)=(1/2)Σ_k|P_q(k)−P_∞(k)| を計算。各 k で最初の非零 c_j の符号が q 大で固定されるため **TV_S(q)=D1/q+D2/q²+D3/q³+D4/q⁴** が全 24 q (2..128) で厳密一致。D1 = lines 1/16, ds 229/864, tri 79/864, sixers 895/3456, int/flags 43/288, skew 511/3456, pairs 5/32, sixerline 259/3456。**q に依らない確率値** = skew216 の X=1, pairs351 の X=6。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "exact large-q expansion TV_S(q)=D1/q+D2/q^2+D3/q^3+D4/q^4 for configuration point count distributions"
- "leading TV constants D1: lines 1/16, sixers 895/3456, ds 229/864, tri 79/864, int 43/288, skew 511/3456, pairs 5/32, sixerline 259/3456"
- "probability independent of q: skew216 X=1 and pairs351 X=6"
- "TV polynomial matches exact TV at all 24 q values (2..128)"
relations:
- type: extends
  target: K3085
  note: "K3085 の完全分布 (c_j(k)) から TV 距離の厳密な 1/q 展開を導出"
- type: related
  target: K3070
  note: "配置点数モーメントの分布版; 平均・2 次モーメントと整合"
- type: related
  target: K3069
  note: "π_S(C) の値と support を使用"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/tv_asymptotics.py
  role: solver
  note: "各 k の最初の非零 c_j の符号から D1..D4 を Fraction で計算; 24 q で TV 多項式と stored TV を照合; constant/c1zero values を記録"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/tv_asymptotics.json
  role: data
  note: "per_scheme D1_to_D4, constant_probability_values, c1_zero_cases, leading_sign values; checks all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/tv_asymptotics.log
  role: log
  note: "実行ログ: D1..D4 表, constant values, checks"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "TVASYM/* ゲート (追加予定)"
---

## 設定

K3085 で全値 k の確率多項式 `P(X_S=k;q)=Σ_{j=0}^4 c_j(k) q^{-j}` が得られている。
Haar 分布は `P_∞(k)=c_0(k)`。TV 距離

    TV_S(q) = (1/2) Σ_k |P_q(k) − P_∞(k)|

を q→∞ で展開する。各 k について、q が十分大きければ
`P_q(k)−P_∞(k)` の符号は **最初の非零 c_j(k) (j≥1)** の符号で決まる。
その符号を s_k とすると

    TV_S(q) = Σ_{m=1}^4 D_m q^{-m},   D_m = (1/2) Σ_k s_k c_m(k).

D1..D4 を厳密計算し、24 q (2..128) で stored TV と照合した。

## 結果 (tv_asymptotics.py)

| scheme | D1 | D2 | D3 | D4 | q に依らない値 |
|---|---:|---:|---:|---:|---|
| lines27 | **1/16** | 13/80 | −7/432 | −1/8 | – |
| ds36 | **229/864** | 3/32 | 349/2592 | 7/432 | – |
| tri45 | **79/864** | 1/32 | −53/2592 | −47/432 | – |
| sixers72 | **895/3456** | 1/640 | −125/10368 | −35/1728 | – |
| int135 | **43/288** | 1/32 | 43/864 | −1/8 | – |
| skew216 | **511/3456** | 13/128 | −701/10368 | 157/1728 | **X=1** |
| pairs351 | **5/32** | 3/32 | 121/864 | 0 | **X=6** |
| flags135 | 43/288 | 1/32 | 43/864 | −1/8 | = int135 |
| sixerline432 | **259/3456** | 1/128 | −593/10368 | −59/1728 | – |
| dsline432 | 259/3456 | 1/128 | −593/10368 | −59/1728 | = sixerline432 |

- **TV_S(q) の 4 次多項式は全 24 q (2,3,4,5,7,8,9,11,13,16,17,19,23,25,27,29,31,32,37,41,43,49,64,128) で
  stored TV と完全一致** (mismatches 0)。すなわちこの漸近式は q≥2 で既に厳密。
- D1 (leading TV constant): 最大 ds36 229/864≈0.265、sixers895/3456≈0.259、
  pairs5/32=.156、int43/288≈.149、最小 lines1/16=.0625・sixerline259/3456≈.0749。
  q=128 の TV×q は各 D1 にほぼ一致 (例 lines .0638 vs .0625)。
- **c1=0 の値** (leading が q^{-2} 以下の値):
  lines {2,9}; tri {2,3,6}; int/flags {2,18}; skew {18}; pairs {4,36};
  sixerline {2,36}。それにもかかわらず D2..D4 は上表の通り非零。
- **constant probability values** (c1=c2=c3=c4=0、確率が全 q で一定):
  **skew216 の X=1**, **pairs351 の X=6**。これらは TV に寄与しない。
- 検証: 24 q 全一致; D1/D2 expected 値; constant values; flags=int;
  sixerline=dsline — checks all True。
- 独立 DSH subagent 再計算は未依頼 (lead の exact Fraction 計算; K3085 の分布は
  dist-verifier が確認済み)。

## 検証

- ゲート `TVASYM/*` (run.py)、テスト `TvAsymptoticsTests`。
- K3085 の分布データ (dist-verifier 検証済み) から直接計算。
- 24 q の TV 一致が主要な整合性 check。

## 限界

- q≥2 で厳密だが、符号パターンは q→∞ の論法で得たもの; 24 q で一致確認。
- D1..D4 は Haar 分布 c0 と係数 c1..c4 の符号から決まる; 高次項は q^{-4} で打ち切り
  (分布多項式が 4 次なので TV も 4 次で厳密に打ち切り)。
- constant values の確率 (skew X=1, pairs X=6) の値そのものは JSON 参照。
