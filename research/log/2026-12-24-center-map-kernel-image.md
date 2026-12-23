# Z(C[W]) → End_W(V) の kernel/image 分解 (新ゴール round 37 / 丸 394–396, 2026-12-24)

round 37 は group algebra center dim25 から V=⊕_{10 sets} C[S] への像 (dim10) と
kernel (dim15) を分けた (K3116)。

## K3116: center kernel (center_kernel.py)

- **dim Z(C[W])=25 = image 10 + kernel 15**。
- **V に現れない 15 既約**:
  rows [0,2,4,5,7,9,10,12,14,16,18,19,21,22,24]
  degrees [1,6,10,15,15,20,20,24,30,60,60,64,80,81,90]。
- **kernel projector e_ker = 1 − e_support = Σ_{j absent} e_j**:
  class-sum 係数 (exact rational) を保存; C1 値 = 587/864 = 1 − 16620/51840
  (present degrees² 和 =16620)。
- **e_i の V 上 rank**: present = M_i d_i, absent = 0; 合計1881=dimV。
- 検証: center25=image10+kernel15, absent rows/degrees, kernel projector,
  ranks — checks all True。
- 独立 DSH subagent 再計算は未依頼 (lead exact integer; K3106/K3107/K3113 と整合)。

## 検証・数値

- **920 ゲート 0 失敗** (前回 917 + CTRKER 3)、**597 テスト OK** (前回 594 + 3)。
  (最初の gate 実行で kernel projector C1 の期待値を誤って M_i² 和で計算 → 1 失敗;
  present degrees² 和 16620 に修正。)
- K3116 validation エラー 0。
- 新規 K: **K3116**。
- 新規 script: `center_kernel.py`;
  出力: `output/center_kernel.{json,log}`, `output/run_round37_checks.log`。
- opencode deepseek/muse は free usage limit 継続。

## 残る問い・次の方向

1. absent 個別 e_j の class-sum 係数; V 上での e_i の具体的行列。
2. 11 incidence maps が生成する Hecke 部分代数の次元 / 積構造。
3. v1,v2 の意味/Gram 189, exterior/symmetric lattice 不変性の理由, g の意味/37 の起源。
4. C12/C13 の理由, torsion (Z/2)² の W-加群解釈, K3088 独立検証, 分布漸近,
   g45/g20/40, F3 拡張, E7/E8, Gassmann/分離能, zeta pullback, twist/H¹。

## ファイル

- `center_kernel.py`
- `output/center_kernel.{json,log}`, `output/run_round37_checks.log`
- K: `research/knowledge/items/K3116-center-map-kernel-image-25-10-15.md`

> **round 38 補足 (hecke-verifier CONFIRM)**: kernel projector の保存係数は
> **mass-weighted** `m(C)=|C|·[class-sum K_C coefficient]` (C1=587/864 は同じ)。
> absent rows/degrees, ranks 25/10/15, trace on V=0, ranks sum1881 を独立確認。
