# 2026-12-22 27 直線置換キャラクタの分解 π = 1 + χ₆ + χ₂₀ (新ゴール round 78)

前ラウンド: `research/log/2026-12-22-cubic-trace-power-gram.md` (K3024)。

## やったこと

- **`line_perm_character_check.py`** (新規): π(C) = cycle_type_27 の 1-サイクル数,
  χ₆ = t−1 (K3022), χ₂₀ = π − t として内積を計算:
  ⟨π,1⟩=1, ⟨π,π⟩=3, ⟨π,χ₆⟩=1, ⟨π,χ₂₀⟩=1, ⟨χ₆,χ₂₀⟩=0, ⟨χ₂₀,χ₂₀⟩=1, χ₂₀ degree 20.
  → **π = 1 + χ₆ + χ₂₀** (multiplicity-free, 1+6+20=27)。
  χ₂₀ の値域 {−2,−1,0,1,2,4,5,10,20}。
  output/line_perm_character_check.json (checks 11 all True)。
- **K3025** 追加。K3022/K3024 に追記。

## 検証

- ゲート LINECHAR/* 2、テスト LinePermCharacterTests 2、全ゲート再実行。lead 計算。

## ファイル

- 新規: `line_perm_character_check.py`, `output/line_perm_character_check.json`, `output/line_perm_character_check.log`
- 更新: `run.py`, `test_sixer.py`, K3022, K3024
- 知識: `K3025`
