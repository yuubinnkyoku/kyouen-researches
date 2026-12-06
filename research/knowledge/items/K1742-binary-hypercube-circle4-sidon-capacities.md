---
id: K1742
title: 二値超立方体の共円4点ゲームは共面4点ゲームと一致し、Z^d-Sidon集合と特徴づけられる（a(5)=12、a(6)=15）
kind: proposition
status: proved
topics: [circle-4, hypercube, sidon, capacity, higher-dimension]
aliases: [binary hypercube circle-4 equals coplanar-4, circle-4 Sidon characterization, a(5)=12, a(6)=15]
relations:
- type: depends_on
  target: K0545
  note: {0,1}^d の共面4点組の長方形構造と計数公式 R_d=2^(d-3)(3^d-2^(d+1)+1) を引用する（橋渡しの⇐方向）
- type: related
  target: K0713
  note: 中点定理（対和一致⟺長方形）が命題Dの実体。Sidon/B_2 の枠組みと容量計算への応用が新規
- type: related
  target: K0526
  note: a(3)=5 の既知値が独立再計算で一致（較正）
- type: related
  target: K0714
  note: a(4)=7 の既知値が独立再計算で一致（較正）
- type: related
  target: K0546
  note: d=5 の6点共超平面版（最大7）とは別ゲーム。a(5)=12 は共円/共面4点版として新規
- type: related
  target: K0828
  note: 1次元Sidonを円柱ゲームの高さ集合に使用。本項目は盤点集合全体のZ^d-Sidon性で独立
- type: related
  target: K0504
  note: 変種対照表の「d次元・共円または共線（4点版）」行の理論的基礎
- type: related
  target: K1748
  note: 本項目の繰越課題 a(6) を解決（a(6)=15・2系統の独立完全探索）。分割上界 a(d+1)≤2a(d) と
    a(7)∈[24,30]・a(8)∈[32,60] の区間更新も K1748
artifacts:
- path: research/experiments/dimensional-circle-kyouen-20261206/README.md
  role: proof-note
  note: 命題C/Dの証明、a(d)表、機械検証の説明
- path: research/experiments/dimensional-circle-kyouen-20261206/scripts/hypercube_theorem_check.js
  role: verifier
  note: 命題Cの円幾何直接判定（外心連立系の小行列式）と長方形判定の二系統全数照合 d=1..6
- path: research/experiments/dimensional-circle-kyouen-20261206/scripts/sidon_bb.js
  role: code
  note: 命題Dによる差分クラス完全B&B（a(d)の計算）
- path: research/experiments/dimensional-circle-kyouen-20261206/scripts/verify_independent.py
  role: verifier
  note: Python/Fraction独立検証器 V1-V9（V1: 命題Cのd次元rank/minor方式再検証、V2: a(d)総当たり、V3: witness対和検証）
- path: research/experiments/dimensional-circle-kyouen-20261206/output/hypercube_theorem_check_d1_6.json
  role: data
  note: 命題Cの機械検証結果（d=1..6全PASS、長方形数1,12,100,720,4816が閉形式と一致）
- path: research/experiments/dimensional-circle-kyouen-20261206/output/sidon_bb_d5.json
  role: data
  note: a(5)=12の厳密計算とwitness
- path: research/log/2026-12-06-dimensional-circle-kyouen.md
  role: log
  note: 新規性確認・実施内容・限界の記録
scope: >-
  平面共円ゲームの高次元一般化（禁止=4相異点が同一円周上または同一直線上）のうち、
  盤が二値超立方体 {0,1}^d の場合の理論。命題C（共円⟺共面、全d）と命題D（Sidon特徴づけ、
  全d）は全称証明。a(d) は d≤6 で厳密（a(6)=15 は K1748・d=7 は [24,30]・d=8 は [32,60] で未確定）。
---

## 命題

共円4点ゲーム（禁止 = 4相異点が同一円周上 or 同一直線上）を二値超立方体
{0,1}^d（d≥1）でプレイする。容量を a(d) とする。

