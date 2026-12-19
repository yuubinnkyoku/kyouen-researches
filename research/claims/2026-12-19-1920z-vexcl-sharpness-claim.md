# Claim: V-EXCL sharpness (fast lane s11)

- claim_id: 2026-12-19-1920z-vexcl-sharpness-claim
- session: 2026-12-19 ~19:20Z fast lane s11
- status: CLOSED
- opened: 2026-12-19T19:20Z
- closed: 2026-12-19 ~19:5xZ
- scope: K2678 が無条件証明した minV > D (定理 V-EXCL) の鋭敏性。
  inf minV/D は 1 に迫れるか (一様マージンはあるか)。
  手法: K2678 の補題 SPEC (ψ スペクトル閉形式)・補題 TOP3
  (minV = 2h_{p3}、D(T) = max(g₃−f₂, g₂−f₃)) を前提に、
  β 座標 (β_r = dist(2rφ, π/2+πℤ)) を導入し:
  (a) 恒等式 β: X = M cos β、h = M sin β、ψ 順序 = β 逆順序。
  (b) 補題 FAM: family spot (s = round(π/(2φ)) 偶数 ≥ 6、
      k = s/2+1) で top-3 が {s/2−1, s/2, s/2+1} と厳密特定。
  (c) 法則 LAW: minV・D(T)・gap の閉形式
      (gap = sin e(cos2φ−sin2φ)/(sin2φ(cos e+sin e)) ≈ e/(2φ))。
  (d) 系 DENSITY: f(u) = π/(2 arctan(1/u)) の連続性で
      inf minV/D(T) = 1。
  (e) [COMPUTED] family spot で大域 D = D(T) (39/39 厳密、
      t=904/1808 float) → [CONJECTURE] inf minV/D = 1。
- kind: proof (hand) + machine verification
- relation: K2678 (補題 SPEC/TOP3 を前提、鋭敏性の定量評価)、
  K2677 (V-EXCL のマージン閉形式化)、K2649 (φ/π 無理性、π 近似)
- artifacts:
  - research/experiments/vexcl-sharpness-1920z-20261219/ (kit)
  - research/knowledge/items/K2679-vexcl-sharpness.md
  - research/log/2026-12-19-vexcl-sharpness-1920z.md

## 予備検証 (claim時点)

- law モード: t=14,28,42,56,70 で法則 vs 厳密 BigInt、相対誤差
  ≤ 4e-13、minV = 2h_{p3} ✓、D = D(T) ✓。
- sweep: 偶数 t ≤ 80、39/39 で D = D(T) (厳密)。
- K2678 grid の最接近 (23,28),(24,28) = 1.00046 が family 記録帯
  (t=28, s=44) の最初の点であることを確認。

## 制約

- repo checkout なし (check.py/build.py 未実施・慣例開示)。
  PC 到達不可 (scheduled task)。
- 11×11 空盤 UNKNOWN 不変・verdicts 不消費。
- 1845z claim (winner-is-TT) は本体証明で、本 claim はその
  鋭敏性の定量評価であり重複しない。

## 結果 (closure)

すべての計画項目が完了:

1. [PROVED] 恒等式 β・補題 FAM・法則 LAW・系 DENSITY
   (inf minV/D(T) = 1)。proof.md §2–5 に手証明全文。
2. [COMPUTED] family spot D = D(T): 39/39 厳密 (t ≤ 80)、
   t=904/1808 float 1e-14 + gap 厳密 (法則と ≤ 9.1e-10)。
3. [OBSERVED] レジーム REG: floor(s/2)+1 ≤ k ≤ s−2 ⟹ D = D(T)
   が P3 551 スポット無違反。崩壊機構 (k = s の準退化 TT rung、
   ε = 2e で (0,±M) 近複製) を特定。
4. [CONJECTURE] SHARP: inf minV/D = 1。記録系列 t=28 → 729826
   (gap 4.59e-4 → 6.48e-8、法則予測)。残る課題: レジーム内で
   D ≥ D(T) の証明 (u/v 座標の 1 次元ギャップ構造への帰着が
   有望 — K2679 未解決メモ)。
5. 一様マージン不存在: minV − D は family で e → 0 とともに
   消滅 (V-EXCL は一様には強化できないことの定量示唆)。

K2679 として昇格 (status: proved — 法則と系が本体、予想 SHARP は
明示的に [CONJECTURE] 分離)。kit 7 モード決定性 2 回バイト一致、
MANIFEST-sha256 付き。
