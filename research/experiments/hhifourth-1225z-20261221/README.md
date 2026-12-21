# hhifourth-1225z-20261221 — T_hi/T_lo 四次展開・d3_hi・d3_lo・R₃ 閉形式

K2779（hhithird-1225z）の次課題 1・2 をクローズする高速レーン実験。

## 結果（要点）

1. **d3_hi 閉形式 [EXACT]** — 交点方程式の j⁻⁴ 係数比較。
   d3_hi = γ_hi + H″γ_hi²/(2C_step) − Kc1·γ_hi/C_step + L_hi(chi0)/C_step
   = −1.519284955759937685686552657734898908172735001943124086562。
   K2779 の Newton 観測 −1.5193 を閉形式化。出生点は
   x_hi = α*j+chi0−γ_hi/j+γ_hi/j²+d3_hi/j³+O(j⁻⁴)。
2. **d3_lo 閉形式 [EXACT]** — T_lo 側交差の j⁻³ 係数。
   d3_lo = (H_lo′(c₀)D2 + H_lo″γ²/2 − K_lo′(c₀)γ + L_lo(c₀))/C_step
   = −1.935758518833261328758624497924283727489126165539365570779。
3. **R₃(D, parity) 閉形式** — m_hi·j の j⁻⁴ 係数。
   R₃ = C_step·d3_lo − (C_step+H″D)D2 − H″γ²/2
   + (Kc1+Kc2D+Kc3D²/2)γ − L_hi(chi0+D) − X(parity,D)。
   全サンプル点で負（R₃(1.697) = −0.7528 偶/−0.4548 奇 =
   K2779 推定と一致）。パリティギャップ −(3w₁²/8+3τw₂/2−5τ⁴/8) 精確。
4. 副産物 [COMPUTED]: L_hi(chi0)・L_lo(c₀)・Lc1..Lc4・H_lo′/H_lo″/K_lo′
   の 60 桁値・D2 の 66 桁拡張・R₄ 推定（dR3·j: +1.43 偶/+0.81 奇 at
   D=1.697・j 5 桁で安定）。
5. 技術 lesson: v1 は L_hi(chi0+D) を 1 次で打ち切り dR3·j ∝ j の
   発散残差（−0.1913 at frac→1）を出した。取りこぼしは
   Lc2D²/2+Lc3D³/6+Lc4D⁴/24 と符号違いで完全一致（+0.1913）。

## ファイル

- `PROOF.md` — 導出と検証の全体（§4 に v1 バグの解剖）。
- `engine4.py` — T_hi・T_lo 両方の 1/j 級数を (sA,cA,sB,cB,√2,τ,b)
  モノミアル多項式係数で x⁴ まで機械展開する純 Python エンジン
  （G・H は K2778/K2761 公表閉形式と 1e-71 一致の相互検証済み）。
- `hhifourth.py` — 検証スクリプト（mode 1-6・60 桁 Decimal・決定的）。
- `outputs/hhifourth-run{1,2}.txt` — 2 回実行（byte 一致・
  md5 23282e7f9a31382b5e9419c4ee1d2ab1）。
- `MANIFEST-sha256` — SHA-256。

## 検証モード

1. 精確恒等式（engine vs 公表閉形式両側・D2 恒等式・L-tail vs v1 残差）ALL OK
2. L_hi・L_lo・K_lo vs 数値 Richardson ALL OK
3. Newton 両側交点（d3_hi・d3_lo）ALL OK
4. 18 census events R₃ 再現 ALL OK
5. random-j 12 点 ALL OK
6. R₃ 構造（D 依存・パリティギャップ）

## エピステミック状態

11×11 空盤は UNKNOWN（不変）。L_hi・L_lo・d3_hi・d3_lo・R₃ は
PROVED級導出 + 60 桁 COMPUTED 検証（O(j⁻⁵) 剰余の明示定数は非明示）。
R₄ 推定値は COMPUTED。verdicts 不消費・check.py/build.py 未実施
（repo checkout なし・慣例開示）。