1. **命題C（橋渡し、全称）**: {0,1}^d の4相異点について共円または共線 ⟺ 共面。
   よって二値超立方体上の共円4点ゲームと共面4点ゲームは同一のゲームであり、
   既存の共面レーンの全成果が共円版にそのまま移る。
2. **命題D（Sidon特徴づけ、全称）**: S ⊆ {0,1}^d が共円4点に対して安全
   ⟺ S が Z^d の Sidon (B_2) 集合（相異なる2点対の整数和 p_i+p_j がすべて相異なる）。
3. **計数上界（全称）**: |S|(|S|−1) ≤ 3^d − 1。d=1,2,3 では a(d) が上界と一致。
4. **a(d) の値**: a(1)=2, a(2)=3, a(3)=5, a(4)=7, **a(5)=12**, **a(6)=15**
   （有限完全探索で厳密。a(6) は K1748 で2系統の独立完全探索により決定）。
   a(7) ∈ [24,30]、a(8) ∈ [32,60]（K1748・下界は検証済みwitness、上界は分割上界 a(d+1)≤2a(d)）。

## 証明

命題C: (⇒) 円は平面上に載るので共円4点は共面、直線も同様。(⇐) 共面4点は
K0545（全称証明済み）により互いに素な非空座標集合を反転して得られる長方形
{v, v+a, v+b, v+a+b}（a·b=0, a,b≠0）に限るが、長方形の4頂点は対角線交点を
中心とする円に載る。系として {0,1}^d に共線4点組は存在しない（3相異点が共線
なら中点座標が端点座標の平均で {0,1} 値になり得ない）。

命題D: (⇐) 対和の等しい2対は4相異点の平行四辺形をなす。{0,1}^d 内の平行四辺形
{v, v+a, v+b, v+a+b} で supp(a)∩supp(b)≠∅ なら4点のどこかの座標が {0,1} から
はみ出す（a_i, b_i の符号で場合分け）ので、実際には a·b=0 の長方形であり、
命題Cにより禁止。(⇒) 禁止4点組は命題Cにより長方形で、対角対の対和が一致する。

計数上界: 対差 p_i−p_j のクラスは {−1,0,1}^d∖{0} の符号商で (3^d−1)/2 個。
Sidon 集合の全対差は相異なるので |S|(|S|−1)/2 ≤ (3^d−1)/2。

a(d): 命題Dにより幾何判定なしの差分クラス完全B&Bで計算。d≤5 は完全探索で
厳密（witness: d=5 は {0,1,6,10,13,15,19,20,23,25,26,28} の整数エンコード）。
d=1..4 の値は K0526/K0714 の既知値（共面版）と一致し、命題Cの較正になる。
a(6)=15 は K1748 により、xor平行移動+最小重み枝分かれ+軌道代表の対称性簡約を用いた
差分クラスB&B（82,734,809ノード）と two-half 分解（S_5標準形B 11,312個・182,845,523ノード）
の2系統独立の完全探索で決定（16点Sidon集合は存在しない）。

## 根拠と限界

- 命題C/Dと計数上界は全称証明（本文の証明 + K0545 に依存）。
- 命題Cは d=1..6 で全4点組（d=6 は C(64,4)=635376 組）を円幾何の直接判定
  （外心連立系 2c·u_i = |p_i|²−|p_1|² の可解性、3×(d+1) 拡大行列の小行列式）と
  長方形判定の二系統で機械照合（不一致0）、長方形数が K0545 の閉形式
  R_d と一致。Python/Fraction の独立実装（V1, V2, V3）でも再検証。
- a(d) の d≤5 は完全探索（有限完全列挙）+ 独立検証。d=6 は K1748 により 15 に確定
  （2系統の独立完全探索 + Python独立検証バッテリ V1-V8 + 決定性記録）。
- 命題C/Dは二値超立方体限定。{0,1,2}^d では3点共線が存在し、対和一致の
  平行四辺形も長方形とは限らないため命題Dは不成立。
