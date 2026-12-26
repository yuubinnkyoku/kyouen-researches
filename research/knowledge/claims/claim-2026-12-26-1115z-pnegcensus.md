---
claim_id: claim-2026-12-26-1115z-pnegcensus
session: 2026-12-26 fastlane 高速レーン（単独セッション）
status: CLOSED
created: 2026-12-26
items: [K3444]
---

# claim: den<0 領域の約数双射と簡約系の完全分割（K3444）

## 目標

K3443 PNEG-SCAN の有限観測（σ-走査 den>0 フィルタが落とす
非正準 MN-解 312 個・h ≤ 500）を全称定理化する。

## 主張

1. **PNEG-CENSUS（証明済み・全称）**: den<0 領域（σ > h・t < σ−h）の
   root-2 積分 MN-解は C = hσ((σ−h)²+h²) の約数対
   （X′ ≡ Y′ ≡ σh (mod g)・X′ ≡ Y′ (mod 2g)・
   σh−g(σ−h) < X′ ≤ σh−g・X′ > Y′）と全単射。
   K3440 R2-COUNT の X < 0 側鏡像。
2. **COMPLETE-CENSUS（証明済み・全称）**: 簡約系の正整数解は
   X > 0 側（R2-COUNT）と X < 0 側（PNEG-CENSUS・σ > h のみ非空）の
   直和で完全に尽くされる。
3. **PNEG-RARITY（有限計算）**: 候補窓は 99.2% で非空。
   稀少性の源泉は合同・整除条件（通過率 ~5×10⁻⁷）。
   h ≤ 500 で 312 解・h ≤ 1000 で 1,079 解。

## 検証

- 約数窓 census（定理ルート）と独立 t-走査の二実装が
  h ≤ 500（312 = 312）・h ≤ 1000（1,079 = 1,079）で集合完全一致
  （miss 0・extra 0）。全行 BigInt で MN 系・root-2 積分を再検証。
- r2div.js の censusNeg（K3443 の Pneg 掃引）とも 312 行完全一致。
- 決定的（統計出力に壁時計フィールドなし）。

## エピステミック状態

PNEG-CENSUS・COMPLETE-CENSUS は手証明（全称・初等・完成平方と
合同の翻訳のみ）。PNEG-RARITY の統計は有限計算であって個数の
全称分類ではない。Pneg 解は正準母集団の外にあり既存の全称定理
（R2-PRIM 等）に影響しない。

## 慣例開示

11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py は
repo checkout なしのため未実施。K 番号は push 時点の最新 main と
照合（K3443 は本セッションが出版済み・仮番号 K3444）。
