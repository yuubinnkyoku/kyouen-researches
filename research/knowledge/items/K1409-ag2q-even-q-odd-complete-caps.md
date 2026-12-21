---
id: K1409
title: "AG(2,q) s=2 偶数q 完全capの奇数サイズ反例 (AG(2,16) k=9/11/13・AG(2,32) k=15/17/19) と錐パリティ崩壊 G(S)≠|S| mod 2 の q=16 錐内有限反例 — K1408 予想の否定"
kind: proposition
status: proved
topics: [grundy, geometry]
aliases:
- odd-size complete caps exist in AG(2,16) and AG(2,32) (K1408 conjecture refuted; even parity is a small-q phenomenon at q=4,8 only)
- cone-terminal parity breaks at q=16 (odd complete caps containing F exist), so the K1408 lemma premise (all terminals even) fails
- exact finite counterexample to the parity collapse: cone position S (10 points, F subset S, unique child is the odd terminal T) has G(S)=1 != 10 mod 2 = 0
- greedy-completion lemma: a point is addable to a cap iff unattacked, hence every arc extends to a complete cap by arbitrary greedy addition
relations:
- type: refutes
  target: K1408
  note: K1408 が予想として残した「全偶数 q で極大 cap が偶数サイズ」は AG(2,16) の奇数完全 cap (k=9,11,13) で偽。K1408 の q=4,8 有限結果と全称補題自体は不変。さらに K1408 の帰結「全偶数 q の錐で G=|S| mod 2」も q=16 錐内位置 S で有限反例 (G(S)=1)。
- type: related
  target: K1402
  note: q=4,8 の greedy 完結分布のサイズ集合 {4,6}/{6,8,10} が K1408/K1300 の板全体極大 cap センサスと正確一致 (較正アンカー)。
- type: related
  target: K1386
  note: 偶数標数の完全 cap パリティは小 q (q=4,8) でのみ偶数に揃い、q=16/32 では奇数が現れる。小 q 幾何盤のスペクトラム系列の解釈に影響。
artifacts:
- path: research/experiments/ag2q16-odd-complete-caps-20261129/DECLARATION.md
  role: certificate
  note: 事前登録宣言 (publish-then-execute・宣言 d6efd903・HEAD pin eb04d94c)
- path: research/experiments/ag2q16-odd-complete-caps-20261129/out/fresh_run.log
  role: certificate
  note: 宣言後 fresh 実行・全出力が事前登録 sha256 と一致
- path: research/experiments/ag2q16-odd-complete-caps-20261129/scripts/ag2.py
  role: source
  note: impl A (GF 乗法表・直線テーブル・greedy 完結・行テーブル検証)
- path: research/experiments/ag2q16-odd-complete-caps-20261129/scripts/verifyB2.py
  role: source
  note: impl B (exp/log GF・外積共線判定・第一原理外部点全走査・sechist 掃引)
- path: research/experiments/ag2q16-odd-complete-caps-20261129/scripts/verifyC.py
  role: source
  note: impl C (多項式係数タプル長除算 GF・独立全検証・S の addable 集合検査)
- path: research/experiments/ag2q16-odd-complete-caps-20261129/scripts/capverC.c
  role: source
  note: impl D (C・clmul 剰余・本 run ではビルド環境制約により未実行と開示)
- path: research/experiments/ag2q16-odd-complete-caps-20261129/out/coneG_q16.json
  role: data
  note: 奇数終端 T・唯一子位置 S・G(S)=1 (states=2, terminals=1) の厳密 DP 結果
