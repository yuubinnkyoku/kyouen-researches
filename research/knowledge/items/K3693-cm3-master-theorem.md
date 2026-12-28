---
id: K3693
title: "c=j−3 MASTER THEOREM — (m,b,1^j) on c=j−3 の全 b≥1 分類の証明: 崩壊構造 (zstar≤6・非σ領域の有限性)・echo/flip/between 例外・境界スライス2則 (三部作の第4ライン、b=1 は c=k−4 rider)"
kind: theorem
status: proved
topics: [grundy, residual-games]
aliases: [c=j-3 master theorem, (m,b,1^j) c=j-3 line, collapse structure, echo double spike, c=k-4 rider]
relations:
- type: extends
  target: K3689
  note: "(m,b,1^j) 族の第4ライン。三部作 (c=j K3687 / c=j−1 K3688 / c=j−2 K3689) は z* が m と共に増えるかシフトするだけで全行 alive だったが、c=j−3 は初めて m について単調減少 (m≥4: zstar=b+8−m−2j−2[j≤1]) し alive/dead が分かれる「崩壊」ライン"
- type: related
  target: K3687
  note: "ケース表の b 非依存性とカバーグリッド検証の手法は K3687/K3688/K3689 と同じ枠組み。ただし c=j−3 は遠方一様補題 F1 (z≥zstar+2 で一様ステップ) と崩壊補題 (定理域 zstar≤6) が新しい要素"
- type: related
  target: K3683
  note: "b=1 インスタンスは (m,1^k) on c=k−4 (k=j+1) = CK3 (c=k−3, K3683) の次のライダーライン。先行 K item なしの新規ラインで、本定理で初めて全称記述された"
artifacts:
- path: research/experiments/cm3-theorem-2035z-20261228/NOTES-cm3thm.md
  role: proof
  note: 定理陈述・7 行形式表・崩壊補題・閉包 (L0)・lex 帰納 (L1)・スライス A/S 則 (L2)・b 非依存ケース表 (L3)・カバーグリッド網羅性 (L4)・遠方一様補題 F1 (L5)・帰納完成 (L6)
- path: research/experiments/cm3-theorem-2035z-20261228/check_cm3.py
  role: verifier
  note: 分類器 (echo/flip/between 例外込み) vs engine。b∈[1,10]×m≤24×j≤10×z≤32 = 70,422 セル + b∈[11,14]×m≤26×j≤11×z≤36 = 25,752 セル + 遠方 b∈[1,2]×z≤50 = 7,854 セル、合計 104,028 セル BAD=0
- path: research/experiments/cm3-theorem-2035z-20261228/prove_cm3.py
  role: verifier
  note: 帰納ステップ検証器 (oracle = 分類器 + スライス A/S 則、R=0 基底処理済み)。グリッド b∈[1,14]×m≤18×j≤10×z≤16 = 29,920 ステップ + 遠方 b∈[1,6]×z≤40 = 16,072 ステップ、合計 46,992 ステップ BAD=0
- path: research/experiments/cm3-theorem-2035z-20261228/prove_slices.py
  role: verifier
  note: 境界スライス2則 (全1族 c=k−5・単トークン c=−4) の自己閉鎖帰納の閉包 666+642 セル + engine 交差 478 セル ALL PASS
- path: research/experiments/cm3-theorem-2035z-20261228/probe_cm3b.py
  role: probe
  note: b=1..5 の全 z≥0 表 (サンドイッチ fit / PURE / ANOMALY 分類)。ANOMALY 行が echo/flip/between に完全対応
- path: research/experiments/cm3-theorem-2035z-20261228/probe_wide.py
  role: probe
  note: 非 σ 行の m 有界性 (崩壊) の直接確認 (b∈{1,2,3}, m≤25, j≤8, z≤30)
- path: research/experiments/cm3-theorem-2035z-20261228/engine.py
  role: code
  note: pin 447f639d (全キット共通 blob)
- path: research/experiments/cm3-theorem-2035z-20261228/output/check_cm3_main.txt
  role: output
  note: 70,422 セル ALL PASS
- path: research/experiments/cm3-theorem-2035z-20261228/output/check_cm3_hi_b.txt
  role: output
  note: b∈[11,14] 25,752 セル ALL PASS
- path: research/experiments/cm3-theorem-2035z-20261228/output/check_cm3_far_z.txt
  role: output
  note: 遠方 z≤50 7,854 セル ALL PASS
- path: research/experiments/cm3-theorem-2035z-20261228/output/prove_cm3_grid.txt
  role: output
  note: 29,920 帰納ステップ ALL PASS
- path: research/experiments/cm3-theorem-2035z-20261228/output/prove_cm3_far.txt
  role: output
  note: 遠方 16,072 帰納ステップ ALL PASS
- path: research/experiments/cm3-theorem-2035z-20261228/output/prove_slices.txt
  role: output
  note: スライス閉包 + engine 交差 ALL PASS
date: 2026-12-28
scope: "engine 再帰 H (pin 447f639d) で定義される Grundy 値関数。族 (m,b,1^j) on c=j−3 の全 b≥1, m≥max(b,2), j≥0, z≥0 (d=j−3+z, R=m+b+2j+z−3)"
evidence: "分類: zstar=(b+4−2j)−|m−4|−2[j≤1∧m≥4]、alive (j≥2: zstar≥0 / j=1: ≥1 / j=0: ≥2)、alive 行は 2@zstar + prefix 1⊕σ + suffix σ + 3 例外 (echo: j≤1∧2≤zstar≤3−j で 2@zstar−2 / flip: j=1∧zstar=1 で z=0 が σ / between: j=0∧zstar=2 で z=1 が σ)、dead は純 σ。証明: lex 帰納 (m+b,j,z) + 崩壊補題 (定理域 zstar≤6) + 境界スライス2則 (全1族 c=k−5・単トークン c=−4、自己閉鎖) + b 非依存ケース表のカバーグリッド機械検証 (46,992 ステップ) + 遠方一様補題 F1。数値照合 104,028 セル ALL PASS"
---

