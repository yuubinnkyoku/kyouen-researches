# 2026-12-20 2245z mono/edge-sign claim (fast lane s11)

status: CLOSED
scope: F_j ladder の残課題（K2749 未解決リスト）のうち以下を本セッションで着手:

1. **MONO 補題（両窓の θ 単調性）**: h_r(theta) が ep- 窓・ep+ 窓で θ について厳密単調増加であることの証明。
   ep- 側は全 member r <= k-1 で初等不等式のみ（h' >= 2k-2j-4 > 0）の見込み。
   ep+ 側は r <= k-(j+3)（右腕を含む）と 2r*theta <= pi/4 の小 r の2ケースで初等証明の見込み。
2. **edge-sign 判定の全称化**: 条件付き member 判定が窓端符号で完全決定されること
   （70716/70716 の観測 [COMPUTED] を [PROVED] に昇格・ep- 側は全称、ep+ 側は covered class）。
3. **k_off < k_death の順序の全称証明**（K2749 未解決 (a)）: MONO + 単一交叉補題（追補⑥ PROVED）から導出。
4. **k_ra_end の閉形式**（K2749 未解決・0.68 定数の正体）:
   右腕 r=k-(j+3) の ep- theta_lo 端値の Taylor 展開から
   k_ra_end ~ pi*(4j^2+14j+81/8)/6+3/4・ratio -> 2/3（0.68 は j~12 の pre-asymptotic 値 0.679..）の見込み。
5. **k_death の3次項構造**: u^3 係数 -(3j^2+39j/4+175/24)・補正 pi*D/(4A^2) = O(1/j^2) は微小で、
   実測との +-0.5 ずれの正体は floor 効果（実数交叉 k* の小数部分）であることの検証。

重複回避: 2145z fjladder セッション（K2748/K2749）の追補⑧まで確認済み・本 claim のスコープは
同セッションの「次の引き継ぎ」リストの残課題のみで、新規の数学的内容を持つ。
K 番号は push 直前に main で空きを確認して採番。

## 結果 (2245z セッション終了時)

1. MONO 補題: ep− 側は全称 PROVED（h′ ≥ 2k−2j−4 ≥ 2・初等不等式のみ）。
   ep+ 側は covered class（caseA r ≤ k−j−3・caseB 2rθ_hi ≤ π/4）で PROVED。
   band（r = k−c, c ≤ j+2）は単調でないため主張せず（条件付き实例は
   拡張センサスで退化1件のみ・OPEN）。
2. edge-sign 判定: ep− 側全称・ep+ 側 covered class で PROVED
   （70716/70716 観測を昇格・不一致 82 件は j=0, r=1 の退化境界接触）。
3. k_off < k_death の順序: 全称 PROVED（K2749 未解決 (a) クローズ）。
   実測整数寿命 = floor(実数交叉 k*) が 12/12。
4. k_ra_end 閉形式: k_ra_end ~ π(4j²+14j+81/8)/6+3/4 [ASYMPTOTIC]。
   0.68 の正体は 2/3 への漸近の pre-asymptotic 値（j=12 で 0.6798）。
   j=13..20 を新規決定（455, 519, 587, 660, 736, 817, 902, 991）。
5. k_death 3次項: u³ 係数 −(3j²+39j/4+175/24)・k* への寄与 ≤ 0.026 で
   微小。±0.5 ずれの正体は u⁴ 以上 + floor 効果（前セッション仮説の訂正）。
   追加成果: MIRROR 補題 h_shared(k−c) = h_shared(c−1)（追補⑧の一般化）。

成果: K2750 (proved)・K2751 (computed)・K2749 追補⑨・
kit research/experiments/mono-edgesign-2245z-20261220/・
log 2026-12-20-mono-edgesign-2245z.md。
