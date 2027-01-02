---
id: K8525
title: "caps m4 全域反転窓法則 (j=3..10) + j=2 例外: 支配窓 w_j (6,9,12,14,17,19,21,23) の下の全スロット域 k=j+1..w_j−1 において、行 k−j は全記録基底 B=k+2..200 のすべてで帯全体が厳密反転 t_0 > t_1 > … > t_j (機械検証・次数 j 前提込み)。j=3: k=4..5、j=4: 5..8、j=5: 6..11、j=6: 7..13、j=7: 8..16、j=8: 9..18、j=9: 10..20、j=10: 11..22。境界 k=w_j ではトップ対は既に非反転 (帯は上から治る)。出版済みトップ対反転記録 (K8507 D3' j=4 {6,7,8}、K8518 E3 j=5 {9,10,11}、K8520 H2 j=6 {9..13}) を統一された全帯法則に昇格し、全スロット域 (j=6 は k=7 へ、j=5 は k=6 へ) と j=7..10 に拡張。j=10 の窓下限 {11..22} と k=23 トップ対境界は本キットの掃引で確立 (支配窓 j=10 の全体は 1000z レーンのステーク対象であり本項では主張しない)。例外 j=2: 反転窓なし (k=3 ではサポート自体が基底依存・基底5でちょうど失敗し6..40で保持、k=4..8 はサポート全域成立下に全記録基底で全帯反転なし)"
kind: proposition
status: computed
topics: [caps, caps-m4-row, en-scan, threshold-model, reversal-window, dominance-window, band-structure]
aliases: [full-reversal window law, full-band reversal, reversal window j=10, j=2 exception]
relations:
  - type: strengthens
    target: K8507
    note: "D3' (j=4 トップ対反転 {6,7,8}) を全帯反転に昇格し k=5 と j=5..10 に拡張"
  - type: strengthens
    target: K8518
    note: "E3 (j=5 トップ対反転 {9,10,11}) を全帯反転に昇格し k=6..8 と j=7..10 に拡張"
  - type: strengthens
    target: K8520
    note: "H2 (j=6 トップ対反転 {9..13}) を全帯反転に昇格し k=7,8 と j=7..10 に拡張; B0inc の上から治る構造と整合"
  - type: related
    target: K8505
    note: "w_3=6 (j=3 支配窓) が窓の上境界"
  - type: related
    target: K8524
    note: "窓の外 (k≥w_j) で帯が治った後のトップ対順は Δ_j 恒等式と整合"
artifacts:
  - path: research/experiments/caps-m4row-gendelta-fullrev-exitcensus-20270102/scripts/gendelta_fullrev_exitcensus.py
    role: verifier
    note: "G2 ゲート: 各 (j,k) で famP[k−j] の次数 j 前提を検査し、全記録基底 B=k+2..200 でサポート全体 (ncP[0..j]>0) と厳密全帯反転を要求、境界 k=w_j でトップ対非反転を要求。j=2 例外は k=3 の基底5..40 掃引と k=4..8 の全記録基底で記録。55304 チェック PASS・再実行バイト同一・外部tamper検出"
  - path: research/experiments/caps-m4row-gendelta-fullrev-exitcensus-20270102/output/gendelta_fullrev_exitcensus_report.json
    role: data
    note: "記録された実行 (g2_full_reversal: law・windows・exception_j・j2_k3_fail_bases)"
  - path: research/experiments/caps-m4row-gendelta-fullrev-exitcensus-20270102/README.md
    role: certificate
    note: "法則の記述、j=2 例外の詳細、主張分解 (記録基底証拠のみで手証明なし)、not claimed"
---

## 主張の分解

**成分1 (全帯反転・記録基底での機械検証・computed).**
j=3..10 の各 j について、k=j+1..w_j−1 (w_j = 6,9,12,14,17,19,21,23;
w_3..w_9 は出版済み支配窓開始、j=10 の窓下限 {11..22} と k=23 境界は
本キットの掃引で確立) の全 k で、行 k−j は族 Newton 係数において
次数 j であり (前提をキット内で検査)、全記録基底 B=k+2..200 の
すべてでサポート全体が正かつ t_0 > t_1 > … > t_j が厳密に成立。
出版済みのトップ対反転記録 (K8507 D3'、K8518 E3、K8520 H2) は
この法則のトップ対成分・部分枠に相当し、本項はそれを全帯・
全スロット域・j=7..10 へ拡張したもの。

**成分2 (境界の挙動).**
各 j で k=w_j においてトップ対は既に非反転 (t_j > t_{j−1}、
2基底で符号一致)。すなわち帯は上から治る (K8520 の B0inc6 が
k=14 でステップごとに上から治るのと同じ向きの構造)。

**成分3 (j=2 例外・機械検証記録).**
j=2 には反転窓がない。k=3 ではサポート {0..2} 自体が基底依存で
基底5でちょうど失敗 (掃引域 5..40 で唯一の失敗、6..40 で保持)。
k=4..8 ではサポートは全記録基底で成立するが全帯反転はどこにも
ない。j≥3 の法則が j=2 で壊れる構造的境界を記録。

## 限界 (過大主張なし)

- 全記録基底 (k+2..200) での機械検証であり、基底についての
  手証明はない (支配窓自体の手証明も未解決のまま)。
- 支配窓 j=10 の全体 (k≥23 での t_10 > t_9) は 1000z レーンの
  ステーク対象であり、本項は窓下限と k=23 境界のみを主張。
- 11×11 は UNKNOWN のまま、verdicts 不消費。check.py/build.py は
  PC 到達不能のため未実行。
