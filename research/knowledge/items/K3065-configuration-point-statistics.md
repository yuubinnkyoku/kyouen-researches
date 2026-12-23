---
id: K3065
title: "**全 F_q 立方曲面上の配置点数統計**: X_S=#S(F_q) (S=27 lines,36 double sixes,45 tritangent planes,72 sixers) の形重み付き平均・2次モーメント・trace 共分散を P_C(q) から厳密計算。**E[X]=1, 1−q⁻¹, 1, 1−q⁻¹+q⁻⁴** (lines, DS, tri, sixers; 全 q)。E[X²]=(3−q⁻¹+q⁻²−2q⁻³+3q⁻⁴, 3−6q⁻¹+4q⁻²−q⁻³+q⁻⁴, 3−2q⁻¹+4q⁻²−4q⁻³+q⁻⁴, 5−10q⁻¹+11q⁻²−16q⁻³+23q⁻⁴); E[tX]=(2−q⁻³+q⁻⁴, 1−q⁻¹+2q⁻⁴, 1−q⁻³+2q⁻⁴, 2−2q⁻¹+q⁻²−q⁻³+3q⁻⁴); 24 q 値 & q=2 orbit 重みで一致。Haar 極限は二乗 (lines,DS,tri,sixers)=(3,3,3,5)、E[tX]=(2,1,1,2)。**Das の a_j は ±既約キャラクタ**で、平均の閉形式は π_S との共有成分から説明できる。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "average number of F_q-rational lines on smooth cubic surfaces is 1; tritangents 1; double sixes 1-1/q; sixers 1-1/q+1/q^4"
- "second moment E[X_S^2] and trace cross moment E[t X_S] for 27 lines, 36 double sixes, 45 tritangents, 72 sixers"
- "Haar limits: E[X]=1, E[X^2]=(3,3,5,3), E[tX]=(2,1,1,2)"
relations:
- type: extends
  target: K3059
  note: "trace モーメント E[t^k] の枠組みを configuration 点数 X_S に拡張 (同じ P_C(q) 重み)"
- type: related
  target: K3054
  note: "surface zeta (25 L_C) とは別の『配置点数の平均』; P_C(q) は Das 公式"
- type: related
  target: K3062
  note: "π27, π45, π72 の固定点数 (K3062 の cycle type) を重みに使用"
- type: related
  target: K3064
  note: "36 double sixes の π36=1+χ15'+χ20 を重みに使用"
