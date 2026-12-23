# W(E6) representation ring — tensor products / Sym²・Λ² / FS indicators (新ゴール round 23 / 丸 366–368, 2026-12-24)

round 23 は character table から W(E6) の表現環の基本データを計算した (K3097)。
全 25 既約は orthogonal (FS=+1)、tensor product が既約になるのは 51 対で、
非自明は χ6⊗χ10=χ60 の 2 対のみ。

## K3097: representation ring (representation_ring.py)

- **FS indicator**: 全 25 既約で **+1** (orthogonal/real; negative 0)。
- **tensor table**: 325 対 (i≤j); nonzero multiplicity entries **3352**;
  全対で dim check (Σm·deg=deg_i deg_j)・対称性 check 通過。
- **既約 tensor product は 51 対**:
  - 49 対は 1 または sign との自明な積。
  - **非自明は 2 対のみ: χ6⊗χ10=χ60** (2 つの 6 次元既約 × 10 次元既約)。
- 代表例:
  - **χ6⊗χ6=1+15+20**; **Sym²6=1+20**, **Λ²6=15**。
  - **χ6⊗χ10=χ60** (既約)。
  - χ15⊗χ15=1+15+15'+20+24+60+90 (dim225)。
  - χ20⊗χ20=1+6+15+15'+2·20+24+30+60+2·64+81 (dim400)。
  - χ10⊗χ10=1+1'+15+15'+20+24+24' (dim100; 1'=sign)。
- **Sym²/Λ²** は全 25 既約で計算; dim 検証 (d(d±1)/2) と χ²=Sym²+Λ²。
- 検証: FS all+1, tensor dims/symmetry, nonzero3352, irr pairs51, nontrivial2,
  χ6²=1+15+20, χ6⊗χ10=60, Sym²6/Λ²6 — checks all True。
- 独立 DSH subagent 再計算は未依頼 (lead exact integer; K3054/K3070 と整合)。
- 注意: 最初の K3097 の例で degree を key にした exploratory print が同じ次数の
  既約 (15 が4つ, 24が2つ等) を上書きしていたため、例の一部を正しい index 分解
  (15+15' 等) に修正してから commit した。

## 検証・数値

- **878 ゲート 0 失敗** (前回 875 + REPRING 3)、**555 テスト OK** (前回 552 + 3)。
  - 最初の gate 実行で detail に set を入れて JSON 化に失敗 → sorted list に修正。
    model.json が途中書き込みで壊れたため git から復元し再実行。
- K3097 validation エラー 0。
- 新規 K: **K3097**。
- 新規 script: `representation_ring.py`;
  出力: `output/representation_ring.{json,log}`, `output/run_round23_checks.log`。
- opencode deepseek/muse は free usage limit 継続。

## 残る問い・次の方向

1. **37 の起源** (K3096), 37-torsion generator; other set families の discriminant。
2. tensor table の associativity / fusion ring 全体; decomposition matrix。
3. C12/C13 の理由, torsion (Z/2)² の W-加群解釈, K3088 独立検証, Hecke 代数,
   分布漸近, g45/g20/40, F3 拡張, E7/E8, Gassmann/分離能, zeta pullback, twist/H¹。

## ファイル

- `representation_ring.py`
- `output/representation_ring.{json,log}`, `output/run_round23_checks.log`
- K: `research/knowledge/items/K3097-representation-ring-tensor-sym-alt.md`
