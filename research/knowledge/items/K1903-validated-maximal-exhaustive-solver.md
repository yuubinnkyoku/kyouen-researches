---
id: K1903
title: 不変条件検証済みK石極大安全配置全列挙ソルバ
kind: method
status: active
topics:
- maximal-safe
- verification
- finite-complete-enumeration
aliases:
- validated maximal exhaustive solver
- invariant-tested k-stone maximal search
relations:
- type: related
  target: K0312
  note: 11×11の8/9石排除という適用先。本項目自体は完了計算を主張しない
- type: related
  target: K1224
  note: 同種の全列挙カタログ実験（7×7）との対照実装
artifacts:
- path: research/experiments/maximal-exhaustive-validation-20261208/README.md
  role: source
  note: 目的・構成・実行方法・採用条件
- path: research/experiments/maximal-exhaustive-validation-20261208/scripts/catalog.js
  role: solver
  note: リッチ曲線カタログ生成（整数係数正規化）
- path: research/experiments/maximal-exhaustive-validation-20261208/scripts/search2.js
  role: solver
  note: D4 prefix-canonicity・安全性・F-bound・需要境界・被覆伝播・幅制約つき全列挙
- path: research/experiments/maximal-exhaustive-validation-20261208/scripts/search2dbg.js
  role: verifier
  note: 全ノード不変条件総当たり検証ビルド
- path: research/experiments/maximal-exhaustive-validation-20261208/scripts/verify_catalog.py
  role: verifier
  note: Fraction外心+半径²による独立カタログ検証器
- path: research/experiments/maximal-exhaustive-validation-20261208/scripts/brute6.js
  role: verifier
  note: 枝刈りなし総当たり対照
- path: research/experiments/maximal-exhaustive-validation-20261208/scripts/orbit_sum.py
  role: verifier
  note: D4軌道サイズ集計による総配置数復元
scope: N×N標準q=4盤のK石極大安全配置の全列挙手順とその検証手順
evidence: invariant_testing_and_published_value_replication
---

# 不変条件検証済みK石極大安全配置全列挙ソルバ

N×N標準q=4盤のK石極大安全配置（安全=リッチ曲線上に4石なし、極大=全非石点がちょうど3石の
リッチ曲線上）を全列挙する Node.js 実装と、その検証資産の採用手順。

## 構成

1. `catalog.js`: 三つ組→整数係数方程式 `k(x²+y²)+Dx+Ey+F=0` 正規化→一意化でリッチ曲線
   （≥4点の円・直線）を列挙。
2. `search2.js`: 昇順石置きのDFS。枝刈りは D4 prefix-canonicity（8写像・辞書式）、
   安全性（禁止点）、F-bound `F(S)=Σ_{|C∩S|=3}(|C|−3) ≥ N²−K`、需要境界
   `F_final ≥ F_cur + U_now − r`、被覆伝播（liveness・thr=3−r）、幅制約
   （両座標幅≤N−2の葉刈り、s_{N−1} 既知時のみ正当）。
3. `search2dbg.js`: 全ノードで Unow/Fcur/G/H/forbidden/h/liveh を総当たり再計算し
   増分実装と照合する検証ビルド。
4. `verify_catalog.py`: 別正規化（Fraction外心+半径²・点対直線）によるカタログ独立検証。
5. `brute6.js`: 枝刈りなし総当たり。`orbit_sum.py`: 軌道サイズ→総配置数復元。

## 採用条件（重要）

本方式の非存在主張（「K石極大安全配置は存在しない」）は次を満たした場合のみ採用する。

- (a) 不変条件ビルドで全ノード整合（少なくとも同一コードでの小盤全ノード検証）、
- (b) 正の制御（既知証人の再発見）と既知有限結果（個数・排除境界）の一致。

理由: 初期実装には4バグがあり、うち葉処理のバグ（r=0で fut を負にするF-bound誤適用）は
**全ての葉を刈り「常に0証人」を返す**。検証なしの全列挙は偽の非存在（偽の s_11 ≥ 9 等）を
黙って主張しうる。バグの詳細は実験READMEと報告書に記録した。

## 限界

- 11×11 K=8 クラスの排除は本ソルバ単体では完了不能（中間深さ r≥3 で F-bound が実質無力、
  maxW=1,146 vs NEED=113。実測 ~10³ nodes/s）。チャンク化・レジューム機構が別途必要。
- 幅制約は s_{N−1} の既知性に依存し、K ≥ s_{N−1} の探索では無効。
- D4標準形は軌道代表を数える。総配置数は軌道サイズ集計（対称軌道はサイズ<8）で復元する。
