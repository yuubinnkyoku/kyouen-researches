---
id: K2243
title: "G₄(0,c) の完全解（c ≤ 150 偶数全走査）+ 最小ノルム公式: (1) d=4 固定ノルムゲーム（禁止 = 8点組で Σt=0 ∧ Σt²=c・盤面 B_n={−n..n}）を偶数 c ∈ {2,…,150} で完全走査し、非剛性34ゲーム・剛性41ゲームを確定。最小非剛性は c=60（a=−(c+2)/4 系の球面ゲームでは非剛性最小・禁止 {−4,−3,−2,−1,1,2,3,4} 唯一・D∞=1・s(n)=2n for n≥4）。剛性は c<60 の偶数全部 + {62,64,66,70,74,80,82,86,90,94,104,110}。D∞ は c=132/148 で 8 まで増加。交差検証 34ゲーム×n∈{n₀,n₀+1} の68点で census が骨格予測と全一致・定理B（2n+1 ≤ k + 2C(k,6)/7）全点 OK・naive 全数列挙交叉も一致（G₄(0,60) n=4・G₄(0,68) n=5）。(2) 最小ノルム公式: 2d 個の相異なる零和整数の Σt² 最小値は d(d+1)(2d+1)/3、等号 witness は {±1,…,±d} のみ。d=3,4,5 で機械確定（28/60/110・witness 唯一・d=5 は [−11,11] の10点組一括完全走査 27,718組）。一般 d は第3pushで完全証明に昇格（K2244・ブロック分解+両端交換+2ブロックgap-1の整数性強制）。帰結: 各次元 d の最初の非自明ゲームは G_d(0, d(d+1)(2d+1)/3)（禁止={±1,…,±d} のみ・D∞=1・s(n)=2n for n≥d）"
kind: computation
status: computed
date: 2026-12-13
experiment: research/experiments/parabola-ddim-moment-curve-0735z-20261213/
topics: [geometry, maximal-safe, parabola, d-dimensional, stabilization-length, counting-bounds]
aliases:
- complete solution of fixed-norm games G4(0,c) for even c up to 150: 34 non-rigid games (minimum c=60 with unique forbidden set {-4,-3,-2,-1,1,2,3,4}, D_inf=1, s(n)=2n for n>=4) and 41 rigid games (all even c<60 plus 62,64,66,70,74,80,82,86,90,94,104,110)
- D_inf for d=4 grows to 8 at c=132/148 within the scanned range; skeleton-census crosscheck at 68 points ALL PASS, theorem B (2n+1 <= k + 2C(k,6)/7) holds at every point
- minimal-norm formula: the minimum of sum t^2 over 2d distinct zero-sum integers is d(d+1)(2d+1)/3, attained only by {+-1,...,+-d}; machine-established for d=3,4,5 (28/60/110, unique witness, d=5 by exhaustive scan of all 27,718 ten-point sets in [-11,11])
- the general-d formula was a conjecture with a proof sketch at the time of this item; it is now fully proved in K2244 (block decomposition + end-block exchange + gap-1 integrality)
- consequence: the first non-trivial game in each dimension d is G_d(0, d(d+1)(2d+1)/3) with forbidden set {+-1,...,+-d} only, D_inf=1, s(n)=2n for n>=d
relations:
- type: supports
  target: K2240
  note: "骨格定理の d=4 適用確認（68点交差全一致）と定理B（d=4 形 2n+1 ≤ k + 2C(k,6)/7）の全点検証"
- type: related
  target: K2241
  note: "d=3 完全解（35ゲーム）の d=4 対応物。d=3 最小 c=28 と d=4 最小 c=60 が最小ノルム公式 28/60 で統一される"
- type: related
  target: K2242
  note: "d=4 では 2モーメント族 G₄(0,c) は球面ゲームの envelope（e₃ 不変量を無視した過大な禁止集合）。本走査は envelope 族の骨格定理適用の実例"
- type: related
  target: K2244
  note: "最小ノルム公式の一般 d 完全証明（第3push）。本項の d=3,4,5 機械確定を全 d に昇格・d=6,7 の完全列挙も追加"
artifacts:
- path: research/experiments/parabola-ddim-moment-curve-0735z-20261213/output/skeleton_d4_results.json
  role: data
  note: "d=4 偶数 c ≤ 150 全走査34ゲームの完全データ: 禁止集合・資格対・droppable・D∞・全 D 最大化解・n₀・s(n) 一般式"
- path: research/experiments/parabola-ddim-moment-curve-0735z-20261213/output/crosscheck_d4.log
  role: data
  note: "骨格 vs census 交差検証 68点 fails=0 ALL PASS・定理B（d=4 形）全OK・naive 交叉（G₄(0,60) n=4・G₄(0,68) n=5）一致"
