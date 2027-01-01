# 2027-01-01 0930z fast lane (cont2) — caps m=4 row: Census FRONTIER-ARITH (K8440)

## セッション概要

- 0930z fast lane セッションの続き (第5出版)。第4成果 FRONTIER-CENSUS
  (K8439) の直後に、フロンティアテーブルを k ≤ 160 まで延長し、
  2つの閉形式予想 (CONJ-FRONT1, CONJ-FRONT3) が完全支持された
  FRONTIER-ARITH を実行した。
- K番号: K8438 は 0830z レーンの TT-POS-4-12 (10:21:06Z)、K8439 は
  本レーンの FRONTIER-CENSUS に使用済み。K8440 で出版 (push 前に
  空きを確認)。

## 成果: Census FRONTIER-ARITH (K8440・有限観測+予想)

K8439 の近対角符号フロンティアを k ≤ 160 に延長し、閉形式予想を
2つ確立した。

- **CONJ-FRONT1**: k_frontier(j,1) = ⌈13j/3⌉+1 (j ≥ 5)。
  j ∈ [5,30] の26点すべて完全一致。v=1 行追加フロンティアの傾きは
  正確に 13/3。剰余構造 3k_j − 13j ∈ {3,4,5} (j ≥ 5)。
- **CONJ-FRONT3**: k_frontier(j,3) = ⌈(33j+29)/2⌉ (j ≥ 1)。
  j ∈ [1,8] の8点すべて完全一致。傾き 33/2。
- **v=2**: 20点観測 (10..138)、間隔は7と6の混合、LSQ傾き6.74。
  閉形式未特定。最初の13間隔の和が88で周期13構造 (88/13) が候補。
- **v=4**: j ≤ 4 で k ≤ 160 に負なし (604セル非負確認)。
- **含意**: (1) 帯幅 w(k) = max{j : ⌈13j/3⌉+1 ≤ k} の閉形式候補
  (K8437 BANDWIDTH の算術化)、(2) K8439 の例外行 v 拡大閾値
  (31, 48, 64) が CONJ-FRONT3 の j=1,2,3 インスタンス、
  (3) 傾きの急増 (4.33 → 6.74 → 16.5 → >160) が NumL の t=0
  テイラー構造の理論課題を提示。

## キット caps-m4row-frontier-arith-20270101

- scripts/probe_arith.py: 決定論的プローブ (4,342セル・8.3秒)。
  ターゲット: v=1 j≤30、v=2 j≤20、v=3 j≤8、v=4 j≤4、k ∈ [10,160]。
- scripts/verify_arith.py: fail-closed 検証器。5ゲート (G1-META,
  G2-TABLE 各エントリ直接確認 d(k_f)<0 ∧ d(k_f−1)≥0・None は
  全区間非負確認, G3-CONJ1 26予測再計算, G4-CONJ3 8予測再計算,
  G5-COUNTS) 983チェック ~2.5秒 ALL PASS。tamper 7/7 exit 1
  (table31, table13v3, conj1, conj3, v4claim, counts, theorem)。
- output/arith_results.json: フロンティアテーブル + 予想チェック。

## 教訓

- プローブの走査範囲ギャップに注意: probe6 で KLO=131 から走査した
  ところ (j=27..30, v=1) がすべて k=131 を返した。実際の first-k
  (118, 123, 127, 131) は [81,130] にあった。first-k の定義は
  「k=10 から連続走査での最初の負」なので、範囲を分割すると
  first の意味が壊れる。KLO=81 に修正して再実行し、CONJ-FRONT1 の
  26点一致を確認した。

## エピステミック規約

本成果は**有限センサス+予想**であり全称定理ではない。証明済み
言明は T_k-EXACT 系列 (k ≤ 13) のまま。

## 次課題

- (a) CONJ-FRONT1/3 の証明 (NumL の t=0 テイラー構造からの導出)。
- (b) v=2 の閉形式特定 (j ∈ [21,33] プローブ、周期13候補 88/13)。
- (c) 13/3・33/2 の定数の理論的説明。
- (d) T14-EXACT (a₀(14)=38、例外3行、23スライス、t13 テンプレート)。

check.py/build.py not run (PC unreachable, scheduled task).
11x11 empty board UNKNOWN. Verdicts NOT consumed.
