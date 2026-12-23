# 2026-12-22 mass 公式の q=2・全 18 類検証 (新ゴール round 74)

前ラウンド: `research/log/2026-12-22-cubic-twist-counts.md` (K3020)。

## やったこと

- **`mass_formula_q2.py`** (新規): q=2 の 18 Frobenius 類で
  mass_C(2) = Σ_{c∈C} 1/|Aut_F2(c)| を aut_order から計算し、|C|·P_C(2)/51840 と
  Fraction 厳密比較 → **18/18 一致** (不一致 0)。
  - 全 mass = 16 = 2^4; 全 F2 形数 = 20160·16 = 322560 = Σ orbit size;
    Σ|C|P_C(2) = 51840·16 = 829440。
  - 例: C16 1/720 (=36·2/51840), C13 9/4, C20 15/4, C24 7/6, C25 6/5, C7 5/6。
- **K3021** 追加。K2953/K3020/K3008 に追記。

## 検証

- ゲート MASSFORMULA/* 2、テスト MassFormulaQ2Tests 2、全ゲート再実行。lead 計算。

## ファイル

- 新規: `mass_formula_q2.py`, `output/mass_formula_q2.json`, `output/mass_formula_q2.log`
- 更新: `run.py`, `test_sixer.py`, K2953, K3008, K3020
- 知識: `K3021`
