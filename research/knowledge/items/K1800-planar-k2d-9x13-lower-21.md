---
id: K1800
title: 平面 K_2D(9,13) ≥ 21（a=9 列開設・線形域予測 K=m+a−1 の開幕値）。k=21 SA witness（seed 1・530.5s・3,260,871 moves）の catalog-free Fraction 検査 C(21,4)=5985 組 0違反・独立実装（外心明示・from-scratch）でも 0違反。上界は K1758 予算定理 min(27, 28)=27 で値域 [21,27]。埋め込み可能な全出版 witness 基底14種からの構成的延長は all/new 両モードで完全陰性
kind: proposition
status: proved
topics: [circle-4, planar-grid, capacity, column-exact, stabilization-length, sa-heuristic, lower-bound]
aliases: [k2d 9x13 lower bound 21, k2d 9x13 witness, a9 column opening, k2d 13x9 lower bound transpose]
relations:
- type: extends
  target: K1792
  note: 旧下界は (7,13)=19 の 9×13 埋め込み（空列追加）による 19。本 witness は +2 更新で a=9 列の最初の確定値
- type: depends_on
  target: K1758
  note: 上界 K_2D(9,13) ≤ min(3a, m+2a−3) = min(27, 28) = 27（予算定理）
- type: related
  target: K1796
  note: a=7 列の線形域 K=m+6 に続き、a=9 は列開設時点で線形域予測 K=m+a−1（=m+8）の値 21 を直撃。a=8 列の m+7 仮説（K1794・k=22 列挙進行中）と並ぶ列方向の証拠
- type: related
  target: K1797
  note: witness 構造は (8,9) k17 と同じく低不足型（k=3a−6・分割 {1,1,1,1,2}）だが列数が多く、構成的延長は全出版基底で陰性の新構造
artifacts:
- path: research/experiments/planar-k2d-a9-column-20261207/output/sa_9x13_k21_s1.json
  role: data
  note: (9,13) k=21 SA seed 1 found:true・witness 発見（530.5s・3,260,871 moves・best_score 0）→ K_2D(9,13) ≥ 21
- path: research/experiments/planar-k2d-a9-column-20261207/output/wit_9x13_k21_s1.json
  role: data
  note: k=21 witness [0,3,7,15,20,22,30,32,44,52,63,67,75,82,90,91,104,105,107,109,116]（box [9,13,1]・id=x+9y）。列点数は x0,x1,x3,x8 が3点・x4..x7 が2点・x2 が1点（列不足和 6 = 3a−k・k=3a−6 型・分割 {1,1,1,1,2}）・行 y6 は空行
- path: research/experiments/planar-k2d-a9-column-20261207/output/verify_9x13_k21_s1.json
  role: verifier
  note: witness の catalog-free Fraction 検査（verify_witness.py・外心明示・列挙器とコード非共有）。C(21,4)=5985 組・0違反・safe:true
- path: research/experiments/planar-k2d-a9-column-20261207/output/indep_verify_9x13_k21_s1.json
  role: verifier
  note: 第二検証器（indep_verify_witness.py・from-scratch・3点外接円を Fraction で明示解き残り1点を判定・共線は別経路）でも 5985 組 0違反。対照実験（正方形4点=共円・水平4点=共線）で両方 violation 検出済み
- path: research/experiments/planar-k2d-a9-column-20261207/output/ext_9x13_k21_new.json
  role: data
  note: 構成的延長探索 new モード: 9×13 に埋め込み可能な全出版 witness 基底14種で k=21 構成不能（budget 中断ゼロ・完全）
- path: research/experiments/planar-k2d-a9-column-20261207/output/ext_9x13_k21_all.json
  role: data
  note: 同 all モード（追加点は盤面全体の空セル）でも全基底陰性（budget 中断ゼロ・完全）。witness は既知構造の延長でない新構造
- path: research/experiments/planar-k2d-a9-column-20261207/output/indep_verify_witness.py
  role: verifier
  note: 独立検証器本体（verify_witness.py とコード非共有・sha256 は MANIFEST 参照）
