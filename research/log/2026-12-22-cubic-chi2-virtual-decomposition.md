# 2026-12-22 χ₂ の virtual 分解と ψ₁₅ の発見 (新ゴール round 84)

前ラウンド: `research/log/2026-12-22-cubic-chi-k-virtual-correction.md` (K3029)。

## やったこと

- **`chi2_virtual_decomposition.py`** (新規): ψ₁₅ := 1+χ₂₀−χ₂ を定義 → degree 15, norm 1,
  整数値 → 既約キャラクタ。**χ₂ = 1 + χ₂₀ − ψ₁₅** を確認。
- 9 関数の span で norm-1 整数結合 (≤4 項, ±1,±2) を全探索 → degrees [1,6,15,20] の
  4 種のみ (1, χ₆, χ₂₀, ψ₁₅)。ψ₁₅ の値も記録。
- **K3030** 追加。K3028/K3029 に追記。

## 検証

- ゲート CHI2DEC/* 2、テスト Chi2VirtualDecompositionTests 2、全ゲート再実行。lead 計算。

## ファイル

- 新規: `chi2_virtual_decomposition.py`, `output/chi2_virtual_decomposition.json`, `output/chi2_virtual_decomposition.log`
- 更新: `run.py`, `test_sixer.py`, K3028, K3029
- 知識: `K3030`
