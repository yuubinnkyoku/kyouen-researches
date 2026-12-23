# 2026-12-22 W(E6) 完全キャラクタ表の検証 (直交性・FS indicator・sign-twist 対合) (新ゴール round 91)

前ラウンド: `research/log/2026-12-22-cubic-w-e6-character-table.md` (K3036)。

## やったこと

- **`character_table_verification.py`** (新規): 25×25 表の
  - 行直交 (δ_ij), 列直交 (Σ_i χ_i(C)²=|W|/|C|) → 全 25 で成立
  - FS indicator ν_i = (1/|W|)Σ|C|χ_i(C²) = 1 (全 25; square map 使用)
  - sign-twist 対合: 固定 5 (degrees 10,20,60,80,90), 10 対; 次数保存の対合。
  output/character_table_verification.json (checks 8 all True)。
- **K3037** 追加。K3036 に追記。

## 検証

- ゲート CTVER/* 2、テスト CharacterTableVerificationTests 2、全ゲート再実行。lead 計算。

## ファイル

- 新規: `character_table_verification.py`, `output/character_table_verification.json`, `output/character_table_verification.log`
- 更新: `run.py`, `test_sixer.py`, K3036
- 知識: `K3037`