scope: AG(2,16) (GF(2^4)=GF(2)[x]/(x^4+x+1)) と AG(2,32) (GF(2^5)=GF(2)[x]/(x^5+x^2+1)) の有限計算による反例。点 id = y*q+x。F = {(0,0),(1,0),(0,1)}。完全 cap = 極大 cap (点追加不能)。greedy 完結補題は全称。
evidence: publish-then-execute (宣言 d6efd903・宣言後 fresh 再実行が事前登録 sha256 5 点と完全一致・fetch-back 16/16 byte 一致)。3 独立実装 (行テーブル / log-exp / タプル長除算) が全 6 witness の cap 性・完全性・S の addable 集合で完全一致。sechist 閉公式 hist[1]=k(q+1)−2C(k,2), hist[2]=C(k,2) も掃引一致。greedy は固定 seed で決定論的。
---

# 偶数 q 完全 cap の奇数サイズ反例と q=16 錐パリティ崩壊 (有限反例)

## 主張

1. **K1408 予想の反例 (板全体・有限)**: AG(2,16) に奇数サイズの完全 (極大) cap が存在する。
   witness: k=9 (ids [53,80,84,99,108,167,173,213,218])、k=11 (ids
   [2,16,29,89,153,158,191,195,206,240,246])、k=13 (ids
   [18,32,44,53,56,82,84,115,117,131,164,198,249])。AG(2,32) にも
   k=15, 17, 19 の witness (ids は宣言・out/witnesses.json)。
   → K1408 が予想として残した「全偶数 q で極大 cap が偶数サイズ」は偽。
   偶数パリティは q=4,8 でのみ観測される小 q 現象。
2. **較正**: q=4, q=8 の randomized greedy 完結の終端分布は全サイズ偶数で、
   サイズ集合 {4,6}/{6,8,10} は K1408 板全体センサスと正確一致
   (q4 2000 試行 {4:278,6:1722}・q8 2000 試行 {6:468,8:269,10:1263})。
3. **錐 (F 開始) の終端パリティ**: q=8 は 4000 試行全て偶数終端
   ({6:955,8:568,10:2477})。q=16 は F を含む奇数終端 k=11
   (ids [0,1,16,52,54,82,93,119,123,163,209]) を含む。q=32 も k=17。
   → K1408 全称補題「終端全偶数 ⇒ G=|S| mod 2」の**前提**が q=16 で崩壊。
4. **錐パリティ崩壊の q=16 有限反例 (厳密計算)**: F を含む奇数終端
   T = [0,1,16,30,45,52,57,148,167,174,221] (k=11) に対し
   S = T \ {(14,1)} = [0,1,16,45,52,57,148,167,174,221] (k=10, F ⊂ S, 錐内位置) は
   着手可能点集合がちょうど {(14,1)} で、唯一の子 T は終端 (G(T)=0)。
   **G(S) = mex{0} = 1 ≠ 10 mod 2 = 0** (subtree DP: states=2, terminals=1)。
   → 「全偶数 q の錐で G(S)=|S| mod 2」は q=16 で成り立たない (有限確定)。
5. **greedy 完結補題 (全称・証明つき)**: cap S に対し、外部点 p が S ∪ {p} の
   cap 性を保つ加可能点であることと、p が未攻撃 (p を通る直線がいずれも S の
   2 点を含まない) ことは同値 (S が cap なら「p を通る直線が S の 2 点を含む」
   ⟺ 3 点共線)。よって未攻撃点を任意に (固定順でなくてよい) 追加し続ける操作は
   必ず有限回で停止し、停止時の S は完全 cap。全 witness はこの操作で構成。

## 注意

- 「完全 cap」は AG 内での極大性 (点追加不能) であり、PG(2,q) への言及を含まない。
  K1408 自体の q=4,8 有限結果・全称補題・sechist 全標数公式はいずれも不変。
- 異なる既約多項式による GF 表現は点ラベルの異なる同型平面を定めるため、
  検証は同一 field 構造 (x^4+x+1 / x^5+x^2+1) で行った (3 実装が独立に同 field を再導出)。
- q=16 錐全体の DP (caps ⊇ F の全列挙) は状態数が過大で未実施。主張 4 は
  錐内 1 位置の厳密計算であり、錐全体の G 分布は未知。
- 標準 11×11 盤の verdict は消費しない (全時点 UNKNOWN)。
