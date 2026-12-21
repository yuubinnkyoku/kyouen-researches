---
id: K2041
title: "3×m・q=5 行フル極大個数 F(20) = 104,805,100,442（m≥12 なので K0071 により全極大総数）— K1679 の持ち越し項を実行、δ·m² は 36.01→31.40 と単調減少継続（m=16..20）、密度 0.921512、同一バイナリ 2 走・較正 13 点・カタログ円数 m=4..23 公表値一致"
kind: proposition
date: 2026-12-10
experiment: research/experiments/three-row-q5-f-table-m20-20261210/
topics: [rectangles, maximal-safe, variants]
aliases: [q5 F table m20, 3xm q5 F(20), q5 全極大総数 m20]
relations:
- type: extends
  target: K1679
  note: "K1679 が「m=20..23 はカタログ・原子検証まで準備済み・主系計算は次回実行に持ち越し」と明記した m=20 を実行。F(20)=104,805,100,442 は新規 1 点。カタログ円数 120 は K1679 公表の準備済み値と一致"
- type: depends_on
  target: K1658
  note: "主系 count_full_3xm_v2.js は K1670/K1679 と同一バイナリ不改変（q=5 起動）。較正 m=4..16 の全 13 点が K1658 公表値と一致。カタログは catalog_exact.py の catalog(3,m,5) を m=45 まで拡張生成（円数 m=4..23 は公表値と全一致）"
- type: depends_on
  target: K0071
  note: "m=20 ≥ 12 なので行フル 12 石が全極大。F(20) は行フル個数であると同時に全極大安全配置の総数"
- type: related
  target: K1671
  note: "δ(20)=0.078488（厳密分数 469,818,457/5,985,876,375）。δ·m² は m=16..20 で 36.01→34.45→33.19→32.13→31.40 と単調減少継続。K1671 の δ_q=O(1/m^{q−3})（q=5 では O(1/m²)）と整合。同日 K2042 の IE 分解は δ₁=Θ(N₅/m⁵) を示し、N₅/m² 台地（1.28–1.33・m=27..45）と合わせて δ=Θ(1/m³) の条件付き予想を与える"
- type: related
  target: K2042
  note: "K2042 の Bonferroni 厳密検査は m=20 まで拡張され、本項の F(20) を入力に使用（δ/δ₁=0.8555・違反 0）"
artifacts:
- {path: research/experiments/three-row-q5-f-table-m20-20261210/README.md, role: kit-readme}
- {path: research/experiments/three-row-q5-f-table-m20-20261210/output/f3xm_q5_m20.json, role: canonical-output}
- {path: research/experiments/three-row-q5-f-table-m20-20261210/output/run1_m20.out, role: raw-run}
- {path: research/experiments/three-row-q5-f-table-m20-20261210/output/run2_m20.out, role: raw-run}
- {path: research/experiments/three-row-q5-f-table-m20-20261210/output/calibration_m4_16_run1.json, role: calibration}
- {path: research/experiments/three-row-q5-f-table-m20-20261210/MANIFEST-sha256.txt, role: manifest}
---

## 内容

K1679（3×m・q=5 行フル極大個数の m=17..19 拡張）が次回実行に持ち越した
m=20 の主系計算を、同一バイナリ・同一検証スタックで実行した。

**F(20) = 104,805,100,442**（D = C(20,4)³ = 113,731,651,125・密度 0.921512・
δ = 0.078488・δ·m² = 31.40）。m≥12 なので K0071 により全極大安全配置の
総数でもある。

## 検証スタック

1. 主系 count_full_3xm_v2.js は K1670/K1679 と同一バイナリ（不改変・q=5 起動）。
2. 較正: m=4..16 の 13 点が K1658 公表値と全一致。
3. カタログ m=4..45 を再生成し、円数は m=4..23 で公表値と全一致（m=20 は 120）。
4. 原子検証: m=4..23 は出版検証出力と完全一致（2 走）、m=24..45 は新規
   （K2042 キットで実施・全点 atomSetsEqual）。
5. 決定性: 2 走（run1: 797,760 ms ≈ 13.3 分・1 コア共有環境）。
   count/classes/pairs は完全一致（ms タイミングのみ相違）。

## エピステミック状態

- F(20) は有限厳密計算値（主系 + 較正 + 原子検証 + 2 走決定性）。
- δ·m² 単調減少は m=16..20 の有限観察（極限値の存在・値は未決定）。
- m=21..23 はカタログ・原子検証済みだが主系計算は今後の課題。
- check.py / build.py 未実行（repo checkout なし・慣例開示）。
- K2041 は仮番号（main 反映時に空きを確認して付番）。
