---
id: K2641
title: 11×11の安全層はN₆=3,251,956,656、N₇=43,127,108,252、N₈=428,949,009,232（握手恒等式と独立実装で一致、層0〜8の累計475,524,648,398）
kind: computation
status: computed
topics:
- square-outcomes
- verification
aliases:
- n11 safe layers 6 7 8
- 11×11 安全層
relations:
- type: extends
  target: K0023
  note: 厳密な安全層の範囲を層0〜5から層0〜8へ拡張。層0〜5の値は3系統で再現
- type: verifies
  target: K0023
  note: 層0〜5 = 1, 121, 7,260, 287,980, 8,399,740, 187,879,156 を握手Rust・flat C++・DFS C++の3系統で再確認
artifacts:
- path: research/experiments/n11-safe-layers-6-8-20261219/README.md
  role: source
  note: 結果表・3系統の実装と検証・実行記録・再現コマンド
- path: research/experiments/n11-safe-layers-6-8-20261219/count_handshake.rs
  role: solver
  note: 握手恒等式 N_k = Σ L(S)/k による Rust 実装 (Brief から独立作成)。層6〜8を最初に算出
- path: research/experiments/n11-safe-layers-6-8-20261219/handshake_par.cpp
  role: verifier
  note: オーケストレータの独立 C++ 実装。同じ恒等式を別のコードで計算し、小さい層では直接カウントと突き合わせる
- path: research/experiments/n11-safe-layers-6-8-20261219/verify_flat.cpp
  role: verifier
  note: 枝刈りなしの全 k-部分集合走査 (Brief から独立作成、k ≤ 6)
- path: research/experiments/n11-safe-layers-6-8-20261219/verify_flat7.cpp
  role: verifier
  note: 上を k = 7 に拡張したもの (オーケストレータ)
- path: research/experiments/n11-safe-layers-6-8-20261219/layer_count_par.cpp
  role: verifier
  note: オーケストレータの昇順 DFS・blocked 盤による直接カウント (並列)
- path: research/experiments/n11-safe-layers-6-8-20261219/output/handshake_n11_k8.log
  role: log
  note: 握手Rustの層0〜8の実行ログ
- path: research/experiments/n11-safe-layers-6-8-20261219/output/handshake_cpp_n11_k8.log
  role: log
  note: 独立 C++ 握手カウンタの実行ログ (層8の検証)
- path: research/experiments/n11-safe-layers-6-8-20261219/output/flat_worker_n11_k6.log
  role: log
  note: flat C++ の k=6 実行。安全6集合の直接カウントと層7
- path: research/experiments/n11-safe-layers-6-8-20261219/output/dfs_single_n11_k6.log
  role: log
  note: 単素スレッド DFS による層0〜6の直接カウント
- path: research/experiments/n11-safe-layers-6-8-20261219/output/handshake_full_run.log
  role: log
  note: 握手Rustの n=2..8 回帰と 11×11 層0〜6
- path: research/experiments/n11-safe-layers-6-8-20261219/MANIFEST-sha256.txt
  role: manifest
  note: 実験ディレクトリ内の全ファイルのsha256 (自己エントリなし)
scope: 標準q=4の正方形盤 B_11 (121点)。安全 k-部分集合の個数 N_k (k ≤ 8)。禁止4点組は共円・共線 (4×4 行列式 = 0)
evidence: 有限計算。層6〜7は3系統、層8は握手恒等式による2実装 (Rust と C++、コード非共有) で一致。n=2..8 の総数と層0〜5の既知値を再現
---

# 11×11 の安全層 6〜8

## 結果

標準 11×11 盤の安全 k-部分集合の個数:

| k | N_k | C(121,k) に対する比率 | 前の層からの増加率 |
|---:|---:|---:|---:|
| 5 | 187,879,156 | 0.9451 | 22.4 |
| 6 | **3,251,956,656** | 0.8461 | 17.3 |
| 7 | **43,127,108,252** | 0.6830 | 13.3 |
| 8 | **428,949,009,232** | 0.4767 | 9.9 |

層 0〜8 の累計は 475,524,648,398。増加率は層ごとに低下し、全 k-部分集合に占める安全集合の比率も
低下する。

## 方法

3系統の実装 (定義書のみ共有):

1. **握手恒等式** N_k = Σ_{|S|=k−1} L(S) / k (L(S) = S の合法な拡張点の個数)。安全集合を昇順 DFS で
   列挙し、k−1 層の各集合の L(S) を足す。層 k を直接列挙せずに済む。
   Rust 実装 (`count_handshake.rs`) と C++ 実装 (`handshake_par.cpp`) は別々のコード。
2. **枝刈りなしの全 k-部分集合走査** (`verify_flat.cpp`): C(121,k) 個すべての k-集合を辞書式に
   列挙し、各集合で C(k,3) 個の Bad[T] を OR して安全判定。安全な k-集合の個数 (N_k の直接カウント)
   と最大元より大きい点への拡張数 (N_{k+1} の直接カウント) を数える。
3. **昇順 DFS・128ビット blocked 盤** (`layer_count_ref.cpp` / `layer_count_par.cpp`): すべての安全集合を
   直接数える。

## 検証

- F_n (n=3..11) = 14, 194, 826, 2491, 6364, 14564, 29152, 54441, 95670 を再現。
- n=2..8 の安全局面総数 15, 298, 5,811, 151,394, 5,081,289, 179,810,350, 6,700,711,937 を再現。
- 層 0..5 (既知値) を3系統すべてが再現。
- 層 6 = 3,251,956,656: 握手Rust、flat C++ (k=5 の拡張数)、DFS C++ 単素スレッドの3系統で一致。
- 層 7 = 43,127,108,252: 握手Rust、flat C++ (k=6 の安全集合 3,251,956,656 個の拡張数)、
  C++ 握手 (`handshake_par.cpp` の層7の直接カウント) の3系統で一致。
- 層 8 = 428,949,009,232: 握手Rust (`--kmax 8`) と C++ 握手カウンタ (`handshake_par.exe 11 7`)
  の2実装で一致。両実装とも各層で Σ L(S) が k で割り切れることを検査し、C++ 版は層1〜7で
  握手による値と直接カウントが一致することを検査。
- flat C++ の k=7 拡張 (`verify_flat7.cpp`) は 5×5・6×6・7×7 の既知の層数で検査済み。
  11×11 の k=7 の実行 (層7の直接カウント) は本項目の作成時点で未了。

## 限界

- 層 9 以降は未計算。
- 安全局面数は勝敗の情報を含まない。11×11 空盤の勝敗は UNKNOWN のまま。
