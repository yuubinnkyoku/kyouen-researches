---
id: K3699
title: "c=j−4 MASTER THEOREM — (m,b,1^j) on c=j−4 の全 b≥1 分類の証明: alive しきい値 law ≥ max(0,3−j)・anomaly は (j,law) 6 ペアで b 非依存・m≤3 有限コア 15 行・深部代数 3 補題 (第5ライン、b=1 は c=k−5 rider)"
kind: theorem
status: proved
topics: [grundy, residual-games]
aliases: [c=j-4 master theorem, (m,b,1^j) c=j-4 line, alive threshold law >= max(0,3-j), anomaly pairs (j,law), deep-FIT algebra, c=k-5 rider]
relations:
- type: extends
  target: K3696
  note: "K3696 の予想 (明示分類器、205,779 セル有限照合) を全称定理に昇格。分類の内容はそのまま (alive しきい値・anomaly 6 ペア・FIT サンドイッチ・m≤3 コア)、本定理で帰納プログラム L0–L6 を完走させ証明完了"
- type: related
  target: K3695
  note: "境界スラ�ス A6 (全1族 on c=k−6) と S5 (単トークン on c=−5) は族外子の値の供給源として oracle に必須。K3695 が全称定理であることが本証明の前提"
- type: related
  target: K3693
  note: "証明の枠組み (lex 帰納 + 閉包 + b 非依存ケース表 + カバーグリッド + 遠方一様) は cm3 と同じ。cm4 で新しい要素: 2 レジーム則 (j≤3/j≥3) の下での B 子の law シフト (j 偶 +2/奇 +0)、anomaly の (j,law) 幾何、深部代数 3 補題 (deep-FIT law≥6 / deep-dead law≤−7 / core-tail j≥6)、j≥4 の j 一様性"
- type: related
  target: K3697
  note: "c=j−5 ラ㪤ン (第6ラ㪤ン) の経験的探索 (崩壊構造の確認)。本定理で確定した c=j−4 の次の対角線であり、cm5 の境界スラ㪤ス・fit 則の検証は本定理の枠組みの延長線上にある"
- type: related
  target: K3698
  note: "並走レーンが K3698 を c=j−5 境界スラ㪤ス (A7/S6) の全称定理に使用したため、本 item は K3699 に再採番 (K3697 も並走の c=j−5 探索が使用済み)"

artifacts:
- path: research/experiments/cm4-master-2110z-20261228/NOTES-cm4thm.md
  role: proof
  note: 定理陈述・閉包 (L0)・lex 帰納 (L1)・R=0 基底 (L2)・b 一様性 (L3)・MAIN グリッド (L4)・遠方グリッド + z-cap 補題 (L5)㏻深部代数 3 補題 + j 一様性 (L6)・被覆表・帰納完成
- path: research/experiments/cm4-master-2110z-20261228/prove_cm4.py
  role: verifier
  note: 帰納ステップ検証器 (oracle = K3696 分類器 + K3695 スライス)。base 3 + MAIN 40,476 + far 73,664 + core-far 9,221 + jlow-far 45,960 + translation 29,328 + deep algebra 196 = 198,648 チェック ALL PASS BAD=0
- path: research/experiments/cm4-master-2110z-20261228/engine.py
  role: code
  note: pin 447f639d (全キット共通 blob)
- path: research/experiments/cm4-master-2110z-20261228/MANIFEST-sha256
  role: manifest
- path: research/experiments/cm4-master-2110z-20261228/output/prove_cm4.txt
  role: output
  note: 全 7 セクション ALL PASS
date: 2026-12-28
scope: "engine 再帰 H (pin 447f639d) で定義される Grundy 値関数。族 (m,b,1^j) on c=j−4 の全 b≥1, m≥max(b,2), j≥0, z≥0 (R=m+b+2j+z−4)"
evidence: "分類: d=m−b、σ=(m+b+j)%2、law=d−1−2⌊j/2⌋ (j≤3) / d−2j+3 (j≥3)。m≥4: alive iff law≥max(0,3−j)、anomaly は (j,law) 6 ペア (j≤2 ∧ 3−j≤law≤4−j: (0,3) D13, (0,4) T024, (1,2) D02, (1,3) D13, (2,1) S1, (2,2) D02、b 非依存)、他 alive はサンドオ���チ 2@law + prefix 1⊕σ + suffix σ、dead は純 σ。m≤3: 15 特殊行コア + 残り純 σ。証明: lex 帰納 (m+b,j,z) + R=0 基底 + b 一様性 (σ=(d+j)%2 は b 非依存、コア子は m=4 親のみ) + MAIN 40,476 ステップ + 遠方 3 グリッド 129,845 ステップ + 深部代数 (deep-FIT law≥6 の 5 z-ケース、deep-dead law≤−7、core-tail j≥6) + j≥4 一様性 + z-cap 接尾一様。機械検証 198,648 チェック ALL PASS"
---

