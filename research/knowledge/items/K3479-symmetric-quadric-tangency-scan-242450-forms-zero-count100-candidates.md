---
id: K3479
title: "Symmetric-quadric接線型slice探索: F7上242,450個の対称行列/二次形式を走査し、各等方直線上の射影零点数t_l∈{0,1,2,8}を全400直線で計算。t=1/2等の単一型がちょうど100直線になるformは1個も無く（t1最大96等）、100-line 2cover候補0。Random12万＋全対角2400＋circular2401＋全block2×2 117649の限定探索で、全形式/合同類の網羅ではない"
kind: computation
status: computed
topics: [geometry, verification, search-methods]
aliases:
- zero symmetric quadratic forms over F7 yield exactly100 tangency-type lines among242450 scans
- quadric tangency slices no cover candidates
- symmetric quadratic form scan random120k diagonal2400 circulant2401 block2x2 117649
relations:
- type: related
  target: K3458
  note: "round22の別新規構成法。CEGAR8明示2coversは既知orbitのみだった一方、quadric接線型sliceは100-line候補にすら到達0。非対称2cover非存在・新profile非存在の証明ではない"
- type: related
  target: K3474
  note: "balanced C8/C4は既知census外の明示orbit-weight sliceを全滅。quadricsは対称形式の零点数による別のconstructive slice探索で候補0。両者ともbounded negative"
- type: related
  target: K3478
  note: "同じround22の独立進展: a21 nonpartial compact630負。代数形式slice負はtrade下界とは独立"
artifacts:
- path: research/experiments/w37-asym-round22-20261227/REPORT.md
  role: source
  note: "round22詳細: CEGAR8モデル表・arm accounting・quadrics全family histogram/limits。総数表記242,050は内訳合計242,450の算術typoでrootがtracked copy修正"
- path: research/experiments/w37-asym-round22-20261227/results/quadrics_scan.json
  role: certificate
  note: "raw集計: families random_uniform_allsym120000,all_diagonal2400,circulant_4x4 2401,all_block2x2 117649（合計242450）、all_valid_covers[]、notes"
- path: research/experiments/w37-asym-round22-20261227/results/quadrics_digest.json
  role: certificate
  note: "family別 count100_per_t全0、valid_covers0、count ranges/histograms"
- path: research/experiments/w37-asym-round22-20261227/src/quadrics_scan.py
  role: solver
  note: "400 isotropic lines上で対称形式Qの射影零点数t_l計算・family走査"
- path: research/experiments/w37-asym-round22-20261227/results/results.json
  role: data
  note: "CEGAR8明示モデル詳細も含む集約。quadricsは上記別artifact"
scope: "random uniform120,000 forms（決定論seed）＋全diagonal2400＋circulant2401＋全symmetric block2×2 117649のみ。全7^10対称形式やSp合同類を網羅せず、t=1/2以外のtangency/部分選択/重み付き組合せも探索しない。候補0でprofile/Aut解析なし。新2cover非存在の証明ではない。"
evidence: |
  **(1) 発想と計算**
  Muse round21のsemisimple algebraic slice案。W(3,7)の等方直線lはF7^4の全等方2D部分空間、
  射影点は8個。非零対称行列Sに対しQ_S(v)=v^T S v。各射影点でQの値は平方倍を除き
  well-defined、l上の射影零点数t_l∈{0,1,2}（Q|l≡0ならt=8）。
  t∈{1,2,8}等の単一tangency型の直線集合S_tがちょうど100本なら
  2cover候補になり得るので、全400直線でt_lを計算しhistogramを走査。
  Worker asym-round22がOR-Tools/Pythonで実装、elapsed148.665秒。

  **(2) 走査したfamilyと件数（raw artifact実数）**
  ```
    family                    forms     t=1 count range   count==100 forms
    random_uniform_allsym    120000     0..96 (max96)      0 for all t
    all_diagonal               2400     0..392             0 for all t
    circulant_4x4              2401     0..392             0 for all t
    all_block2x2             117649     0..392             0 for all t
    合計                     242450                         0
  ```
  raw `quadrics_scan.json`の内訳合計は **242,450**。報告文の242,050は
  内訳と400不一致の算術typo（rootがtracked copyで修正、数値証拠はraw）。
  全family・全t∈{0,1,2,8}で **ちょうど100本になるformは0件**。
  従ってdegree check（100-line集合が各点load2か）以前に有効候補0、
  `all_valid_covers=[]`、valid_covers0。
  Randomの典型的範囲: t1 max96、t2 modes224/175/168、t0 modes126/175/168、
  t8はほぼ0/小（zero formのみt8=400等）。Histogram全保存。

  **(3) 限界**
  Random120,000は決定論seedの標本で、全7^10対称形式・Sp(4,7)合同類を
  網羅しない。diagonal/circulant/block2x2は限定構造family。単一tangency型
  ちょうど100以外の重み付き組合せ・別代数品種は未探索。候補0のため
  profile/Aut/orbit解析なし。新2cover・非対称2cover・固定Y0非存在の
  証明ではない。単なるconstructive sliceのbounded negative。
---

## 要約

対称二次形式QをF7上の全等方直線に制限し、射影零点数t_l∈{0,1,2,8}による
tangency-type sliceを新しい2cover構成法として走査しました。Random12万＋
全対角2400＋circulant2401＋全block2×2 117649＝**242,450 forms**で、
単一型がちょうど100直線になるformは**0件**（t1 random最大96）。
したがって100-line degree check以前に候補0で、新2coverは得られていません。
限定family/標本のbounded negativeであり、新2cover非存在や全形式網羅の
証明ではありません。
