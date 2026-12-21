---
id: K1785
title: 任意方向 Sum2 補題: どの原始方向 (p,q) の平行線対でも、方向座標 s=px+qy のペア和が等しい横断2点対は共円。K1758/K1759 の対和非交制約（C1/C2）は軸平行インスタンス
kind: proposition
status: proved
topics: [circle-4, planar-grid, pair-sum-disjoint, perpendicular-bisector, necessary-condition, generalization]
aliases: [any-direction sum2 lemma, generalized pair-sum disjointness, direction coordinate pair sum concyclicity]
relations:
- type: generalizes
  target: K1758
  note: 行間対和補題（方向 (1,0) のインスタンス）を任意原始方向に一般化
- type: generalizes
  target: K1759
  note: 3軸対和非交補題の c=1 平面インスタンス（C1: 方向 (0,1)・C2: 方向 (1,0)）を任意原始方向に一般化
- type: related
  target: K1783
  note: K1783/K1784 の列挙が枝刈りに使う C1・C2 は本補題の軸平行インスタンス
- type: related
  target: K1784
  note: 枝刈りとしては C1/C2/本補題のいずれも完全 catalog と同一点（禁止組の第4点追加時）で発火するため計算上冗余だが、安価な前段フィルタとして有用
artifacts:
- path: research/experiments/planar-k2d-saturation-a6-20261206/scripts/sum2_direction_check.py
  role: verifier
  note: 経験検証。5 格子 (4,9)(5,11)(5,12)(6,12)(6,13) × 12 原始方向（|p|,|q|≤3）の等和横断ペア対全 26,770 事例を Fraction 外心で検査し 0 違反
- path: research/experiments/planar-k2d-saturation-a6-20261206/output/sum2_direction_check.json
  role: data
  note: 検査結果（total 26,770・violations 0・pass true、格子×方向別の内訳）
scope: >-
  平面（格子に限らず一般の平面上の点）における全称補題。原始方向
  gcd(p,q)=1、p²+q²≥1、平行な相異なる2直線上の2点対。3D 版や
  高次元版は含まない。
---

## 主張

**補題（任意方向 Sum2）**. (p,q) を原始ベクトル（gcd(p,q)=1）とし、
s := px+qy、c := qx−py とおく。直線 L_c : qx−py=c 上の相異なる2点 A,B と、
平行な相異なる直線 L_c′（c′≠c）上の相異なる2点 C,D が
s_A+s_B = s_C+s_D を満たすなら、A,B,C,D は同一円周上にある。

対偶として、安全集合（4点共円も4点共線も禁止）では**どの原始方向についても**
「平行2直線上のペアの s 和は直線ペアを跨いで相異なる」。K1758 の行間対和補題
は (p,q)=(1,0)、K1759 の平面 c=1 インスタンス（C1・C2）は (0,1) と (1,0) の
場合に相当する。

## 証明

P := p²+q² とおく。(s,c) は (x,y) を一意に復元し、逆写像は
f(s,c) := ((ps+qc)/P, (qs−pc)/P)。f の2乗ノルムは
|f(s,c)|² = (s²+c²)/P（交叉項 2pqsc が打ち消し合う）。

**ステップ1（弦の垂直二等分線は s 和のみで決まる）**.
A=f(s_A,c), B=f(s_B,c)（s_A≠s_B）とすると
A−B = (s_A−s_B)(p,q)/P、
|A|²−|B|² = (s_A−s_B)(s_A+s_B)/P。
点 X が |X−A|²=|X−B|² を満たすことは
−2X·(A−B) + |A|²−|B|² = 0、すなわち (s_A−s_B)/P ≠ 0 で割って
**2s(X) = s_A+s_B** と同値である。よって弦 AB の垂直二等分線は
方向 (p,q) に垂直な直線 s = (s_A+s_B)/2 であり、**c に依存しない**。

**ステップ2（共通二等分線上に中心が存在する）**.
仮定より B₀ := bisector(AB) = bisector(CD)（同じ直線 s=(s_A+s_B)/2）。
中心 O は B₀ 上で |O−A|²=|O−C|² を満たす必要がある。この条件は O について
線形であり、O を B₀ に沿う媒介変数 t で動かすとき
d/dt[O·(A−C)] = (−q,p)·(A−C) = −(c−c′)
（直接計算: (−q,p)·((p(s_A−s_C)+q(c−c′), q(s_A−s_C)−p(c−c′))/P = −(c−c′)P/P）。
c≠c′ より非退化で、解 O が一意に存在する。

この O は bisector(AB) 上なので |O−A|=|O−B|、bisector(CD) 上なので
|O−C|=|O−D|、かつ |O−A|=|O−C|。よって4点はすべて O 中心の同一円周上。
（4点は2つの相異なる平行線に分かれて配置されるため共線ではなく、円は真円。）∎

## 系（witness の必要条件）

禁止=4共円 or 4共線の平面安全集合 W は、すべての原始方向 (p,q) について:

1. L_c 上の W の点対の s 和は、相異なる直線対を跨いで重ならない
   （K1758/K1759 の C1・C2 の任意方向版）。
2. 特に、任意の原始方向の任意の直線上に W の点が 4 個あれば共線で禁止
   （これは catalog の直線組であり、本補題とは独立に自明）。

## 検証

sum2_direction_check.py が 5 格子 × 12 方向の等和横断ペア対全 26,770 事例を
Fraction 厳密外心で検査し 0 違反（上記証明の定式化・記号の誤りがないことの
機械確認）。軸平行ケースは K1783 の列挙・較正でも間接的に検証済み。

## エピステミック状態

本項目は上の証明を含む全称命題（平面上の任意の点、格子に非依存）。
経験検証は補助。3D（K1759 の c>1 インスタンス）への任意方向拡張は
未着手（平面の証明の f(s,c) 跡の 3D 外積版が必要）。
標準 11×11 空盤・19 roots・二石 root {60,27}・第三手 {100,108}・全 closure class は
全時点 UNKNOWN・verdict 不消費・check.py/build.py 未実行（慣例開示）。
