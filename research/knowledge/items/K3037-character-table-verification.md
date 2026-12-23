---
id: K3037
title: "**W(E6) 完全キャラクタ表の検証**: 行・列直交 (列: Σ_i χ_i(C)² = |W|/|C|)、全 25 既約で **Frobenius–Schur indicator ν_i = (1/|W|)Σ|C|χ_i(C²) = 1** (全て実キャラクタ)、**sign-twist χ↦χ⊗sign は次数保存の対合**: 固定 5 個 (degrees 10,20,60,80,90) + 10 対。値は全て整数。"
kind: verification
status: verified
topics: [geometry, verification]
aliases:
- "W(E6) character table verification: row/column orthogonality, FS indicators all 1"
- "sign twist on the 25 irreducibles: 5 fixed points (degrees 10,20,60,80,90) and 10 pairs"
- "character table is real, integer-valued and orthonormal"
relations:
- type: extends
  target: K3036
  note: "再構成した完全キャラクタ表の独立検証 (直交性・FS indicator・sign-twist 対合)"
- type: extends
  target: K3035
  note: "sign キャラクタを使った twist 対合の全 25 既約への拡張"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/character_table_verification.py
  role: solver
  note: "25×25 表の行・列直交、FS indicator (square map 使用)、sign-twist 対合を計算"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/character_table_verification.json
  role: data
  note: "row_orthonormal, column_orthogonality, fs_indicators all 1, sign_twist_pairs (25 entries), fixed indices [4,9,18,21,24] degrees [10,20,60,80,90], checks 8 all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/character_table_verification.log
  role: log
  note: "実行ログ: orth True, fs all 1 True, fixed, pair, checks all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "CTVER/* 2 ゲート"
---

## 結果 (character_table_verification.py)

- **行直交**: ⟨χ_i,χ_j⟩ = δ_ij (25 既約、全て norm 1)。
- **列直交**: Σ_i χ_i(C)² = |W|/|C| が全 25 クラスで成立。
- **FS indicator**: ν_i = (1/|W|) Σ_C |C| χ_i(g²) = **1 (25/25)** — 全て実キャラクタ
  (W(E6) rational と整合; g² は square class map で計算)。
- **sign-twist 対合**: χ ↦ χ⊗sign は 25 既約の置換で、次数を保つ対合。
  - **固定点 5 個**: indices [4,9,18,21,24] = degrees **10,20,60,80,90**
    (χ = χ⊗sign ⇔ 奇クラスで消える)。
  - **10 対**: 1↔1, 6↔6, 15 の 2 対, 20 の 1 対, 24↔24, 30↔30, 60↔60, 64↔64, 81↔81 など。
- 値は全て整数。checks 8 個 all True。

## 検証

- ゲート `CTVER/*` 2 個、テスト CharacterTableVerificationTests 2 個。
- lead 計算 (subagent なし)。

## 限界

- 教科書の W(E6) キャラクタ表との照合は未 (自己整合性の検証)。


## 追記 (round 93, K3038): 構造定数の整数性

- 表から求めた N_{ij}^k (15625 個) が全て非負整数 → 表の整合性の強い傍証。
