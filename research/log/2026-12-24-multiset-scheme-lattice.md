# multiset schemes と index-2 格子の parity 記述 (新ゴール round 26 / 丸 372–374, 2026-12-24)

round 26 は K3100 の subset schemes に対して、**multiset (symmetric-power) schemes**
を計算し、同じ index-2 character lattice を生成することを示した (K3101)。
index2 の parity 記述と 2-torsion generator e_2 も与えた。

## K3101: multiset scheme lattice (multiset_scheme_lattice.py)

- multiset fixed counts: `M_{S,k}(C)=[t^k]∏(1−t^L)^{−1}` (k=1..12, 10 schemes,
  120 characters) を 25 既約に分解。
- **rank25, SNF [1²⁴,2]** (index2), rank mod2=24, mod3,5,7=25。
- **唯一の mod2 relation は subset schemes (K3100) と同一**:
  R = {2,3,4,5,6,7,8,10,11,12,13,14,15,16,17,21,24} (17 irreps)。
- **basic 7-dim span に入る 11 個も同一**: 10 個の k=1 π_S + lines27 k=2 (=pairs351)。
- よって subset / multiset は同じ格子
  **L = {v∈Z²⁵ : Σ_{i∈R} v_i ≡ 0 (mod 2)}** を生成する。
- **index2 の唯一の非零 class**: e_i (i∈R) が代表; **e_2 (6次元既約) は 2-torsion
  generator** で e_2∉L, 2e_2∈L。
- 検証: rank25/SNF, mod p ranks, R same, inspan 11, e2 parity — checks all True。
- 独立 DSH subagent 再計算は未依頼 (lead exact integer; K3100 と整合)。

## 検証・数値

- **887 ゲート 0 失敗** (前回 884 + MSUBLAT 3)、**564 テスト OK** (前回 561 + 3)。
- K3101 validation エラー 0。
- 新規 K: **K3101**。
- 新規 script: `multiset_scheme_lattice.py`;
  出力: `output/multiset_scheme_lattice.{json,log}`, `output/run_round26_checks.log`。
- opencode deepseek/muse は free usage limit 継続。

## 残る問い・次の方向

1. **R (17 irreps) の表現論的意味**, 2-torsion generator e_2 の幾何的意味。
2. **exterior power / symmetric power / ordered tuple schemes** の格子との比較。
3. g の意味/37 の起源, C12/C13 の理由, torsion (Z/2)² の W-加群解釈, K3088 独立検証,
   Hecke 代数, 分布漸近, g45/g20/40, F3 拡張, E7/E8, Gassmann/分離能,
   zeta pullback, twist/H¹。

## ファイル

- `multiset_scheme_lattice.py`
- `output/multiset_scheme_lattice.{json,log}`, `output/run_round26_checks.log`
- K: `research/knowledge/items/K3101-multiset-scheme-lattice-parity-description.md`
