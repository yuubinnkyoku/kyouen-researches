# 2026-11-28 AG(2,5) s=2 の G=2 4-キャップ特徴付け addendum 宣言

## HEAD pin

本宣言出版時点の main HEAD は出版直前に再取得した値を本文末尾に記す。

## 目的

K1386 の次の課題「AG(2,5) s=2 の G=2 4-キャップ 3000/6500 の幾何学的特徴付け」
(K1336 機構との照合・K1338 の AG(2,7) 分析の小q版) を解決する。

## 事前登録値 (宣言前 scratch・開示)

AG(2,5) s=2 (25点・30直線) について、全 6,500 個の 4-キャップ C の

- hasM5(C) = C が極大5-キャップを含む拡大をもつ
- has6(C) = C が6-キャップへの拡大をもつ

を全数計算した scratch 結果 (characterize_g2.py):

- **4-キャップの三分類: both (hasM5 ∧ has6) = 3,000・6only = 3,500・
  max5only = 0・neither = 0。全 6,500。**
- **G(C)=2 ⟺ both** (予測と ground-truth DP の不一致 0/6,500)。
- 6-キャップは全て極大 (アサート済み)。極大5-キャップは 600。
- 従って: **AG(2,5) の全 4-キャップは6-キャップに拡大可能であり、
  G=2 となるのは極大5-キャップを含むものちょうど 3,000 個。
  残り 3,500 個は G=0** (子はすべて非極大5-キャップ = G=1)。

## 受理条件

1. fresh 再実行 (宣言後) が上記の全数値と完全一致
   (stats both=3000/6only=3500/max5only=0/neither=0・mismatches 0)。
2. 盤は grundy.py の build_ag(5) (K1386 出版コード)・design 検査 fail-closed。
3. G の ground truth は子5-キャップの DP 値からの mex (6-キャップ全極大
   アサート込み) で、K1386 出版 sizeGTable の size4 {G0:3500, G2:3000}・
   size5 {G0:600, G1:6000} と整合。

## 構成

- addendum script: `research/experiments/smallq-geometry-grundy-spectra-20261128/scripts/characterize_g2.py`
- addendum 出力: `research/experiments/smallq-geometry-grundy-spectra-20261128/out/characterize_g2.txt`
- K1386 更新 (限界セクションの課題を定理に置換)・完了log 追記。

## verdict

11×11 は UNKNOWN のまま・verdict 不消費 (bookkeeping のみ)。
