# 2026-12-22 完全キャラクタ表からクラス構造定数 (新ゴール round 93)

前ラウンド: `research/log/2026-12-22-cubic-character-table-verification.md` (K3037) + 索引更新。

## やったこと

- **`class_multiplication_coefficients.py`** (新規): 完全キャラクタ表から
  N_{ij}^k = |C_i||C_j|/|W| Σ_ρ χ_ρ(C_i)χ_ρ(C_j)χ_ρ(C_k)/χ_ρ(1) を全 25³=15625 組計算。
  - 全て非負整数 (分母 0, 負 0); 和規則 Σ_k|C_k|N_{ij}^k=|C_i||C_j|; 対称性; N_{ii}^{C1}=|C_i|。
  - N_{C16,C16}^{C1}=36=|C16|。
  - 最大 6480。flat 表保存 (86 KB)。
  output/class_multiplication_coefficients.json (checks 5 all True)。
- **K3038** 追加。K3036/K3037 に追記。

## 検証

- ゲート CLSMULT/* 2、テスト ClassMultiplicationCoefficientsTests 2、全ゲート再実行。lead 計算。

## ファイル

- 新規: `class_multiplication_coefficients.py`, `output/class_multiplication_coefficients.json`, `output/class_multiplication_coefficients.log`
- 更新: `run.py`, `test_sixer.py`, K3036, K3037
- 知識: `K3038`
