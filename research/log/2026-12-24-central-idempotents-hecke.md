# End_W(V) の中心 idempotents を class-sum basis で明示 (新ゴール round 35 / 丸 390–392, 2026-12-24)

round 35 は K3107 の中心 idempotents を group algebra C[W] の class-sum basis で
明示した (K3113)。

## K3113: central idempotents (central_idempotents_hecke.py)

- W(E6) の全 25 類は real (classpow(C,359)=C): χ_i(C^{-1})=χ_i(C)。
- 10 既約 rows [1,3,6,8,11,13,15,17,20,23] の primitive central idempotents
  `e_i=(d_i/|W|)Σ_C|C|χ_i(C^{-1})C` の 25 類 class-sum 係数を exact rational で保存。
- Σ_{i∈rows} e_i は V-support (10 既約) への central projector
  (係数 = (|C|/|W|)Σ_i d_i χ_i(C))。
- character orthogonality (1/|W|)Σ_C|C|χ_iχ_j=δ_ij を 10×10 で確認。
- e_i の V 上 rank = M_i d_i = [11,66,30,90,400,96,210,240,576,162] (K3107 と一致;
  合計1881=dimV)。
- 検証: real classes, support projector, orthogonality, ranks, 10 idempotents —
  checks all True。
- 独立 DSH subagent 再計算は未依頼 (lead exact integer; K3106/K3107 と整合)。

## 検証・数値

- **914 ゲート 0 失敗** (前回 911 + CENTIDEM 3)、**591 テスト OK** (前回 588 + 3)。
- K3113 validation エラー 0。
- 新規 K: **K3113**。
- 新規 script: `central_idempotents_hecke.py`;
  出力: `output/central_idempotents_hecke.{json,log}`,
  `output/run_round35_checks.log`。
- opencode deepseek/muse は free usage limit 継続。

## 残る問い・次の方向

1. group algebra center (dim25) 全体と V-center (dim10) の kernel (残り15既約) への射影;
   e_i の V 上行列の明示。
2. 11 incidence maps が生成する Hecke 部分代数の次元 / 積構造。
3. v1,v2 の意味/Gram 189, exterior/symmetric lattice 不変性の理由, g の意味/37 の起源。
4. C12/C13 の理由, torsion (Z/2)² の W-加群解釈, K3088 独立検証, 分布漸近,
   g45/g20/40, F3 拡張, E7/E8, Gassmann/分離能, zeta pullback, twist/H¹。

## ファイル

- `central_idempotents_hecke.py`
- `output/central_idempotents_hecke.{json,log}`, `output/run_round35_checks.log`
- K: `research/knowledge/items/K3113-explicit-central-idempotents-class-sums.md`

> **round 38 補足 (hecke-verifier CONFIRM)**: 保存値は **mass-weighted**
> `m_i(C)=d_i|C|χ_i(C)/|W|` (=各群元の係数; class-sum K_C の係数は
> `c_i(C)=m_i(C)/|C|=d_iχ_i(C)/|W|`)。実体は `e_i=(d_i/|W|)Σ_C χ_i(C) K_C`。
> 全250係数・real classes・orthogonality・ranks を独立確認 (CONFIRM)。
