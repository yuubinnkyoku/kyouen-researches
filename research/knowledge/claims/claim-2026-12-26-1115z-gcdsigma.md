---
claim_id: claim-2026-12-26-1115z-gcdsigma
session: 2026-12-26 fastlane 高速レーン（単独セッション）
status: CLOSED
created: 2026-12-26
items: [K3450]
---

# claim: GCD-SIGMA（GCD-REFINE の系）と支配性説明の限界（K3450）

## 目標

K3443 open question 2（正準 root-2 積分解で gcd(tb,h) = h が
94.7% を占める理由の理論化）に取り組む。

## 主張

1. **GCD-SIGMA（証明済み・全称・GCD-REFINE の系）**:
   h/gcd(tb,h) | gcd(σ,h)、すなわち gcd(tb,h) ≥ h/gcd(σ,h)。
   gcd(σ,h) = 1 ⟹ gcd(tb,h) = h ちょうど。
   σ ≠ h ⟹ gcd(tb,h) ≥ 2（R2-GCD の別証明）。
2. **GCD-DOMINANCE（有限計算・h=2..200）**: 支配性（93.6%）の
   説明として e = gcd(σ,h) = 1 は不十分（e = 1 は 6.6% のみ）。
   例外 2,903 個はすべて e ≥ 2（系の必要条件・違反 0）。
   e ≥ 2 の部分母集団でも h₁ = 1 が 94.0%・理論化は未解決。
3. **交叉検証**: 第 3 の独立実装（約数 census）で h=2..200 の
   総数 45,634 = K3440 r2count-2-200 出版値・σ = h スライス
   547 = K3439・h=2..120 では 17,201 = K3443 P2。

## 検証

- h₁ | gcd(σ,h): 45,634/45,634（違反 0・h=2..200）。
- d < h 例外の e ≥ 2: 2,903/2,903（違反 0）。
- 全行 BigInt で MN 系を再検証。決定的。

## エピステミック状態

GCD-SIGMA は手証明（全称・GCD-REFINE から 2 行）。GCD-DOMINANCE
は有限計算であって支配性の全称説明ではない（否定的所見として
記録）。census 総数の一致は独立実装による相互検証。

## 慣例開示

11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py は
repo checkout なしのため未実施。K 番号は push 時点の最新 main と
照合（K3443/K3444 は本セッション出版済み・K3445-K3449 は
w37/1113z セッション使用済みを確認・仮番号 K3450）。
