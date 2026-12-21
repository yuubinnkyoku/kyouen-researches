# 2026-12-15 s0 fast lane: lat3-rtie-general (K2380)

04:12Z開始。前回0330zセッション（K2379出版で完了）に続き、K2379(b)/
K2377(b)の残課題「rank≥3の一般格子のr分類」に着手した。

## 判断

- 最新main確認: HEAD b2fc09a8（放物線レーン・実験dirのみ更新）。
  K2379は03:43:57Zに出版済み（d1f10d46・itemsの最近コミットの
  ファイル一覧で確認・path-filtered list_commitsは不使用）。
  K2380は未使用。当初案の「2D一般格子r分類」はK2379 RANK2-DICHOTOMY
  と完全重複するため破棄し、rank-3+側に変更したのは前セッションの
  とおり。
- mount（bank/ledger/df-pn環境）はPC到達不可のため使用不可。
  repo上で完結する証明基盤作業（手証明+認証済みcensus）のみ実施。

## 実施内容

1. **手証明6本**（K2380 itemに記載）: NONNEG-PAIRS・FACE-REDUCTION
   （+CODIM2-CLASSIFY・Delaunay面構造の系）・PARITY-BOUND-ALL-LAT・
   MONOTONE・PRODUCT-DOUBLING・RECT-POWERS・PYRAMID-5。
2. **kit lat3_rtie.py**: 認証済み候補箱+Voronoi胞反復成長+面完全
   列挙による21格子のach完全census（2D 7・3D 11・4D 3）+明示witness
   の認証済み検証。LAT3RTIE_OK checks=16241 failures=0・3回
   byte-identical（sha256 f94981be…）・stderr空・~2分/run。
3. **主結果**: ach(3) ⊇ {2,3,4,5,6,8}・⊆ {2,…,8}（r=7のみopen・
   予想ach(3)={2,3,4,5,6,8}）・ach(4) ∋ 10（PRODUCT-DOUBLING 5·2が
   censusで厳密一致）・D4={2,3,4,8}で16不達成・PYR-OFFCENTER観察
   （generic格子でもr=5）。
4. **出版**: kit（experiments/lat3-rtie-general-0412z-20261215/）+
   K2380 item + K2379(b)/K2377(b)への【→ K2380】マーカー。

## 開発中バグ（開示・誤PASSなし）

最大: PYRAMID-5のc_z計算で(a²+b²)/4がPythonのfloat除算となり
(a,b)=(2,1)でfloatがFraction比較に漏出。kitのequidist/onset/R²恒等式
検査が即検出。F(a²+b²,4)に修正。他: witness手計算誤り4件
（FCC八面体成分・D4 16-cell点数・D4 edge内積・hex2×Z外心）と
合成球面オフセット誤り。いずれもkit自身のcheckが検出。

## エピステミック状態

11×11空盤はUNKNOWN（不変）・verdicts不消費・check.py/build.py未実行
（repo checkoutなし・fast-lane慣例・開示）・PC到達不可
（scheduled task実行）。r=7の不在はcensus観察であり証明ではない
（K2380で予想として明示）。

## 次回への引継ぎ

- **最優先**: rank-3のr=7決着（Voronoi 5 L-type×CODIM2-CLASSIFY制約
  で各typeの7頂点Delaunay胞を厳密排除または構成）。
- PYR-OFFCENTER一般条件・rank-4残り値（12=6·2はFCC⊕Z censusで即判定）。
- 並走レーン活発（放物線レーンが毎分push）。push直前にHEAD・K番号再確認。
