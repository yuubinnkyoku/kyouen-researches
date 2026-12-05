---
id: K1715
title: "4×m・q=7 盤のオールフル (Σ=24) レベルの厳密計数 N(m,24) m=20..30 の新規決定（2,222,301,771,651,513,197・8,569,356,468,263,375,390・30,714,878,998,663,088,697・103,120,060,700,259,644,675・326,403,755,691,337,277,502・979,484,874,614,963,833,872・2,799,954,769,442,672,412,619・7,656,356,213,096,709,009,684・20,099,810,749,450,951,297,209・50,822,039,594,920,451,452,286・124,117,858,919,382,052,724,297）— 転置行列 (transfer matrix) 法による第 3 独立アルゴリズム・多項式時間化・カタログ特徴づけの m=30 までの拡張"
kind: proposition
date: 2026-12-05
experiment: research/experiments/four-row-q7-allfull-transfer-matrix-20261205/
topics: [rectangles, maximal-safe, variants, counting]
aliases: [transfer matrix q7 allfull, N(m,24) transfer matrix, 転置行列 q7 壁計数, column-pattern DP four-row]
relations:
- type: extends
  target: K1701
  note: "公表値 N(m,24) m=7..19 (IE) を転置行列で全点再現 (較正 13 点厳密一致) し、m=20..30 の 11 セルを新規厳密決定。IE とはアルゴリズム・算術経路 (3素数 mod+CRT vs 完全整数) が独立の第 3 手法"
- type: depends_on
  target: K1711
  note: "Bonferroni 片側下界 T−S_1 (m=20..25) の上に新規値が収まることを 11 セルで検証 (サンドイッチ T−S_1 ≤ N ≤ T−S_1+S_2bound)。隣接比 1 次理論 ((m+1)/(m−5))^4(1+s1(m)−s1(m+1)) を m=19→30 で再検証し obs/pred 1.0102→1.0007 の単調収束を確認"
- type: extends
  target: K1711
  note: "カタログ特徴づけ (≥7 点円 = m−3 個の 8 点局部円 C_t のみ) の機械検証範囲を m=25 から m=30 へ拡張 (Node catalog モード m=7..30・Python Fraction 独立実装 m=7..20)。K1711 定理の無条件適用範囲が m=30 に"
- type: depends_on
  target: K1701
  note: "オールフル補題 (proved・全行 6 石の配置が極大安全 ⟺ 全カタログ円 ≤6 石) により壁計数が列方向局所制約問題に帰着"
- type: related
  target: K0317
  note: "8 点局部円カタログの特徴づけは転置行列の前提。特徴づけ自体の証明は K0317 レーンの対象 (本項は m=7..30 で両実装機械検証)"
artifacts:
- path: research/experiments/four-row-q7-allfull-transfer-matrix-20261205/README.md
  role: proof
  note: "手法 (列パターン転置 DP・状態 = 直前3列 12bit + 行石数混合基数 2401・m 線形時間)・新規 11 セル表・84 チェック検証スタック・再現コマンド・範囲と限界"
- path: research/experiments/four-row-q7-allfull-transfer-matrix-20261205/scripts/wall_q7_dp.js
  role: verifier
  note: "転置行列 DP 本体 (3素数 mod + BigInt CRT・brute モード = 生外接円カタログ直接列挙・catalog モード = 特徴づけ機械検証・selftest)"
- path: research/experiments/four-row-q7-allfull-transfer-matrix-20261205/scripts/dp_check_q7.py
  role: verifier
  note: "独立 Python DP (スパース辞書・完全 int・CRT なし)。m=7..12 の 6 点で Node DP と一致"
- path: research/experiments/four-row-q7-allfull-transfer-matrix-20261205/scripts/catalog_check_q7.py
  role: verifier
  note: "独立 Python (Fraction・垂線交差による外心) カタログ検証。m=7..20 全点 PASS・点集合完全一致"
- path: research/experiments/four-row-q7-allfull-transfer-matrix-20261205/scripts/checks_q7.py
  role: verifier
  note: "算術検証スタック 84 チェック (較正・独立実装・第一原理 T/S_1・恒等式・Bonferroni サンドイッチ・隣接比・S_2 優位) 全 PASS"
- path: research/experiments/four-row-q7-allfull-transfer-matrix-20261205/output/dp_calibration_7_19.jsonl
  role: data
  note: "Node DP 較正記録 m=7..19 (公表値 13 点全て厳密一致・residues 付き)"