- path: research/experiments/parabola-ddim-moment-curve-0735z-20261213/output/d5_minc_check.log
  role: data
  note: "最小ノルム公式 d=5 機械確定: [−11,11] の10点組一括完全走査 27,718組中、Σt=0 ∧ Σt²=110 は {±1,…,±5} 唯一・c<110 は零個"
- path: research/experiments/parabola-ddim-moment-curve-0735z-20261213/scripts/fixednorm_skeleton_general.py
  role: solver
  note: "一般 d 版骨格スクリプト。d=4 走査と d=3 偶数c全走査に使用（d=3 で第1push版と全ゲーム一致・較正済み）"
---

## 対象範囲

d=4 固定ノルムゲーム G₄(0,c): 盤面 B_n={−n..n}、禁止 = 8点組で Σt=0 ∧ Σt²=c。
s₀=0・偶数 c ∈ {2,…,150}（奇数 c は原理的に不可能）を完全走査した。
d=4 の D∞ 表（c: D∞・非剛性34ゲーム）:
c=60:1 / 68:2 / 72:2 / 76:2 / 78:1 / 84:3 / 88:2 / 92:2 / 96:3 / 98:2 / 100:2 /
102:3 / 106:2 / 108:5 / 112:4 / 114:3 / 116:4 / 118:2 / 120:6 / 122:2 / 124:5 /
126:4 / 128:5 / 130:1 / 132:8 / 134:2 / 136:6 / 138:5 / 140:5 / 142:3 / 144:5 /
146:4 / 148:7 / 150:4（s(n)=2n+1−D∞ for n ≥ n₀）。

## 結果

- 非剛性 **34 ゲーム**。最小は c=60: 禁止 {−4,−3,−2,−1,1,2,3,4} 唯一・
  D∞=1・s(n)=2n for n≥4。
- 剛性 **41 ゲーム**: 偶数 c < 60 全部 + {62,64,66,70,74,80,82,86,90,94,104,110}。
- D∞ は c とともに増加傾向（c=108:5・120:6・132/136:8/6・148:7 など、
  走査範囲内の最大は c=132 の 8）。
- 交差検証: 34ゲーム × n ∈ {n₀, n₀+1} の **68 点**で census 完全列挙が骨格予測
  2n+1−D∞ と全一致、定理B の d=4 形（2n+1 ≤ k + 2C(k,6)/7）も全点 OK（fails=0）。
  naive 全数列挙との交叉も一致（G₄(0,60) n=4・G₄(0,68) n=5）。

## 最小ノルム公式

2d 個の相異なる整数で Σt=0 となるものの Σt² の最小値は **d(d+1)(2d+1)/3**
（= 2Σ_{j=1}^d j²）、等号 witness は {±1,…,±d} のみ:

| d | 最小 c | witness | 機械検証 |
|---|--------|---------|----------|
| 3 | 28 | {−3,−2,−1,1,2,3} 唯一 | 偶数 c<28 全剛性（d=3 全走査・K2241） |
| 4 | 60 | {−4,−3,−2,−1,1,2,3,4} 唯一 | 偶数 c<60 全剛性（d=4 全走査・本項） |
| 5 | 110 | {−5,…,−1,1,…,5} 唯一 | [−11,11] の10点組一括完全走査 27,718組（output/d5_minc_check.log） |

- d=3,4,5 は**機械確定**（完全列挙）。一般 d は証明概略（交換引数:
  (s,t) → (s+1,t−1) の交換は和を保ち Σt² を 2(t−s−1) > 0 だけ減らすので、
  最小化集合は「両端に隙間がない」構造に押し込められ、連続ブロック分解
  （各ブロック長 ≥ 2）に帰着する）つきの**予想**として明記する。過大主張しない。
- 帰結（d=3,4,5 で確定部分）: 各次元 d の最初の非自明ゲームは
  G_d(0, d(d+1)(2d+1)/3)（禁止 = {±1,…,±d} のみ・D∞=1・s(n)=2n for n≥d）。

## 根拠

- s(n) 値は骨格定理（K2240・全称証明）と census（有限完全列挙・枝刈りDFS
  + naive 交叉）の双方による。D∞ は有限最適化の全探索で厳密。
- 禁止集合・資格の列挙は |t| ≤ √c の全数で、過不足なし。
- d=5 最小ノルムは [−11,11] 内の10点組の**一括完全列挙**（27,718組）で、
  範囲外の点は Σt² ≥ 110 の増大のみ寄与するため過不足なし。

## 限界

- c ≤ 150（d=4）の有限走査であり外挿ではない（骨格定理により各 c は
  有限計算で延長可能）。
- 最小ノルム公式は第3pushで一般 d の完全証明に昇格（K2244・d=6,7 の枝刈り完全列挙も追加済み）。
- d=4 の 2モーメント族は球面ゲームの envelope（K2242）であり、幾何的な
  球面ゲーム解釈の過不足は不変量階梯の e₃ で決まる別課題。
- 11×11 空盤・標準盤には無関係。verdicts 不消費。
