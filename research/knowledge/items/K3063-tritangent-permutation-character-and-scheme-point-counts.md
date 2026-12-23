---
id: K3063
title: "**45 三重接平面置換キャラクタ π45 = 1 + χ20 + χ24 (新分解) とスキーム有理点数の拡張公式**: 27/72/45 の 3 置換キャラクタを内積で分解し全て multiplicity-free: π27 = 1+χ6+χ20 (K3025), π72 = 1+χ6+χ15'+χ20+χ30 (K3026), **π45 = 1+χ20+χ24** (degree 45; χ24 は row 13 の 24 次既約)。#S(F_{q^n}) = Σ_{m|n} m c_m = π_S(g^n) が 132 (class,n) 組 × 3 scheme = **396 チェック不一致 0**。固定数は K3026/tritangent 保存値、直線数は K3015 と全一致。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "tritangent plane permutation character of W(E6) is 1 + chi20 + chi24 (degree 45)"
- "sixer permutation character is 1 + chi6 + chi15' + chi20 + chi30; line character is 1 + chi6 + chi20"
- "all three W(E6) permutation characters are multiplicity-free"
- "#S(F_{q^n}) = sum_{m|n} m c_m equals pi_S(g^n) for 132 (class,n) pairs x 3 schemes, 0 mismatches"
relations:
- type: extends
  target: K3026
  note: "sixer 置換キャラクタ 1+χ6+χ15'+χ20+χ30 (K3026) を再確認; 45-plane の新分解を追加"
- type: extends
  target: K3025
  note: "27-line 置換キャラクタ 1+χ6+χ20 を再確認"
- type: related
  target: K3062
  note: "45-plane 分解と有理点数拡張公式は scheme zeta (K3062) の cycle type から計算"
- type: related
  target: K3036
  note: "完全キャラクタ表 (25 既約) を内積に使用; row index は JSON labels 順 (0-based)"
- type: related
  target: K3015
  note: "n=1 の 27-line 有理点数 = K3015 の直線数; 全 n で Σ_{m|n} m c_m と一致"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/scheme_zeta_functions.py
  role: solver
  note: "π27/π72/π45 を 25 類の fixed 数と χ 表から内積分解; 拡張 n の point count を cycle と char 値で照合"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/scheme_zeta_functions.json
  role: data
  note: "character_decompositions (27/72/45 の row, degree, multiplicity), checks 12 all True, extension_character_checks {n_checked 132, mismatches []}"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/scheme_zeta_functions.log
  role: log
  note: "実行ログ: char decompositions; pi_checks 27/72/45 True; ext_mismatch 0"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "SCHZETA/* (char 分解・拡張点数) ゲート"
---

## 設定

K3062 の 3 つの有限 W(E6)-集合 (27 lines, 72 sixers, 45 tritangent planes) の
置換キャラクタ π_S(C)=#fixed points of g on S を、K3036 の 25 既約キャラクタ表
(`w_e6_character_table.json`; row index 0-based) で分解する:

    m_i = (1/51840) Σ_C |C| π_S(C) χ_i(C).

## 結果 (scheme_zeta_functions.py)

内積分解 (すべて multiplicity-free; degree の和 = scheme サイズ):

| scheme | degree | 分解 (row index: degree) |
|---|---:|---|
| 27 lines | 27 | row 1 (1) + row 3 (6) + row 11 (20) = **1 + χ6 + χ20** (K3025) |
| 72 sixers | 72 | row 1 (1) + row 3 (6) + row 8 (15) + row 11 (20) + row 15 (30) = **1 + χ6 + χ15' + χ20 + χ30** (K3026) |
| 45 tritangent planes | 45 | row 1 (1) + row 11 (20) + row 13 (24) = **1 + χ20 + χ24** (新) |

- **新結果: 45 三重接平面の置換キャラクタ = 1 + χ20 + χ24** (degree 45; χ24 は
  row 13 の 24 次既約の一方; もう一方の 24 次は row 12)。π45 は multiplicity-free。
- π27, π72 の分解は K3025/K3026 と一致; row index まで特定 (K3025/K3026 は
  degree での記述だったが、本計算で row 1=1, row 3=χ6, row 8=χ15', row 11=χ20,
  row 13=χ24, row 15=χ30 と同定)。
- 内積は全て整数 (分母 0 なし); 再構成 π_S(C)=Σ m_i χ_i(C) が 25 類で全一致
  (`pi27_reconstruction`, `pi72_reconstruction`, `pi45_reconstruction` = True)。
- π45 = 1+χ20+χ24 は [S6 double cosets? などの既知表] との照合を muse subagent に依頼。

### 有理点数の拡張公式の検証

各 scheme S について、cycle type c_m から計算した
`#S(F_{q^n}) = Σ_{m|n} m c_m` が、Frobenius g^n の固定点数 (`π_S(g^n)`) に一致する
ことを全 25 類・n=1..order(C) で確認:

- (class, n) 組: **132 個** (Σ_C order(C) = 132)。
- 3 scheme すべて: **396 チェック、不一致 0** (`extension_character_checks`:
  n_checked 132, mismatches [])。
- n=1 (q=2): fixed_27 = 有理直線数 (K3015 の g=1 ヒストと一致)、
  fixed_72 = K3026 の sixers_fixed、fixed_45 = `tritangent_fixed_counts.json` の
  saved 値; 25/25 一致。
- n>1 の例: 27-line の n 拡張は K3015 の L_d = Σ_{ℓ|d} ℓ c_ℓ (gcd 型公式) と一致。
  sixer/tritangent の n 拡張は本項目が新規。

## 検証

- ゲート `SCHZETA/*` (run.py)、テスト `SchemeZetaTests`。
- opencode deepseek-v4.1-flash-free subagent の独立再計算 (brief:
  `C:/Users/yuubi/zeta_round2/brief_compute_ds.md`; 結果追記)。
- opencode muse-ember-1.1-free の文献・表現論レビュー (結果追記)。
- lead 計算: W(E6) 51840 元の直接列挙 (e6.enumerate_group) による cycle type。

## 限界

- キャラクタ表 (K3036) は本プロジェクトの再構成表; 分解はその表に依存する。
  (muse の文献照合で π45 = 1+χ20+χ24 の既知表との一致を確認予定。)
- π45 の decomposition は「degree 45 の置換表現」の分解; 離散的な 45 点集合の
  permutation character であり、幾何学的な「45 平面の配置」以上の情報ではない。
- 拡張 n は n ≤ order(C) まで (周期 order で繰り返す); 全 n は周期性から従う。
- 有理点数は q^n 上の rational points of the finite scheme (固定点数) であり、
  曲面上の点ではない。
