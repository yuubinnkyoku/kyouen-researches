# 2026-12-20 0730z (task 10): s=12 ep+ 全 480 形式符号構造全称確定 (S12-EP+-FORMSCAN, K2705)

## 概要

0730z セッションの第 10 タスク。K2703 (s=12 ep− formscan) の姉妹実験
として、s=12 ep+ 窓 (cot(π/23), cot(π/24)) の全 480 原子線形候補形式
に対する box_q0 = +f14+g14 との差の符号構造を Sturm / BigInt exact で
全称確定した (K2705 [PROVED])。**K2704 の反証可能予言 (m24div 8 形式)
が完全的中** (missing 0・extras 0)。宇宙レベル条件付き +2g12 を 1 本
発見 (低 t 側 below、s=10 ep+ の +2g10 と平行的な +2·g_s 族)。

## 実行内容

1. **並走確認**: 最新 main (1846a408)・claims 一覧を確認。s=12 certify
   (7317c350, OPEN) は ep+ formscan と無関係 (rank certify)。
   K2705/K2706 番号は未使用 (search_code で確認)。
   s=12 ep+ formscan の claim は存在せず → claim stake
   (58f136f7, 2026-12-20-0730z-s12-epplus-formscan-claim.md OPEN) を push。
2. **cot(π/23) の 1e-12 enclosure を Sturm 二分で bootstrap**:
   T0 = (7275540322183, 7275540322184)·10⁻¹²。I23 = Im((t+i)^23) は
   有理根 0 個 (23 奇素数)、7.27 上方根 1 個 (cot(π/23) が最大正根)、
   7.28 上方根 0。I24 の 7.27 上方根 1 個 (cot(π/24))・7.60 上方根 0
   も再確認。
3. **formscan12p.js を作成** (formscan12m.js から 14 箇所の適応):
   窓反転 (t0 = cot(π/23) 左・t2 = cot(π/24) 右)、BR = (7.27, 7.60)、
   boxq0[12] = boxq0[13] = 1 (+f14+g14)、inWindowRational を I23/I24
   に交換、at-t0 ↔ at-t2 の役割交換 (m24 整除整合は t2 側に、at-t0 は
   I23 共因子のみ・整除要件なし)、spot 条件を Re(z^12) < 0 に反転、
   prescan ep+ always 37 形式・条件付き候補 0 を埋込み、
   **K2704 予言 8 形式の照合を allOK に織り込み**。
4. **実行**: allOK = true、33 秒。決定性 2 回 byte 一致 (timestamp 除く)。

## 結果 (K2705)

- **分類 (480 形式)**: always-below 420 / never-below 58 /
  conditional-1 1 / identical-to-box 1 (+f14+g14)。
  479 形式中**ちょうど 1 本**だけが box と開窓内交差:
  **+2g12**、cross ∈ (7361541009022, 7361541009025)·10⁻¹²、
  **below ⟺ t < cross (低 t 側)**、無理交差点。
  s=10 ep+ の +2g10 (低 t 側) と平行 (**+2·g_s 族**)。
  s=10 の第 2 条件付き −f2+g8 の s=12 対応 −f2+g10 は K2704 縮退族に
  吸収され always-below (k-ladder のここだけ破綻)。
- **K2704 予言 完全的中**: m24div (at-t2 = cot(π/24)) 8 形式 =
  予言の {−f2+g2, −f2+g10, −f2+f14, +g2+f10, +g2+g14, +f10+g10,
  +f10+f14, +g10+g14}、missing 0・extras 0。atT2Forms 同一の 8。
  **at-t0 (cot(π/23)) 縮退 0 形式**。K2703 と合わせ、s=12 両窓で
  縮退は K2704 点 cot(π/24) にちょうど 8 形式集中、他端 0。
- **有理一致排除**: 全 479 形式とも開窓内有理根なし。
  below-somewhere 421 形式 C(421,2) = 88,410 ペア、開窓内有理一致 0。
- **有限突合**: B≤40 spot 158 個 (Sturm 厳密列挙、Re(z^12) < 0)、
  480 × 158 = 75,840 個の exact 符号が分類予測と全一致。
  prescan always 37 ⊆ always 420、prescan 条件付き候補 0 と整合。
- **派生**: +2g12 は未達成 (prescan B≤20 spot が交差の両側にある
  ため、達成なら prescan 条件付き候補に出たはず) ⟹ ep+ の達成
  below-set は always 37 + box で完結、prescan rank 38 一定の基礎付け。

## s=10 ↔ s=12 対照 (ep+ 窓)

| 項目 | s=10 ep+ (K2697) | s=12 ep+ (K2705) |
|---|---|---|
| 形式宇宙 | 364 | 480 |
| 条件付き | 2 (+2g10 低 t, −f2+g8 高 t) | 1 (+2g12 低 t) |
| m4/m24 div 8 形式 | K2704 族 | K2704 族 (予言どおり) |
| 非縮退端点 (cot(π/19)/(π/23)) | — | 0 形式 |
| spot (B≤40) | 155 | 158 |
| q0count | 2 | 2 (prescan) |

## 出版

- K2705 (research/knowledge/items/K2705-s12-epplus-formscan.md)
- kit: research/experiments/s12-epplus-formscan-0730z-20261220/
  (formscan12p.js, README.md, outputs/formscan12p.json [150,380 bytes],
  MANIFEST-sha256.txt)
- claim CLOSED: research/claims/2026-12-20-0730z-s12-epplus-formscan-claim.md

## 教訓・備考

- 64KB truncation 対策 (前タスクの教訓) を適用: 出力 JSON は
  ページネーション連結で全文 (150,380 chars) を取得し、push 後
  fetch-back でサイズ・JSON.parse・全フィールド照合を実施。
- m24 little-endian [1,8,2,−8,1] は ep+ では右端点 t2 の minpoly として
  使用 (役割交換)。前タスクのバグ修正済み規約を維持。
- 11×11 空盤は UNKNOWN (不変)。verdicts 不消費。
- check.py/build.py は repo checkout なしのため未実施 (慣例開示)。

## 次回レジューム候補

1. **GEN-2GS 予想の検証** (+2·g_s / +2·f_s 条件付き族の一般化):
   s=8 両窓 (K2693/K2694 の形式宇宙で +2g8/+2f8 が条件付きか) と
   s=14 両窓 (新規 formscan または軽量 spot-level 検査) で反証可能
   テスト。s=8 は既存 kit の再利用で高速。
   さらに一般 s での手証明 (交差点の解析) が可能なら GEN-2GS として
   K 項目化。
2. **s=14 ep− formscan** (K2704 の m28div 8 形式予言の反証可能
   テスト)。窓 (cot(π/28), cot(π/29))、m28 = cot(π/28) の minpoly
   (次数 φ(56)/2 = 12? 要確認 — 28 = 4·7 なので minpoly 次数は
   φ(56)/2 = 12)。重めなので中時間タスク。
3. **s=12 certify** は並走が claim OPEN 中 (7317c350) — skip。
