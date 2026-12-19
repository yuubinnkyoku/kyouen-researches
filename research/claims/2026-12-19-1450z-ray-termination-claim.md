# Claim: ray termination 1450z (fast lane s11)

- claim_id: 2026-12-19-1450z-ray-termination-claim
- session: 2026-12-19 14:50Z fast lane s11
- status: CLOSED
- opened: 2026-12-19T14:50Z
- closed: 2026-12-19T15:1xZ (本セッション完了時)
- scope: K2672 無限族予想の判定、(11,7) 共鳴レイ family A/B の終端確定
- kind: computation + proof
- artifacts:
  - research/experiments/ray-termination-1450z-20261219/ (kit 全体)
  - research/knowledge/items/K2674-ray-no-resumption-ktpi.md
  - research/knowledge/items/K2672-intfail-census-k60-t500-resonance-rays.md (予想部更新)
  - research/log/2026-12-19-ray-termination-1450z.md

## 並行出版との関係

反映前の最新 main 再取得で、同日の並行 1500z セッションが 14:51Z に
K2673 (証明書つき全メンバースキャン famA m ≤ 272・famB m ≤ 245 +
ウィンドウ競合理論) を出版済みであることを検出した。本 claim のうち
帯判定 (famA [0,52]・famB [0,21]・終端 m=53/22) と K2672 予想反駁は
K2673 が先着。本セッションは重複を出版せず、以下の独自寄与のみを
K2674 として出版した。

## 主張 (本セッションの独自寄与・判定済み)

1. [PROVED] 再開なし定理 (タイ勝者形・全 m): famA m≥53・famB m≥22 で
   W < タイ値。m≤128/96 は厳密スイープ、以降は δ>2φ の有理数境界。
   K2673 のスキャン上限 (m=272/245) と補題適用範囲 (x∈(0,2)) を超えて
   全 m をカバー。
2. [PROVED] 終端機構の厳密整数版: タイ勝者 failure には δ<2φ かつ
   2|x_R| ≤ |x_{k−2}| (底窓 BW1) が必要。非failure 点では
   W = |x_{k−2}|。K2673 の crossover x=2/3 は1次近似、厳密境界は
   x* = 2/3 − O(φ²)。
3. [PROVED] 1345z addendum の第二フリップ予測 (m≈225) は誤り。
   A/B ラベル境界は δ=φ で δ/φ→∞ により B 型永続。
4. [COMPUTED] ktpi j=7..12 全 failure (CK 成立・終端未発見)。
5. [COMPUTED] K2673 帯判定の独立検証: 独立実装キットで famA m=21..56・
   famB m=12..25 の 50 レコード完全一致。

## 検証

- validate all_ok (交差検査 693+440+275+40+319+18 ケース・出版アンカー
  11・フリップ判定・底窓境界)。決定性 2 回 byte 一致。ネガティブ
  コントロール 8/8 非 failure。
- 手証明は proof.md (補題 B1/B2・必要条件・再開なし・第二フリップ)。
  全称は「failure ⟹ TT 勝者」仮定条件つきで、ktpi 族と非 TT failure
  不可能性は未解決として明記。

## 制約

- repo checkout なし (check.py/build.py 未実施・慣例開示)。PC 到達不可
  (scheduled task)。
