---
id: K1907
title: 7×7の8石極大安全行の完全個数は3,722軌道・29,752配置
kind: computation
status: computed
topics:
- maximal-safe
- finite-complete-enumeration
- independent-verification
aliases:
- n7 k8 maximal row complete census
- 3722 orbits n7k8
relations:
- type: extends
  target: K1226
  note: K1226の331 leader打ち切りcensus（完全性不主張）を完了全列挙で確定。331/331が本結果の部分集合
- type: depends_on
  target: K1903
  note: 不変条件検証済み全列挙ソルバ（採用条件を満たして実施）
- type: depends_on
  target: K1224
  note: 7×7幾何カタログの正本（本実装のカタログはverify_catalog.py別正規化で一致済み）
- type: consistent_with
  target: K1230
  note: Z_7(8)=56,927,728（安全8集合・極大でないもの含む）≧ 本結果29,752（極大）と矛盾しない
artifacts:
- path: research/experiments/maximal-exhaustive-validation-20261208/output/maximal_n7_k8.json
  role: data
  note: 完了結果（3,722軌道の全証人リスト・軌道サイズヒストグラム・実行統計）
- path: research/experiments/maximal-exhaustive-validation-20261208/scripts/verify_n7k8.js
  role: verifier
  note: 全証人の安全性・極大性・軌道非重複・K1226証人の軌道含有の独立検証
- path: research/experiments/maximal-exhaustive-validation-20261208/scripts/check_k1226_subset.js
  role: verifier
  note: K1226の331 leaderが本結果の部分集合であることの検証
- path: research/experiments/maximal-exhaustive-validation-20261208/output/k1226_leaders.json
  role: data
  note: 検証入力として固定化したK1226 census leadersのコピー
scope: 標準q=4・7×7盤の8石極大安全配置の全数（有限盤の全数結果・大盤へ外挿しない）
evidence: complete_enumeration_plus_independent_witness_verification_plus_subset_crosscheck
---

# 7×7の8石極大安全行の完全個数は3,722軌道・29,752配置

標準共円盤（q=4）7×7の8石極大安全配置（安全=リッチ曲線上に4石なし、極大=全非石点が
ちょうど3石のリッチ曲線上）をD4 prefix-canonicityつきDFSで全列挙した。

## 主張（有限計算）

- **D4軌道数はちょうど3,722**（完了・9,476,562節点・枝刈り内訳 F=5,679,275 / canon=3,788,747 /
  skip=1,443,872 / force=2・depthNodes [1,10,171,2397,25930,204481,1099717,3709753,4434102]）。
- **軌道サイズ分布 {8:3,716, 4:6}・総配置数 29,752 = 3,716×8 + 6×4**。
  安定化群位数2の軌道は6個（K1226のcensusでは1個しか知られていなかった）。
- K1226のbounded census 331 leaderは**全て本結果の部分集合（331/331）**。
  K1226の出版証人 [17,19,22,26,27,28,30,31]・180°回転不変 [3,6,14,19,29,34,42,45]・
  三点共線ゼロ [10,12,15,20,25,27,42,45]・[10,12,14,23,39,40,45,46] もすべて本軌道集合に含まれる。

## 検証（K1903の採用条件に従う）

1. (a) 不変条件ビルド（search2dbg.js）は本番ビルドと同一コード系で11の(N,K)対
   （3×3 k5・4×4 k5/6/7・5×5 k5..k9・6×6 k6/k7・7×7 k6/k7）で全ノード整合済み。
2. (b) 正の制御: 7×7 k7でK1224公表の16配置・2軌道を再現、k6で0証人（K0031整合）、
   6×6全行でK0030公表分布と厳密一致。
3. 結果の独立検証（verify_n7k8.js）: **3,722証人全てが独立カタログ検査で安全かつ極大**、
   D4正準形で**3,722軌道すべて互いに非合同（重複0）**、軌道サイズ分布が
   pack_result.py（Python）とverify_n7k8.js（JS）の2独立計算で一致。
4. 外部クロスチェック: K1226の331 leaderとの部分集合判定（check_k1226_subset.js）331/331 PASS。

## 非主張

- 7×7 k=9以降の行・8×8 k=8行（K0032は51軌道を公表・本実装での再現は実行中）は本項目に含まない。
- 有限盤の全数結果であり大盤へ外挿しない。
- 「leaves=3,722=witnesses」（到達葉がすべて極大）は本走行の観察であり、一般定理としては主張しない。
