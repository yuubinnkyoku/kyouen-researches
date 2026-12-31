---
id: K8292
title: "CAPS クロス除数問題 m=4 行: d=2 側8図形は決して below-Φ(5) に侵入しない (定理NEVERENTER-D2)"
kind: proposition
status: proved
topics: [caps-counting-class-theory, cross-divisor-problem, m4-row, below-tier, universal-theorem]
relations:
  - extends K8287
  - extends K8291
  - related K8086
  - related K8166
artifacts:
  - research/experiments/caps-m4row-d2neverenter-20261231/README.md
  - research/experiments/caps-m4row-d2neverenter-20261231/scripts/verify_neverbelow_d2.py
  - research/experiments/caps-m4row-d2neverenter-20261231/output/neverbelow_d2_verification.json
  - research/experiments/caps-m4row-d2neverenter-20261231/MANIFEST.sha256
scope: |
  全称 (grade: universal, 手証明 + 機械対照): 定理NEVERENTER-D2 —
  8図形 (2,2), (2,3), (2,4), (3,3), L(2)=(2,1), L(3)=(3,1), L(4)=(4,1),
  L(5)=(5,1) は t ≥ 4, w ≥ 4 の全域で V < 1 (非 below-Φ(5))。
  これは K8287 組立候補集合の d=2 側のうち「t ≥ 4 で一度も below に
  ならない」図形の完全リスト。
  証明: 正規化形 V = c₀ + Σ_k (c₁_k t + c₀_k)C(N−5,t−k) (c₀ ∈ {13..16},
  全 c₁_k ≤ 0、t ≥ 4 で非消滅項の係数はすべて ≤ 0、例外は L(5) の
  (t=4,k=4) のみで二項係数 C(n,0)=1 の u 定数項) → V(t,·) は w について
  非増加 → 最悪 w=4。t ∈ [4,8] は w=4 直接評価 (40点すべて負)、
  t ≥ 9 は二項係数 ≥ 1 の線形上界 bound(t) (8図形とも傾き負・
  bound(9) < 0: (2,2) −90, (3,3) −8, L(2) −171, L(5) −50)。
  観察 (grade: observation): 残る d=2 侵入図形 ((2,5),(3,4),L(6),L(7) 等) の
  退出時刻は v とともに増大 (掃引上限内で閉形式未取得)。
  スコープ外: t=3 (本レーンドメイン外、(3,3) は t=3 で below [K8287])、
  行内位置、11×11 判定、ゲーム勝敗、w=3、q ≤ 3、侵入図形の退出境界。
evidence: |
  検証器 verify_neverbelow_d2.py (標準ライブラリのみ、fail-closed、0.2秒):
  G1 engine回帰 3,840 / G2 正規化表恒等 (8図形全点) 3,456 / G3 係数符号
  6,336 / G4 u単調性 7,104 / G5 小t直接評価 40 / G6 線形上界 7,184 /
  G7 engine end-to-end 22,272。計 50,232 チェック・0 失敗。
  正規化表は K8287 検証器と同一のジェネリック導出アルゴリズムで抽出し、
  ハードコード表 vs engine (S_cf 由来 V_cf) を全 grid 点で照合。
  check.py / build.py は未実行 (PC 到達不可)。
---

# K8292: CAPS m=4 行 d=2 側8図形は決して侵入しない

K8287 組立候補集合の d=2 側の非侵入図形を全称確定した。
K8289/K8290/K8291 (d=3 側 below 地図) と対をなす「侵入なし」結果で、
残課題① (候補集合十分性) の絞り込み部品: この8図形は d=2 側
below-Φ(5) ティアに一切寄与しない。

## 定理NEVERENTER-D2 (全称)

(2,2), (2,3), (2,4), (3,3), L(2), L(3), L(4), L(5) は
t ≥ 4, w ≥ 4 で常に V < 1 (非 below)。

## 証明の構造 (退出解析 K8289/K8290 との対照)

退出解析が「below ⟺ Num ≥ 0 の根の位置」だったのに対し、非侵入は
「V の全域上界」で足りる:
1. 正規化形はすべて「小さい正の定数 (13..16) − t の負1次係数 ×
   C(N−5,t−k) の和」。負項の深さ k は最深欠損で決まる。
2. 係数が t ≥ 4 で一律非正 (唯一の例外 L(5)(t=4,k=4) は二項係数が
   C(n,0)=1 で u に非依存) → V は w について非増加 → 最悪ケース w=4。
3. t ∈ [4,8] は w=4 の40点を直接評価 (すべて ≤ −38)。
4. t ≥ 9 は二項係数 ≥ 1 から V ≤ bound(t) (1次・傾き負・bound(9) < 0)。
   例: (3,3) bound = 28−4t、L(5) bound = 67−13t。

## d=2 側の残る構造 (観察grade)

侵入図形 ((2,5),(2,6),(3,4),L(6),L(7) 等) の退出時刻は v とともに増大し、
(2,7) v≥5 や L(8) v≥9 では掃引上限 (t≤399) を超える。閉形式は未取得で
次回候補。d=2 側ティア最大の記述には (残課題②) ρ₅ < δ₂ 比較が残る。

## K8287 残課題への接続

- ① 候補集合十分性: d=2 側は「非侵入8図形 (K8292) + 侵入図形」に分解。
  侵入図形のなかでティア最大を与えるのは argmax ファミリー
  {L(j): j≥6} ∪ {(2,5),(2,6),(2,7),(3,3),(3,4),(3,5)} (K8287 観察) で、
  (3,3) は t ≥ 4 で侵入しない (本定理) ので t ≥ 4 では除外できる。
- ④ 組立定理M4: d=1 側公式 (K8287) + d=3 側 below 地図 (K8289/K8290/K8291)
  + d=2 側非侵入リスト (本項目) で部品が揃いつつある。