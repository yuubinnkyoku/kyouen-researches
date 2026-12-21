# Claim 2026-12-21-1225z — h_hi 三次展開 K_hi(c)・R₂ 閉形式・d2_hi 証明（fast lane）

- **status: CLOSED (extension published as K2780)**
- **target**: K2778 次課題1・2（research/experiments/hhiclosed-1115z-20261221/PROOF.md §7）。
  T_hi(j, α*j+c) の三次展開 1+G_hi/j+H_hi/j²+K_hi(c)/j³+O(j⁻⁴) の多項式閉形式、
  m_hi·j の j⁻³ 係数 R₂(D, parity) の閉形式、交点方程式 j⁻³ 係数比較による
  d2_hi の確定（候補 +γ_hi の証明または反例）。
- **方法**: 記号展開（sympy）+ 60 桁 Decimal 数値二経路検証（hhi.py 方式の拡張）+
  census 18 events + random-j での R₂ 再現 + Newton x_hi での d2_hi 収束検証。
- **成果物（予定）**: research/experiments/hhithird-1225z-20261221/（kit）・
  K item（K2779 予定・push 直前に再確認）・session log・claim CLOSED。
- **scope**: 高速レーン。11×11 空盤は UNKNOWN（不変）・verdicts 不消費・
  branch/PR なし・main 直接反映。
- **並走**: 長期レーン 27514/28003 進行中（無関係・push 競合は push 直前 HEAD 再取得で回避）。

## Results (closure)

- **K2779 として出版**（research/knowledge/items/K2779-hhithird.md）。K2778 次課題1・2をクローズ。
- K_hi(chi0) = 4√2·τ² [EXACT]（3 経路 5e-69）・**d2_hi = +γ_hi [EXACT]**
  （自己相似形 x_hi = α*j+chi0−γ_hi/j+γ_hi/j²+O(j⁻³)）・
  R₂(D, parity) 閉形式（D の 3 次多項式・parity gap 3τ²(chi0+D−1)/α* 精確
  ・frac→1 で +0.133579 = K2778 観測 +0.134 の正体）。
- 検証 6 mode ALL OK・決定性 md5 1ace76410e4e04b5e349f019c00fa204・
  18 census + 12 random-j 全件 |dR2| ≤ 0.0020。
- 副産物 [COMPUTED]: d3_hi ≈ −1.5193・R₃(D=1.697) ≈ −0.75 偶/−0.45 奇
  （abs/rel 2 独立推定一致）。
- kit: research/experiments/hhithird-1225z-20261221/（fetch-back 7/7 byte-exact）。
- log: research/log/2026-12-21-hhithird-1225z.md。11×11 空盤 UNKNOWN 不変。

## Addendum (extension, same session)

- **target**: K2779 次課題1・2（d3_hi の閉形式 = 四次展開 L_hi(c)・交点方程式 j⁻⁴ 係数比較、R₃ の閉形式 = m_hi·j の j⁻⁴ 係数）。R₃ には T_lo 側四次（L_lo・d3_lo）も必要。
- 観測値（検証ターゲット）: d3_hi ≈ −1.5193（Newton j=1e4..1e8 で 4 桁安定）・R₃(D=1.697) ≈ −0.75 偶/−0.45 奇（abs/rel 2 独立推定一致・18 census + 12 random-j の dR2·j）。
- 成果物（予定）: kit research/experiments/hhifourth-1225z-20261221/・K item（K2780 予定・push 直前に再確認）・log・claim CLOSED。


## Addendum closure (K2780)

- **成果物**: kit research/experiments/hhifourth-1225z-20261221/（fetch-back
  全件 byte-exact）・K item K2780・K2779 次課題1・2ストライククローズ・
  log research/log/2026-12-21-hhifourth-1225z.md。
- **結果**: d3_hi = −1.519284955759937685686552657734898908172735001943124086562
  [EXACT]（観測 −1.5193 と一致）・
  d3_lo = −1.935758518833261328758624497924283727489126165539365570779 [EXACT]・
  R₃(D,parity) 閉形式（R₃(1.697) = −0.7528 偶/−0.4548 奇 = addendum 観測と
  一致・パリティギャップ −(3w₁²/8+3τw₂/2−5τ⁴/8) 精確）。
  検証 6 mode ALL OK・決定性 md5 23282e7f9a31382b5e9419c4ee1d2ab1・
  18 census + 12 random-j 全件 |dR3| ≤ 0.0038・dR3·j 有界 [+0.81,+2.59]。
  副産物 [COMPUTED]: R₄ 推定（dR3·j = +1.43 偶/+0.81 奇 at D=1.697・
  j=375 と 1.7e7 で同一値）・D2 の 66 桁拡張。
  v1 の L-tail 打ち切りバグは残差フィット+engine 高階微分で診断
  （PROOF.md §4・残差 −0.1913 vs L-tail +0.1913 完全一致）。
  11×11 空盤 UNKNOWN 不変。