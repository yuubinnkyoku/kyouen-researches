---
id: K1789
title: "種類1禁止曲線の各石予算は2-(N,r−1,1)充填数で置き換えられる — q=5の奇数leaveパリティでU_{4,5}は140から138へ、M_{4,5} ∈ {21} ∪ [24,138]"
kind: proposition
status: proved
topics: [rectangles, geometry, variants]
aliases: []
relations:
- type: extends
  target: K0318
  note: "K0318の各石あたり種類1曲線予算 floor(C(N,2)/C(r-1,2)) を充填数 D(N,r-1,2) に置き換える。2つの相異なる円は合計2点までしか交わらず両者が対象行の石sを含むため外部石の共有は1個まで、よって外部(r-1)集合は点対充填をなす"
- type: related
  target: K1197
  note: "K1197が引用したU_{4,5}=140は138へ鮮鋭化。witness-free幅集合{21,22}・witness帯m=5..20と組み合わせてM_{4,5} ∈ {21} ∪ [24,138]（旧[24,140]）"
artifacts:
- path: research/experiments/fixed-width-psts-packing-sharpening-20261207/README.md
  role: proof
  note: "各石充填構造の補題・奇数leaveパリティ・D(12,3,2)=20（穿孔cyclic STS(13)構成）・新旧q=5上界表・検証と限界"
- path: research/experiments/fixed-width-psts-packing-sharpening-20261207/scripts/psts_packing_sharpening.py
  role: verifier
  note: "幾何カタログ検査（4×6..4×10）・分枝限定法によるD(n,3,2)完全決定（n=6,8,10）・旧公式6値再現ガード・独立整数最適化によるH検算"
- path: research/experiments/fixed-width-psts-packing-sharpening-20261207/output/psts_sharpening.json
  role: data
  note: "幾何検査結果・充填数witness・新旧q=5上界表・17厳密改善ケース一覧"
scope: "全w ≥ 1・q ≥ 4の一般上界の鮮鋭化（十分条件のまま）。q=5での数値改善。真の安定化長の値ではない"
evidence: "手証明（各石充填構造＋奇数leaveパリティ＋穿孔STS(13)構成）＋機械較正（幾何カタログ、D(n,3,2)完全決定、K0318旧公式の完全再現、独立H最適化）"
---

# 種類1禁止曲線の各石予算は2-(N,r−1,1)充填数で置き換えられる

## 命題

K0318の設定（幅w、q点版、r=q−1、a=r−1、N=r(w−1)、対象行L）で、
Lの既存石sを通る種類1禁止曲線（Lの既存石ちょうど1個を含むもの）の個数は

\[
y_s \le D(N, r-1, 2)
\]

で抑えられる。ここで D(N,k,2) はN点上の2-(N,k,1)充填数（各点対を高々1回
覆うk点ブロックの最大個数）である。よってK0318の

\[
y \le b\left\lfloor\frac{\binom N2}{\binom{r-1}2}\right\rfloor
\]

は

\[
y \le b\cdot D(N,r-1,2)
\]

に置き換えられる。

q=5（r−1=3、N=4(w−1)は偶数）では奇数leaveパリティにより

\[
D(N,3,2) \le \left\lfloor\frac{\binom N2 - N/2}{3}\right\rfloor
< \left\lfloor\frac{\binom N2}{3}\right\rfloor
\]

であり、特に D(12,3,2)=20（上界はパリティ、下界はcyclic STS(13)
（Z_13基底ブロック{0,1,4},{0,2,7}）の点0穿孔で達成）。

## 数値的帰結

K0318のYに代入すると、q=5列の上界は

| w | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|
| U旧 | 40 | 140 | 336 | 658 | 1142 | 1816 | 2715 | 3870 |
| U新 | 40 | **138** | 331 | 654 | 1136 | 1809 | 2708 | 3862 |

(3,5)は不変（e-refinementが既にパリティ上界8と一致する負の対照）。
K1197・K0857・K0833と組み合わせて

\[
\boxed{M_{4,5} \in \{21\} \cup [24,138]}
\]

（旧表記{21} ∪ [24,140]）。残る有限検証幅が2幅減る。

## 証明の骨子

sを通る種類1曲線は円（sと空点pを通る直線はL自身だがLの石数<r）。
2つの相異なる円は合計高々2点で交わるため、両方がsを含むなら
**外部石の共有は高々1個**。外部石は高々N個なので、外部(r−1)点集合たちは
2-(N,r−1,1)充填をなす。パリティ: N偶数のとき点vのleave次数
(N−1)−2d_vは常に奇数で、未覆い点対を持つ点はleave次数≥1、よって
leaveはN/2辺以上、ブロック数は(C(N,2)−N/2)/3以下。
詳細な証明・検証は実験READMEに置く。

## 限界

- 鮮鋭化後もUは十分条件（Mの上界）であり、真の安定化長ではない。
- D(12,3,2)=20は抽象充填として達成される。円で実現される幾何構成が
  20を達成するかは非自明だが、上界の正当性には不要。
- q≥6では同じ置換が成立するが（leave次数は(N−1) mod (r−2)の合同）、
  数値的改善は主張しない（(4,8)では2-(21,6,1) designの存在可能性）。
- 機械検証は幾何カタログ（4×6..4×10）・D(n,3,2)完全決定（n=6,8,10）・
  旧公式6値の完全再現・独立H最適化。一般定理の根拠は手証明である。
