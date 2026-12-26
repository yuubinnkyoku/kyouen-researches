---
claim_id: claim-2026-12-26-1115z-tbexact
session: 2026-12-26 fastlane 高速レーン（単独セッション）
status: CLOSED
created: 2026-12-26
items: [K3453]
---

# claim: TB-EXACT（p 進精確恒等式）と h | tb 失敗の完全局所化（K3453）

## 目標

K3450 open question 1（e ≥ 2 の部分母集団でも h₁ = 1 が 94.0% を
占める理由の理論化）に取り組む。

## 主張

1. **TB-EXACT（証明済み・全称）**: h | m（m = hσ・Case A で
   g = 2h−σ ≥ 1）なる任意の MN-解で、任意の素数 p に対し
   v_p(tb) = v_p(h) + v_p(σ) − v_p(2h−σ) + v_p(t+b−σ+h)。
   (C) 恒等式 g·tb = σh(t+b−σ+h) の p 進読み。
2. **EXACT-FAIL（証明済み・全称）**: p^a ∥ h で
   p^a ∤ tb ⟺ v_p(2h−σ) > v_p(σ) + v_p(t+b−σ+h)。
3. **FAIL-LOCUS（証明済み・全称）**: p^a ∤ tb なら p 奇は
   p^a | σ、p = 2 は 2^(a+1) | σ が必須。
4. **AUTO-DIV（証明済み・全称系）**: locus 空なら h | tb が自動。
   GCD-SIGMA より強い（(h,σ)=(8,12) で d=8 ちょうどを強制・
   GCD-SIGMA は d ∈ {2,4,8} しか言えない）。
5. **DOMINANCE-DECOMP（有限・h=2..200）**: 失敗 2,903 個はすべて
   合同可能類 M（8,665 個・19.0%）内で類内失敗率 33.5%。
   6.36% = 19.0% × 33.5% の完全局所化。

## 検証

- 恒等式・⟺・locus・AUTO-DIV: 正準 h=2..200 の 45,634 解
  （= K3440 出版値）・h=2..500 の 241,382 解・PNEG 312 解
  （h≤500）・1,079 解（h≤1000）すべてで違反 0。
- 全行 BigInt で MN 系を再検証。(h/d) | e も違反 0。
- 決定的（2 回実行で byte-identical）。

## エピステミック状態

TB-EXACT/EXACT-FAIL/FAIL-LOCUS/AUTO-DIV は手証明（全称・初等
付値論）。DOMINANCE-DECOMP の統計は有限計算であって漸近論ではない
（失敗の完全局所化という構造主張自体は全称）。

## 慣例開示

11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py は
repo checkout なしのため未実施。K 番号は push 時点の最新 main と
照合（K3451 は 1113z セッションが 11:49:56Z に使用済みを確認・
仮番号 K3453・push 前に再照合・K3452 は 1113z が
  J-PARITY-DUAL で使用済み）。
