---
id: K3721
title: "T_s (s 奇) 偶数行の完全法則 (waterfall): 偶数行 m∈[2,s+1] は 2 つの mod 4 クラス (E/F: m≡s+1、top m=s+1 / misfire: m≡s−1、top m=s−1) に分かれ、行 m は top 行と等しく例外列 Exc(m)={(s−3−m)/2, (s−3−m)/2−2, ...} のみ相違 (ペア (m,m+4) の相違列はちょうど j*=(s−3−m)/2)。例外列の値は m 非依存の ECHO(s−1−j+[j 奇],0)。これにより T_s 全行 (odd collapse + 偶数 waterfall + FIT) が経験法則として完結"
kind: empirical-law
status: holdout-verified
topics: [grundy, residual-games]
aliases: [even-row waterfall law, T_s even rows, exception columns, class-top degeneracy, m-independent exception values]
relations:
- type: extends
  target: K3720
  note: "K3720 §7 の偶数行近似縮退を完全法則化: 近似ではなく例外列の位置・値まで特定。T_s (s 奇) の全行分類が完結 (odd m≤s は collapse で証明済み oracle 行、偶数 m≤s+1 は本項、m≥s+2 は FIT 行)"
- type: related
  target: K3717
  note: "auxiliary (Q LOSS ⇒ A 子 WIN、吸収補題の帰納に必要) の A 子は T_{s'}(e,j,z) (e 偶数 ≤ s'−1) の偶数行。本法則により auxiliary は証明済み oracle 行とのパターン照合に帰着"
- type: related
  target: K3718
  note: "b=1 行 (T_{t+1}) の偶数行の正体。K3718 の misfire / E-F 行型の一般 s 版"
artifacts:
- path: research/experiments/cm7-twovalue-2230z-20261228/NOTES-twovalue.md
  role: notes
  note: §9 に偶数行 waterfall 法則の全文 (K3720 NOTES と共用)
- path: research/experiments/cm7-twovalue-2230z-20261228/verify_even_rows.py
  role: verification
  note: 偶数行完全法則の検証器。s=9..17 in-sample、s=19,21 純ホールドアウト、計 1,008 セル BAD=0
- path: research/experiments/cm7-twovalue-2230z-20261228/output/verify_even_rows.txt
  role: output
  note: 検証ログ (ALL PASS)
---

# T_s 偶数行の完全法則 (waterfall)

## 法則 (s 奇、偶数 m ∈ [2, s+1])

クラス: m ≡ s+1 (mod 4) → E/F クラス (top = s+1)、
m ≡ s−1 (mod 4) → misfire クラス (top = s−1)。

行 T_s(m, j, ·) の値:
- j ∈ Exc(m) = {(s−3−m)/2, (s−3−m)/2−2, ...} ∩ [1,∞) のとき:
  **ECHO(s−1−j+[j 奇], 0)** (m 非依存。E/F クラスは偶数 j で
  h=s−1−j、misfire クラスは奇数 j で h=s−j)。
- それ以外はクラス top 行と同一:
  - E/F top (j_max=s): j ≤ s で奇数 j は ECHO((s−1)−2⌊(j−1)/2⌋, 0)、
    偶数 j は FIT((s−1)−2⌊(j−1)/2⌋, 0)。j > s は PURE (m+j)%2。
  - misfire top (j_max=s−1): j ≤ s−1 で奇数 j は PURE(1)、
    偶数 j は ECHO((s−1)−2⌊(j+1)/2⌋, 0)。j > s−1 は PURE。

ペア版: 行 m と m+4 (同一クラス) の相違列はちょうど
{j*} (j*=(s−3−m)/2 ≥ 1 のとき)、m ≥ s−3 では完全同一
(T_s(s−3)==T_s(s+1)、misfire (s−5)==(s−1) を除く j=1)。

## 意義

- K3720 の偶数行「近似縮退」が完全法則になった。T_s (s 奇) の
  全行が経験法則として完結: odd m ≤ s = 証明済み A_{s+1} oracle
  (collapse)、偶数 m ≤ s+1 = 本法則、m ≥ s+2 = FIT 行。
- 吸収補題 (K3720 §5) の帰納に必要な auxiliary の A 子は
  T_{s'} の偶数行そのもの。本法則により auxiliary は証明済み
  oracle 行 (K3717) とのパターン照合に帰着する。
- 残る構造: 偶数行法則自身の帰納証明は子で even-s T_{s'+1} の
  左部行 (m ≤ s+1、未法則化) を必要とする (相互帰納)。

## エピステミック状態

経験的・ホールドアウト検証済み (s=9..17 で法則を固定し
s=19, 21 で純ホールドアウト、計 1,008 セル BAD=0、
engine pin 447f639d)。全称主張はしない。

## 次課題

- auxiliary のパターン照合 (oracle 行 LOSS セル vs 偶数行 WIN
  領域の記号検証)。
- even-s T の左部行 (m ≤ s+1) の法則化 (相互帰納の相手側)。

## Corrigendum (K3727、2026-12-29)

例外列族 Exc(m) の下限は ∩[1,∞) でなく **∩[0,∞)** が正しい。
E/F クラス (m≡s+1 (mod 4)) の m≤s−3 では (s−3−m)/2 が偶数のため
j=0 に到達し、**j=0 も例外列、値は ECHO(s−1,0)**。旧公式の j=0
外挿 FIT(s+1,0) は両帯 (ρ≥0・ρ<0) で誤り (verify_joint.py グリッドで
808 セル不一致、s ごとの手数えと一致)。misfire クラスは (s−3−m)/2 が
常に奇数で j=0 例外を持たず、top 行 m=s+1 も例外なし — 両者は旧公式
どおり。本項の検証グリッドは j≥1 で j=0 が未被覆だったためこの誤りが
検出されなかった。**j≥1 の本項の結果はすべて不変**。
詳細・合同 R 帰納への統合は K3727。
