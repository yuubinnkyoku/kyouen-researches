# 2026-12-22 trace t = 1 + 反射表現キャラクタ の直交関係検証 (新ゴール round 75)

前ラウンド: `research/log/2026-12-22-cubic-mass-formula-q2.md` (K3021)。

## やったこと

- **`trace_character_check.py`** (新規): field_spectrum の size |C| と trace t から
  Σ|C|t = 51840 = |W|, Σ|C|t² = 103680 = 2|W| を計算 → <t,1>=1, <t,t>=2 →
  χ := t−1 は既約 (norm 1, degree 6)。
  - 反射類 C16 (size 36, order 2, t=5) で χ=4 = 6 次元反射表現の反射の trace
    → χ は反射表現 (sign twist ではない)。よって t = 1 + χ_refl。
  - output/trace_character_check.json (checks 9 all True)。
- **K3022** 追加。K3003/K3016 に追記。

## 検証

- ゲート TRACECHAR/* 2、テスト TraceCharacterTests 2、全ゲート再実行。lead 計算。

## ファイル

- 新規: `trace_character_check.py`, `output/trace_character_check.json`, `output/trace_character_check.log`
- 更新: `run.py`, `test_sixer.py`, K3003, K3016
- 知識: `K3022`
