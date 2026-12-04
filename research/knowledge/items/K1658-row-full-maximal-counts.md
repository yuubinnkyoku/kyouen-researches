---
id: K1658
title: "行フル（容量）極大安全配置の個数 F(w,q,m) — 4×m・q=8 は m=8..72 の全 65 点で F(m)（m≥11 は全極大総数・F(72)=4.7×10³⁶）、3×m は q=5 m=4..16・q=6 m=5..16・q=4 m=5..15、容量存在閾値 A_{w,q}、漸近密度 F(w,q,m) ~ C(m,q−1)^w（q≥4・証明付き）"
kind: proposition
date: 2026-12-04
experiment: research/experiments/row-full-maximal-counts-20261204/
topics: [rectangles, maximal-safe, variants]
aliases: [row-full counts, 容量極大個数, 行フル計数, F(w,q,m)]
relations:
- type: extends
  target: K1657
  note: "K1657 残課題「行フル配置の個数」を完了。4×m q=8 の m≥11 では F(m) が全極大総数（K0077 により全極大が行フル 28 石）。m=8..10 の完全極大ヒストグラム（欠陥部分 K1657 + 28石部分 F(m)）も確定"
- type: extends
  target: K1654
  note: "3×m の行フル個数を q=5 m=8..11（12石）・q=4 m=11..15（9石）に拡張。q5 m≥12・q6 m≥9 は K0071/K0070 により全極大総数。q4 m=11..15 は総数ではない（欠陥極大が共存）"
- type: depends_on
  target: K0077
  note: "4×m m≥11 の全極大=行フル 28 石。F(m) の総数への昇格に使用"
- type: depends_on
  target: K0071
  note: "3×m q=5 m≥12 の全極大=行フル 12 石"
- type: depends_on
  target: K0070
  note: "3×m q=6 m≥9 の全極大=行フル 15 石"
- type: depends_on
  target: K0302
  note: "3×m q=4 m≥24 の全極大=行フル 9 石（本項の q4 計数範囲 m≤15 では総数への昇格は不可）"
- type: depends_on
  target: K0317
  note: "4×m q=8 の F(m) の m=25..72 は K0317 証明済み census（局部円族のみ・C8(m)=m−3）に依存。m≤24 は本実験の from-scratch カタログと一致"
- type: verifies
  target: K1183
  note: "q=4 m=7,8 の行フル 64/976 を再現（第三独立系）"
- type: related
  target: K1641
  note: "4×m q=5 の μ に対応する容量側計数。行フル個数は μ の双対量（最大極大の重複度）"
artifacts:
- path: research/experiments/row-full-maximal-counts-20261204/README.md
  role: proof
  note: "主張・IE 公式・v1 バグ解析・検証スタック・再現コマンド・範囲限界・漸近系の証明"
- path: research/experiments/row-full-maximal-counts-20261204/output/results_20261204.json
  role: data
  note: "全数値・対照 10 点+witness 5 件・検証記録・範囲限界の統合 JSON"
- path: research/experiments/row-full-maximal-counts-20261204/output/catalogs_exact.json
  role: data
  note: "完全カタログ（4×m q8 m≤24 + 3×m q4/q5/q6 m≤16、Fraction 厳密 from-scratch）"
- path: research/experiments/row-full-maximal-counts-20261204/output/witnesses_4row.json
  role: data
  note: "4行 witness（m=8 完全 388 件 + m=9,10,11 各 20 サンプル）"
- path: research/experiments/row-full-maximal-counts-20261204/output/witnesses_3row.json
  role: data
  note: "3行 witness（q5 m=6 完全 127・m=7 完全 8288 + q4/q6 サンプル）"
- path: research/experiments/row-full-maximal-counts-20261204/output/negative_controls.json
  role: data
  note: "負の対照（行サイズ正常・円違反・検証器が拒否すべき配置）"
- path: research/experiments/row-full-maximal-counts-20261204/scripts/catalog_exact.py
  role: verifier
  note: "カタログ from-scratch 全列挙（Fraction 厳密・局部円族照合込み）"
- path: research/experiments/row-full-maximal-counts-20261204/scripts/count_full_4xm.js
  role: verifier
  note: "4行 3系統計数器（IE G-DP / マスク対 SOS / 直接4重列挙）"
- path: research/experiments/row-full-maximal-counts-20261204/scripts/count_full_3xm.js
  role: verifier
  note: "3行 行ごとカウントベクトル法（修正版）+ 直接3重列挙"
- path: research/experiments/row-full-maximal-counts-20261204/scripts/verify_geometry.py
  role: verifier
  note: "カタログ不使用幾何検証器（全三点組円・全ペア直線の直接計数）"
status: computed
---

# 行フル（容量）極大安全配置の個数 F(w,q,m)

## 主張

固定幅 w×m・q 点版で、各行ちょうど q−1 石の**行フル配置**は自動的に極大候補
（追加石は必ず行を q 石にする）。そのうち安全なものの個数を F(w,q,m) と書く。

1. **4×m・q=8（28石）**: F(m) を **m=8..72 の全 65 点**で厳密決定（BigInt）。
   代表値: F(8)=388、F(10)=144,984,310、F(12)=358,072,722,456、
   F(24)=14,339,062,736,432,759,797,400、F(48)=29,389,686,905,802,173,197,461,825,254,376、
   F(72)=4,709,125,070,256,899,478,463,153,166,977,409,016。
   **m≥11 では F(m) が極大安全配置の総数**（K0077: 全極大は行フル 28 石）。
2. **3×m・q=5（12石）**: F = 0,0,127,8288,123385,931309,5064210,22571041,
   84817527,276837170,801693538,2121683866,5180631143（m=4..16）。
   **m≥12 は総数**（K0071）。
