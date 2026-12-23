---
id: K3072
title: "**q=3 の直接幾何検証**: F3 上 explicit smooth 立方曲面 4 例 (classes C4,C9,C5,C10) で N_3,N_9,N_27,N_81 を直接再計算し、t_d=(N_d−1−3^{2d})/3^d が L 多項式の trace_word と全一致。F3 有理直線数 (PG(3,3) の 130 直線を直接判定; 3,0,1,0) が π27(C)=1+χ6(row3)+χ20(row11) と一致; F9 有理直線数 (PG(3,9) 7462 直線; 3,0,7,0) が π27(C²)=Σ_{m|2} m c_m と一致 (C5 の既存 f9_lines=7 とも一致)。odd characteristic での zeta/L 予言の具体曲面上の直接確認。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "direct q=3 verification of the zeta/L-polynomial prediction on four explicit smooth cubic surfaces over F3 (classes C4, C9, C5, C10)"
- "F3 rational line counts 3,0,1,0 and F9 rational line counts 3,0,7,0 match pi_27(C^d)=1+chi6+chi20"
- "N3,N9,N27,N81 for four F3 witnesses match the trace word t_d = tr(g^d | NS)"
- "q=3 odd-characteristic geometric check of K3054 zeta functions and K3063 line count formula"
relations:
- type: extends
  target: K3054
  note: "L_C(u) / trace_word の予言を F3 の explicit 曲面 4 例で直接点カウント検証"
- type: extends
  target: K3063
  note: "π27(C)=1+χ6(row3)+χ20(row11) を F3/F9 の有理直線数で直接確認"
- type: related
  target: K3057
  note: "field spectrum / tower formula N_d=q^{2d}+1+q^d t_d の q=3 直接確認"
- type: related
  target: K3065
  note: "配置点数統計の幾何的土台 (27 lines の有理点数)"
- type: extends
  target: K3070
  note: "round 6 の統計検証 (stats10-verifier) と並ぶ独立方向; K3070 は形式重み平均、本項目は explicit 曲面の直接幾何"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/oddq_zeta_check.py
  role: solver
  note: "4 F3 witnesses の N_3,N_9,N_27,N_81 を census_f3.count で直接再計算; t_d vs trace_word; PG(3,3) の 130 直線を直接列挙し line count vs π27; F9 予測 (cycle type) と stored f9_lines を照合"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/oddq_zeta_check.json
  role: data
  note: "witnesses 4 (class, N3..N81, t_d_direct/from_trace_word, lines_F3_direct/pred_cycle/pred_character, lines_F9_pred, stored_f9_lines), checks all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/oddq_zeta_check.log
  role: log
  note: "実行ログ: N counts と lines counts (F81 は 152,140,164,149 s)"
- path: research/experiments/w3q-sixer-stabilizer-20261218/f9_lines_oddq.py
  role: solver
  note: "PG(3,9) の 7462 直線を全列挙 (820 points; 42.9s) し 4 witnesses の F9 有理直線数を直接カウント; π27(C²) と比較"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/f9_lines_oddq.json
  role: data
  note: "witnesses 4 の lines_F9_direct (3,0,7,0) と pred_from_cycle (3,0,7,0), match all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/f9_lines_oddq.log
  role: log
  note: "F9 line enumeration log"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "ODDQ/* 3 ゲート (実装済み)"
---

## 設定

K3054 は smooth cubic surface の zeta 関数
Z_X(T)=1/((1−T)(1−qT)L_X(T)),  L_X(T)=det(1−T g | NS) (g=Frobenius on NS, rank 6)
を 25 類の L 多項式として与え、K3063 は有理直線数を
π27(C)=1+χ6(C)+χ20(C) とした。本項目は **odd characteristic (q=3)** の
explicit smooth 立方曲面 4 例で、これらの予言を直接幾何カウントで確認する。

- 使った F3 witnesses は既存の `output/f3_witness*.json` (先行シリーズの F3 search の
  生成物; 係数は `census.MONO` 順). 各曲面を改めて smoothness test し、
  `census_f3.count(q, form)` で N_3,N_9,N_27,N_81 を直接再計算。
