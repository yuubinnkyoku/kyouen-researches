id: K2278
title: "d=2m レジッドの μ₈..μ₁₄ 決定（Ê∪F(u) モデル）と F(2)/F(3) の (m,d) 平面侵入マップ: m≥22 で μ₈..μ₁₄=[8m−24, 8m−16, 8m−12(F2), 8m−8, 8m, 8m+2, 10m−40]（プール側紙証明、スペクトル完全性は7サンプル有限完全列挙）。例外表 m=7..21（m=7: F(3)=54 が μ₁₁ に侵入 [42,44,48,54,56,58,60]、m∈{9,12,14}: F(2)∈T(m) で非侵入、m=21: 8m+2=10m−40=170 タイ）。侵入マップ（k=m 線、m∈[7,40]×d∈[m,3m] 完全列挙）: F(2) は遠方場 d≥2.5m−3 で μ₁₀、kd で μ₁₁、遷移帯で μ₁₀..μ₁₇、非侵入帯は m 偶数 d=2.5m−3（q=4m−6, 2q=8m−12∈T(q)）と m 奇数 d=1.5(m−1)（q=2m−3, 4q=8m−12∈T(q)）と m∈{9,12,14}。F(3) は遠方場で μ₁₅₊、μ₁₄ 以下は m=7 と遷移帯散点のみ。F(2) の μ-index は常に ≥9"
kind: proposition
status: computed
date: 2026-12-13
experiment: research/experiments/parabola-ddim-moment-curve-s0-fm-multi-1415z-20261213/
topics: [geometry, parabola, d-dimensional, number-theory, spectrum, exchange-graph]
aliases:
- Proposition D (d=2m mu8..mu14, pool side paper): at d=2m, Ehat = T(m) u T(3m) u {8m+2}; below 10m-40 the pool is exactly the 13 values {2m,4m-4,4m,6m-12,6m-6,6m,8m-24,8m-16,8m-12(F2),8m-8,8m,8m+2,10m-40} for m>=22 (T(m) slices 1-4 plus slice-5 minimum; T(3m) contributes nothing new below 10m-40: s=1 gives only 6m, s>=2 gives >=12m-4), so mu8..mu14 = [8m-24, 8m-16, 8m-12, 8m-8, 8m, 8m+2, 10m-40]. F(3)=10m-16 and F(u>=4) lie above the mu14 window for m>=22
- census C2 (finite complete enumeration, 7 samples): pruned BFS (norm <= mu1 + cap, cap = model mu14) at m in {7,13,15,19,21,25,30}: every reachable value <= cap lies in Ehat u F-pool, extra = missing = empty at all 7 samples (m=7 includes F(3)=54 in the model). The no-other-intruder claim below mu14 is verified ONLY at these samples; generalization to all m is not claimed
- C3 consistency: model reproduces K2276 published first-11 full-spectrum observations at (13,26), (14,28), (15,30)
- intrusion map (k=m line, complete finite box m in [7,40] x d in [m,3m], 1513 registers): F(2)=8m-12 mu-index histogram: mu10 538, mu11 369, mu12 288, mu13 83, mu14 108, mu9 20, mu15..mu17 94, inE 132. Structure: far field d>=2.5m-3 -> mu10 (T(q) and 4d+2 contribute nothing below 8m-12; base = 8 values of T(m)); kd (d=m) -> mu11 (4m+2 adds a 9th); transition band: T(q) slices 2,3 and 4d+2 intrude into [6m, 8m-12) pushing F(2) to mu10..mu17; inE bands: m even d=2.5m-3 (q=4m-6, 2q=8m-12 in T(q)), m odd d=1.5(m-1) (q=2m-3, 4q=8m-12 in T(q)), and m in {9,12,14} (Lemma N, T(m) membership). F(3)=10m-16: far field mu15+ (13 T(m) values below), dips below mu15 only at m=7 and transition-band spots; inE at m in {2,4,8,10,16,17,22} and T(q) slice coincidences. F(2) mu-index is always >= 9 (consistent with K2277 non-interference)
relations:
- type: depends-on
  target: K2277
  note: "値モデルの F(u) 側は定理W（スペクトル所属・全称）。Ê 側は K2269"