3. **3×m・q=6（15石）**: F = 0,16,3278,106488,1525607,13336920,87159013,
   456313620,2008159511,7687646440,26246922745,81328346564（m=5..16）。
   **m≥9 は総数**（K0070）。
4. **3×m・q=4（9石）**: F = 0,0,64,976,7672,40464,176142,616932,1893812,
   5008216,12101634（m=5..15）。m=7..10 は総数と一致（K1183/K1654 交差）、
   **m=11..15 は 9 石行フルの個数で総数ではない**（欠陥極大が共存。
   総数の行フル性は K0302 により m≥24）。
5. **容量存在閾値 A_{w,q}（新概念）**: 行フル極大安全配置が存在する最小 m は
   4×m q=8: **8**、3×m q=4: **7**、q=5: **6**、q=6: **6**。
   m 未満は不可能も論証（q=8 m≤7: 行フル=満盤がカタログ円で不安全、
   q=5 m≤5・q=6 m≤5・q=4 m≤6: 満盤不安全）。
6. **漸近密度（証明付き）**: 固定 w・q≥4 に対し

$$F(w,q,m) \sim \binom{m}{q-1}^{w} \quad (m \to \infty)$$

   証明: 違反円は 3 点で決まるので高々 C(wm,3)=O(m³) 個。円と水平線の交点は
   ≤2 なので、q 点が全て石になる確率は O(m^{−q})。和の評価で欠損率
   O(m^{3−q}) → 0（q≥4）。q=8 では m≤72 の census（K0317）により
   欠損率 ≤ (m−3)[42/(m(m−1))]⁴ ~ 42⁴/m⁷ が得られ、m=72 で
   実欠損 3.1440×10⁻⁷ と上界が表示桁で一致（二重違反の無視可能性を実証）。
   q > 2w では違反円が存在し得ず F = C(m,q−1)^w が全 m で厳密。
   q=3 は円違反が Θ(1) で漸近密度は 1 にならない（境界ケース）。
7. **完全極大ヒストグラム**: 4×m q=8 の m=8..10 は
   {25:3740, 26:2700, 27:400, 28:388} 計 7228、
   {26:38476, 27:1720, 28:745056} 計 785252、
   {27:6400, 28:144984310} 計 144990710（欠陥部 K1657 + 28石部 F(m)）。
   3×m q=5 の m=8..11 は {10:132, 11:2128, 12:123385} 計 125645、
   {10:8, 11:1372, 12:931309} 計 932689、{10:8, 11:368, 12:5064210} 計 5064586、
   {11:64, 12:22571041} 計 22571105（欠陥部 K1654 + 12石部 F）。

## 根拠

- **計数公式（4行）**: 行フル配置は空き集合 E_r（|E_r|=m−7）の四つ組で一意。
  安全 ⟺ 全カタログ円 C が C∩E ≠ ∅。包除により
  F(m) = Σ_T (−1)^|T| Π_r C(m−|U_r(T)|, m−7)。G-DP で多項式時間・BigInt 厳密。
- **計数公式（3行・修正版）**: 円 C のグリッド点数 n_C に対し安全条件は
  |C∩E| ≥ n_C−(q−1)（6 点円・q=5 は ≥2 空きが必要）。
  **v1 は「各円≥1 空き」で過大計数**（q=5 m=5,6,7 で 35/2165/35143 →
  正しくは 0/127/8288）。出版対照がこのバグを捕捉した。
- **多系統検証**: 4行は IE G-DP == マスク対 SOS（m≤16）== 直接4重列挙
  （m≤10）の 3 系統一致。3行はベクトル法 == 直接3重列挙
  （q5 m=4..9・q6 m=5..9・q4 m=5..8）。
- **外部対照**: K1654 完全ヒストグラムの 10 数値
  （q5: 127,8288・q6: 16,3278,106488,1525607・q4: 64,976,7672,40464）と
  K1657 容量 witness m=11..15 の 5 件が全て再現。
- **幾何検証**: カタログ不使用検証器（全三点組円・全ペア直線を直接計数）で
  4×8 全 388 件・3×5 m=6 全 127 件・m=7 全 8288 件ほかサンプル計
  8,900+ 件が全 PASS、負の対照で健全性確認。
- **決定性**: サンドボックスリセット後に全値が byte-identical 再現。

## 範囲と限界

- 4×m q=8 の F(m): m≤24 は本実験 from-scratch カタログ、m=25..72 は K0317 の
  証明済み census 依存。**m=73 以降は未計算**（第2円族の出現でカタログが変化）。
- 3×m: カタログは m≤16 のみ from-scratch。q4 m≥16・q5 m≥17・q6 m≥17 は
  コスト制約で未計算。q4 の m=11..15 は総数ではない。
- 漸近系の証明は計数の from-scratch 範囲を超えた全 m に対する一般論証
  （カタログ構造に依存しない和の評価）だが、定数の精密化（O(m^{3−q}) の
  最適性）は未検討。
- μ・Grundy・勝敗は対象外。11×11 正方盤の状態は本項では消費しない。
  本成果で 11×11 に直接効く構造補題・枝刈りは現時点でない。

## 残課題

- q=4 m≥16・q=5 m≥17・q=6 m≥17 の F 延長（カタログ m≤16 を超える
  from-scratch 拡張または族構造の解析的拡張）。
- 4×m q=8 m=73 以降（第2円族を含むカタログでの IE。族が O(1) 個増えるだけ
  なので G-DP はそのまま使えるはず）。
- 3×m q=4 の m=19..23（K1654 の μ 未決定帯）における行フル個数と
  欠陥極大の競合の定量的把握。
- 漸近欠損率の第2項（二重違反）の精密化: δ(m) = (m−3)[42/(m(m−1))]⁴·(1+O(m^{−1})) の形式化。