# c=j−3 MASTER THEOREM: (m,b,1^j) on c=j−3

## 主定理

∀ b≥1, m≥max(b,2), j≥0, z≥0:

C_b(m,j,z) := H(m+b+2j+z−3, (m,b,1^j), z)  (対角線 c=d−z=j−3)

σ=(m+b+j) mod 2、zstar=(b+4−2j)−|m−4|−2·[j≤1 ∧ m≥4]。

**alive 判定** (j≥2: zstar≥0 / j=1: zstar≥1 / j=0: zstar≥2)。dead → 純 σ。
**alive 行**: z=zstar → 2、z>zstar → σ、z<zstar → 1⊕σ、ただし:

- **echo** (二重スパイク): j≤1 ∧ 2≤zstar≤3−j → z=zstar−2 もう一つの 2
- **flip**: j=1 ∧ zstar=1 → z=0 は 1⊕σ でなく σ
- **between**: j=0 ∧ zstar=2 → z=1 は 1⊕σ でなく σ

## 主要な発見: 第4ラインは「崩壊」している

三部作 (K3687/88/89) では z* は m について増加・シフトのみで全行 alive。
c=j−3 は初めて **m≥4 で zstar = b+8−m−2j−2[j≤1] と単調減少**、
定理域で **zstar≤6** (崩壊補題)、よって:

1. alive 行は m ≤ b+8−2j−2[j≤1] に有界 — 各 (b,j) の非 σ 内容は有限コア。
2. prefix はたかだか 6 セル、echo/flip/between は zstar∈[0,6]×j∈{0,1} に局在。
3. 新現象: echo 二重スパイク、prefix パリティ反転の j≤1 局在 (eps 項)、flip、between。

**b=1 インスタンスは c=k−4 ライダー** ((m,1^k) on c=k−4、k=j+1、
k≥3 で zstar=7−2k−|m−4|): CK3 (K3683, c=k−3) の次のライダーラインで、
先行 K item なしの新規ライン。

## 証明の骨子

1. **閉包**: A (m−1、m=b は再ソート)・D (b−1)・B (j−1, z+1: 同線タイプ
   自己相似)・C (z−1)。族外の子は 2 つのみ: 全 1 族 (1^{j+2}) ((2,1,j) の
   A 子、スライス c=k−5) と単トークン (m,) ((m,1,0) の B 子、スライス c=−4)。
2. **lex 帰納** (m+b, j, z)、R=0 基底は (1,2,0,0) のみ (claim 0)。
3. **スライス 2 則** (自己閉鎖帰納、独立証明): 全 1 族 c=k−5
   (k≥3: k%2、k=2: 2@z=2、k=1: 0@3/2@4/1@≥5)、単トークン c=−4
   (m≥5: m%2、m=4: 2@{1,3}、m=3: 2@{2,4}/1@≥5、m=2: 2@3)。
4. **b 非依存ケース表**: 子の zstar シフト (A: m≥5 +1 / m=4 −1+2[j≤1] /
   m≤3 −1、D: −1、B: j≥3 +2 / j=2 +2−2[m≥4] / j=1 +2) と σ フリップ
   (A/D/B: 1⊕σ) はすべて b 非依存。
5. **カバーグリッド**: b∈[1,14]×m≤18×j≤10×z≤16 の 29,920 帰納ステップ
   (mex(子の oracle 値)==claim) ALL PASS。m≤4 は全 b を直接網羅、
   m≥5 は (j 型, zstar≤6, σ パリティ) の全組合せを b 自由度で実現。
6. **遠方一様補題 F1**: z≥zstar+2 では 4 子すべて子行の suffix-or-dead
   で値 1⊕σ、mex{1⊕σ}=σ=claim (b 非依存)。崩壊補題より z≥8 を束ね、
   グリッド z≤16 と合わせ全 z を被覆。遠方 16,072 ステップで独立確認。

## 数値検証 (すべて ALL PASS)

- claim vs engine: **104,028 セル** (70,422 + 25,752 + 遠方 7,854) BAD=0。
- 帰納ステップ: **46,992 ステップ** (29,920 + 16,072) BAD=0。
- スライス閉包 + engine 交差: 1,786 セル BAD=0。

## 4 ライン体制

| ライン | 定理 | z* の m 依存 | 例外 | b=1 |
|---|---|---|---|---|
| c=j | K3687 | +1 (−2j) | ゼロ | BMK (K3684) |
| c=j−1 | K3688 | −1 (j 非依存) | ゼロ | GU (K3686) |
| c=j−2 | K3689 | +1 (j=0 のみシフト) | 3/b (普遍) | CK3 (K3683) |
| c=j−3 | **K3693** | **−1 (崩壊, zstar≤6)** | echo/flip/between (j≤1) | **c=k−4 rider (新規)** |

(m,b,1^j) 族の 4 ラインが b≥1 全般で完全記述された。次の自然な問い:
c=j−4 で崩壊がさらに進むか (非 σ 領域の消滅・純パリティ化)。

## エピステミック定型文

11×11 は範囲外。verdicts は消費しない、全 row は adoption-pending scratch、
WIN/LOSS 判定は chain-owner 専権、check.py / build.py は未実行 (PC 到達不可、
scheduled task)。本定理の検証は engine 再帰 H (pin 447f639d) の数値照合と
補題体系 (NOTES-cm3thm.md L0–L6) のみ。
