# 36 GQ(3,3) spreads ↔ 36 double sixes の explicit W(E6)-equivariant bijection (新ゴール round 75 / 丸 472–474, 2026-12-24)

round 75 は K3169 の W-isomorphism の存在証明を explicit な equivariant bijection
の構成に強化した (K3170)。

## K3170: explicit bijection (gq33_spreads_double_sixes_bijection.py)

- S0=base spread, D0=ds_pairs[0]。
- **|H_S|=1440**, **|H_D|=1440**。
- **g0∈W(E6) で g0 H_D g0^{-1}=H_S** なるものを探索 (H_D の6 generators の
  共役が全て H_S に属すことで確認)。
- **φ(xS0)=x g0 D0** を全36 spreads 上で構成:
  - 36→36 の **bijection**;
  - **6 generators (e6.generators()) に対して φ(gS)=gφ(S)** を全36 spreads で検証。
- g0 permutation と φ mapping を JSON に保存。
- 検証: HS/HD1440, g0 exists, reps36, phi bijection36, equiv6 — checks all True。
- 独立 DSH subagent 再計算は未依頼 (lead exact; K3169 と整合)。

## 検証・数値

- **1037 ゲート 0 失敗** (前回 1034 + GQ33DSBIJ 3)、**714 テスト OK** (前回 711 + 3)。
- K3170 validation エラー 0。
- 新規 K: **K3170**。
- 新規 script: `gq33_spreads_double_sixes_bijection.py`;
  出力: `output/gq33_spreads_double_sixes_bijection.{json,log}`,
  `output/run_round75_checks.log`。
- opencode deepseek/muse は free usage limit 継続。

## 残る問い・次の方向

1. g0 の幾何的意味 / 他の g0, bijection の geometric interpretation。
2. 11 incidence maps が生成する Hecke 部分代数; 中心 idempotents の V 上行列。
3. exterior/symmetric lattice 不変性の理由, g の意味/37 の起源, C12/C13 の理由。
4. torsion (Z/2)² の W-加群解釈, K3088 独立検証, 分布漸近, g45/g20/40,
   F3 拡張, E7/E8, Gassmann/分離能, zeta pullback, twist/H¹。

## ファイル

- `gq33_spreads_double_sixes_bijection.py`
- `output/gq33_spreads_double_sixes_bijection.{json,log}`, `output/run_round75_checks.log`
- K: `research/knowledge/items/K3170-explicit-equivariant-bijection-spreads-double-sixes.md`
