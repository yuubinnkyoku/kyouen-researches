# Claim: winner-is-TT unconditional proof (fast lane s11)

- claim_id: 2026-12-19-1845z-winner-is-tt-claim
- session: 2026-12-19 ~18:42Z fast lane s11
- status: OPEN
- opened: 2026-12-19T18:42Z
- scope: K2677 が open として残した V-EXCL（垂直型 failure の不在＝winner-is-TT
  の最後のギャップ）の完全解決。K2673/K2674/K2672 がともに open と明記した
  「非 TT failure の不可能性（D 側窓理論）」の完結を目指す。
  手法: K2677 の補題 PC・定理 EQ・定理 RED を前提とし、ψ スペクトル解析
  （θ_r = dist(2rα, πZ)、ψ_r = θ_r − π/4、X 順序 = ψ 順序）により:
  (a) 補題 TOP3: 正（x 優勢）rung が 3 本以上あれば D < 2h_{p3} = minV
      （上位 3 正 rung からの 5 点構成が常に V 最小値を厳密に下回る）。
  (b) 補題 2P: 正 rung ちょうど 2 本かつ負 rung 2 本以上なら minV > minTT_H
      （ψ_{R*} + ψ_{q2} < 0）。
  (c) k=3 の V-config 存在領域はちょうど t ∈ (1+√2, 2+√3) で、そこでは
      H-rung が存在しない（V-only）。
  (d) 定理 C3（K2646・全称機械証明済み）: k=3 failure は t ∈ (α, β) ⊂ (1, 1.5)。
      (α, β) ∩ (1+√2, 2+√3) = ∅。
  (e) 結論: すべての failure で D-winner は H 型 → 定理 RED → tt_winner。
      winner-is-TT が有理 t > 1（全整数スポットを含む）で無条件証明される。
- kind: proof (hand) + machine verification
- relation: K2677 (V-EXCL の解決・PC1/EQ/RED/系k2 を前提), K2646 (定理 C3 を
  使用), K2673/K2674 (D 側窓理論 open 項目の完結), K2672 (census 518 failure
  での検証), K2669 (TT 双条件), K2645 (k=3 パラメータ化)
- planned artifacts:
  - research/experiments/winner-is-tt-1845z-20261219/ (kit)
  - research/knowledge/items/K2678-winner-is-tt-unconditional.md (K番号はpush直前に要再確認)
  - research/log/2026-12-19-winner-is-tt-1845z.md

## 予備検証 (claim時点)

- CAL (2,5): W=D=960 (出版アンカー一致)。
- CAL (3,10/7): W=D=4255440 failure・C3 区間 (α,β) 内・H 型
  (D = minTT_H = 4255440, V-config 0)。
- CAL (3,3), (3,5/2): V-only (正2・負1・V-config 1・H-rung 0)・非 failure。
- k=3 V-only 領域 (1+√2, 2+√3) の Farey 645 点 (B≤40): 全点 V-only 構造
  一致・failure 0。

## 制約

- repo checkout なし (check.py/build.py 未実施・慣例開示)。PC 到達不可
  (scheduled task)。
- 11x11 空盤 UNKNOWN 不変・verdicts 不消費。
- 並走 1630z failgeo claim (OPEN) は大 t 側の census 枝刈りが主題で、本 claim
  は構造側 (V 側) であり重複しない。
