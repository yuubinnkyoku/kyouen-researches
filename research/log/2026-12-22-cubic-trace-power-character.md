# 2026-12-22 t_prefix = trace(g^k) の検証と Frobenius-Schur indicator (新ゴール round 76)

前ラウンド: `research/log/2026-12-22-cubic-trace-character-check.md` (K3022)。

## やったこと

- **`trace_power_character_check.py`** (新規):
  - t_prefix[k−1] == trace(class(g^k)) を power map (power[2],power[3],power[4]) で
    全 25 類について検証 → 一致。
  - χ_k(g) := χ_refl(g^k) = t_prefix[k−1] − 1 のノルム: 1, 3, 4, 8 (k=1..4);
    ⟨χ₁,χ₂⟩ = 0; Frobenius–Schur indicator ν = (1/|W|)Σ|C|χ(g²) = 1。
  - output/trace_power_character_check.json (checks 9 all True)。
- **K3023** 追加。K3022 に追記。

## 検証

- ゲート TRACEPOW/* 2、テスト TracePowerCharacterTests 2、全ゲート再実行。lead 計算。

## ファイル

- 新規: `trace_power_character_check.py`, `output/trace_power_character_check.json`, `output/trace_power_character_check.log`
- 更新: `run.py`, `test_sixer.py`, K3022
- 知識: `K3023`
