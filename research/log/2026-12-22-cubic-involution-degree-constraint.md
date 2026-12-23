# 2026-12-22 involution 数による W(E6) 残り既約次元の制約 (新ゴール round 87)

前ラウンド: `research/log/2026-12-22-cubic-norm1-full-search.md` (K3032)。

## やったこと

- **`involution_degree_constraint.py`** (新規): order-2 クラスの size から involution 数
  892 (=1+270+45+36+540) を計算; 全キャラクタ有理 (実) なので Σd = 892, Σd² = 51840。
  既知 7 既約の Σ=168, Σ²=8348 を差し引き、残り 18 既約は Σ=724, Σ²=43492。
- 次数表の再構成 (|W| の約数のみの DFS) は時間内に終わらず → 制約のみ記録。
- **K3033** 追加。K3031 に追記。

## 検証

- ゲート INVSUM/* 2、テスト InvolutionDegreeConstraintTests 2、全ゲート再実行。lead 計算。

## ファイル

- 新規: `involution_degree_constraint.py`, `output/involution_degree_constraint.json`, `output/involution_degree_constraint.log`
- 更新: `run.py`, `test_sixer.py`, K3031
- 知識: `K3033`
