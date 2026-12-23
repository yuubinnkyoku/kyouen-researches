---
id: K3074
title: "**base-change cross-scheme correlations**: 10 自然集合の順序対 (S,T) 100 組 × d=2..12 で A_d(S,T)=E[π_S(C)π_T(C^d)] を厳密計算 (1100 cells)。負相関は **93 cells, すべて d=5 (38), d=9 (45), d=10 (10)**; 符号 census 993 pos / 14 zero / 93 neg。最負は d=5 tri45→sixers72 −0.2869 (cov −9), tri45→sixerline432 −0.2821, →skew216 −0.2813; d=5 は tri45/int135/flags135 の各行が全 10 列で負、pairs351 行 8 列; d=9 は lines27 行 10 列・ds36 行 8 列; d=10 は tri45 行全 10 列。d=7,11 は K3070 の Haar cross-correlation と一致。24 q direct & q=2 orbit check 0 mismatch。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "base-change cross-scheme correlations E[pi_S(C) pi_T(C^d)] for all 100 ordered pairs of 10 natural W(E6)-sets, d=2..12"
- "93 negative cross-scheme base-change correlations, all at d=5,9,10; sign census 993 positive, 14 zero, 93 negative"
- "most negative: d=5 tritangents -> sixers correlation -0.2869"
- "d=5 rows tri45/int135/flags135 all-negative across all 10 targets"
relations:
- type: extends
  target: K3073
  note: "同一 scheme の autocorrelation を全 100 順序対 (S,T) に拡張; 負相関 9→93 cells"
- type: extends
  target: K3070
  note: "d=1 の cross moment E[π_Sπ_T] の base-change 版; d=7,11 で K3070 Haar cross-corr に戻る"
- type: related
  target: K3069
  note: "10 集合の cycle type から π_S(C), π_T(C^d) を計算"
- type: related
  target: K3062
  note: "π_T(C^d)=Σ_{m|d} m c_m"
- type: related
  target: K3054
  note: "W(E6) rational classes / exponent 360 (K3073 の構造的事実) と整合"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/base_change_cross_correlation.py
  role: solver
  note: "1100 ordered pairs の A_d(S,T) 係数 (u⁰..u⁴), Haar cov/corr, 負相関 census, d=7,11 の K3070 照合, 24q & q=2 検証"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/base_change_cross_correlation.json
  role: data
  note: "per_d 2..12 × 100 pairs (correlation, haar_covariance, cross_coeffs), negative_counts_by_d, top_negative_cases 30, checks all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/base_change_cross_correlation.log
  role: log
  note: "実行ログ: negative counts by d, top negative cases, checks"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "BCROSS/* 3 ゲート (実装済み)"
- path: research/experiments/w3q-sixer-stabilizer-20261218/verify_base_change_cross_correlation.py
  role: verifier
  note: "DSH subagent bc-cross-verifier の独立再計算 script (35KB)"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/subagent_bc_cross_verify_results.json
  role: verifier
  note: "bc-cross-verifier の独立検証: verdict PASS (all seven claimed facts independently reproduced); failed_checks []"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/subagent_bc_cross_verify_report.md
  role: verifier
  note: "bc-cross-verifier 最終レポート: PASS; 1100/1100 corr, 5500/5500 coeff entries exact; 26400 direct 24q, 1100 q=2; zero discrepancies"
---

## 設定

K3073 の base-change autocorrelation を **異なる scheme 間**に拡張する。
10 自然集合 S,T (K3069) と d≥1 に対し

    A_d(S,T;q) = E[π_S(C) π_T(C^d)]
               = Σ_C |C| P_C(q) π_S(C) π_T(C^d) / (51840 q⁴),

    M_d(T;q)=E[π_T(C^d)],  m1(S)=E[π_S],
    Cov_d(S,T)=A_d(S,T)−m1(S)M_d(T),
    corr_d(S,T)=Cov_d / sqrt(Var(π_S) · Var(π_T(C^d))).

