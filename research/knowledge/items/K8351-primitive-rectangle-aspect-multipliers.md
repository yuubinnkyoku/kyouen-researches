---
id: K8351
title: 固定型の固定外接箱縦横比を実現する原始整数倍率は有限例外または合同条件付き無限族に分かれ、個数はφ関数で評価できる
kind: proposition
status: proved
topics: [geometry, verification, rectangles]
aliases: []
relations:
- type: related
  target: K8255
  note: 固定型の並進込み全相似像計数に対し、本項では原始倍率かつ外接箱の辺比固定に限定する。
artifacts:
- path: research/experiments/primitive-box-aspect-20270101/README.md
  role: proof
  note: 支持扇上の原始性、ユニモジュラ変換、Möbius反転、出現合同条件の証明。
- path: research/experiments/primitive-box-aspect-20270101/check.py
  role: verifier
  note: 五角形の原始倍率直接走査。
- path: research/experiments/primitive-box-aspect-20270101/independent.py
  role: verifier
  note: 独立全倍率計数とMöbius反転、4型照合。
- path: research/experiments/primitive-box-aspect-20270101/output.txt
  role: data
  note: 五角形の照合結果。
- path: research/experiments/primitive-box-aspect-20270101/independent-output.txt
  role: data
  note: 4型・57600セルと対角閉式の照合。
scope: 固定有限非共線整数点集合P（共円を含む）、gcd(a,b)=1の方向付きGaussian整数倍率、指定縦横比W:H=w:h（互いに素な正整数）、外接軸平行箱の座標差。並進・対称性剰余・勝敗ではない。
evidence: 支持扇、原始行のGL₂(Z)拡張、Möbius反転とφ(n)/2^{ω(n)}→∞による証明、2系統有限照合。
---

凸包の辺数をkとする。高々4k本の支持切替半直線で開扇形を分割し、各扇で幅W=A·z、高さH=B·zと書く。階数2の開扇と境界半直線は固定比に対して各々全スケール通算で原始倍率高々1個、総数高々8k。階数1の開扇でB=(h/w)Aのときだけ無限族があり得る。

その各扇でg=gcd(A₁,A₂)、d=g/gcd(g,w)とおく。W=tw,H=thを実現するにはd∣t。原始行A/gをユニモジュラ行列に拡張した座標(n,s)ではn=tw/g、原始性はgcd(n,s)=1、扇内制約は有理定数α<βによるαn<s<βn。よって個数は正確にΣ_{e∣n} μ(e)(ceil(βn/e)−floor(αn/e)−1)であり、(β−α)φ(n)との差の絶対値は2^{ω(n)}以下。φ(n)/2^{ω(n)}→∞から、十分大きなtで原始倍率が存在することと、一つ以上の一致する階数1開扇のdがtを割ることは同値。一致扇がなければ有限個に尽きる。

固定共円五角形{(±5,0),(0,±5),(3,4)}の正方形寸法10mでは原始倍率数4·#{b∈Z:−⌊m/2⌋≤b≤⌊m/3⌋,gcd(m,b)=1}、それ以外の正の正方形寸法では0。主項(10/3)φ(m)。ダイヤ型では8φ(m)、非正方形2×1長方形では固定比あたり原始倍率のスケールは一つ以下。五角形54,864原始倍率・1500寸法と、別4型57600寸法セルの全倍率からのMöbius反転、m=1..2000閉式が一致。可視格子点法の特殊化で、学術先取権・素因数分解の高速化・ゲーム計算量の改善は主張しない。[詳細証明](../../experiments/primitive-box-aspect-20270101/README.md)。
