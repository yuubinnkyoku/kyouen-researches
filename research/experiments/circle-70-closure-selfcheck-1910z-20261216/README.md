# K2541 self-check（第2 vantage・同一セッション）— 独立アルゴリズムで全数一致

kit: `circle-70-closure-selfcheck-1910z-20261216`（高速レーン s11・1905z セッション続き）
対象: `research/experiments/circle-70-direction-window-closure-1905z-20261216/`（K2541・commit 08d63486）

## 概要

K2541 の列挙と kill ステップを、出版検証器（接尾辞最小和 DFS + 整数 det4）と
**アルゴリズムが異なる** 3 つの方法で再導入し、全数一致を確認した。

## 独立層

1. **k=4 を itertools.combinations で再列挙**: 窓幅 0.1248 < 最安スワップ
   0.2527（√37 − √34）により W = 64 接頭 + √34 クラスから 6 個が強制される
   ことを組み合わせ論理で直接確認: C(8,6) = 28 集合を全生成し、
   予算・閉・円循環を再計算 → **28 / 4 / 0 一致**。
2. **k=3・k=2・t=2 を drop/add swap 空間で再列挙**: pool（72 要素・
   classes ≤ √34・ベクトル和 = 0）と beyond（24 要素）に分割し、
   70 部分集合 W を (A, R) = (追加, 落下) 対で一意に符号化
   （|R| = |A| + 2・sum(R) − sum(A) ≥ poolsum − BUD・閉条件は
   sum_vec(R) = sum_vec(A)、t=2 は sum_vec(W) = −ud）。落ちる側の DFS は
   降順 + 到達可能性枝刈りで、出版 DFS と探索空間が構造的に異なる →
   **4740 / 28 / 0・122288 / 184 / 0・476 / 0 / 0 全一致**。
3. **円循環判定を Fraction 外接円検査で再実装**: det4 の代わりに
   最初の 3 非共線頂点の外接円 (D, E) を有理数で厳密構成し、全頂点が
   x² + y² + Dx + Ey = 0 を満たすかを Fraction で検査 →
   **全閉集合（4 + 28 + 184 個）が非円循環で一致**（cyclic 候補 0）。

## 命題の再確認

- m = 70 の方向集合で実現可能なものは存在しない（全ケース円循環候補 0）→
  **maxCircle(70) < 70 の kill ステップは二重に独立に確認**。
- pool のベクトル和 = 0（各 class が対称に全 sign を含む）もその場で検証。

## n=69 実行可能性探査（参考・検証ではない）

`scripts/probe69_feasibility.py`: n=69 では必要要素が 152 個（長さ² ≤ 80）・
k=4 の窓幅 1.956（all-t=1 のみ・t サブケースはさらに別）。CPython で
k=4 の列挙が 280 秒で完了せず（timeout kill）。n=69 は長期レーン向き。
また n=69 では窓幅 ≥ 1 のため**全 k に t サブケース**が存在する
（n=70 では k=3,4 は全 t=1 だった）。この差が難度をさらに上げる。

## 再現

```
python3 scripts/selfcheck70.py          # 約 2 秒・期待値は行内表示
python3 scripts/probe69_feasibility.py  # 参考探査（280s で timeout 観測）
```

## エピステミック状態

同一セッション内の self-check であり、第三者 xcheck（他 vantage）とは
区別する。K2541 本体の全称証明は出版 kit の検証器と本 self-check の
2 実装で確認済み。11×11 空盤 UNKNOWN・verdicts 不消費・check.py/build.py
未実施（repo checkout なし・慣例開示）。
