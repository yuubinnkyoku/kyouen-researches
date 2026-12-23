# reflection representation の exterior / symmetric powers (新ゴール round 34 / 丸 388–390, 2026-12-24; round 38 訂正)

> **訂正 (round 38, hecke-verifier)**: 本ログ初版は row2 を reflection V として
> 扱っていたが、true reflection representation は **row3** (`reflection_row_index=3`;
> row2=sign⊗row3)。row3 で再計算した結果は以下の通り:
> - Λ^k V (k=1..6): rows **[3,6,9,5,2,0]** (初版 [2,6,9,5,3,0] は sign twist)。
> - Sym^k V (row3): k=3 {3,11,15}; k=5 {1,3²,6,11²,15²,17,20};
>   偶数 k は初版と同じ (Sym²=1+χ20(row11), Sym⁴, Sym⁶)。
> - **27 lines = V + Sym²V = 1+χ6(row3)+χ20(row11)**。初版の
>   「1+Λ⁵V+Sym²V」は dim28 で誤り (Λ⁵V=row2 は sign twist)。
> 現在の正本は K3112 と `output/reflection_lambda_ring.json` (row3)。

round 34 は 6 次元 reflection representation V=χ6 (row2) の Λ^k V / Sym^k V
(k=1..6) を Adams power sums と Newton identities で計算し、25 既約に分解した (K3112)。

> 注: K3111 は他レーン (`K3111-oddq-bridge-identity.md`) が使用していたため、
> 本項目は **K3112** として作成。

## K3112: reflection λ-ring (reflection_lambda_ring.py)

- **Λ^k V (k=1..6) はすべて既約**:
  rows [2,6,9,5,3,0], degrees [6,15,20,15,6,1] = χ6, χ15, χ20, χ15', χ6', sign。
  Λ⁶V = sign; dims C(6,k)。
- **Sym^k V (k=1..6)**:
  - k=1: {2:1} (χ6)
  - k=2: {1:1,11:1} = 1+χ20(row11)
  - k=3: {2:1,10:1,14:1} = χ6+χ20(row10)+χ30
  - k=4: {1:1,3:1,8:1,11:2,20:1}
  - k=5: {0:1,2:2,5:1,10:2,14:2,16:1,19:1}
  - k=6: {1:2,3:2,6:1,8:2,11:4,13:1,15:1,17:1,20:2,23:1}
  - dims [6,21,56,126,252,462]。
- **27 lines = 1+χ6(row3)+χ20(row11) = 1 + Λ⁵V + Sym²V**。
- 検証: Λ/Sym expected, dims, Λ irreducible, Λ⁶=sign, π_lines 同定 — checks all True。
- 独立 DSH subagent 再計算は未依頼 (lead exact integer; K3069/K3097 と整合)。

## 検証・数値

- **911 ゲート 0 失敗** (前回 908 + REFLAM 3)、**588 テスト OK** (前回 585 + 3)。
- K3112 validation エラー 0。
- 新規 K: **K3112**。
- 新規 script: `reflection_lambda_ring.py`;
  出力: `output/reflection_lambda_ring.{json,log}`,
  `output/run_round34_checks.log`。
- opencode deepseek/muse は free usage limit 継続。

## 残る問い・次の方向

1. 他の既約表現の λ-ring / Schur functors; reflection V の high symmetric powers。
2. 中心 idempotents の明示行列 / class sums; 11 incidence maps が生成する部分代数。
3. v1,v2 の意味/Gram 189, exterior/symmetric lattice 不変性の理由, g の意味/37 の起源。
4. C12/C13 の理由, torsion (Z/2)² の W-加群解釈, K3088 独立検証, 分布漸近,
   g45/g20/40, F3 拡張, E7/E8, Gassmann/分離能, zeta pullback, twist/H¹。

## ファイル

- `reflection_lambda_ring.py`
- `output/reflection_lambda_ring.{json,log}`, `output/run_round34_checks.log`
- K: `research/knowledge/items/K3112-reflection-representation-lambda-ring.md`
