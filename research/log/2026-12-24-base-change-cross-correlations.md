# base-change cross-scheme correlations (新ゴール round 8 / 丸 332–334, 2026-12-24)

round 8 は K3073 の same-scheme base-change autocorrelation を **全 100 順序対
(S,T)** に拡張し、`A_d(S,T)=E[π_S(C) π_T(C^d)]` (d=2..12) を計算した (K3074)。
負相関が 9 cells → **93 cells** に広がり、d=5,9,10 に集中する構造が見えた。

## K3074: base-change cross-scheme correlations (base_change_cross_correlation.py)

- 10 集合 S,T; d=2..12; 1100 cells。
- A_d(S,T)=Σ_C |C| P_C(q) π_S(C)π_T(C^d)/(51840q⁴) の u⁰..u⁴ 係数;
  Haar 共分散・相関; d=1 は K3070 cross moment; d=7,11 は K3070 Haar 相関に一致。
- 検証: 24 q 直接評価 mismatch 0 (1100×24); q=2 orbit 重み mismatch 0;
  d=7,11 の K3070 照合 1e-12 以内。

### 符号 census (1100 cells)

- **993 positive, 14 zero, 93 negative**。
- **負相関は d=5,9,10 のみ** (d=2,3,4,6,7,8,11,12 は全て正):
  - **d=5: 38 cells** — 負の行: tri45 (10/10), int135 (10/10), flags135 (10/10),
    pairs351 (8/10); 他 6 行は非負。
  - **d=9: 45 cells** — 負の行: lines27 (10/10), ds36 (8/10), int135/flags135 (7/10),
    tri45 (7/10), pairs351 (6/10)。
  - **d=10: 10 cells** — tri45 行のみ (10/10)。
  - zero 14 cells: d=5 に 1, d=9 に 13。
- **最負**:
  - d=5 tri45→sixers72 **−0.2869** (cov −9); →sixerline432/dsline432 −0.2821 (cov −52);
    →skew216 −0.2813 (−26); →pairs351 −0.2730 (−41); →int135/flags135 −0.2594 (−15);
    →ds36 −0.2561 (−4); →lines27 −0.2483 (−3); →tri45 −0.2114 (−4)。
  - d=9 lines27→skew216 −0.1488 (−15); →sixerline/dsline −0.1482 (−30);
    →pairs351 −0.1475 (−24); →tri45 −0.1474 (−3); →int/flags −0.1451 (−9)。
  - d=10 tri45→sixerline/dsline −0.1412 (−35); →skew216 −0.1378 (−17)。
- **d=7,11 の整合**: π_T(C^d)=π_T(C) なので corr_d(S,T) は K3070 の Haar cross
  相関行列と全 100 対で一致 (PASS)。
- **対角 S=T** は K3073 の same-scheme 相関 (9 negative cells) と一致。
- **DSH subagent bc-cross-verifier**: verdict PASS; all seven facts independently
  reproduced; failed_checks []; sign census/negative rows/top 30/d7,11/24q/q2/
  diagonal すべて確認。

## 検証・数値

- **832 ゲート 0 失敗** (前回 829 + BCROSS 3)、**509 テスト OK** (前回 506 + 3)。
- K3074 knowledge validation エラー 0。
- 新規 K: **K3074**。
- 新規 script: `base_change_cross_correlation.py`,
  `verify_base_change_cross_correlation.py`; 出力:
  `output/base_change_cross_correlation.{json,log}`,
  `output/subagent_bc_cross_verify_results.json`。
- opencode deepseek/muse は free usage limit 継続; 独立検証は DSH subagent が担当。

## 残る問い・次の方向

1. **負相関の構造的解釈**: なぜ d=5,9,10 に負が集中するのか; 行・列のパターン
   (d=5 は tri45/int135/flags の全列負、d=10 は tri45 行のみ)。
2. **有限 q の符号** (cross-scheme): Haar 負 93 cells の q=2 符号を計算;
   q→∞ 漸近。
3. **d の一般パターン**: d=2..30 のスキャン (K3073 では same-scheme で d=5,9,10,
   15,18,25,27 に負); cross でも同様か。
4. 他 18 F3 クラス・45 接平面/72 sixers 直接カウント (K3072 拡張)。
5. E7/E8 signed rootct, Gassmann/分離能理論, zeta pullback。
6. twist/H¹, 他 35 クラス Aut, bounds 改善。

## ファイル

- `base_change_cross_correlation.py`, `verify_base_change_cross_correlation.py`
- `output/base_change_cross_correlation.{json,log}`,
  `output/subagent_bc_cross_verify_results.json`, `output/run_round8_checks.log`
- K: `research/knowledge/items/K3074-base-change-cross-scheme-correlations.md`
