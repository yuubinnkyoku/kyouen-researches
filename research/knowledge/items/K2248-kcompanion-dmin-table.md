---
id: K2248
title: "K(n) 同伴表（d∞ の完全決定・69ゲーム）: 固定ノルム族 G_d(0,c) の最大 safe サイズは K(n)=2n+1−d∞（d∞=min valid |D|・骨格対応の双対）で n≥n₀ から厳密成立。d=3（偶数 c≤118・35ゲーム・K2241）と d=4（偶数 c≤150・34ゲーム・K2243）の全ゲームで d∞ を決定: 分布 d=3 {1:14, 2:19, 3:2}・d=4 {1:18, 2:15, 3:1} で d∞≤3（D∞ は8まで増加するのと対照的に平坦）。d∞=1 ⟺ 禁止集合全体が共通点を持つ。d∞=3 は (3,112),(3,118),(4,132) のみ。s(n)=K(n)（d∞=D∞）は69ゲーム中8ゲームのみ。最大ギャップ K−s=5 は G₃(0,110)。census 交叉（独立実装・n₀,n₀+1 の両側・737 check ALL PASS）"
kind: computation
status: computed
date: 2026-12-13
experiment: research/experiments/parabola-ddim-moment-curve-0800z-20261213/
topics: [geometry, maximal-safe, parabola, d-dimensional, stabilization-length, counting-bounds]
aliases:
- K(n) companion of the skeleton theorem: max safe size K(n)=2n+1-d_inf for n>=n0, where d_inf=min{|D|: D valid} over the same validity conditions (a)(b) as K2240's D_inf; saturated safe sets biject with valid D for n>=n0, and max safe is automatically saturated
- complete d_inf table for all 69 published non-rigid games: d=3 even c<=118 (35 games) and d=4 even c<=150 (34 games); distribution d=3 {1:14, 2:19, 3:2}, d=4 {1:18, 2:15, 3:1}; d_inf<=3 throughout while D_inf reaches 8
- d_inf=1 iff the forbidden sets have a common point (blocking singleton); d_inf=3 only at (d,c)=(3,112),(3,118),(4,132)
- s(n)=K(n) (d_inf=D_inf) in only 8 of 69 games: (3,28),(3,42),(3,52),(3,90),(3,108),(4,60),(4,78),(4,130); max gap K-s=D_inf-d_inf=5 at G3(0,110)
relations:
- type: extends
  target: K2240
  note: "骨格定理の s(n)=2n+1−D∞（最小飽和側）に対する双対 K(n)=2n+1−d∞（最大safe側）を同じ有限性議論で確立し、出版済み全ゲームに適用"
- type: related
  target: K2241
  note: "d=3 の35ゲームの s 側出版値（D∞・n₀・最大化D個数）を独立再構築で全一致確認の上、d∞ を新規に決定"
- type: related
  target: K2243
  note: "d=4 の34ゲームの s 側出版値を独立再構築で全一致確認の上、d∞ を新規に決定"
- type: related
  target: K2247
  note: "min+2d ゲーム（c=34,68）は d∞=1 の一般定理の実例。本項の census 交叉系統（C3）は K2247 の V3 と同じ独立実装を共有"
artifacts:
- path: research/experiments/parabola-ddim-moment-curve-0800z-20261213/scripts/dmin_companion.py
  role: solver
  note: "C1–C4: 出版骨格の独立再構築・valid D 全数列挙（(b)単調剪定DFS）・盤面 census（n₀,n₀+1・s/K両側）・bitmask 全数列挙交叉"
- path: research/experiments/parabola-ddim-moment-curve-0800z-20261213/output/dmin_companion_results.json
  role: data
  note: "69ゲームの完全データ: d_inf・D_inf・|D|ヒストグラム・n0・K/s 一般式"
- path: research/experiments/parabola-ddim-moment-curve-0800z-20261213/output/dmin_companion.log
  role: data
  note: "C1–C4 ログ（737 check・fails=0 ALL PASS）"
---

## 命題・範囲

固定ノルム族 G_d(0,c)（d=3: 偶数 c=2..118 の非剛性35ゲーム・d=4: 偶数 c=2..150 の
非剛性34ゲーム・計69ゲーム）について、K2240 骨格定理の双対量
**d∞ = min{|D| : D valid}** を全ゲームで計算し、
**K(n) = 2n+1−d∞（n≥n₀）** を確定する。

根拠の骨格: n≥n₀ では飽和 safe 集合 S と valid D（(a) 全禁止 F が D と交わる
(b) 各 q∈D に証人 τ_q ⊆ board∖D）が D=board∖S で一対一（K2240 と同じ
有限性議論・禁止・資格・droppable は |t|≤√c で有界）。最大 safe 集合は
飽和する（安全に追加できる点があれば最大性に矛盾）ので
K(n)=max 飽和 safe サイズ=2n+1−min valid |D|。

## 結果

- **d∞ 分布**: d=3 {1: 14, 2: 19, 3: 2}・d=4 {1: 18, 2: 15, 3: 1}。
  全 69 ゲームで **d∞≤3**。D∞ が c=112/132 で 7〜8 まで増加するのと対照的に
  d∞ は平坦（c→∞ でも有界か、は次回の観察課題）。
- **d∞=1 ⟺ 禁止集合全体が共通点を持つ**（{q} valid ⟺ q∈⋂F かつ q に証人。
  q∈⋂F なら q∈F⊆何らかの禁止なので証人は自動で存在）。
  d∞=1 の 32 ゲームはすべて共通点型。例: c=28（唯一の禁止 {±1,±2,±3}・
  任意の元が共通点）、c=34（0∈A∩B）。
- **d∞=3** は (3,112), (3,118), (4,132) のみ。いずれも禁止集合数が多く
  （13/11/19組）共通点を持たない。
- **s(n)=K(n)**（d∞=D∞）は 8/69 ゲームのみ:
  (3,28), (3,42), (3,52), (3,90), (3,108), (4,60), (4,78), (4,130)。
  それ以外は K 側が厳密に大きく、最大ギャップ **K−s = D∞−d∞ = 5** は
  G₃(0,110)（d∞=1, D∞=6）。
- 観察: valid |D| のヒストグラムは非連続になりうる（(4,132) は
  {3:80, 4:157, 5:80, 6:7, 8:1} で |D|=7 が無いのに |D|=8 が存在）。

## 機械検証（ALL PASS・737 check）

- C1: 出版骨格データ（forb/elig/droppable/n₀/D∞/最大化D個数）を本キットの
  枝刈り列挙（独立実装・naive 交叉済み）で再構築し 69 ゲーム全てで一致。
- C2: valid D の全数列挙（droppable 冪集合・(b) 単調剪定 DFS）で
  D∞ と最大化 D の個数が出版値と全ゲーム一致。
- C3: 盤面 census（droppable を仮定しない独立実装）で n=n₀ と n₀+1 において
  最小飽和サイズ（s 側・出版値と一致）と最大飽和サイズ（K 側・新規）が
  2n+1−D∞ / 2n+1−d∞ と一致（69ゲーム×2点×2側）。
- C4: 盤サイズ ≤15 のゲームは bitmask 全数列挙ヒストグラムでも交叉（第三系統）。

## 現在の根拠と限界

- 有限完全計算（c≤118/150・外挿でない）。d∞≤3 の c→∞ 挙動は未確定の観察。
- K(n)=2n+1−d∞ の一般式部分は骨格対応（K2240 と同じ有限性定理）による。
- 11×11 空盤・標準盤には無関係。verdicts 不消費。