- path: research/experiments/planar-k2d-a9-column-20261207/output/extend_k23_a9target.js
  role: source
  note: extend_k23.js の BASES を 9×13 埋め込み可能な全出版14基底に拡張した検証用コピー（検索コ core 不改変・selftest pass）
scope: >-
  平面格子 {0..8}×{0..12}（禁止=4相異点が同一円周上 or 同一直線上）の
  最大安全集合サイズの下界 K_2D(9,13) ≥ 21 の確定。上界は K1758 予算定理により
  27。値域 [21,27]。転置対称性により K_2D(13,9) ≥ 21 も従う。
---

## 主張

1. **K_2D(9,13) ≥ 21**（a=9 列開設・最初の確定値）。witness
   `[0,3,7,15,20,22,30,32,44,52,63,67,75,82,90,91,104,105,107,109,116]`
   （box [9,13,1]・id=x+9y・SA seed 1・530.5s・3,260,871 moves）。
   catalog-free Fraction 検査 C(21,4)=5985 組 0違反。独立実装
   （indep_verify_witness.py・外心明示・コード非共有）でも 5985 組 0違反。
   旧下界は (7,13)=19（K1792）の埋め込みによる 19。
2. **上界 27 は K1758 予算定理**: min(3a, m+2a−3) = min(27, 28) = 27。
   値域 [21,27]。転置で K_2D(13,9) ≥ 21。
3. **線形域予測 K=m+a−1 の a=9 開幕**: 予測値 21 (=13+9−1) を witness が
   直撃。a=6（m+5・6連続）・a=7（m+6・4連続）に続き、a=8（m+7 仮説・
   K1794 で (8,14) ≥ 21 が下界側で直撃済み）と並ぶ列方向の証拠。
4. **witness 構造**: 列点数は x0,x1,x3,x8 が3点・x4,x5,x6,x7 が2点・x2 が
   1点（列不足和 6 = 3a−k・k=3a−6 型・分割 {1,1,1,1,2}）。
   行 y6 は空行・行帽 ≤3。
5. **構成的延長は完全陰性**: 9×13 に埋め込み可能な全出版 witness 基底
   14種（(8,12) k19・(7,13) k19・(6,13) k18・(7,12) k18・(8,11) k18・
   (6,12) k17×2・(7,11) k17・(8,10) k17・(6,11) k16・(6,13) k16・(7,10) k16・
   (8,9) k17・(6,9) k14）を all・new 両モードで完全排除
   （budget 中断ゼロ）。witness は既知構造の延長でない新構造。
   陰性は「k=21 witness が出版済み witness を部分集合として含む」構成族の
   完全排除であり、一般の非存在証明ではない。

## 方式

- 下界 witness は hunt20_sa.js（K1790 出版コード・xorshift seed 指定）で
  発見。catalog は 9×13（sha256 pin fd6457d9…・82,541 quads・
  gen_catalog --verify PASS・DET=0 健全性+完全性双方向）。SA 検索のみに
  使用し、下界の正当性は witness の catalog-free Fraction 検査に依存。
- 検証は2実装: verify_witness.py（外心明示・列挙器とコード非共有）と
  本セッション新規の indep_verify_witness.py（from-scratch・3点の外接円を
  Fraction で明示解き残り1点の円上判定・共線4点は面積判定で別経路）。
  対照実験で共円・共線とも violation を検出することを確認済み。
- 構成的延長探索は extend_k23_a9target.js（extend_k23.js の BASES 拡張
  コピー・検索コア不改変・selftest pass）。

## エピステミック状態

K_2D(9,13) ≥ 21 は Fraction 検査 witness による厳密下界。上界 27 は
K1758 出版予算定理。SA はヒューリスティック（失敗は何も証明しない・
成功 witness は Fraction 検査で昇格後にのみ採用）。k=22 (=3a−5) の
完全列挙モードは未構築（本項目の主張には未使用）。
標準 11×11 空盤・19 roots・二石 root {60,27}・第三手 {100,108}・
全 closure class は全時点 UNKNOWN・verdict 不消費。check.py/build.py
未実行（sandbox に repo 全体なし・慣例開示）。
