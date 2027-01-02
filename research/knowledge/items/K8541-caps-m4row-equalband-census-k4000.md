---
id: K8541
title: "caps m4 等号バンド・クラス法則センサスの k=4000 全数拡張 (計算・厳密整数のみ): j=3..6 k=201..4000・j=7..11 k=C(j)..4000 (C=495/745/1067/1470/1963、いずれも last-gap-possible 26/48/88/145/222/322/448/603/790 超え) の 29,465 点全点で辞書予測 floor(δ_j)+1−[{A_{j−1}}>{δ_j}] == 整数出口差 N_{j−1}*−N_j* (0 不一致)、全点 Q_j<0・Q2_j<0・A>0・非飽和・タイなし・floor(δ)=0 (比ブラケットと Q_j 多項式の両経路)、クラスは正確に {等号, ワンステップ}。拡張等号表 (合計 1,110 点: j=3..11 で 335/248/157/126/86/58/53/34/13、最初/最後 224/3998・216/3984・257/3994・226/3945・651/3987・782/3980・1125/3973・1525/3901・2038/3997)、連続等号ラン (最長 6: j=3 の 2930-2935 と 3028-3033、k~2900-3100 クラスターが j=3..9 の全行に出現)、最長ワンステップラン 92..455 (j 増で増大)、密度は全行 1/N_j 未満 (K8540 帰結と整合、j=9 は 1/55 の 0.7% 下まで接近)、ln窓一次予測はヒューリスティックとして ±25% 外れ得る (j=3: 予測 372.5 vs 観測 335、j=9: 42.8 vs 53、j=11: 19.0 vs 13) — {A_{j−1}(k)} は回転軌道で一様分布ではない、全点 δ_j>ρ_j 厳密符号 +1。出版済みセンサス (K8527 j=3..6 k=9..200・K8531 j=7..11 k=12..C(j)−1) を同一機構で再導出し固定テーブルと一致 (G4 join)"
kind: proposition
status: computed
topics: [caps, caps-m4-row, en-scan, threshold-model, exit-class-law, census, equal-band, exact-computation]
aliases: [equal-band census k=4000, extended equal tables, consecutive equal runs, one-step runs, equal density below 1/N, class-law census extension]
relations:
  - type: extends
    target: K8531
    note: "j=7..11 クラス法則センサス (k=12..C(j)−1) を k=4000 まで拡張し、同キットの機構で再導出・一致検証 (G4 join)"
  - type: extends
    target: K8527
    note: "j=3..6 クラス法則センサス (k=9..200) を k=4000 まで拡張し、同キットの固定テーブルと一致検証"
  - type: related
    target: K8540
    note: "δ_j 漸近定理の計算側対応: 全点 δ>ρ・密度 < 1/N_j・ln窓予測の限界を記録"
  - type: related
    target: K8532
    note: "走査開始 C(j) はシャープ last-gap-possible 境界の直後 (走査域はギャップ不可能と Q_j<0 スイープで確認)"
  - type: related
    target: K8530
    note: "Q_j/Q2_j 多項式による floor(δ)=0・δ<1 の二重保証を全点で使用"
artifacts:
  - path: research/experiments/caps-m4row-equalband-j311-20270102/scripts/equalband_j311.py
    role: verifier
    note: "fail-closed 検証器: チャンクリアルタイムスキャン (40 チャンク・アトミック・冪等) + 検証フェーズ (全行の安い厳密事実再検査・決定論的サンプル完全再計算 k≡0 mod 97 ∪ 等号点 ∪ 境界・凍結集計表比較)。P0 blob pin・P1 441 行アンカー・G1・G3・G4 join・G6 タンパー 7/7。448,929 チェック PASS、新規コールド再実行バイト同一"
  - path: research/experiments/caps-m4row-equalband-j311-20270102/output/equalband_j311_report.json
    role: data
    note: "記録された実行 (g2_census: scan_points 29465・rho_minus_count 0・min_margin 2.807e-05・per_j 等号表と stats、g4_join: 出版テーブル一致カウント)"
  - path: research/experiments/caps-m4row-equalband-j311-20270102/README.md
    role: certificate
    note: "等号バンドマップ表 (j・N_j・ρ_j・等号数・密度・1/N_j・最初/最後等号・最長連続等号・最長ワンステップラン) と構造観察 (連続ランの回転軌道ヒューリスティック・ln窓予測の ±25% 限界)。未主張: {A} 一様分布・密度の定理的定量"
---

## 成果の分解 (computed)

**1 (クラス法則全数拡張・厳密).** 29,465 点 (j=3..6 k=201..4000、
j=7..11 k=C(j)..4000) の全点で、出口差 N_{j−1}*−N_j* が辞書予測
floor(δ_j)+1−fg (fg = [{A_{j−1}} > {δ_j}]、厳密 big-int) と一致
(0 不一致)。全点で Q_j<0・Q2_j<0 (δ<1 が比ブラケットと多項式
の両経路で厳密)、A_{j−1},A_j>0、タイなし、マージン最小
2.807e-05 (floor 5e-10)。クラスは正確に {等号, ワンステップ}。

**2 (等号バンドマップ・厳密数表).** 拡張等号表 (上記タイトル
参照、完全リストは report JSON の g2_census.per_j)。連続等号:
最長 6 (j=3: 2930-2935・3028-3033)、j=4: 2936-2939、j=5:
2940-2943 と 3020-3023、j=7: 2946-2948 と 3015-3017、j=9:
2950-2951 と 3012-3013 — k~2900-3100 に全行共通のクラスター
(heuristic: この付近で {A_{j−1}} の局所増分が整数に近い)。
最長ワンステップラン: 92/84/92/157/156/297/401/356/455 (j=3..11)。

**3 (密度と K8540 の整合・厳密+heuristic).** 全行で密度 < 1/N_j
(K8540 帰結 C と整合)。ln窓一次予測 (1/N − β_j/k の積分) は
j=3 で +11% 過大、j=9 で −19% 過小、j=11 で +46% 過大 —
一次予測はヒューリスティックであり、{A_{j−1}(k)} が回転軌道
(一様分布ではない) ことが限界の原因と読む (heuristic・未証明)。

**4 (出版センサスとの join・厳密).** K8527 (j=3..6, k=9..200:
gap/equal 表・トリコトミー) と K8531 (j=7..11, k=12..C(j)−1:
gap/equal/multigap/sat 表・クラスカウント) を本キットの機構で
再導出し固定テーブルと完全一致 (5,677+768 点)。

## 限界 (過大主張なし)

- 全て有限計算 (k ≤ 4000)。クラス法則・等号バンドの全称は
  K8527/K8531/K8540 の定理側による。
- 密度の定量・一様分布・連続ランの軌道説明は heuristic。
- 11×11 は UNKNOWN、verdicts 不消費。check.py/build.py 未実行
  (PC 到達不能)。
