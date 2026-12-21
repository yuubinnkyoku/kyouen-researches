# 11×11 の安全層 6〜8 の厳密な局面数 (2026-12-19)

> **実験一次資料**: 本文の数値・実行状態は記録時点のもの。現在の結論の正本は knowledge (K2641)。

## 問い

標準 11×11 盤 (121 点) の安全 k-部分集合の個数 N_k を k = 6, 7, 8 について厳密に求める。
層 0〜5 (1, 121, 7,260, 287,980, 8,399,740, 187,879,156) は既知 (K0023)。

## 結果

| k | N_k | C(121,k) に対する比率 | 前の層からの増加率 | 系統数 |
|---:|---:|---:|---:|---:|
| 0 | 1 | 1.0000 | – | |
| 1 | 121 | 1.0000 | 121.0 | |
| 2 | 7,260 | 1.0000 | 60.0 | |
| 3 | 287,980 | 1.0000 | 39.7 | |
| 4 | 8,399,740 | 0.9887 | 29.2 | |
| 5 | 187,879,156 | 0.9451 | 22.4 | |
| 6 | **3,251,956,656** | 0.8461 | 17.3 | 3 (握手Rust・flat C++・DFS C++) |
| 7 | **43,127,108,252** | 0.6830 | 13.3 | 3 (握手Rust・flat C++・DFS C++) |
| 8 | **428,949,009,232** | 0.4767 | 9.9 | 2 (握手Rust・C++握手) |

Σ_{k=0..8} N_k = 475,524,648,398。

## 実装 (定義書のみ共有、コードは非共有)

| 実装 | 起点 | 方法 |
|---|---|---|
| `count_handshake.rs` | muse-ember-1.1 (opencode CLI) | **握手恒等式** N_k = Σ_{\|S\|=k−1} L(S) / k。安全集合を昇順 DFS で列挙し、各 (k−1)-集合の拡張可能点数 L(S) を足す。Bad[T] (3点 T を含む禁止4点組の第4点のビット集合) を OR していく。16スレッド (最小2点で分割)。各層で Σ が k で割り切れることを検査 |
| `verify_flat.cpp` / `verify_flat7.cpp` | deepseek-v4.1-flash (opencode CLI) / オーケストレータが k=7 に拡張 | **枝刈りなしの全 k-部分集合走査**。C(121,k) 個すべての k-集合を辞書式列挙し、各集合で C(k,3) 個の Bad[T] を OR して安全判定。安全な k-集合の個数 (=N_k の直接カウント) と、最大元より大きい点への拡張数 (=N_{k+1} の直接カウント) を数える |
| `layer_count_ref.cpp` / `layer_count_par.cpp` / `handshake_par.cpp` | オーケストレータ | **昇順 DFS と 128ビットの blocked 盤**。禁止4点組を 4×4 行列式で列挙し bad3[a][b][c] (a<b<c) から点 p を加えるときの blocked を更新。すべての安全集合を直接数える (単素スレッド版と、最小2点で分割した16スレッド版)。`handshake_par.cpp` は同じ DFS で handshake 恒等式も使う (Rust 版とコードは非共有) |

## 検証

- 禁止4点組数 F_n (n=3..11) = 14, 194, 826, 2491, 6364, 14564, 29152, 54441, 95670 を再現。
- n = 2..8 の安全局面総数 15, 298, 5,811, 151,394, 5,081,289, 179,810,350, 6,700,711,937 を再現
  (握手Rust: `output/handshake_full_run.log`、DFS C++: 8×8 の総数 6,700,711,937)。
- 層 0..5 (既知値) を3系統すべてが再現。
- 層 6 = 3,251,956,656: 握手Rust (`output/handshake_full_run.log`)、flat C++ k=5 の layer_next
  (3,251,956,656、下の実行記録)、DFS C++ 単素スレッド (`output/dfs_single_n11_k6.log`: 3,448,530,914 ノード)。
- 層 7 = 43,127,108,252: 握手Rust (`output/handshake_n11_k7.log`) と flat C++ k=6 の layer_next
  (ワーカー実行: `verify_flat n=11 k=6 threads=16 ... safe_k_subsets=3251956656 layer_next=43127108252 elapsed_seconds=98.67`)、オーケストレータの C++ 昇順 DFS による層7の
  直接カウント 43,127,108,252 (`output/handshake_cpp_n11_k8.log`) の3系統で一致。
- 層 8 = 428,949,009,232: 握手Rust (`output/handshake_n11_k8.log`) と、コードを共有しない C++ 握手カウンタ
  `handshake_par.exe 11 7 16` (`output/handshake_cpp_n11_k8.log`) の2実装で一致。C++ 版は層1〜7で
  握手による値と直接カウントが一致すること、各層の Σ L(S) が割り切れることを検査している。
  全 C(121,7) 個の 7-集合の枝刈りなし走査 (`verify_flat7.exe 11 7 16`、層7・層8の直接カウント) と
  8-集合の直接列挙 (`layer_count_par.exe 11 8 16`) は本記録時点で実行中 (未了)。
- 握手Rustの内部検査: 各層で Σ L(S) が k の倍数、列挙した深さでは握手による値と直接カウントが一致、
  F_n = (Σ_T |Bad[T]|)/4。
- flat C++ の k=7 拡張は 5×5・6×6・7×7 の既知の層数で検査 (`output/flat7_small_boards.log`)。

## 実行記録

| 実行 | 結果 | 時間 |
|---|---|---|
| `count_handshake.exe --n 11 --kmax 7` | 0:1 1:121 2:7260 3:287980 4:8399740 5:187879156 6:3251956656 **7:43127108252** | 32 s (16スレッド) |
| `count_handshake.exe --n 11 --kmax 8` | ... 7:43127108252 **8:428949009232** | 383 s (16スレッド、他ジョブと共用) |
| `verify_flat7.exe 11 5 16` | safe 5-集合 187,879,156、layer_next 3,251,956,656 | 3.2 s |
| `verify_flat.exe 11 6 16` (ワーカー) | safe 6-集合 3,251,956,656、layer_next 43,127,108,252 | 98.7 s |
| `layer_count_par.exe 11 6 16` | 層 0..6 が既知値と一致 | 43 s |
| `handshake_par.exe 11 7 16` | 層 0..7 の直接カウントが既知値と一致、握手 N₈ = **428,949,009,232** | 481 s (16スレッド) |

## 再現

```sh
rustc -O -C opt-level=3 -C target-cpu=native count_handshake.rs -o count_handshake
./count_handshake --n 11 --kmax 8
g++ -O2 -std=c++17 -pthread verify_flat7.cpp -o verify_flat7 && ./verify_flat7 11 6 16 && ./verify_flat7 11 7 16
g++ -O2 -std=c++17 -pthread handshake_par.cpp -o handshake_par && ./handshake_par 11 7 16
g++ -O2 -std=c++17 -pthread layer_count_par.cpp -o layer_count_par && ./layer_count_par 11 8 16
```

## 限界

- 層 9 以降は未計算 (C(121,9) ≈ 1.1×10¹³、比率はさらに下がるが、ノード数は層 8 の約10倍)。
- 安全局面数は勝敗の情報を含まない。11×11 空盤の勝敗は UNKNOWN のまま。