d=1 では A_1(S,T)=E[π_Sπ_T] (K3070 の cross moment; S=T は 2 次モーメント)。
本項目は d=2..12 × 100 順序対 = **1100 cells** を厳密計算した (u⁰..u⁴ 係数、
Haar 共分散・相関)。π_T(C^d)=Σ_{m|d} m c_m(T) は cycle type から計算。

## 結果 (base_change_cross_correlation.py)

### 符号 census (1100 cells)

- **993 positive, 14 zero, 93 negative**。
- **負相関は d=5,9,10 のみ**:
  - **d=5: 38 cells** — 負の行: tri45 (10/10 列), int135 (10/10),
    flags135 (10/10), pairs351 (8/10)。他 6 行 (lines27, ds36, sixers72, skew216,
    sixerline432, dsline432) は非負。
  - **d=9: 45 cells** — 負の行: lines27 (10/10), ds36 (8/10),
    int135/flags135 (7/10), tri45 (7/10), pairs351 (6/10)。
  - **d=10: 10 cells** — 負の行: tri45 (10/10) のみ。
  - zero 14 cells: d=5 に 1, d=9 に 13。
  - 他 d=2,3,4,6,7,8,11,12 は全て正。
- **最負の 10 cells**:
  - d=5 tri45→sixers72 **−0.2869** (cov −9)
  - d=5 tri45→sixerline432/dsline432 **−0.2821** (cov −52)
  - d=5 tri45→skew216 −0.2813 (cov −26)
  - d=5 tri45→pairs351 −0.2730 (cov −41)
  - d=5 tri45→int135/flags135 −0.2594 (cov −15)
  - d=5 tri45→ds36 −0.2561 (cov −4); tri45→lines27 −0.2483 (cov −3);
    tri45→tri45 −0.2114 (cov −4)
  - d=9 lines27→skew216 −0.1488 (cov −15); →sixerline/dsline −0.1482 (−30);
    →pairs351 −0.1475 (−24); →tri45 −0.1474 (−3); →int/flags −0.1451 (−9)
  - d=10 tri45→sixerline/dsline −0.1412 (cov −35); →skew216 −0.1378 (−17)
- **d=7,11 の整合**: π_T(C^d)=π_T(C) (K3073: gcd(d,30)=1 で power map 固定)
  なので A_d(S,T)=E[π_Sπ_T] であり、**corr_d(S,T) は K3070 の Haar 相関行列と
  全 100 対で一致** (script で check; 1e-12 以内)。
- 全 1100 cells の u⁰..u⁴ cross coefficient 配列・Haar 共分散・相関を JSON に保存。
- 検証: 24 q 値の直接評価 0 mismatch (1100×24); q=2 の 36-orbit 重み 0 mismatch。

## 検証

- ゲート `BCROSS/*` (run.py)、テスト `BaseChangeCrossCorrelationTests`。
- K3070 の Haar 相関行列との d=7,11 照合 (100 対) が独立の整合性 check。
- **独立 DSH subagent bc-cross-verifier が再計算** (`verify_base_change_cross_correlation.py`,
  `output/subagent_bc_cross_verify_results.json`, `output/subagent_bc_cross_verify_report.md`):
  **verdict PASS, all seven claimed facts independently reproduced, failed_checks []**。
  sign census 993/14/93、負相関の d と行、top negative 30、d=7,11 の K3070 一致 (100 対)、
  24q/q=2 direct check (26,400 + 1,100 evaluations, 0 mismatch)、diagonal S=T が
  K3073 と一致 (9 negative)、1100/1100 corr・5500/5500 coeff entries exact を確認。
- K3073 (same-scheme) の 9 negative cells は、本項目の対角 S=T に含まれる
  (d=5: 4, d=9: 4, d=10: 1; 9 cells) ことを script で確認可能。

## 限界

- d=2..12 の有限範囲; 負相関の一般パターン (d が 3,5 の倍数等) は未証明。
- 順序対 (S,T) を計算; d=1 (K3070) との整合以外の理論解釈は未着手。
- Haar 相関が主; 有限 q の符号は未確認 (K3073 と同様、q=2 例は負の可能性)。
- P_C(q) は Das 公式前提; q=2 は f2 orbit と一致。
