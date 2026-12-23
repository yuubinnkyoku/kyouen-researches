---
id: K3118
title: "**ordered-tuple lattice の直交補空間 v1,v2 の Fourier 像 = C12,C13,C14 上の class functions**: v1 ↦ **−9·δ_{C14}**, v2 ↦ **−36·δ_{C12}+6·δ_{C13}−9·δ_{C14}** (f_v(C)=Σ_i v_i χ_i(C))。C14 (order9) は全10 schemes で π_S=0; C12/C13 は固定点数行が同一 (tri45=1 のみ) で |C12|=720, |C13|=4320。C12/C13 部分は −|C13|δ_C12+|C12|δ_C13 (720·36=4320·6=25920) に比例し、C12=C13 上で定数な class function と直交。W=L_ord^⊥ は {C14} と {C12,C13} の2方向に対応。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "Fourier transform of v1,v2 (orthogonal complement of ordered-tuple character lattice) gives class functions -9 delta_C14 and -36 delta_C12 + 6 delta_C13 - 9 delta_C14"
- "orthogonal complement of ordered-tuple characters is supported on classes C12, C13, C14"
- "C14 has pi_S=0 for all 10 schemes; C12 and C13 have identical fixed-count rows (tri45=1 only) with class sizes 720 and 4320"
relations:
- type: extends
  target: K3105
  note: "orthogonal complement basis v1,v2 の Fourier 変換による class function 解釈"
- type: related
  target: K3103
  note: "ordered-tuple character lattice L_ord (rank23) の直交補空間"
- type: related
  target: K3093
  note: "C12/C13 の fixed-count 一致 (tri45=1 のみ) を使用"
- type: related
  target: K3092
  note: "C14 の π_S=0 / C12,C13 の fixed-count 行"
- type: related
  target: K3054
  note: "25 類の size / character table / Fourier 変換"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/orthogonal_complement_class_functions.py
  role: solver
  note: "f_v(C)=Σ_i v_i χ_i(C) を計算; C12,C13,C14 support, C12=C13平衡, C14 π=0, 全ordered-tuple chars への直交を検証"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/orthogonal_complement_class_functions.json
  role: data
  note: "f1,f2, supports, class_sizes, pi_C12/C13/C14, checks all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/orthogonal_complement_class_functions.log
  role: log
  note: "実行ログ: f1/f2/orth/sizes/checks"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "OTDUAL/* ゲート (追加予定)"
---

## 設定

K3105 の直交補空間 W=L_ord^⊥ (irrep 座標, basis v1,v2) を Fourier 変換

    f_v(C) = Σ_i v_i χ_i(C)

で class function とみなす。character orthogonality より、v が ordered-tuple
character に直交 ⟺ f_v がその class function に直交。

## 結果 (orthogonal_complement_class_functions.py)

- **v1 ↦ f1 = −9·δ_{C14}** (support は C14 のみ)。
- **v2 ↦ f2 = −36·δ_{C12} + 6·δ_{C13} − 9·δ_{C14}**。
- よって W は **{C14} と {C12,C13} の2方向** に対応する。
  - **C14** (order9): 全10 schemes で **π_S(C14)=0** ⇒ すべての π^k, (π)_k が C14 で0。
  - **C12, C13**: fixed-count 行は同一 (tri45=1 のみ; K3093) ⇒ ordered-tuple
    characters は C12,C13 で同じ値 (π^k は1、 (π)_k は k=1 で1, k≥2 で0)。
  - 従って「C12 と C13 の差」が直交補空間に入る。
  - **|C12|=720, |C13|=4320**; f2 の C12/C13 係数比 −36:6 = −6:1 は
    −|C13|:|C12| に比例 (**720·36 = 4320·6 = 25920**)。
    つまり C12/C13 部分は size-balanced で、C12=C13 上で定数な class function
    と直交。
- f1,f2 が全 ordered-tuple characters (π^k, (π)_k; 120×2) に直交することを
  class-size 内積で直接確認。
- 検証: f1/f2 exact, orthogonality, C14 π=0, C12=C13 行, sizes/balance —
  checks all True。
- 独立 DSH subagent 再計算は未依頼 (lead exact integer; K3105/K3093 と整合)。

## 検証

- ゲート `OTDUAL/*` (run.py)、テスト `OrthogonalComplementClassFunctionsTests`。

## 限界

- Fourier 変換は irrep 座標→class function；W の dim2 が support 3 classes に
  対応する仕組みはこの計算で明示したが、幾何的意味は未解明。
- 独立検証は未依頼。
