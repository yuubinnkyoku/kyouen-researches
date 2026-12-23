# 2026-12-22 abcd 係数から新たな既約キャラクタ、sixers_fixed の完全分解 (新ゴール round 85)

前ラウンド: `research/log/2026-12-22-cubic-chi2-virtual-decomposition.md` (K3030)。

## やったこと

- **`abcd_coefficients_characters.py`** (新規): P_C(q)=q⁴+a q³+b q²+c q+d の係数 a,b,c,d を
  クラス関数として扱う:
  - a=coef0: norm 1, a(1)=−15 → **χ₁₅' := −a は既約 degree 15** (ψ₁₅ とは別)
  - b=coef1: norm 1, b(1)=81 → **χ₈₁ := b は既約 degree 81**
  - χ₃₀ := f−π+a: norm 1, degree 30 → 既約
  - c: norm 3 (⟨c,ψ₁₅⟩=−1), d: norm 4 (⟨d,χ₃₀⟩=1)
  - **sixers_fixed の完全分解 f = 1 + χ₆ + χ₁₅' + χ₂₀ + χ₃₀** (1+6+15+20+30=72)
  - 13 関数 span の norm-1 整数結合探索 → 7 既約 (degrees [1,6,15,20,30,81])。
  output/abcd_coefficients_characters.json (checks 8 all True)。
- **K3034** 追加。K3026/K3028/K3030 に追記。

## 検証

- ゲート COEFCHAR/* 2、テスト AbcdCoefficientsCharactersTests 2、全ゲート再実行。lead 計算。

## ファイル

- 新規: `abcd_coefficients_characters.py`, `output/abcd_coefficients_characters.json`, `output/abcd_coefficients_characters.log`
- 更新: `run.py`, `test_sixer.py`, K3026, K3028, K3030
- 知識: `K3034`
