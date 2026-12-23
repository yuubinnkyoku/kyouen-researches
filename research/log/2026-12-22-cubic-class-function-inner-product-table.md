# 2026-12-22 既知 W(E6) クラス関数の 9×9 内積表 (新ゴール round 82)

前ラウンド: `research/log/2026-12-22-cubic-aut-order-census.md` (K3027)。

## やったこと

- **`class_function_inner_product_table.py`** (新規): 9 関数
  {1,t,χ₆,π,χ₂₀,f,χ₂,χ₃,χ₄} の 9×9 Gram 行列を計算 (全整数・対称; checks 3 all True)。
  行 χ₂₀=[0,0,0,1,1,1,1,1,1], 行 f=[1,2,1,3,1,5,2,2,3], 行 χ₄=[1,2,1,3,1,3,2,0,8]。
- **K3028** 追加。K3024/K3026 に追記。

## 検証

- ゲート CFTABLE/* 1、テスト ClassFunctionInnerProductTableTests 2、全ゲート再実行。lead 計算。

## ファイル

- 新規: `class_function_inner_product_table.py`, `output/class_function_inner_product_table.json`, `output/class_function_inner_product_table.log`
- 更新: `run.py`, `test_sixer.py`, K3024, K3026
- 知識: `K3028`
