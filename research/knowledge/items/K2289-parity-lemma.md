---
id: K2289
title: "s0モーメント曲線交換グラフの偶数性補題（単位交換のnorm変化は2(y−x)+2で常に偶数→任意のcap・任意のmで全到達incは偶数・ペアフィットされた族形式はc・dとも偶数・K2284/K2287/K2288の「全偶数」観測を全称証明へ昇格）"
kind: proposition
status: proved
date: 2026-12-13
topics: [s0-parabola-moment-curve, mu-spectrum, multi-exchange, value-model, exchange-graph]
aliases: [parity-lemma, even-inc-lemma, even-family-forms]
relations:
  - type: related
    target: K2288
    note: "K2288が観測として記録した「境界族127/419のc全偶数・159値形式の全偶数・671ワンオフの偶数inc」を本補題が全称証明で昇格（K2288主定理そのものの証明ではない）"
  - type: related
    target: K2284
    note: "Theorem Q/Q′のS41/S54全形式が偶数（Type I inc=2s(m−a)等）であることの根拠を与える"
  - type: related
    target: K2287
    note: "Ω族inc形式 2m(4g+4e+b)+f²+g²−a²−b²−e² の偶数性は本補題と、和保存恒等式 a+f=b+e+g からの別証明の両方で従う（相互整合）"
artifacts:
  - path: research/experiments/parabola-ddim-moment-curve-s0-theorem-q20-2035z-20261213/scripts/q20_parity.py
    role: verifier
    note: "C1〜C5機械検証: telescope照合（BFS累積inc==norm差の地面真理・0不一致）・到達辺22,389本のΔinc全て偶数・cap {14m−70, 14m−14, 16m, 20m, 24m} 横断で奇数inc 0・公開census値全偶数・207パターン/160形式/419族/671ワンオフの(c,d)・inc全偶数。2回実行byte-identical"
  - path: research/experiments/parabola-ddim-moment-curve-s0-theorem-q20-2035z-20261213/output/q20-parity-run1.log
    role: experiment-output
    note: "検証ログ（run1 == run2・PARITY OK bad=0）"
---

# 偶数性補題（Parity Lemma）

## 1. 対象と主張

s0放物線モーメント曲線の交換グラフ（d=2m・W=[0..m−1]∪[m+1..4m]相対座標・
単位交換は石 x→x−1 と石 y→y+1 の和保存対・norm=Σ(石位置²)・
inc(X)=norm(X)−norm(W)・censusはinc ≤ capの状態を保持）について:

**補題（全称・cap自由）**: 任意のcap・任意のmで、Wから到達可能な
全ての状態Xについて **inc(X) は偶数**。

**系1**: 任意のcapのcensus値スペクトルは偶数値のみを含む
（cap 14m−70・14m−14・16m・20m・24m等すべて）。

**系2**: 連続する2つのm (m, m+1) のペアからフィットされたアフィン族形式
c·m+d は **c・d ともに偶数**（両mで値が偶数のため）。単一mのワンオフ
状態のincも偶数。

## 2. 証明（一行）

単位交換のnorm変化は
(x−1)²−x² + (y+1)²−y² = −(2x−1) + (2y+1) = **2(y−x)+2 ≡ 0 (mod 2)**。
incは経路上の各ステップの変化のtelescope（normは状態関数のため経路
非依存）で、inc(W)=0。ゆえに任意の到達状態のincは偶数の和であり偶数。
∎

censusのスキップ規則（x==y単点ブロック・x==y+2 add-add衝突）は適用
される交換の集合を削減するのみで、適用された各交換の偶数性に影響
しないため、任意の部分グラフ・任意のcapで成立する。

## 3. 帰結とデータ照合（機械検証・q20_parity.py）

- **telescope照合 (C3)**: m∈{13,22,33,58,100}のcap 20m到達集合
  （191/504/345/233/208状態）で、BFS累積inc == norm_of(X)−norm_of(W)
  （石マルチセットから再計算した地面真理）が全状態で一致（0不一致）。
  BFSが内部で使う2(y−x)+2公式の意味的独立性を確認。
- **辺偶数性 (C2)**: 同5点の到達状態から出る全22,389辺の地面真理Δincが
  全て偶数（0奇数）。
- **cap横断 (C1)**: m∈{33,58}×cap∈{14m−70, 14m−14, 16m, 20m, 24m}の
  10組で奇数inc 0。m=58 cap 14m−70は41状態・cap 14m−14は54状態で
  Theorem Q/Q′のS41/S54と一致（交叉確認を兼ねる）。
- **公開census (C4)**: d2m_deep_census.census_statesの値が
  m∈{33,58,100}で全て偶数（m=100の159値は159安定形式そのもの）。
- **データ (C5)**: 207安定パターン・160値形式・419境界族の(c,d)全偶数・
  671ワンオフのinc全偶数。
- **Ω族との相互整合 (K2287)**: Ωのinc形式
  2m(4g+4e+b)+f²+g²−a²−b²−e² において、第1項は常に偶数、
  第2項の偶奇は f+g+a+b+e (mod 2) で、和保存恒等式 a+f=b+e+g から
  a+f+b+e+g = 2(b+e+g) は偶数。よってΩ形式も偶数——補題からの
  導出と代数からの導出が独立に一致。

## 4. エピステミック状態と限界

- **補題・系1・系2: proved（全称・cap自由・一行証明）**。
- 機械検証は補題の証明ではなく独立確認（辺・状態レベルの標本照合と
  出版済みデータ全体の照合）。mod 4以上の不変量は存在しない
  （Δinc=2(y−x+1)でy−x+1の偶奇は交換ごとに変わる）。
- 11×11空盤はUNKNOWNのまま。verdicts不消費・n11レーン不接触・
  generated領域不接触。check.py/build.py未実行（repo checkoutなし・
  fast-lane慣例・開示）。パソコン到達不可（scheduled task実行）。
