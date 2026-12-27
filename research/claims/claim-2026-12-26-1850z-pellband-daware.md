---
claim_id: claim-2026-12-26-1850z-pellband-daware
session: 2026-12-26 1850Z fastlane
status: CLOSED
created: 2026-12-26
items: [K3472]
---

# claim: pellband-daware — divisor-cap skip メンバーの d-aware 完全検証・h≤10⁴⁵ 30/30

## 目標

K3472 未解決 (3) の前半: 1740Z に N = k·p² の約数個
201,553,920 / 134,369,280 が DIV_CAP を超えるとして skip された
帯メンバー j = 28（h ≈ 7.69×10⁴¹）・j = 30（h ≈ 8.88×10⁴⁴）を、
N の約数を材料化しない d-aware 列挙で完全 census する。

## 主張（すべて有限機械検証・全称主張ではない）

1. **d-aware 列挙の同値性**: F = c·d（c | k・d | p²・一意分解）
   による famBand 列挙は出版 generic 列挙（N の約数格子）と
   j = 1..27, 29, 42 の 29 メンバー 1,537,753 候補で
   F-集合・全レコード digest・集計 9 項目すべて一致。
2. **skip メンバー完全 census**: j = 28: **43,425,865 候補**、
   j = 30: **17,516,375 候補**。両メンバーとも p 合成数で
   K3470 定理 8 D-class hit 0 件・危険形 0 件・
   恒等式/window/d 再導出の違反 0 件。
3. **h ≤ 10⁴⁵ 30/30 完全検証**: 上記により 1740Z の
   「28/30 + 2 skip」が「30/30」になった。
   h ≤ 10⁴⁵ 全帯で R < 16 候補・D-class 反例なし。
4. **末尾追加検証（D-class census・すべて違反 0）**:
   j = 31（3,205 候補）・j = 32（538,874）・j = 34（19,337,933）・
   j = 35（1,693）・j = 36（11,664,587）・j = 37（150,139）・
   j = 38（925,668）。j = 39 は進行中（47.6M 候補まで違反 0）。
   Pell 原始部分分解により 12 メンバーの p = P_{4j−1} を完全分解
   （P_167 は素数で出版 Pocklington 証明を独立確認）。
   j = 33, 41, 46 は p の分解が rho 困難で factor-timeout skip
   として明示記録（検証済みと主張しない）。
5. **K3473 の独立確認（第三経路込み）**: j = 42 の 21 {q,q'} 危険形
   インスタンスが d-aware 経路で再現し、(q₀, q₁) 対が
   bandgcd4-m42.json と完全一致。さらに単独 slice census
   （102,878 候補・cwinOK）で第三の独立経路でも同一結果
   （PRP 条件付き反例候補の地位に変更なし）。

## 独立性・健全性の根拠

- 検証ブロックは出版 pellband-check.js から verbatim + d の
  F からの再導出照合 + window 再検査（列挙ロジックから独立）。
- ~19:45Z の sandbox リセットで実装を喪失したため、スクラッチ
  再構築版で全計算を再実行したところ、リセット前の全数値
  （候補数・pairChecks・gcdChecks・dHist・デケード別候補数）と
  完全一致。独立実装 2 回・同一結果。
- 素数判定: p < 3.3×10²⁴ は決定的 MR。それ超は 28-base MR
  （合成数判定は常に確実）。j = 28, 30 は p 合成数メンバーで
  危険形 census の PRP 依存なし。

## エビデンス

- research/experiments/pellband-daware-1850z-20261226/
  （scripts/pellband-daware.js・outputs/regress-*.json・
  outputs/slice-j28-30.json・outputs/slice-j31-46.json・
  outputs/pellband-daware-1850z-summary.json・MANIFEST-sha256）
- 更新: research/knowledge/items/K3472-pellband.md
  （1850Z addendum・未解決 (3) の前半解消）

## 残課題（次回以降）

- j = 34..46 の合成指数メンバー（Pell 原始部分分解 + rho）。
- j = 33, 35, 38, 41, 45 の素指数メンバー（P_131 等の長時間
  分解 or factor-limited skip の明示記録）。
- Python 第三実装による独立検証。
- 11×11 空盤は UNKNOWN 不変・verdicts 不消費・adoption-pending。
