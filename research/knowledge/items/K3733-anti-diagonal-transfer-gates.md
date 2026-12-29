---
id: K3733
title: 反対角線転写のゲート構造 (lens-free): j=0 単一パイル子が唯一のゲート、値/PURE/FIT 転写の zone 分離
kind: empirical-law + structural
status: verified-in-window
date: 2026-12-29
experiment: research/experiments/cm7-transfer-0200z-20261229/
relations:
  - complements-and-mechanizes K3732 (LAW-D/LAW-F の転写項の機構と zone の精密化)
  - depends_on K3728, K3731 (ライン族 (m,b,1^j) の再帰枠組み・参照行)
  - related K3727
tags: [cm7, fastlane, transfer, gate, single-pile, pure, fit, lens]
---

# K3733: 反対角線転写のゲート分析 (lens-free)

engine pin 447f639d (git blob 447f639ded0c0a9e3857518bf643b5657862094d)。
対象は 2 大パイル + 1 の列 X=(m,b,1^j) (m≥b≥1) のセル H(R,X,z)。
K3732 で観測された「反対角線転写」(m+b=k の行の jm・床が b=1 参照行
(k−1,1,1^j) の値に一致する) の機構を R 帰納で分解した。

## 構造定理 (再帰代数・pinned engine セマンティクス内で証明)

転写 TRANSFER(R,k,j,z) := 「H(R,(m,b,1^j),z) = H(R,(k−1,1,1^j),z) が
m+b=k の全行 (m≥b≥2) で成立」。R に関する帰納法で:

1. **j≥1 ステップは無条件**。(m,b) の子は
   (m−1,b)@j(z), (m,b−1)@j(z) [AD k−1], (m,b)@(j−1)(z+1) [AD k],
   zh(R−1,z−1)。参照行 (k−1,1) の子は (k−2,1)@j(z), (k−1,)@(j−1)(z+1)
   [単一パイル], zh。IH で AD k−1 の 2 子は参照子の値に潰れ、
   z 手は共通なので選択肢の値集合が完全一致する。
2. **j=0 が唯一のゲート**。(m,b) の選択肢は {a, zh}、参照は {a, s, zh}。
   a = H(R−1,(k−2,1),z)、zh = 1^H(R−1,(k−1,1),z−1) (z≥1)、
   **s = H(R−1,(k−1,),z+1) は参照行の b=1 パイル除去で生じる単一パイル子で
   (m,b) 側には対応物がない**。mex({a,zh}∪{s}) ≠ mex({a,zh}) ⟺
   s = mex({a,zh}) (s∈{a,zh} なら mex 不変)。よって IH のもと
   TRANSFER(R,k,0,z) の失敗 ⟺ GATE(R−1,k,z) 失敗。
3. 失敗集合は GATE 失敗の伝播閉包 (規則 (R,k,j,z)→(R+1,k+1,j,z),
   (R+1,k,j+1,z−1), (R+1,k,j,z+1)) に含まれる (必要条件)。

engine の正しい移動セマンティクス (本分析の前提):
パイル x≥2 からの石除去は z 不変、1 パイル除去は z+1、z 手は
1 ^ H(R−1,X,z−1) (XOR 付き)。最初に石除去で z+1 と誤認して 2 種の誤った
ゲート式で失敗し、手検証 (H(3,(2,2),1)=0 vs H(3,(3,1),1)=2) で修正した。

## GATE 失敗の閉形式 (経験法則・広窓 BAD=0)

GATE(R',k,z) := 「s = H(R',(k−1,),z+1) が mex({a,zh}) に等しい」の失敗は:

**失敗 ⟺ [z=0 ∧ R'∈{2,3}] ∨ [z 奇数 ∧ R'=z+1 ∧ z ≤ k−2−[k 偶]]
∨ [k 奇数 ∧ z=k−1 ∧ R'=k]**

検証: k≤40, z≤40, R'≤80 の 122,877 点 BAD=0。

## レンズ座標での帰結 (K3732 zone の精密化)

レンズ t = k+z−R'−1 で見るとゲートは t=k−2 (z 奇数列) または
t∈{k−3,k−4} (z=0) にのみ存在し、伝播は δ=k−t を増やす一方。従って:

- **値転写は δ≤1 (m+b ≤ t+1) で成立**。DELTA 検証: R≤40, k≤26, j≤10,
  z≤26 の 1,753,488 セルで t≥k−1 の失敗 0 (境界 t=k−2 で 15,367 失敗)。
- **PURE 化 (死亡構造) は K3732 zone 全体 δ≤2 (m+b ≤ t+2) で転写**。
  PURE 検証: t=7,11,13,15 (≡3(4)) で zone 内 2,100 チェック BAD=0。
  zone 外は「参照 PURE・(m,b) 生存」で LAW-D 第二分枝と整合。
  → **LAW-D の jm 転写は値転写でなく PURE 転写** (境界 δ=2 で値は
  既に違うが PURE 化パターンは一致)。
- **FIT 床は厳密 zone δ≤1 (m+b ≤ t+1) で転写**。FIT 検証: t=5,9,13,17
  (≡1(4)) で 120 行 BAD=0 (f(m,b)=f(1,k−1)=REF_F)。k=t+2 は第二分枝
  (f=3) に切り替わる → **LAW-F の zone 構造は値転写 zone と正確に一致**。

## CLOSURE (伝播閉包の妥当性)

直.failure 16,901 点すべてがゲート伝播閉包に到達可能 (未説明 0)。
閉包は 35,196 点を予測し過剰予測 18,295 は mex 一致の偶然で説明される
(構造上期待: 閉包は必要条件のみ)。

## 単一パイル安定化 (経験)

S(R,n,z) = H(R,(n,),z) は R ≥ T(n,z) で n mod 2 に安定:
**T(n,z) = n+z (z≤n) / n+[n 奇] (z>n)**。
検証: n≤16, z≤12, R<60 で BAD=0。ゲートの s 項はこの安定値で置き換え
可能な場合が多く、GATE 閉形式の証明への足がかり。

## 検証サマリ (全 BAD=0)

| モード | 範囲 | 規模 |
|---|---|---|
| GATE | k≤40, z≤40, R'≤80 | 122,877 点 |
| DELTA | R≤40, k≤26, j≤10, z≤26 | 1,753,488 セル |
| CLOSURE | 同 DELTA 窓 | 直 16,901 / 閉包 35,196 |
| PURE | t=7,11,13,15, zone δ≤2 | 2,100 チェック |
| FIT | t=5,9,13,17, zone δ≤1 | 120 行 |
| 単一パイル T | n≤16, z≤12, R<60 | 全組み合わせ |

## 次課題

1. GATE 閉形式の証明 (単一パイル T + 2 パイル (k−2,1)/(k−1,1) の安定化則
   から mex を閉じる)。
2. 境界レンズ t=k−2 の値転写失敗の完全地図 (ゲートの z 構造から予測可能)。
3. PURE 転写の構造定理化 (値転写の失敗が PURE 化に伝播しない条件)。

## エピステミック定型

本項は pinned engine model 447f639d 内の有限窓での観測・再帰代数による
構造分解であり、全称定理ではない。11×11 空盤は管轄外 (UNKNOWN 不変)。
verdicts 不消費。adoption-pending scratch。WIN/LOSS 判定は chain-owner 専権。
check.py / build.py 未実行 (PC 到達不可・scheduled task)。
