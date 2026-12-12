---
id: K2199
title: "2D locus kill engine: 軌跡レベル完全強制分割列挙による cap 上界確定 — cap(7,10) ≤ 18・cap(7,11) ≤ 19・cap(8,9) ≤ 19・cap(9,9) ≤ 20・cap(9,10) ≤ 21（完全列挙・UNSAT）+ (7,12)@21 real=0 で K2166 パリティの独立エンジン再現 + 16 面検証バッテリ（count モード 6/24/24/0 が K2188 出版計数と一致）"
kind: computation
status: computed
topics: [circle-4, collinear-4, 2d-grid, capacity, pair-sum, pigeonhole, forced-partition, locus, kill-search, cap-table, upper-bound]
aliases: [locus kill, forced partition kill, kill_forced, cap 7x10 18, cap 7x11 19, cap 8x9 19, cap 9x9 20, cap 9x10 21]
relations:
- type: extends
  target: K2194
  note: "K2194 未解決①（(7,10)@19・(7,11)@20 の機械キル探索）を解決し、さらに未確定面 15 面の route 全般へ一般化。count モードの分割実例数は K2194 forcedCases と完全一致。"
- type: related
  target: K2159
  note: "従来のペア和鳩の巣上界 cap ≤ ⌊(3a+2b−3)/2⌋ の各 face で初めて −1 改善（(7,10) 19→18・(7,11) 20→19・(8,9) 20→19・(9,9) 21→20）。"
- type: related
  target: K2166
  note: "(7,12)@21 は real=0（分割実例 0）を全トリガー探索で再現。K2166 の DP 計数との独立交叉確認。"
- type: related
  target: K2180
  note: "a=7 行区間の更新: (7,10) [16,20]→[16,18]・(7,11) [17,20]→[17,19]。下界は不変。"
- type: related
  target: K2164
  note: "トリガー検査機構（最終追加点発火・多語マスク・[4]/[2,2]/[3,1] 除外の健全性論証）は colfull6 = K2164 系列の直接の流用。"
artifacts:
- path: research/experiments/2d-locus-kill-1250z-20261212/README.md
  role: proof
  note: 健全性チェーン（紙）・バッテリ・結果表・エピステミック状態
- path: research/experiments/2d-locus-kill-1250z-20261212/scripts/kill_forced.js
  role: code
  note: 本体エンジン（count/noflip/sym・locus 閉形式照合・プロファイル強制・完全分割・トリガー完全）
- path: research/experiments/2d-locus-kill-1250z-20261212/scripts/verify_kill.py
  role: code
  note: 独立 witness 検証器（Python 整数 Bareiss 行列式・ablib/JS 行列式と独立）
- path: research/experiments/2d-locus-kill-1250z-20261212/output/kf_7x10_19.json
  role: data
  note: (7,10)@19 UNSAT（cap ≤ 18）
scope: >-
  曲線4点ゲーム（q=4）2D格子 a×b 盤の容量 cap(a,b)（quad-free 最大点数）。
  軌跡レベル T における完全強制分割列挙による面上完全 UNSAT と cap 上界の確定。
---

## 手法

T ∈ locus(a,b)（minΣC(T,a,b) = 2b−3 = S、K2194 の全称特性化）では、
任意の quad-free T 点集合が (i) 最小プロファイル（分岐B: 3列×(S−a)/2 +
2列×(3a−S)/2・1列 0。分岐A: 2列×S + 1列×(a−S)）(ii) ペア和族 = [1,S] の
完全分割、の両方を強制される（各列 ≤ 3 は鉛直 4 共線禁止、ペア和の全域単射性は
[2,2] 共円の Lemma S による。ΣC(k_i,2) ≤ S と minΣC = S で等号）。
このクラスを完全列挙し [1,1,1,1]+[2,1,1] トリガー（[4]/[2,2]/[3,1] は構造上
不可能、全列挙で [3,1] は 0 件を機械確認）で禁止 4 点組を完全検査する。

- **UNSAT** ⟺ レベル T に quad-free T 点集合は存在しない（面上の完全 UNSAT）
  ⟹ **cap(a,b) ≤ T−1**。
- **SAT** ⟹ witness が存在し minΣC(T+1) > S（閉形式）から **cap(a,b) = T 確定**。

## 結果（noflip・完全列挙・決定的・2 回実行 byte-identical）

| face | T | 判定 | 新上界 | 従来の上界 |
|---|---|---|---|---|
| (7,10) | 19 | UNSAT | **cap ≤ 18** | 区間 [16,20]・K2159 ≤19 |
| (7,11) | 20 | UNSAT | **cap ≤ 19** | 区間 [17,20]・K2159 ≤20 |
| (7,12) | 21 | UNSAT（real=0） | cap ≤ 20（不変） | 区間 [18,20]・K2159 ≤21 |
| (9,8) | 20 | UNSAT | **cap(8,9) ≤ 19** | 区間 [15,23]・K2159 ≤20 |
| (9,9) | 21 | UNSAT | **cap(9,9) ≤ 20** | 区間 [15,26]・K2159 ≤21 |
| (9,10) | 22 | UNSAT (sym) | **cap(9,10) ≤ 21** | 区間 [15,26]・K2159 ≤22 |

(7,12)@21 の real=0 は K2166（b ≡ 0 mod 6 の分割不存在・偶奇性）を独立エンジン
（全トリガー探索）で再現した交叉確認。

## 検証バッテリ

1. count モード（円検査なしの分割実例数）: (3,3)@6=6・(3,4)@7=24・(3,5)@8=24・
   (3,6)@9=0 — K2194 forcedCases・K2188 出版計数と完全一致。
2. verdict バッテリ 16 面（出版 cap 表 K2177 行 a≤6 + 転置）: SAT 制御 4 面
   （cap=T: (2,2)@3・(3,2)@4・(4,2)@5・(5,2)@6、witness は内部 verify3d に加え
   Python 独立行列式検証で WITNESS_OK）+ UNSAT 制御 11 面（T=cap+1 で全部正解）。
   非軌跡面 (3,7)（S=11 > 3a=9）は入力拒否で正しく除外。
3. 決定性: 見出し面（(9,10) sym 以外の noflip 5 面）を 2 回実行し、
   決定的フィールド（ms 以外全フィールド）が完全一致。

## 未解決（次回候補）

1. 残り route face の sym モード実行（バックグラウンドキュー）:
   (9,11)@23・(11,9)@24・(9,12)@24・(9,13)@25・(13,9)@27・(9,14)@26・
   (9,15)@27・(11,10)@25・(13,10)@28・(15,10)@31。着地順次本項目へ amend。
   (9,10)@22 の noflip 240 秒 TIMEOUT（3.7M nodes・witness 未発見）は部分記録。
2. SAT が出た face は cap がその場で確定する（= T）。a=7 行では 1135z 並走の
   (7,10)@17 colprof5 SAT と組み合わせると (7,10) ∈ {17,18}。
3. 下界との組み合わせで a=9 行・面 (8,9)・(9,9) の区間のさらなる圧縮。
