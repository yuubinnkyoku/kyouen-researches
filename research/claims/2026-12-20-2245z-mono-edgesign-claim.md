# 2026-12-20 2245z mono/edge-sign claim (fast lane s11)

status: OPEN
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