- path: research/experiments/four-row-q7-allfull-transfer-matrix-20261205/output/dp_new_20_30.jsonl
  role: data
  note: "新規厳密値 m=20..30 の 11 セル (residues・wall_ms 付き)"
- path: research/experiments/four-row-q7-allfull-transfer-matrix-20261205/output/catalog_characterization_7_30.jsonl
  role: data
  note: "カタログ特徴づけ Node 検証 m=7..30 全 24 点 PASS (m=26..30 が新規)"
- path: research/experiments/four-row-q7-allfull-transfer-matrix-20261205/output/checks_q7_full_output.txt
  role: verifier
  note: "checks_q7.py 全出力 (total=84 failures=0)"
- path: research/experiments/four-row-q7-allfull-transfer-matrix-20261205/checksums.txt
  role: data
  note: "全成果物の sha256 (scripts 4 本・outputs 11 本)"
status: computed
---

# q=7 4×m オールフル (Σ=24) の転置行列計数と m=20..30 の新規厳密値

## 主張

4×m 標準整数格子・q=7・オールフルレベル Σ=24 の厳密計数 N(m,24) は
**N(20,24)=2,222,301,771,651,513,197・N(21,24)=8,569,356,468,263,375,390・
N(22,24)=30,714,878,998,663,088,697・N(23,24)=103,120,060,700,259,644,675・
N(24,24)=326,403,755,691,337,277,502・N(25,24)=979,484,874,614,963,833,872・
N(26,24)=2,799,954,769,442,672,412,619・N(27,24)=7,656,356,213,096,709,009,684・
N(28,24)=20,099,810,749,450,951,297,209・N(29,24)=50,822,039,594,920,451,452,286・
N(30,24)=124,117,858,919,382,052,724,297**。

1. **転置行列化 (アルゴリズム的帰着・proved)**: オールフル補題
   (K1701) とカタログ特徴づけ (≥7 点円 = m−3 個の 8 点局部円 C_t・
   rows 0,3 → cols t+1,t+2, rows 1,2 → cols t,t+3) により、壁計数は
   「各行ちょうど 6 石 かつ 各幅 4 列窓で円石数 ≤6」の列パターン列の
   計数に帰着し、状態 (直前 3 列パターン・各行石数) の転置行列 DP で
   **m 線形時間**で計算できる (IE の C(m,6)^4 組合せ爆発と対照的)。
   q=7 の壁では全ての違反円が局所 (幅 4) であることがこの帰着の本質で、
   q=6 (非局所円を含むカタログ) にはそのまま適用できない。
2. **多段検証**: 公表値 m=7..19 の 13 点全て厳密一致 (較正)。
   独立 Python 完全整数 DP が m=7..12 の 6 点で一致。生幾何 brute が
   m=7,8 で一致。Bonferroni サンドイッチ (K1711 の証明済 S₂ 上界・
   第一原理独立) が新規 11 セル全てで包含。隣接比 1 次理論が
   obs/pred 1.0102→1.0007 で単調収束。gap=N−(T−S₁) の隣接比が
   S₂ 上界の厳密比より常に小さく (S₂ 優位)・比が 0.922→0.954 で
   1 へ接近 (S₃/S₂ 減衰と整合)。決定性 m=12,20,25 再実行 byte-identical。
   計 84 チェック全 PASS。
3. **カタログ特徴づけの拡張**: m=26..30 の 5 点が新規 (Node)。
   K1711 定理の無条件適用範囲が m=25 → m=30 に拡張。

## レベル解釈

m≥13 は μ レベル (K1182 M_{4,7}=13) なので N(m,24) = 全極大安全配置総数。
m=20..30 の各セルは μ レベルの壁計数であり、隣接比は理論極限
((m+1)/(m−5))^4 に 0.7% 以下の精度で収束済み (m=29→30 で ×2.4422 vs
極限 ×2.4414)。

## 範囲と限界

- 計数は m=30 までの有限範囲 (computed)。m≥31 は未計算 (DP は線形時間
  なので計算可能・カタログ検証も m=30 まで)。
- 転置行列の正しさはカタログ特徴づけに依拠 (m=7..30 で両実装機械検証・
  特徴づけの証明は K0317 レーン対象)。訂正は波及する。
- 11×11 空盤・19 roots・二石 root {60,27}・第三手 {100,108}・S2・
  全 closure class は全時点 UNKNOWN・本結果は verdict を消費しない。