- type: depends-on
  target: K2269
  note: "Ê = T(k)∪T(2d−k)∪{4d+2} の分解と μ₂..μ₇ の決定（本項は μ₈..μ₁₄ への延長）"
- type: related
  target: K2274
  note: "μ₈ の全レジッド決定（d=2..100・完全値モデル）に対し、本項は d=2m での μ₉..μ₁₄ に F(u) を含めて延長。μ₈ の off-by-one 規約を継承"
- type: related
  target: K2276
  note: "10候補アフィン領域分割の multi 側への拡張データ。K2276 残課題「μ₉+ 階段」への F 側の供給"
- type: related
  target: K2270
  note: "補題S（slice ブロック順序）が遠方場・kd の base count の根拠"
artifacts:
- path: research/experiments/parabola-ddim-moment-curve-s0-fm-multi-1415z-20261213/scripts/d2m_mu14_check.py
  description: "C1 表 m=7..40・C3 K2276 整合・C2 census（pruned BFS 完全列挙）ALL PASS"
- path: research/experiments/parabola-ddim-moment-curve-s0-fm-multi-1415z-20261213/scripts/intrusion_map.py
  description: "(m,d) 平面 F(2)/F(3) μ-index マップ（1513 レジッド完全列挙）"
- path: research/experiments/parabola-ddim-moment-curve-s0-fm-multi-1415z-20261213/output/d2m_mu14_output.txt
  description: "C1/C3/C2 全出力（例外表・census 結果）"
- path: research/experiments/parabola-ddim-moment-curve-s0-fm-multi-1415z-20261213/output/intrusion_map_output.txt
  description: "侵入マップ全出力（ヒストグラム・per-m バンド）"

## 主張と根拠の区別

1. **プール側（紙証明・全称）**: m ≥ 22 の d=2m レジッドで、Ê ∪ {F(u)} の 10m−40 以下の値はちょうど13値（上記 aliases の命題D）。T(3m) が 10m−40 以下に新値を寄与しないことは slice 分析（s=1: r=3m のみ → 6m、s ≥ 2: ≥ 12m−4 > 10m−40）による。
2. **スペクトル側（有限完全列挙）**: 「これら13値が全てスペクトルに現れ、他の multi 値が μ₁₄ 以下に無い」ことは m ∈ {7,13,15,19,21,25,30} の7サンプルで pruned BFS（cap 以下完全）により検証済み。**全 m への一般化は主張しない**。
3. **閉形式（m ≥ 22）**: 1+2 より、サンプル範囲では μ₈..μ₁₄ = [8m−24, 8m−16, 8m−12, 8m−8, 8m, 8m+2, 10m−40]。m=7..21 の例外表は C1 出力（機械計算・プール算術は正確、スペクトル完全性はサンプルのみ）。
4. **侵入マップ（有限完全列挙）**: k=m 線の box 内では F(2)/F(3) の μ-index 構造（遠方場 μ₁₀ / kd μ₁₁ / 遷移帯 / 非侵入帯）を完全に列挙。帯の境界の理論説明（slice 1/2/3 の寄与条件・4d+2 の位置）は紙で追認可能だが、box 外（m > 40, d > 3m, k > m）は未調査。

## 次の課題

- census サンプルの拡大（m ≤ 60・遷移帯の k > m レジッド）と「F(u) 以外の multi 不在」の一般化。
- 侵入マップの k > m レジッド（遷移帯の一般 k）への拡張。Ê は (k, 2d−k) 依存なので T(k) 側の slice 分析が必要。
- F(p,q)（p,q ≥ 2）のチェーン構成（K2277 の open 問題）。
