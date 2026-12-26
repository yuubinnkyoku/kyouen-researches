---
claim_id: claim-2026-12-26-1230z-k8k10-fastclass
session: 2026-12-26 0850z fastlane（第6成果）
status: CLOSED
created: 2026-12-26
items: [K3424]
---

# claim: FAST-CLASS・K3422 名簿訂正・KERNEL-DMIN-EQ の h ∈ {25..30} 拡大（K3424）

## 目標

K3422 の classSize スキャン上限（SCAN_CAP = 5×10⁶）により unknown
となっていた 212 候補を解決し、k3 witness 名簿を確定する。あわせて
h ∈ {25..30} の新帯域で KERNEL-DMIN-EQ を判定する。

## 主張

1. **FAST-CLASS（方法・厳密）**: classSize をガウス整数の 2 乗和表現
   全列挙で計算（素因数分解 + Hermite–Serret + 共役指数列挙）。
   M ~ 10²⁶ まで処理可能。表現の完全性は Z[i] の一意分解による。
2. **FAST-CLASS-REGRESS**: 既知 classSize 273 個（h=2..24）と完全一致
   （0 不一致）。212 unknown を解決。
3. **K3-ROSTER-CORRECTION**: K3422 の k3 名簿は過小計数だった。
   +15 witness（h ∈ {12..24}）、訂正後 h ∈ {4..24} で計 87 個。
   公表済み 72 は全て残存・各帯の最小値は不変・K3422 の定理は
   すべて存続（h ∈ {2,3} の非存在は unknown なしで影響なし）。
4. **KERNEL-DMIN-EQ-30（証明済み・拡大）**: h ∈ {25..30} の全 6 新帯域
   で k3 witness が存在（3, 4, 5, 5, 9, 1 個）。KERNEL-DMIN-EQ は
   h ∈ {4..30} の 27 帯で証明済み。最小 witness は h=26: 534,752,428,601
   から h=30: 2,812,222,411,220,639,433,601 まで。h ≥ 31 は OPEN。

## 検証

- 回帰 273/273（0 不一致）+ 決定性。
- k3 witness 102 個（h ∈ {12..30}）の証明書: 全てクラス表現が
  ちょうど 3（素因数分解・表現リスト・三点点組つき）。
- 82 個を元の y-走査（上限解除）で独立確認（全件 k=3）。
- bf 1e9 が h=25..30 で kernel D=h は 0 件（分類の予言どおり）。
- h ≤ 30 で K_m・A_q・uv は Number 安全整数範囲内。

## エピステミック状態

FAST-CLASS は厳密算法。K3-ROSTER-CORRECTION は K3422 の有限データ
（名簿）の訂正で、K3422 の全称定理は存続。KERNEL-DMIN-EQ-30 は
完全列挙 witness による全称的存在証明。20 個の巨大 witness
（M 最大 ~3.5×10¹⁹）は表現リスト証明書が根拠（y-走査は不能）。
h ≥ 31 は OPEN。

## 慣例開示

11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py は
repo checkout なしのため未実施。
