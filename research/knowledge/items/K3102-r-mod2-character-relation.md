---
id: K3102
title: "**R の正体は character table の mod2 relation**: K3100/K3101 の index2 parity 集合 **R={2,3,4,5,6,7,8,10,11,12,13,14,15,16,17,21,24}** (weight17, complement {0,1,9,18,19,20,22,23}) は、**Σ_{i∈R} χ_i(C) ≡ 0 (mod 2) が全 25 類で成立**する mod2 既約指標関係である。よって subset/multiset scheme lattice の parity 条件 L={v: Σ_{i∈R}v_i≡0 mod2} は subset 固有の偶然ではなく、W(E6) character table の mod2 left nullspace (dim19; rank_F2=6, K3091) に属する関係に由来する。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "the 17-irrep set R is a mod-2 relation among W(E6) irreducible characters: sum_{i in R} chi_i(C) is even for all 25 classes"
- "R lies in the left mod-2 nullspace (dimension 19) of the W(E6) character table; complement has 8 irreps {0,1,9,18,19,20,22,23}"
relations:
- type: extends
  target: K3100
  note: "index2 lattice の parity 集合 R の由来を character table mod2 relation として説明"
- type: extends
  target: K3101
  note: "multiset も同じ R / 同じ index2 格子; R の表現論的意味を解明"
- type: related
  target: K3091
  note: "character table の mod2 left nullspace (dim19, rank6) に R が属する"
- type: related
  target: K3092
  note: "mod2 fixed-point congruence / parity 現象との関連"
- type: related
  target: K3097
  note: "既約指標 χ_i の character table データ"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/R_mod2_character_relation.py
  role: solver
  note: "Σ_{i∈R} χ_i(C) mod2 を全25類で計算; R weight/complement/degrees; rank_F2/left_nullity を確認"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/R_mod2_character_relation.json
  role: data
  note: "R, complement, degrees, sum_R_chi_mod2_per_class all 0, checks all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/R_mod2_character_relation.log
  role: log
  note: "実行ログ: sum mod2/checks"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "RMOD2/* ゲート (追加予定)"
---

## 設定

K3100/K3101 の subset/multiset scheme characters が生成する index2 格子は

    L = { v ∈ Z²⁵ : Σ_{i∈R} v_i ≡ 0 (mod 2) },
    R = {2,3,4,5,6,7,8,10,11,12,13,14,15,16,17,21,24}.

R の意味を character table で調べる。

## 結果 (R_mod2_character_relation.py)

- **Σ_{i∈R} χ_i(C) ≡ 0 (mod 2) が全 25 類 C で成立** (sum_R_chi_mod2_per_class
  は全て 0)。
  - すなわち R は **mod2 の既約指標関係** (character table の left mod2
    nullspace の元)。
  - R の重み 17; complement = **{0,1,9,18,19,20,22,23}** (重み8; degrees 1,1,20,
    60,64,64,81,81)。
  - R の degrees: 6,6,10,15,15,15,15,20,20,24,24,30,30,60,60,80,90。
- character table の mod2 left nullspace は dim **19** (rank_F2=6; K3091) で、
  R はその非零元。
- 従って subset/multiset lattice の parity 条件は subset schemes 固有の偶然ではなく、
  **W(E6) の既約指標の mod2 関係**に由来する。
- 検証: sum_R mod2 all0, weight17/complement8, complement expected, rank_F2 6 /
  left_nullity19, degrees — checks all True。
- 独立 DSH subagent 再計算は未依頼 (lead exact integer; K3091/K3100 と整合)。

## 検証

- ゲート `RMOD2/*` (run.py)、テスト `RMod2CharacterRelationTests`。
- character table は `w_e6_character_table.json`; K3091 の rank/nullity を使用。

## 限界

- R が mod2 relation であることは示したが、なぜこの 17 項の和が選ばれるか
  (他の dim19 の関係との関係、Brauer/decomposition matrix 的解釈) は未解明。
- e_2 2-torsion generator の幾何的意味は未解明。
- 独立検証は未依頼。
