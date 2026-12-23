# 2026-12-22 χ_k (k=1..4) の Gram 行列 (新ゴール round 77)

前ラウンド: `research/log/2026-12-22-cubic-trace-power-character.md` (K3023)。

## やったこと

- **`trace_power_gram.py`** (新規): χ_k(g)=χ_refl(g^k), k=1..4 の 4×4 Gram 行列と
  <χ_i,1> を計算: [[1,0,0,1],[0,3,1,2],[0,1,4,0],[1,2,0,8]]; [0,1,0,1] (全て整数)。
- **K3024** 追加。K3023 に追記。

## 検証

- ゲート TRACEGRAM/* 2、テスト TracePowerGramTests 1、全ゲート再実行。lead 計算。

## ファイル

- 新規: `trace_power_gram.py`, `output/trace_power_gram.json`, `output/trace_power_gram.log`
- 更新: `run.py`, `test_sixer.py`, K3023
- 知識: `K3024`
