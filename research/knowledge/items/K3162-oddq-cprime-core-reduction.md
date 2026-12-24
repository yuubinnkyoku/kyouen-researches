---
id: K3162
title: C'行列E_qの0/1コア還元 (Lemma CR) — det E = ±2^(h-1) det C と dim ker B = v2(det C)
kind: proposition
status: proved
topics: oddq, cprime, z-kill, linear-algebra, determinant
aliases: [Lemma CR, コア還元, core reduction]
relations:
  - type: depends_on
    target: K3138
    note: "Lemma SNF v2(det M) >= h-1+dim ker2 B(M) と組み合わせて dim ker B(E)=v2(det C) を得る"
  - type: related
    target: K3134
    note: "U1 (det E_q != 0 の全称証明) は det C_q != 0 と同値。det C_q の値 q<=37 を計算"
  - type: related
    target: K3139
    note: "E の成分は chi_q(明示的 GF(q)* 元) なので C も 0/1 ながら文字論的に定義される"
  - type: related
    target: K3114
    note: "影例外 q=11,17 ⟺ 4 | det C_q (det C = -4, +4)"
artifacts:
  - path: research/experiments/oddq-cprime-core-0400z-20261224/scripts/cprime_core.py
    role: verifier
    note: "コア構成・det E = ±2^(h-1) det C 厳密検証・ker B 突合せ (CR1–CR4)"
  - path: research/experiments/oddq-cprime-core-0400z-20261224/outputs/core_all.json
    role: output
    note: "q<=37 全検証データ: det C, v2(det C), dim ker B 突合せ, 奇素数 corank"
  - path: research/experiments/oddq-cprime-core-0400z-20261224/outputs/snf_core.json
    role: output
    note: "SNF(C_q) (q<=37、整数 SNF と Fraction SNF の 2 実装突合せ)"
  - path: research/experiments/oddq-cprime-core-0400z-20261224/notes/notes-0400z.md
    role: notes
    note: "証明とデータの詳細"
date: 2026-12-24
---

# Lemma CR (コア還元)

## 命題 (proved、全称)

任意の ±1 行列 E (次数 h) に対し、第1行・第1列が全て +1 になるように
行・列の符号反転で正規化した行列 Enorm の右下ブロックから

    C[i][j] = (1 - Enorm[i+1][j+1]) / 2  ∈ {0,1}  (次数 h-1)

と定めると (コア)、Enorm の第1行を他の全行から引くと第1列が e_0 に
なり、残りブロックの成分は {0,-2} であるから

    det E = ±2^(h-1) · det(C)。

証明: 符号反転は det を ±1 因子以外保存する。正規化後、行操作
R_i ← R_i − R_0 (i≥1) で第1列は (1,0,...,0)^T、右下ブロックは
Enorm[i][j] − 1 ∈ {0,−2}。第1列で展開して 2^(h-1) をくくり出すと
det C が出る。∎

## 帰結 (proved)

- Lemma SNF (K3138) との比較で **dim ker2 B(E) = v2(det C)**、
  odd(det E) = ±odd(det C)。
- U1 (全奇素数 q で det E_q ≠ 0) ⟺ 次数 (q−1)/2 の 0/1 行列 C_q が
  全ての q で非特異。
- 影例外 (q=11,17) ⟺ 4 | det C_q。

## 有限データ (computed, q ≤ 37)

det C_q = 1, 1, 1, −4, −3, 4, −9, 49, −125, 9409(=97²), 326041(=571²)
(q = 3,5,7,11,13,17,19,23,29,31,37)。全 q で dim ker B = v2(det C) が
成立、det E = ±2^(h-1) det C も厳密に成立 (core_all.json)。

SNF(C_q) = [1^(n-2), γ, δ] (n = h-1) で最後の 2 因数以外は全て 1
(2 種の独立 SNF 実装で一致、snf_core.json)。γ = δ は
q = 5,7,11,17,19,23,31,37、例外は q=13 ([1^5, 3])、
q=29 ([1^12, 5, 25])、q=41 (奇数部 5·127² が非平方)。
coker(C_q) ≅ (Z/γ)²。

## 重要な負の結果 (heuristic、過大主張の防止)

SNF 奇数因数のペア (det の奇数部が平方) は E_q に特有ではない:
ランダム ±1 行列でも n=6: 97.5%、n=8: 88.1%、n=10: 65.2% で起こる
(300 サンプル、blocks_all.json の MC 基準線)。
E_q に特殊なのは 2 進側 (dim ker B = 0 が 9/11、基準線 ≈30%) と
det C_q の極端な小ささ (q=37 で 0/1 Hadamard 型上界より 13.3 桁小)。

## 限界・未解決

- det C_q の一般公式は未確定 (97, 571 などの素数平方パターン)。
- dim ker B の一般則 (q=11,17 以外で 0 かどうか) は未解決。
  q=41,43,47,53 のデータは K3164。