- type: related
  target: K3060
  note: "P_C(q) の出典 (Das 2020); 形数 #forms(C) と同じ重み"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/config_point_statistics.py
  role: solver
  note: "pi_S (lines/DS/tri/sixers) と P_C(q) から E[X],E[X²],E[tX] の係数 (q^0..q^-4)・variance (q^0..q^-8)・covariance を Fraction で計算; 24 q 値と q=2 orbit 重みで検証"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/config_point_statistics.json
  role: data
  note: "schemes 4 (mean/second_moment/trace_cross coeffs, pi_values), variance_coeffs (u^0..u^8), covariance_trace_coeffs, closed_means, mismatches [], q2_mismatches [], checks 7 all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/config_point_statistics.log
  role: log
  note: "実行ログ: 係数表、variance/covariance、mismatches 0、checks all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "CFGSTAT/* ゲート (追加予定)"
- path: research/experiments/w3q-sixer-stabilizer-20261218/opencode_brief_ds_verify_20261224.md
  role: source
  note: "round 3 deepseek 検証 brief (結果追記)"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/opencode_round3_muse_answer.md
  role: verifier
  note: "muse round 3 review: Das係数の ±既約キャラクタ分解, 平均の orthogonality 導出, form vs uniform 平均 q=2 比較 (16/9,13/9,9/4,11/6), 文献 status"
- path: research/experiments/w3q-sixer-stabilizer-20261218/opencode_brief_muse_round3_20261224.md
  role: source
  note: "muse round 3 brief"
- path: research/experiments/w3q-sixer-stabilizer-20261218/round3_independent_ds.py
  role: verifier
  note: "opencode deepseek-v4.1-flash-free の独立再計算 script (primary cycle-type から pi_S を再計算)"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/round3_independent_ds.json
  role: verifier
  note: "独立再計算 JSON; 全係数 arrays 一致"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/opencode_round3_ds_answer.md
  role: verifier
  note: "deepseek 独立検証: 4 schemes の mean/E[X²]/E[tX]/variance すべて一致; q=2.. 24 q; only flag discrepancy in weyl JSON (K3066) 指摘"
---

## 設定

前ラウンド K3059 では Frobenius trace t=1+χ6(C) の全形平均モーメント
M_k(q)=Σ_C |C|P_C(q)t(C)^k/(51840q⁴) を計算した。本項目では同じ重みで
**配置点数 X_S=#S(F_q)** (S = 27 lines, 36 double sixes, 45 tritangent planes,
72 sixers) の平均・2 次モーメント・trace との共分散を計算する。

    E[X_S]   = Σ_C |C| P_C(q) π_S(C) / (51840 q⁴),
    E[X_S²]  = Σ_C |C| P_C(q) π_S(C)² / (51840 q⁴),
    E[t X_S] = Σ_C |C| P_C(q) t(C) π_S(C) / (51840 q⁴),

π_S(C)=fixed points of g on S (K3062/K3064 の cycle type から; 27-line は K3015)。
P_C(q)=q⁴+a_Cq³+b_Cq²+c_Cq+d_C なので、各モーメントは q⁰..q⁻⁴ の係数で
厳密に書ける。q⁴ の係数は Haar (class-size 重み) の値。

## 結果 (config_point_statistics.py)

係数は [q⁰, q⁻¹, q⁻², q⁻³, q⁻⁴] (全て整数; Fraction で厳密計算)。

| scheme | E[X] | E[X²] | E[t X] |
|---|---|---|---|
| 27 lines | **[1,0,0,0,0]** | [3,−1,1,−2,3] | [2,0,0,−1,1] |
| 36 double sixes | **[1,−1,0,0,0]** | [3,−6,4,−1,1] | [1,−1,0,0,2] |
| 45 tritangent planes | **[1,0,0,0,0]** | [3,−2,4,−4,1] | [1,0,0,−1,2] |
| 72 sixers | **[1,−1,0,0,1]** | [5,−10,11,−16,23] | [2,−2,1,−1,3] |

- **平均の閉じた形 (全 q)**:
  - E[#lines] = **1**, E[#tritangents] = **1**
  - E[#double sixes] = **1 − q⁻¹**
  - E[#sixers] = **1 − q⁻¹ + q⁻⁴**
  (例 q=2: 1, 1, 1/2, 9/16; q=4: 1,1,3/4,193/256; q→∞ で全て 1 へ。)
- **分散** (u=1/q の多項式; 平均が q⁻⁴ まで持つため sixers は u⁸ まで):
  - lines: [2,−1,1,−2,3] (q⁰..q⁻⁴)
  - double sixes: [2,−4,3,−1,1] (q⁰..q⁻⁴)
  - tritangents: [2,−2,4,−4,1] (q⁰..q⁻⁴)
  - sixers: [4,−8,10,−16,21,2,0,0,−1] (q⁰..q⁻⁸)
  例 q=2: var(lines)=27/16, DS=11/16, tri=25/16, sixers=479/256
  (直接 E[X²]−E[X]² と一致)。
- **共分散 Cov(t,X_S)=E[tX_S]−E[X_S] (E[t]=1)**:
  - lines: [1,0,0,−1,1] = 1−q⁻³+q⁻⁴
  - DS: [0,0,0,0,2] = 2q⁻⁴
  - tritangents: [0,0,0,−1,2] = −q⁻³+2q⁻⁴
  - sixers: [1,−1,1,−1,2] = 1−q⁻¹+q⁻²−q⁻³+2q⁻⁴
- **Haar 極限** (q→∞): E[X]=1 (全 scheme; π_S は推移的);
  E[X²]=(3,3,3,5) (lines,DS,tri,sixers) = ‖π_S‖² (K3025/K3026/K3063/K3064 の分解と一致);
  E[tX_S]=(2,1,1,2) = ⟨t,π_S⟩ (t=1+χ6)。
- **検証**: 24 q 値 (2,3,4,5,7,8,9,11,13,16,17,19,23,25,27,29,31,32,37,41,43,49,64,128)
  で直接評価と係数公式が全一致 (mismatches 0); q=2 は 36 orbit の size 重み
  (322560 forms) で mean/second/cross とも一致 (q2_mismatches 0)。
  variance は u⁰..u⁸ の多項式として直接 E[X²]−E[X]² と一致。
- 独立 deepseek subagent が同じ係数・平均・検証を再計算 (結果追記)。

### 平均の閉形式の由来: Das 係数 a_j の既約キャラクタ分解 (muse の指摘; lead 検証)

P_C(q)=q⁴+a_1(C)q³+a_2(C)q²+a_3(C)q+a_4(C) の係数を class function として
キャラクタ表で内積分解すると、すべて **±既約キャラクタ** になる (lead が直接確認):

- a_1 = **−χ15(row 8)**
- a_2 = **+χ81(row 23)**
- a_3 = **−(χ15(row 6)+χ80(row 21)+χ90(row 24))**
- a_4 = **+χ10(row 4)+χ30(row 14)+χ30(row 15)+χ80(row 21)**

すると E[X_S]=Σ_C|C|P_C(q)π_S(C)/(51840q⁴) = Σ_j q^{-j}⟨a_j π_S,1⟩ で、
各係数は「a_j の既約成分のうち π_S に含まれるものの重み付き和」。
π27={1,χ6(3),χ20(11)}, π36={1,χ15(8),χ20(11)},
π45={1,χ20(11),χ24(13)}, π72={1,χ6(3),χ15(8),χ20(11),χ30(15)}。
- q⁻¹: χ15(8) が π36,π72 にのみ → −1 (DS, sixers)
- q⁻², q⁻³: a_2,a_3 の成分 (χ81, χ15(6),χ80,χ90) はどの π_S にも無い → 0
- q⁻⁴: χ30(15) が π72 にのみ (a_4 の中) → +1 (sixers)
したがって 4 つの平均の閉形式が全て説明される: lines/tri は 1、DS は 1−q⁻¹、
sixers は 1−q⁻¹+q⁻⁴。同様に E[t]=1 (a_j に trivial/χ6 が無い) も従い、
Cov(t,X_S)=E[tX_S]−E[X_S] が正当化される。
**先行研究**: これら正確な閉形式を明示した文献は muse の検索範囲では見つからず
([unverified] negative); Das (arXiv:2002.11183) の Table 1 + Frame/Carter キャラクタ表
からの orthogonality corollary と位置づけるのが妥当。新定理ではなく
「未記録と思われる明示的 corollary + 2 次モーメント/共分散の計算」。

## 検証

- ゲート `CFGSTAT/*` (run.py)、テスト `ConfigPointStatisticsTests`。
- opencode deepseek-v4.1-flash-free の独立検証 (brief: `opencode_brief_ds_verify_20261224.md`)。
- opencode muse の文献・理論レビュー (結果追記)。
- P_C(q) は Das 公式 (field_spectrum); q=2 は f2 census (322560 forms) の orbit 重みと一致。

**subagent 検証結果**: deepseek は独立に π_S を cycle type から再計算し、4 schemes の
mean/E[X²]/E[tX]/variance 係数配列・24 q 値・q=2 orbit 平均を全て一致と確認。
また `round3_independent_ds.json` に全数値テーブル一致を記録。唯一の不一致は
K3066 の E6 reference flag (下記) で、本 K3065 の数値ではない。
muse は Das 係数の既約分解・平均の orthogonality 導出・stack vs uniform の注意・
文献 status (明示的記載なし) を提供。

## 限界

- P_C(q) (Das の数え上げ公式) を前提とする (K3059 と同じ)。q=2 の形数は f2 census と
  直接照合; 一般 q の P_C は公式依存。
- 形重み付き平均 (mass 重みと同じ; #forms(C)∝mass_C) であり、F_q-同型類の一様平均
  ではない。F_q-同型類数は twist 数 (K3020) や Aut が必要。
  **q=2 の一様-over-iso-class 平均** (36 orbit を等重み; lead 検証) は
  lines 16/9, double sixes 13/9, tritangents 9/4, sixers 11/6 で、stack/form 平均
  (1, 1/2, 1, 9/16) と大きく異なる。クレームは必ず「form-weighted / stack-weighted」
  と明記する。
- 平均がきれいな閉形式になることの文献的既知性は muse のレビュー待ち。
- 2 次モーメント・共分散は本項目の計算; 高次モーメントは未計算 (一般には q⁻⁴ より
  高次の項が現れる)。
