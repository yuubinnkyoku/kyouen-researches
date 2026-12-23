---
id: K3070
title: "**自然集合 10 種の配置点数統計と共分散構造**: 10 W(E6)-集合の X_S=#S(F_q) について形重み平均・2 次モーメント・E[tX_S]・全 55 対の E[X_S X_T] を厳密計算。平均は (lines,ds,tri,sixers,int,skew,pairs,flags,sixerline,dsline) = (1, 1−q⁻¹, 1, 1−q⁻¹+q⁻⁴, 1, 1−q⁻¹+q⁻⁴, 2−q⁻¹+q⁻⁴, 1, 1−q⁻¹+q⁻²−q⁻³+2q⁻⁴, 同) で全て閉形式。**Haar 共分散は全 55 対で非負・全相関正 (min corr = 1/(2√2) ≈ 0.354 at tri45–sixers72)**; flags135=int135 と sixerline432=dsline432 は相関 1; pairs351 と int135 は 0.929。24 q 値 & q=2 orbit 重みで一致; q=2 の同型類一様平均も算出。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "means and covariance structure of configuration point counts for 10 natural W(E6)-sets"
- "all Haar pairwise correlations of X_S are positive; minimum is 1/(2 sqrt 2) between tritangents and sixers"
- "E[X_S X_T] = sum_C |C| P_C(q) pi_S(C) pi_T(C) / (51840 q^4) for all 55 pairs"
- "stack-weighted means vs uniform-over-isomorphism-class means at q=2 for 10 schemes"
relations:
- type: extends
  target: K3065
  note: "4 集合 (lines,ds,tri,sixers) の平均・2次・共分散を 10 集合・全対に拡張"
- type: extends
  target: K3069
  note: "K3069 の 10 自然集合の π_S (cycle type) を重みに使用"
- type: related
  target: K3059
  note: "trace モーメント E[t^k] の枠組み; 同じ P_C(q) 重み"
- type: related
  target: K3062
  note: "π_S の固定点数・分解と整合"
- type: related
  target: K3064
  note: "36 DS/72 sixer の π と同変同型 (flags≅int, sixerline≅dsline) から相関 1"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/config_stats_10sets.py
  role: solver
  note: "10 集合の mean/second/trace_cross、55 対の cross moment、covariance (u^0..u^8)、Haar 共分散・相関、q=2 uniform mean を Fraction で計算"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/config_stats_10sets.json
  role: data
  note: "single 10, cross_moments 55, covariance_pairs 55, haar_covariance, haar_correlation, uniform_over_iso_class_means_q2, checks 10 keys (8 bool all True + 2 numeric)"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/config_stats_10sets.log
  role: log
  note: "実行ログ: means, Haar correlation matrix, mismatches 0, checks"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "CFGSTAT10/* 3 ゲート (実装済み)"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/subagent_stats10_verify_report.md
  role: verifier
  note: "DSH subagent stats10-verifier の独立検証: 65/65 checks pass; 24 q direct (3360+3360 eval), q=2 orbit, Haar 55 対, 有限 q 共分散全正 (min 5/16 at q=2 ds–tri), min finite-q corr ≈0.218404 at q=3 tri–sixers"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/subagent_stats10_verify_results.json
  role: verifier
  note: "stats10-verifier の独立再計算結果 (checks 65, failures [], mismatches [])"
- path: research/experiments/w3q-sixer-stabilizer-20261218/verify_stats10.py
  role: verifier
  note: "stats10-verifier の独立 script 44KB"
---

## 設定

K3069 の 10 自然集合 S について X_S=#S(F_q)=π_S(Frobenius) とし、Das の P_C(q) を
用いた形重み (stack/mass) モーメントを計算:

    E[X_S] = Σ_C |C| P_C(q) π_S(C)/(51840 q⁴),
    E[X_S²], E[t X_S] (t=1+χ6),
    E[X_S X_T] = Σ_C |C| P_C(q) π_S(C) π_T(C)/(51840 q⁴)  (全 55 対),
    Cov(X_S,X_T) = E[X_S X_T] − E[X_S]E[X_T].

P_C は 4 次なので E[X_SX_T] は u=1/q の 4 次多項式; 平均の積は u⁸ まで; variance/
covariance は u⁰..u⁸ の多項式。Haar 極限 (q→∞) は
E[X_S]=⟨π_S,1⟩=1 (pairs351 は 2)、E[X_SX_T]=⟨π_Sπ_T,1⟩=#orbits on S×T。

## 結果 (config_stats_10sets.py)

### 1. 平均・2 次モーメント・E[tX] の係数 (q⁰,q⁻¹,q⁻²,q⁻³,q⁻⁴)

| scheme | size | E[X] | E[X²] | E[tX] |
|---|---:|---|---|---|
| lines27 | 27 | [1,0,0,0,0] | [3,−1,1,−2,3] | [2,0,0,−1,1] |
| ds36 | 36 | [1,−1,0,0,0] | [3,−6,4,−1,1] | [1,−1,0,0,2] |
| tri45 | 45 | [1,0,0,0,0] | [3,−2,4,−4,1] | [1,0,0,−1,2] |
| sixers72 | 72 | [1,−1,0,0,1] | [5,−10,11,−16,23] | [2,−2,1,−1,3] |
| int135 | 135 | [1,0,0,0,0] | [8,−13,37,−62,48] | [2,0,1,−4,4] |
| skew216 | 216 | [1,−1,0,0,1] | [10,−37,92,−164,147] | [2,−3,3,−4,6] |
| pairs351 | 351 | [2,−1,0,0,1] | [32,−94,245,−434,377] | [4,−3,4,−8,10] |
| flags135 | 135 | [1,0,0,0,0] | [8,−13,37,−62,48] | [2,0,1,−4,4] |
| sixerline432 | 432 | [1,−1,1,−1,2] | [26,−113,371,−690,558] | [3,−4,7,−10,11] |
| dsline432 | 432 | [1,−1,1,−1,2] | [26,−113,371,−690,558] | [3,−4,7,−10,11] (dsline=sixerline) |

