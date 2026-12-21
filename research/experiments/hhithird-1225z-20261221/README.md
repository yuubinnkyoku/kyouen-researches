# hhithird-1225z-20261221 — T_hi 三次展開 K_hi(c)・R₂ 閉形式・d2_hi = +γ_hi

K2778（hhiclosed-1115z）の次課題 1・2 をクローズする高速レーン実験。

## 結果（要点）

1. **K_hi(chi0) = 4√2·τ² [EXACT]** — T_hi の三次係数 K_hi(c) を機械導出
   （engine.py・純 Python 記号級数エンジン）し、chi0 で τ・τ³ 係数が完全消去。
2. **d2_hi = +γ_hi [EXACT]** — 交点方程式の j⁻³ 係数比較。
   出生点は自己相似形 x_hi = α*j+chi0−γ_hi/j+γ_hi/j²+O(j⁻³)。
   γ_hi = π/(4√(√2−1)) が j⁻¹ と j⁻² の両係数に現れる。
3. **R₂(D, parity) 閉形式** — m_hi·j の j⁻³ 係数（D の 3 次多項式・
   パリティ分割）。R₂_even−R₂_odd = 3τ²(chi0+D−1)/α* が精確で、
   K2778 観測の parity gap +0.134 の正体。
4. 副産物 [COMPUTED]: d3_hi ≈ −1.5193（Newton・j=1e4..1e8 で 4 桁安定）・
   R₃(D=1.697) ≈ −0.75（偶）/ −0.45（奇）（abs/rel 2 独立推定で一致）。

## ファイル

- `PROOF.md` — 導出と検証の全体。
- `engine.py` — T_hi の 1/j 級数を (sA,cA,sB,cB,√2,τ,b_w) モノミアル多項式
  係数で機械展開する純 Python エンジン（G_hi・H_hi は K2778 閉形式と
  1e-72 一致の相互検証済み）。
- `hhit.py` — 検証スクリプト（mode 1-6・60 桁 Decimal・決定的）。
- `outputs/hhit-run{1,2}.txt` — 2 回実行（byte 一致・
  md5 1ace76410e4e04b5e349f019c00fa204）。
- `MANIFEST-sha256` — SHA-256。

## 検証モード

1. 精確恒等式（K₀ 3 経路・d2_hi・G″=0・H″・パリティギャップ）ALL OK
2. K_hi 3 経路（engine 多項式 vs 手 t/a 形式 vs 数値 Richardson）ALL OK
3. Newton x_hi 三次構造（d3_hi 推定）ALL OK
4. 18 census events（bandwin-0630z 同一リスト）R₂ 再現 ALL OK
5. random-j 12 点（任意 frac・両パリティ）ALL OK
6. R₂ 構造（K2778 線形フィット・parity gap の全再現）

## エピステミック状態

11×11 空盤は UNKNOWN（不変）。K_hi・d2_hi・R₂ は PROVED級導出 + 60 桁
COMPUTED 検証。d3_hi・R₃ は COMPUTED。verdicts 不消費・
check.py/build.py 未実施（repo checkout なし・慣例開示）。
