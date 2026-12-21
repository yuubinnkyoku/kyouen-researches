---
id: K1873
title: branch cap−1 プロファイル完全分類定理（全称）— branch 予算値の 1 つ下 T = 2b+2m−4 における feasible 行プロファイルは 3 ≤ m ≤ b+1 でちょうど 3 つ Q1 (0, 2m−3, 2b−2m+2, 1)（Sum2 = U・空行 1 つ）・Q2 (0, 2m−4, 2b−2m+4, 0)（Sum2 = U−1）・Q3 (1, 2m−6, 2b−2m+5, 0)（Sum2 = U・3点行 1 つ）・m = 2 は Q1/Q2 の 2 つ・m = b+2 では {Q2, Q3} が K1869 の gen + full-cover と一致（branch と線形の分類が境界で接合・2b+2m−4 = 3b+m−2 = 4b）・m ≥ b+3 は 0 個・b=1..15 機械検証 PASS
kind: proposition
status: proved
topics: [circle-4, 3d-box, capacity, budget-theorem, row-profile, sum2, necessary-conditions, warm-start]
aliases: [branch cap minus 1 profile classification, regime 1 intermediate target profiles, branch-linear gluing theorem]
relations:
- type: depends_on
  target: K1759
  note: 行サイズ ≤ 3（プロファイル空間の定義に必要）
- type: depends_on
  target: K1848
  note: 全行 Sum2 pairwise disjoint ⊆ [1, 2m−3]（予算 U = 2m−3 の根拠）
- type: depends_on
  target: K1755
  note: branch 分支 T = 2b+2m−3。本定理はその 1 下 T = 2b+2m−4 のプロファイル空間を決定
- type: extends
  target: K1870
  note: cap−1 の 5 分類定理 (線形領域 m ≥ b+2) の branch 補完。線形側は 5 プロファイル (full-cover 2 形態) に対し branch 側は 3 プロファイル (Sum2-perfect 2 形態)
- type: extends
  target: K1872
  note: branch cap 一意分類の cap−1 版。m = b+2 で Q2/Q3 が K1869 の gen/full-cover に一致することにより、branch 分類 (K1872/K1873) と線形分類 (K1869/K1870) が T = 4b・m = b+2 の単一セルで接合する
artifacts:
- path: research/experiments/dimcirc-b7-round10-20261207/scripts/verify_branch_profile_thm.py
  role: code
  note: 独立機械検証器 (cap と cap−1 の両 T 値・m=b+2 接合検査内蔵)
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/verify_branch_profile_thm.json
  role: verifier
  note: 検証結果 (cells_checked=390・mismatches=0・gluing_m_equals_b_plus_2=true 15/15・verdict=PASS)
- path: research/log/2026-12-08-dimcirc-round30-b7-m15-decided-handover-hunt.md
  role: log
  note: 発見経緯 (K1872 と同一セッション・キー恒等式の σ 側の自由度解析)
scope: >-
  共円4点ゲームの 3D 箱 B(2,b,m) の容量研究における行プロファイル分類
  の全称定理 (K1870 の branch 補完)。branch 予算値の 1 つ下
  T = 2b+2m−4 における必要条件 feasible プロファイルの完全決定。
  一般域 3 ≤ m ≤ b+1 ではちょうど 3 プロファイルで Sum2-perfect は
  空行 1 つ (Q1) と 3点行 1 つ (Q3) の 2 形態。m = b+2 では
  Q2/Q3 が K1869 の gen/full-cover そのものになり、branch 分類と
  線形分類が境界セル T = 4b で接合する (2b+2m−4 = 3b+m−2)。
---

## 命題（branch cap−1 プロファイル完全分類定理）

b ≥ 1・m ≥ 2 とし、T = 2b+2m−4（branch 予算値の 1 下）・U = 2m−3・
R = 2b。(i) 3n3+2n2+n1 = T・(ii) 3n3+n2 ≤ U・(iii) n3+n2+n1+n0 = R・
(iv) 非負、を満たす (n3,n2,n1,n0) の集合は:

| # | (n3, n2, n1, n0) | Sum2 使用 | 構造 |
|---|---|---|---|
| Q1 | (0, 2m−3, 2b−2m+2, 1) | 2m−3 = U | Sum2-perfect・**空行 1 つ** |
| Q2 | (0, 2m−4, 2b−2m+4, 0) | 2m−4 = U−1 | slack 1・空行なし |
| Q3 | (1, 2m−6, 2b−2m+5, 0) | 2m−3 = U | Sum2-perfect・**3点行 1 つ** |

- **3 ≤ m ≤ b+1**: ちょうど 3 つ (Q1, Q2, Q3)。
- **m = 2**: Q3 は n2 = −2 < 0 で脱落 → ちょうど 2 つ (Q1, Q2)。
- **m = b+2**: Q1 は n1 = −2 < 0 で脱落 → ちょうど 2 つ (Q2, Q3)。
  ここで T = 2b+2m−4 = 4b = 3b+m−2 (線形 cap) であり、
  **Q2 = (0, 2b, 0, 0) = K1869 gen・Q3 = (1, 2b−2, 1, 0) =
  K1869 full-cover**。branch 分類と線形分類がこの単一セルで接合。
- **m ≥ b+3**: ∅ (3 候補すべて n1 < 0)。

## 証明

(i)–(iii) より n0 = 2n3+n2−(2m−3)+1 = σ−n3−U+1（σ = 3n3+n2・
K1872 と同じキー恒等式の T が 1 下った版）。(iv) の n0 ≥ 0 と
(ii) の σ ≤ U より σ ≥ n3+U−1 かつ σ ≤ U。n3 ≥ 2 なら
σ ≥ U+1 で矛盾するので **n3 ∈ {0, 1}**。

- n3 = 0: σ ∈ {U−1, U}。σ = U → n2 = 2m−3・n1 = 2b−2m+2・
  n0 = 1 → Q1。σ = U−1 → n2 = 2m−4・n1 = 2b−2m+4・n0 = 0 → Q2。
- n3 = 1: σ ≥ U かつ σ ≤ U → σ = U → n2 = 2m−6・n1 = 2b−2m+5・
  n0 = 0 → Q3。

候補はこの 3 つだけで、feasibility (非負性) が表の分類を与える。∎

## 独立機械検証

verify_branch_profile_thm.py (b=1..15 × m=2..b+6・195 セル × 2 T 値):
**mismatches = 0・PASS**。特に m = b+2 の接合セル 15 個すべてで
cap−1 値の列挙プロファイルが K1869 の gen + full-cover と集合として
一致 (gluing_m_equals_b_plus_2 = true・15/15)。

## 帰結

1. **branch 中間セルの探索戦略（全称）**: m ≤ b+1 の cap−1 witness
   は Q1/Q2/Q3 のいずれか。Q2 は slack 1 で cold any2 が到達しやすく、
   Sum2-perfect の Q1 (空行 1 つ)・Q3 (3点行 1 つ) は warm start が
   効く。線形領域 (K1870: 5 プロファイル) と branch 領域 (3) の
   プロファイル被覆戦略が場合分け完备。
2. **Sum2-perfect 構造の cap/cap−1 対比**: branch cap は full-cover
   一意 (空行なし・3点行なし・全 2 点行)・branch cap−1 は空行 1 つ
   (Q1) または 3点行 1 つ (Q3) の 2 形態。線形 cap は 1 点行 1 つ
   (K1869 full-cover)・線形 cap−1 は空行 1 つ (P4) または 1 点行
   3 つ (P5)。Sum2 を使い切る witness の行構造候補が (領域, T) から
   完全に決まる。
3. **branch↔線形の接合**: m = b+2 は branch 予算の 1 下が線形 cap と
   一致する唯一のセル族で、両分類が独立の手法 (σ の強制 vs n3 の
   2 値狭窄) から同じ 2 プロファイルに到達する。K1869/K1870 と
   K1872/K1873 の 4 定理が (b, m) 全域で矛盾なく一枚に繋がる。
4. **開放問題 (K1870 と共通)**: cap−k のプロファイル数の一般公式。
   branch: 1, 3, ...・線形: 2, 5, 9, ... の成長様式。

## エピステミック整理

必要条件空間の分類であり witness の存在には言及しない。K1759/K1848
（証明済み）を前提とする。機械検証は代数証明の検査。11×11 空盤・
19 roots は全時点 UNKNOWN・verdict 不消費。check.py/build.py 未実行
(sandbox に repo checkout なし・慣例開示)。
