# 2026-12-22 13 関数 span の {-1,0,1} 全探索 (新ゴール round 86)

前ラウンド: `research/log/2026-12-22-cubic-abcd-coefficients-characters.md` (K3034)。

## やったこと

- **`norm1_full_search.py`** (新規): 13 関数 (1,t,χ₆,π,χ₂₀,f,χ₂,χ₃,χ₄,coef0..coef3) の
  {-1,0,1}^13 全 1,594,323 通りを meet-in-the-middle で走査 → norm-1 ヒット 38 個、
  distinct 7 関数 (degrees 1,6,15,15,20,30,81)。新規既約なし。
  output/norm1_full_search.json (checks 5 all True)。
- **K3032** 追加。K3034 に追記。

## 検証

- ゲート NORMSRCH/* 2、テスト Norm1FullSearchTests 1、全ゲート再実行。lead 計算。

## ファイル

- 新規: `norm1_full_search.py`, `output/norm1_full_search.json`, `output/norm1_full_search.log`
- 更新: `run.py`, `test_sixer.py`, K3034
- 知識: `K3032`