# c=j−4 MASTER THEOREM: (m,b,1^j) on c=j−4

## 主定理

∀ b≥1, m≥max(b,2), j≥0, z≥0:

  C_b(m,j,z) = H(m+b+2j+z−4, (m,b,1^j), z)   (c=j−4)

σ=(m+b+j)%2、d=m−b、law=d−1−2⌊j/2⌋ (j≤3) / d−2j+3 (j≥3) として:

1. **alive しきい値** (m≥4): alive ⟺ law ≥ max(0, 3−j)。dead 行は純 σ。
2. **anomaly** (m≥4): j≤2 ∧ 3−j≤law≤4−j の 6 ペア (b 非依存):
   (0,3) D13・(0,4) T024・(1,2) D02・(1,3) D13・(2,1) S1・(2,2) D02。
3. **FIT** (m≥4): 他の alive 行は純サンドイッチ 2@law・prefix 1⊕σ・suffix σ。
4. **m≤3 有限コア**: 15 特殊行 + 残り純 σ。

## 証明 (L0–L6、詳細は NOTES-cm4thm.md)

- **L0 閉包**: 族外子は (1,2) の A 子 → A6 スライス (K3695) と
  b=1∧j=0 の B 子 → S5 スライス (K3695) のみ。oracle は健全。
- **L1 lex 帰納** (m+b, j, z)、**L2** R=0 基底 3 セル。
- **L3 b 一様性**: σ=(d+j)%2 は b 非依存。m≥5 の方程式は
  (d,j,z,b-class) のみ。b∈{1,2} が全 b を代表、m=4 は b≤3、ダブルは (5,5)。
- **L4 MAIN** 40,476 ステップ (b≤14×m≤18×j≤10×z≤22) BAD=0。
- **L5 遠方** far 73,664 (j≥4, law∈[−6,120]) + jlow-far 45,960 (j≤3,
  law∈[−4,120]) + core-far 9,221 (j≤40) BAD=0 + z-cap 接尾一様補題。
- **L6 深部代数**: (i) deep-FIT law≥6 (5 z-ケース × σ × b-case 4 種 ×
  B-shift、196 チェック)、(ii) deep-dead j≥4 law≤−7、(iii) core-tail
  j≥6、(iv) j≥4 一様性。残る無限帯をすべて閉鎖。

計 198,648 チェック ALL PASS / BAD=0 → 帰納完走、全称定理。∎

## 発見経路

K3694 (経験的観察) → K3695 (境界スライス 2 定理、oracle が揃う) →
K3696 (明示分類器予想、第 1 仮説 law≥0→FIT の 53 BAD 失敗からしきい値を
発見) → 本定理。translation check は最初 law=5 で 4 BAD (T024 anomaly 帯に
A 子が触れる正しい失敗) を出し、不変性の発動下限 law≥6 = 深部代数の
前提と一致したことで深部領域の境界を確定した。

## 意義

(m,b,1^j) 族の第 5 ライン (c=j K3687 / j−1 K3688 / j−2 K3689 / j−3 K3693 に
続き)。b=1 インスタンスは (m,1^{k−1}) on c=k−5 = **c=k−5 rider** の初の
全称記述。c=j−3 (cm3) で発見された alive しきい値の j 依存緩和構造が
2 レジーム則の下でも同一構造で再現され、anomaly の (j,law) 幾何
(6 ペア・b 非依存) と m≤3 有限コアが証明付きで確定した。

## エピステゟック定型文

本 item は全称定理 (証明付き、L0–L6)。検証コードの正しさは engine pin
447f639d の再帰定義に対する照合に依存する。11×11 は範囲外・UNKNOWN。
verdicts は消費しない、全 row は adoption-pending scratch、WIN/LOSS 判定は
chain-owner 専権、check.py / build.py は未実行 (PC 到達不可、scheduled
task)。
