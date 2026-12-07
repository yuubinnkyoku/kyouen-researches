---
id: K1794
title: 平面 K_2D(8,14) ≥ 21（a=8 列最初の確定下界）。k=21 SA witness（seed 4・141.1s・905,774 moves）の catalog-free Fraction 検査 C(21,4)=5985 組 0違反。上界は K1758 予算定理 min(24, 27)=24 のまま。witness は 3P 型（列不足 {1,1,1}）で、出版済み小 witness からの構成的延長は全陰性
kind: proposition
status: proved
topics: [circle-4, planar-grid, capacity, column-exact, stabilization-length, sa-heuristic, lower-bound]
aliases: [k2d 8x14 lower bound 21, k2d 8x14 witness, a8 column start, 3p-type witness, constructive extension negative]
relations:
- type: extends
  target: K1790
  note: (7,14)=20 の埋め込みによる旧下界 20 を witness で 21 に更新。a=7 列（m=13..16 完結）に続き a=8 列の値域調査を開始
- type: depends_on
  target: K1758
  note: 上界 K_2D(8,14) ≤ min(3a, m+2a−3) = min(24, 27) = 24（予算定理・不変）
- type: related
  target: K1791
  note: SA 停滞の非情報性の 3 事例目。(8,14) k=21 は seed 1-3 が best_score 2,2,1 で停滞した直後、seed 4 が witness を発見
- type: related
  target: K1784
  note: a=6 列完結（(6,13)=18・m_stab(6)=13）に続き a=8 列の線形域 K=m+7 の検証を開始。m=14 の予測値 21 と下界が一致
artifacts:
- path: research/experiments/planar-k2d-column-exact-20261207/output/sa_8x14_k21_s4.json
  role: data
  note: (8,14) k=21 SA seed 4 found:true・witness 発見（141.1s・905,774 moves・best_score 0）→ K_2D(8,14) ≥ 21
- path: research/experiments/planar-k2d-column-exact-20261207/output/sa_8x14_k21_s1.json
  role: data
  note: (8,14) k=21 SA seed 1 found:false・best_score 2（240s・1,660,172 moves）。seed 2（best 2・1,905,670 moves）・seed 3（best 1・1,779,954 moves）も同梱
- path: research/experiments/planar-k2d-column-exact-20261207/output/wit_8x14_k21_s4.json
  role: data
  note: k=21 witness [5,7,8,10,20,21,24,31,34,36,44,62,67,73,83,85,89,102,104,105,107]（box [8,14,1]・id=x+8y）。列点数は x0,x1,x3,x4,x5 が3点・x2,x6,x7 が2点（3P 型・k=3a−3）
- path: research/experiments/planar-k2d-column-exact-20261207/output/verify_8x14_k21_s4.json
  role: data
  note: witness の catalog-free Fraction 検査（verify_witness.py・外心明示・列挙器とコード非共有）。C(21,4)=5985 組・0違反・safe:true
scope: >-
  平面格子 {0..7}×{0..13}（禁止=4相異点が同一円周上 or 同一直線上）の
  最大安全集合サイズの下界 K_2D(8,14) ≥ 21 の確定と、a=8 列調査の開始。
  上界は K1758 予算定理により 24（不変）。値域は [21,24]。k=22 (=3a−2)
  の 2P 16ラン + S 4ラン完全列挙（pack_enum4・checkpoint/resume）を
  進行中で、全ラン found:false なら K_2D(8,14)=21 が確定する
  （線形域予測 K=m+a−1=21）。
---

## 主張

1. **K_2D(8,14) ≥ 21**（新下界・a=8 列最初の確定値）。witness
   `[5,7,8,10,20,21,24,31,34,36,44,62,67,73,83,85,89,102,104,105,107]`
   （box [8,14,1]・id=x+8y・SA seed 4・141.1s・905,774 moves）。
   catalog-free Fraction 検査 C(21,4)=5985 組 0違反。
   旧下界は (7,14)=20（K1790/K1791）の 8×14 埋め込みによる 20。
