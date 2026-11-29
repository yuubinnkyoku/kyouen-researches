# AG(2,2^e) サイズq+1 cap: 完全性なしと全方向被覆 (K1423)

実験: research/experiments/ag2q-evenchar-qplus1-caps-20261129/
宣言: research/log/2026-11-29-ag2q-evenchar-qplus1-caps-declaration.md

## 何を解いたか

偶数 q = 2^h (h≥2) の AG(2,q) について:

1. **定理T1 [PROVEN・全称・初等]**: サイズ q+1 の cap は常に全方向被覆 u=0。
   (u≥2 は S∪{∞₁,∞₂} が (q+3)-arc で最大サイズ q+2 に矛盾、
   u=1 は S∪{∞_d} が (q+2)-arc で ℓ_∞ が接線になるが K1421 L1
   ((q+2)-arc は接線なし) に矛盾。)
2. **定理T2 [PROVEN・全称・初等+古典NUC引用]**: サイズ q+1 の完全 cap は
   存在しない。任意のサイズ q+1 cap の核 (nucleus) の AG 内像は未攻撃点。
   **K1419 開放問題 (a)「サイズq+1の全方向被覆完全capは存在するか」に
   否定的かつより強い形で解決** (全方向被覆は自動・完全性は不可能)。
3. **定理T3 [文献引用で全称完結]**: Segre の代数包絡+Hasse–Weil 上下界
   (Ball–Lavrauw expository Theorem 50: 偶数qで hyperoval に含まれない
   完全 arc はサイズ ≤ q−√q+1) により **偶数次 PG(2,q) に完全 q-arc は
   存在しない**。よって K1421 開放 (i) / K1418 開放 (a) が全称で閉じる:
   **AG(2,2^h) のサイズ q の完全 cap は常にちょうど u=2・D=q−1 で
   hyperoval secant-section (K1421 系E の同値) である**。

## 検証

- [EXHAUSTIVE] q=4: 2^16 全サブセット (impl B Python) と全 cap DFS (impl A Node)
  が完全一致。サイズ5 cap 288 個すべて u=0・不完全。
- [EXHAUSTIVE] q=8: 全 9,136,800 cap DFS。サイズ9 cap 125,440 個すべて
  u=0・不完全。較正 (総数・完全分布・サイズ8 u-hist) は K1408/K1418/K1421 と完全一致。
- [WITNESS] e=2..7 (q=4..128): 円錐曲線 + Tr(β)=1 直線の構成的 witness。
- [HEURISTIC] q=16 (60標本) / q=32 (6標本・到達率開示): ランダム greedy arc。
- 二重独立実装 (Node DFS/シフト乗法 vs Python 2^16 力ず+log/exp 表)。
  FRESH-RUN-OK (出版 byte から全出力再生成・byte 一致)。

## 接続

- K1421 (偶数qサイズq二分法) の開放 (i) を閉じ、K1422 (奇数q・並走) が
  残した偶数qレーンの課題に対応。K1422 とは主題非重複 (奇数qサイズq vs
  偶数qサイズq+1/サイズq開放部)。
- K1419 開放 (a) 否定的解決。K1418 開放 (a) 全称解決 (完全⟺u=2・D=q−1)。
- 標準 11×11 空盤・19 central-reply roots・二石root {60,27}・第三手 {100,108}・
  S2・全 closure class は全時点 UNKNOWN・verdict 不消費。
