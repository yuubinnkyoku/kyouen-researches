---
claim_id: claim-2026-12-26-1700z-qparam-ext
session: 2026-12-26 1545z fastlane (1700z extension)
status: CLOSED
created: 2026-12-26
items: [K3470]
---

# claim: R ≥ 4R(Q) の h ≤ 299999 拡張（還元経由）・u-smooth c = 2 予想の撤回

## 目標

claim-2026-12-26-1630z-qparam で確立した還元（定理 8）を検証に転用し、
有限法則の範囲を低コストで拡張する。

## 主張

1. **R ≥ 4R(Q) は h ≤ 299999（1146855 候補）で成立**
   （h ≤ 99999 は直接 R 計算、100003–299999 は証明済み還元
   （定理 8）+ 危険クラス census の機械確認による）。
   拡張範囲 834679 候補で D1/D2u/D2v/D3x02/D3x11 すべて 0 件、
   Q-PARAM 恒等式違反 0、q₀ = q₁ 0 件（NO-QQ）、q₁ Q-smooth
   0 件（v-new）、r₀ = r₁ 0 件。
2. **q₀ = q₁ の全約数探索（h ≤ 299999・75000 帯）**: 解は
   引き続き h = 3 の自明族（c² = k = 4, d² = Q = 25, F² = N）のみ。
3. **u Q-smooth は 13 件**（h ≤ 299999）。うち h = 162575 は
   c = 8 で、**1630Z に記録した「u-smooth ⟹ c = 2」予想は反例に
   より撤回**。13 件すべて r₁（q₁ の新素数部分）合成数 ∨ B ≥ 2
   で D2u/D3x02 不成立（境界例: h = 227011 は B = 2 ちょうど、
   h = 190511 は u = 5¹¹·525001 の巨大 boost 型）。
   新しい予想候補: u Q-smooth ⟹ r₁ 合成数 ∨ B ≥ 2（13/13）。

## 検証

- qparam-check.js（isqrt を Newton 法に修正、判定結果は不変）・
  qparam-eq.js。出力: outputs/qp-199999.json・qp-299999.json・
  qe-199999.json・qe-299999.json（MANIFEST-sha256 更新済み）。
- h ≤ 99999 では直接 R 計算（sharedsource-check.js、ratio min = 4）
  と census 経由が一致（二重検証）。

## エピステミック状態

主張 1 の h ≤ 99999 部分は直接計算による有限法則。
100003–299999 部分は証明済み還元 + D 条件 census による
（有限計算を全称の根拠にはしていない）。主張 3 の予想は
13/13 の有限証拠で全称ではない。

## 慣例開示

11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py は
repo checkout なしのため未実施。
