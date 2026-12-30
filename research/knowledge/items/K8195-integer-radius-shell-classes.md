---
id: K8195
title: 整数半径二乗の有理中心格子円は整数殻の合同類に等長であり三点中心分母の指数は1/3が鋭い
kind: proposition
status: proved
topics: [geometry, verification]
aliases: []
relations:
- type: related
  target: K8004
  note: 固定個別中心の計数ではなく固定整数半径二乗の全中心の整数殻分類。
- type: related
  target: K8194
  note: 固定半径弦の疎列挙とは別の整数半径での構造的分類。
artifacts:
- path: research/experiments/integer-radius-shell-classes-20261231/README.md
  role: proof
  note: Gaussian回転による合同類分類、分母上界および無限構成。
- path: research/experiments/integer-radius-shell-classes-20261231/check.py
  role: verifier
  note: 全弦法との照合と鋭さ族の有限監査。
- path: research/experiments/integer-radius-shell-classes-20261231/result.json
  role: data
  note: 254半径、892中心類、2520点 incidences。
- path: research/experiments/integer-radius-shell-classes-20261231/parent_audit.py
  role: verifier
  note: 因数分解型弦列挙との独立照合。
- path: research/experiments/integer-radius-shell-classes-20261231/parent_audit.json
  role: data
  note: 299追加半径、264類、1672点 incidences。
scope: 整数半径二乗 N>0、有理中心の最小共通分母q、円周整数格子点。2点の場合も中心有理を仮定。
evidence: Gaussian一意分解、合同式、距離・面積と外心分母の整数性、明示無限族、独立照合。
---

最小共通分母 q の有理中心 a/q に格子点があるなら、q の素因数はすべて分裂素数。q=η·barη, gcd(η,barη)=1 と選べば全点 P は z=(qP−a)/η² で整数中心殻 |z|²=N の単一合同類 mod barη に等長に対応する。この類は barη に関して単元であり、等ノルム性から全 z はさらに普通の整数 q を法として合同となる。全ての有理中心の整数点をこの構成で復元できる。

2点以上では q² の正偶数倍となる弦長二乗が4N以下なので q≤floor√(2N)。q=5^e, N=(q²+1)/2 の無限族は等号達成。3点以上なら z を q で縮小した格子三角形の外心分母は q のままなので q が行列式を割り、最大三角形面積から q³≤3√3 N/2。m=5(6j+1), 三角形 (0,0),(m,1),(−9,m) の既約外心 (A+iB)/q, q=(m²+9)/2, N=A²+B² の構成は q/N^(1/3)→1、指数1/3を改善できない。定数の鋭さと4点以上での下界は未確定。

254半径の全弦法と892中心類2520点で一致。独立生成法で299追加半径264類1672点も一致。学術的初出、一般有理半径の同じ分母上界、勝敗判定高速化は主張しない。

[証明と再現](../../experiments/integer-radius-shell-classes-20261231/README.md)
