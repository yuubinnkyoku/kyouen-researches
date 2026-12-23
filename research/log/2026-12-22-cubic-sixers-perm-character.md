# 2026-12-22 sixers_fixed は degree 72 の置換キャラクタ (新ゴール round 79)

前ラウンド: `research/log/2026-12-22-cubic-line-perm-character.md` (K3025)。

## やったこと

- **`sixers_perm_character_check.py`** (新規): f=sixers_fixed について
  ⟨f,1⟩=1 (推移的), ‖f‖²=5, ⟨f,χ₆⟩=1, ⟨f,χ₂₀⟩=1, ⟨f,π⟩=3, ⟨f,t⟩=2 を計算。
  ρ:=f−π は ρ(1)=45, ⊥1,χ₆,χ₂₀, ‖ρ‖²=2 → f = 1+χ₆+χ₂₀+ρ (ρ は degree 45 の
  2 既約の和; 同定は未)。
  output/sixers_perm_character_check.json (checks 11 all True)。
- **K3026** 追加。K3016/K3025 に追記。

## 検証

- ゲート SIXERCHAR/* 2、テスト SixersPermCharacterTests 2、全ゲート再実行。lead 計算。

## ファイル

- 新規: `sixers_perm_character_check.py`, `output/sixers_perm_character_check.json`, `output/sixers_perm_character_check.log`
- 更新: `run.py`, `test_sixer.py`, K3016, K3025
- 知識: `K3026`