2. **上界 24 は不変**（K1758 予算定理 min(3a, m+2a−3) = min(24, 27)）。
   値域 [21,24]。線形域予測 K=m+a−1=21 と下界が一致。
3. **witness は 3P 型**: 列点数は x0,x1,x3,x4,x5 が 3点、x2,x6,x7 が 2点
   （列不足和 3 = 3a−k、分割 {1,1,1}・k=3a−3 構造で pack_enum5 の
   3P モードと整合）。行点数は y13 が 3点、y0..y4・y10 が 2点、
   y5,y7,y8,y9,y11,y12 が 1点、y6 が 0点（行に空行の制約なし）。
4. **出版済み witness からの構成的延長はすべて陰性**:
   (7,14) k20 witness+1点（2配置×プール）、(7,13) k19 witness+2点
   （4配置×C(pool,2)）、(6,13) k17 witness×3+4点・(6,12) k17 witness+4点
   （9配置×C(pool,4)）のすべての平行移動配置・列/行キャップ ≤3 内
   プールで 21 点安全集合は構成できない（カタログ全検査・増分意味論）。
   witness は既知構造の延長でない新構造。
5. **SA 停滞の非情報性・3事例目**: seed 1-3 は best_score 2, 2, 1 で
   240s 停滞し、seed 4 が 141.1s で witness を発見。(7,14) k20
   （K1791・列挙が発見）・(7,13) k19（K1792・seed 4 が発見）と同じ
   「停滞直後に発見」パターン。
6. **追記（2026-12-07 07:35Z）: 構成的延長の全基底拡張と maximality**。
   extend_k23.js（catalog-free 直接 det 検査・検証 5 ゲート PASS・
   8×14 全 7,053,052 subset で出版 catalog 70,518 quads と完全一致）で
   (a) (8,15) k=22 の構成的延長を全 17 出版 witness 基底・new/all 両
   モードで完全排除（主張4の 2 基底から全基底へ拡張）、(b) (8,16) k=23
   も同様に全基底・両モードで陰性、(c) **本項目の witness は 8×14 上で
   inclusion-maximal**（非 witness 全 91 セルが witness 3 点との禁止
   四つ組を ≥1 完成・最小 2）: この witness への 1 点追加は存在しない。
   実験 dir README「構成的延長の完全排除と witness の maximality」節・
   output/ext_*.json・wit8x14_k21_violation_profile.json 参照。


## 方式

- 下界 witness は hunt20_sa.js（K1790 出版コード・xorshift seed 指定）で
  発見し、verify_witness.py（Python/Fraction・外心明示・列挙器とコード
  非共有）で検査。catalog は 8×14（sha256 pin 614905cd…・
  gen_catalog --verify PASS・70,518 quads・catalog/box mismatch guard 付き）。
- 構成的延長探索の意味論: 基底 witness の埋め込みは平行移動で安全
  （共円・共線は平行移動不変）、追加点を含む違反4点組は必ず追加点を
  含むため、追加点を1点ずつ増分検査すれば最初の違反組の最終点追加時
  に棄却される（完全）。列/行キャップ ≤3 は必要条件（4点同一列/行は
  共線禁止）でプール制限に使用。

## エピステミック状態

K_2D(8,14) ≥ 21 は Fraction 検査 witness による厳密下界。上界 24 は
K1758 出版予算定理。k=22 完全列挙は進行中（本項目の主張には未使用）。
SA はヒューリスティック（失敗は何も証明しない・成功 witness は
Fraction 検査で昇格後にのみ採用）。標準 11×11 空盤・19 roots・
二石 root {60,27}・第三手 {100,108}・全 closure class は全時点
UNKNOWN・verdict 不消費。check.py/build.py 未実行（sandbox に
repo 全体なし・慣例開示）。
