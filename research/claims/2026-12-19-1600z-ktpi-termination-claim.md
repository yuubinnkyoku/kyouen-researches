# Claim: ktpi termination 1600Z (fast lane s11)

- claim_id: 2026-12-19-1600z-ktpi-termination-claim
- session: 2026-12-19 ~16:00Z fast lane s11
- status: CLOSED
- opened: 2026-12-19T16:00Z
- closed: 2026-12-19 (本セッション出版時)
- scope: ktpi ray j·(22,7) の終端確定、無限帯法則の反証、シャドウ窓機構
- kind: computation + proof identity
- artifacts:
  - research/experiments/ktpi-shadow-1600z-20261219/ (kit 全体)
  - research/knowledge/items/K2675-ktpi-termination-shadow-windows.md
  - research/log/2026-12-19-ktpi-shadow-1600z.md

## 主張 (判定済み)

1. [COMPUTED・無条件] ktpi レイ (k,t) = j·(22,7) の failure 集合は
   j ∈ [1, 40] に確定 (j ≤ 266)。j=1..40 CERT-FAIL、j=41..266 全て
   CERT-NOFAIL (90 従来 + 136 本セッション新規証明書・リーン
   パイプライン・無条件直接判定)。K2674 が「終端未発見・開問題」と
   した質問への回答。K2673 の未解決族リストの解決。
2. [COMPUTED] 素朴な無限帯法則 (max(dist(s,ℤ),dist(2s,ℤ)) < √2/4)
   の反証。予測帯 j≈147–153・187–266 は証明書で、299–306・372–379・
   412–492 は厳密スイープ (j ≤ 600) で全て NOFAIL。
3. [PROVED] シャドウ窓恒等式: 整数 dip s = n+s* (n ≥ 1) で 5 点混合窓
   rungs {k−4n, k/2−3n, 2n, k/2+n, k} の xspan = minTT·cos(4nφ)。
   j=226・452・147 で 8 桁一致の整数検証。
4. [PROVED (1 次) + COMPUTED] 帯 1 の一意性: n=0 ではシャドウ窓が TT
   クラスタに退化し窓は n=1 で誕生。帯条件 s < 0.1768 ⟺ j < 39.95 が
   厳密端 j=40/41 と一致。
5. [CONJECTURE] 全 j ≥ 41 の no-resumption (残領域: 全 n の 1/3・2/3
   dip、hump 対角支配の全称化)。j ≤ 600 は厳密スイープで支持。

## 検証

- リーンパイプライン等価検証: 361 グリッド点 + 9 慣例点 + j=131 全
  フィールド一致 (nbad=0)。決定性再実行 byte 一致。
- スイープ D 側違反 0 (560 メンバー)。帯 1 正コントロール 40/40
  FAIL-cand (n=0 シャドウ不存在と予測一致)。
- 大整数フィールドは sha256+桁数 slim 化 (決定論的再現可能)。

## 制約

- repo checkout なし (check.py/build.py 未実施・慣例開示)。PC 到達不可
  (scheduled task)。
- 11×11 空盤 UNKNOWN 不変・verdicts 不消費。