※ dsline432 の E[tX] は sixerline432 と同一 [3,−4,7,−10,11] (表記の誤り防止;
JSON が正本)。

- **平均の閉形式**: lines 1; ds 1−q⁻¹; tri 1; sixers 1−q⁻¹+q⁻⁴; int135 1;
  skew216 1−q⁻¹+q⁻⁴; pairs351 2−q⁻¹+q⁻⁴; flags135 1;
  sixerline432=dsline432 1−q⁻¹+q⁻²−q⁻³+2q⁻⁴。
- 2 次モーメント・E[tX] の全係数は表の通り; 24 q 値と q=2 orbit 重みで一致。

### 2. 全 55 対の cross moment と Haar 共分散・相関

- 全 55 対の E[X_SX_T] 係数 (u⁰..u⁴) と Cov の u⁰..u⁸ 係数を JSON に保存。
  例: lines×ds [2,−3,2,−1,3]; lines×sixers [3,−4,4,−5,8];
  sixers×ds [3,−6,5,−7,12]; int×skew [7,−22,58,−104,91];
  int×flags [8,−13,37,−62,48] (= int の 2 次モーメント);
  sixerline×dsline [26,−113,371,−690,558]。
- **Haar 共分散は全 55 対で非負**、**Haar 相関は全て正** (min = 1/(2√2) ≈ 0.3536,
  tri45–sixers72)。Haar 相関行列 (対称):
  - lines: ds .50, tri .50, sixers .71, int .80, skew .71, pairs .80, flags .80,
    sixerline .71, dsline .71
  - ds: tri .50, sixers .71, int .53, skew .71, pairs .67, flags .53,
    sixerline .57
  - tri: sixers .35, int .80, skew .47, pairs .67, flags .80, sixerline .42
  - sixers: int .57, skew .83, pairs .76, flags .57, sixerline .80
  - int: skew .76, pairs .93, flags **1.00**, sixerline .76
  - skew: pairs .94, flags .76, sixerline .93
  - pairs: flags .93, sixerline .91
  - flags: sixerline .76
  - sixerline: dsline **1.00**
  (完全行列は `output/config_stats_10sets.json` の `haar_correlation`; 上三角の抜粋。)
- 相関 1 は同変同型 (flags135≅int135; sixerline432≅dsline432) の反映。
- **q=2 の stack 平均 vs 一様-over-iso 平均**:
  lines 1 vs 16/9; ds 1/2 vs 13/9; tri 1 vs 9/4; sixers 9/16 vs 11/6;
  int135 1 vs 13/4; skew216 9/16 vs 28/9; pairs351 25/16 vs 229/36;
  flags135 1 vs 13/4; sixerline432 3/4 vs 91/18; dsline432 3/4 vs 91/18。
  一様平均は 10 集合すべて JSON `uniform_over_iso_class_means_q2` に保存。
- **検証**: 24 q 値 (2..128) で全 mean/second/cross 係数公式 = 直接評価
  (mismatches 0); q=2 は 36 orbit の size 重みで全対一致 (q2_mismatches 0)。

## 検証

- ゲート `CFGSTAT10/*` (run.py)、テスト `ConfigStats10Tests`。
- 全 55 対の cross moment 係数式・q=2 orbit 重み・Haar 相関符号・同変同型相関 1 を check。
- opencode 無料枠は round 5–6 時点で deepseek/muse とも usage limit;
  **K3070 の独立再計算は DSH subagent stats10-verifier が完了**
  (`output/subagent_stats10_verify_report.md`; `verify_stats10.py`):
  65/65 checks pass、24 q の 3,360 直接評価 × 2 (再計算多項式 / JSON 多項式) 0 mismatch、
  q=2 の 36 orbit 重み全対 0 mismatch、Haar 55 対、K3070 の全表・抜粋・q=2 平均一致。
  **追加知見**: 有限 q でも全 55 共分散が全 24 q で >0 (min 5/16 at q=2, ds–tri);
  finite-q 相関も全て正で、最小は q=3 の tri–sixers で corr≈0.218404
  (q=2 では min≈0.219318)。入力 π_S は DSH census-verifier が K3069 で確認済み。

## 限界

- P_C(q) は Das 公式 (field_spectrum) 前提; q=2 は f2 census と整合。
- 形重み (stack) 平均であり、同型類一様平均ではない (上記 q=2 比較)。
- 2 次・cross まで; 3 次以上は未計算。高次は平均が q⁻⁴ を持つため分母が高次になる。
- 「全相関正」は Haar 極限の主張だったが、stats10-verifier が **有限 q (24 q) でも
  全 55 共分散 >0・全相関 >0** を確認 (min cov 5/16 at q=2 ds–tri;
  min corr ≈0.218404 at q=3 tri–sixers)。