- t_d=(N_d−1−3^{2d})/3^d を、クラスの `trace_word` (t_d=tr(g^d|NS), zeta JSON) と比較。
- **F3 有理直線数**: PG(3,3) の 40 点・130 直線を直接列挙。直線上の 3 次式は 4 点で
  消えれば恒等的に 0 (4>3) なので、各直線の 4 点すべてで F=0 を検査。
  π27(C)=#fixed lines=1-cycles of cycle_type_27 と比較 (char 公式 1+χ6+χ20 とも)。
- **F9 有理直線数**: PG(3,9) の 820 点・7462 直線を全列挙 (42.9s)。直線上の 10 点で
  F=0 を検査 (10>3)。π27(C²)=Σ_{m|2} m c_m (cycle type から) と比較。
  C5 witness には既存の f9_lines=7 があり、それとも一致。

## 結果 (oddq_zeta_check.py + f9_lines_oddq.py)

| witness | class | order | trace | cycle_type_27 | N3 | N9 | N27 | N81 | t_d 直接 = trace_word | F3 lines 直接 = pred | F9 lines 直接 = pred |
|---|---|---|---:|---|---:|---:|---:|---:|---|---:|---:|
| f3_witness.json | **C4** | 4 | 3 | 4^6 1^3 | 19 | 73 | 811 | 7129 | [3,−1,3,7] | **3** = 3 | **3** = 3 |
| f3_witness_3_3.json | **C9** | 3 | 1 | 3^9 | 13 | 91 | 919 | 6643 | [1,1,7,1] | **0** = 0 | **0** = 0 |
| f3_witness_4_2.json | **C5** | 4 | 1 | 4^5 2^3 1 | 13 | 109 | 757 | 7129 | [1,3,1,7] | **1** = 1 | **7** = 7 (stored 7) |
| f3_witness_6_4_3.json | **C10** | 6 | −1 | 6^4 3 | 7 | 91 | 703 | 6643 | [−1,1,−1,1] | **0** = 0 | **0** = 0 |

- **点カウント**: 4 例すべてで N_3,N_9,N_27,N_81 の直接再計算が
  N_d=3^{2d}+1+3^d t_d (t_d=tr(g^d|NS)) と一致; t_d は zeta JSON の
  trace_word と完全一致 (周期的拡張含む)。F81 の直接カウントは 1 例 140–165 s。
- **F3 有理直線**: 4 例で直接数えた直線数 3,0,1,0 が cycle type の 1-cycles 数
  (=π27(C)) および char 公式 1+χ6(row3)+χ20(row11) と一致。
- **F9 有理直線**: 直接数えた 3,0,7,0 が π27(C²)=Σ_{m|2} m c_m と一致
  (C4: 3 本の 1-cycles のみ → 3; C5: 1-cycle 1 + 2-cycles 3×2=6 → 7)。
- 4 classes は F3 で実現する 22 類の一部; 15 類の F3 witness すべてではない。

## 検証

- ゲート `ODDQ/*` (run.py)、テスト `OddqZetaCheckTests`。
- script 内 checks: all_smooth, all_point_counts_match_trace_word,
  all_F3_line_counts_match, all_stored_counts_match,
  all_stored_f9_lines_match, all_F9_line_counts_match = all True。
- 既存 witness JSON の stored counts (3,9,27,81 の分) と再計算値が一致。
- 独立 subagent 再計算は未実施 (lead の直接計算; DSH stats10-verifier は K3070 を確認)。
  再現には `oddq_zeta_check.py` (F81 で ~10 分) と `f9_lines_oddq.py` (~1 分)。

## 限界

- q=3 のみ; 4/25 クラス (C4,C9,C5,C10) のみ; N_d は d≤4 まで。
- 直線数の直接確認は F3 と F9 (C²) のみ; 45 接平面/72 sixers の
  直接幾何カウントは未実施 (K3069 の構造は W(E6) 側の計算)。
- F3 witnesses の係数は既存ファイルに依存; 新規探索はしていない。
- F81 count は pure Python で 1 例 ~150 s (最適化なし)。
