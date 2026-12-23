# 2026-12-22 すべての W(E6) クラス関数は gcd 型不変量 + trace 分布表 (新ゴール round 67)

前ラウンド: `research/log/2026-12-22-cubic-gcd-line-invariants.md` (K3015)。

## やったこと

- **`gcd_class_function_table.py`** (新規):
  - 一般原理: target_d(c) が gcd(d,360) のみ → 任意の W(E6) クラス関数 f で
    f(target_d(c)) は gcd 型のみ。
  - 24 型の trace ヒストグラム (36 軌道) を計算。
  - 63 fields (58 tower + 5 missing; t と n_points の行キーがあるもの)・2268 rows で
    per-rep t と gcd 公式 trace が全一致、保存 n_points が q²+1+q·t と全一致 (0 不一致)。
  - d=3,4,5,6 は t/n_points キーなし、d=1,2 は行なし → 6 体未カバーと明記。
- **K3016** 追加。K3003/K3015/K3008 に追記。

## 結果

- クラス関数 (trace, order, cycle_type_27, sixers_fixed, t_prefix, t1, t2, abcd) は
  すべて gcd 型不変量。
- trace 分布表: g=1 {−2:1,−1:3,0:8,1:11,2:9,3:2,4:1,5:1}, g=2 {−2:2,0:2,1:6,2:8,3:9,4:7,7:2},
  g=72 {2:4,7:32}, g=360 {7:36} など。

## 検証

- ゲート GCDCLASS/* 2、テスト GcdClassFunctionTableTests 2、全ゲート再実行。lead 計算。

## ファイル

- 新規: `gcd_class_function_table.py`, `output/gcd_class_function_table.json`, `output/gcd_class_function_table.log`
- 更新: `run.py`, `test_sixer.py`, K3003, K3008, K3015
- 知識: `K3016`
