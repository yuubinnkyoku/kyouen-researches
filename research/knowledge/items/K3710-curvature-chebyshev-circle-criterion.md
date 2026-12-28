---
id: K3710
title: C³曲線グラフの四点共円不存在と符号付き曲率の厳密単調性の同値定理
kind: proposition
status: proved
topics: [geometry, variants, maximum-safe, verification]
aliases: []
relations:
- type: related
  target: K3707
  note: 三次整数グラフの合同的全域保証と異なり、実凸枝上の解析的必要十分条件
- type: related
  target: K2189
  note: 放物線の零和型禁止を曲率折返しによる実共円可能性と照合
artifacts:
- path: research/experiments/curvature-chebyshev-circle-criterion-20261229/README.md
  role: proof
  note: RolleとWronskianによる全称同値証明・単項式と双曲線への応用
- path: research/experiments/curvature-chebyshev-circle-criterion-20261229/scripts/verify.py
  role: verifier
  note: 有理数直接四点行列式監査
- path: research/experiments/curvature-chebyshev-circle-criterion-20261229/output/audit.json
  role: data
  note: 有限監査結果
scope: "非空開区間I⊂R、f∈C³(I)、厳密凸または厳密凹（f''の零点を許容）。実グラフ上の任意異なる四点と有限部分盤。"
evidence: "Rolle二段とW行列式合流極限、順序付き四点集合の連結性からの同値証明。12,012有理点組の直接監査と合同不要の実例。"
---

非空開区間I上のC³関数 f について 厳密凸または厳密凹であるとする。グラフのどの異なる4点も共円・共線とならないことと、符号付き曲率 κ=f''/(1+f'²)^(3/2) が I で厳密単調なことは同値。

単項式 f(x)=a x^d (a≠0,d≥2整数) の正枝では、d=2は全域、d≥3は曲率折返し点 T=[(d−2)/(a²d²(2d−1))]^(1/(2d−2)) の片側で安全。Tを跨ぐ任意開区間には実共円4点が存在する。整数非零aならx≥1上の有限整数点部分盤は全点安全だが、全格子盤の結果ではない。

[証明と再現監査](../../experiments/curvature-chebyshev-circle-criterion-20261229/README.md)
