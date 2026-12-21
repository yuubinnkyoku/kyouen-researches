---
id: K1977
title: "E2初のneither-side点: pos(89,17)（quartet分岐・C=72=2³·3²）のbox内整数点 (±55,±219) の4点は C∤(r+3w) ∧ C∤(r−3w) を満たす（s⁺=384, s⁻=54: 8|s⁺ ∧ 9|s⁻ および鏡映向き 8|s⁻ ∧ 9|s⁺ の両分割が実現、T4の複数被覆単位機構の直接実例）。K1974次課題「一般分岐でのneither-side点の存在」に肯定的解答。軌道はneither定数（unit ±6 step、対角合同厳密、T5）。w=55 は二次合同類 mod 1513 [55,123,1390,1458] の最小類。census 4点（both有効・Q軌道 C₀=12|w,r）と合わせ in-box 8点で、main-only/flip-only は box内に存在しない。二次合同類による110分岐box内全列挙（スキップ0）で他の全分岐（原理可能101分岐を含む）のbox内neitherは0"
kind: computation
status: computed
topics: [circle-4, branch-structure, master-equation, flip-dichotomy, quartet, census]
aliases: [first neither-side points, pos(89,17) neither orbit, split covering 8 and 9, neither orbit constancy]
relations:
- type: verifies
  target: K1975
  note: T4のneither構造障害（被覆単位≥2で分割被覆）が実例で実現することを確認。T5軌道不変性をneither軌道で直接検証（±6 step 1586点検査の一部）
- type: extends
  target: K1974
  note: K1974次課題「一般分岐でのneither-side点（C∤(r+3w) ∧ C∤(r−3w)）の存在: census行は定義上main有効だが、分岐方程式の解で両側無効のものがあるか（分岐Cでは不可能、一般は未解決）」に肯定的解答: pos(89,17)に存在。K1974系2のneg(5,4)不可能性はT2の特例（K1975）
- type: related
  target: K1957
  note: pos(89,17)はquartet Q=72対の分岐（K1976の19分岐表でもquartetタグ）。Q軌道（both）とneither軌道が同一分岐で共存する最初の例
- type: related
  target: K1946
  note: K1946掃引ではpos(17,89)はINFEASIBLE（est. candidates 7.27e+117）でcensus-range orbitsのみ列挙、neither軌道は不可視だった。二次合同類による全列挙が初めて検出（w=55は類residueそのもの）
artifacts:
- path: research/experiments/e2-split-flip-20261209/scripts/e2_split_flip.js
  role: verifier
  note: S10（類法box内全列挙+neither探索）+S10b（neither軌道ウォーク: neither定数・対角合同・on-branch検査）。15396アサーション TOTAL_BAD=0、2回実行byte-identical
- path: research/experiments/e2-split-flip-20261209/output/run1.log
  role: log
  note: NEITHER POINTS FOUND セクションに4点のs⁺/s⁻値、S10bに軌道検証
- path: research/experiments/e2-split-flip-20261209/README.md
  role: derivation-record
---

# pos(89,17) の neither-side 点（K1977）

## 発見

pos(89,17): p=89, q=17, pq=1513, C=|p−q|=72=2³·3²、ラベル形
23985·w² − 1513·r² = −10368。box |w| ≤ 33073696, |r| ≤ 44000000 内の
分岐方程式の整数点は8点: census 4点（both有効）と **neither 4点 (±55,±219)**。

| 点 | s⁺=r+3w | s⁻=r−3w | 72|s⁺? | 72|s⁻? |
|---|---|---|---|---|
| (55,219) | 384 = 2⁷·3 | 54 = 2·3³ | 否 (60余) | 否 (54) |
| (55,−219) | −54 | −384 | 否 | 否 |
| (−55,219) | 54 | 384 | 否 | 否 |
| (−55,−219) | −384 | −54 | 否 | 否 |

T1検算: pq(r²−9w²) = 1513·(47961−27225) = 1513·20736 = 31373568 =
2·72²·(55²+1) = 10368·3026 ✓。

## T4機構の直接実現（分割被覆）

C = 72 = 2³·3² は被覆単位2つ（8 と 9）。T2/T3より 8 は片側、9 は片側を
完全に被覆するが、(55,219) では **8|s⁺=384（v₂=7≥3）かつ 9|s⁻=54（v₃=3≥2）**
で単位が両側に分割: 72|s⁺ でも 72|s⁻ でもない。鏡像 (−55,219) は逆分割
（8|s⁻=384, 9|s⁺=54）。4点で両分割向き×両符号が実現。

- v₂(s⁺s⁻) = v₂(384·54) = v₂(20736) = 8: T3精確式
  1 + 2·3 + v₂(3026) − v₂(1513) = 1+6+1−0 = 8 ✓
- v₃(s⁺s⁻) = 4: T2式 2·2 + v₃(3026) − v₃(1513) = 4+0+0 ✓

## 軌道構造（T5検証）

K1946掃引のunit（ラベル形、g=1）で ±6 step ウォーク: 軌道は
**neither定数**、対角合同 s± ≡ λ±^k·s±₀ (mod 72) 厳密。in-boxでは
2軌道（up to sign）: N1 = ±(55,219), N2 = ±(55,−219)（rフリップで異なる軌道）。
w=55 は分岐の二次合同類 mod 1513 = [55,123,1390,1458] の最小類で、
neither点は軌道の最小点（unit適用で |w| は単調増大）。

## censusとの関係

census 4点は both 有効（C₀=12 | w,r の Q軌道、K1976）。neither 4点は
C₀ ∤ w（55 mod 12 = 7）で非Q軌道。pos(89,17) はフリップ全有効19分岐
（census行すべてflip有効）でありながら box内にneither軌道を持つ:
census（main有効点の世界）からは原理的に見えない。

## 完全性の範囲

- box内: 110分岐すべてを二次合同類で全列挙（類法107 + unitウォーク2 + 約数対1、
  スキップ0）。neither は pos(89,17) の4点のみ、他109分岐（原理可能101を含む）は0。
- box外: 未探索。原理可能102分岐の box外neither軌道の有無は open。
- K1946掃引（窓 |w| < 1.376e+120 だが est. 7.27e+117 で INFEASIBLE）には
  より大きなneither点が存在するはず（unit適用で無限に増大）。

## エピステミック状態

- 発見自体は有限計算（computed）: 4点のneither性は機械検証+手計算確認。
- T4機構との整合は理論的必然（C=72は複数被覆単位）で、発見はT4の実現例。
- check.py/build.py 未実行（repo checkoutなし・パソコン到達不可・慣例開示）。

## 次の課題

- 原理可能101分岐の box外・窓内のneither軌道探索（類法の w-範囲拡張で
  コストは w_max/1513 比例。neg(25,13) C=38=2·19、pos(37,1) C=36=4·9 が
  小さいCの候補）。
- neither軌道のゲーム的意味: neither点は4点円再構成もそのflipも整数を与えない。
  (d1,d2)平面上の「幽霻円」として幾何学的実体があるか。
- C=72の分割被覆が実現する算術的条件の一般化（どの (p,q) が neither を持つか）。
