---
id: K8252
title: 有理半径二乗A/Bの全格子点は分子殻の単一合同類から復元でき外心分母はAだけで制約される
kind: proposition
status: proved
topics: [geometry, verification]
aliases: []
relations:
- type: related
  target: K8004
  note: 個別中心固定での点計数と対照に、固定半径から全中心を整数殻の相似で復元。
- type: related
  target: K8251
  note: 四点でも非整数固定分母の立方根指数が鋭い別構成。
artifacts:
- path: research/experiments/rational-radius-numerator-shell-20261231/README.md
  role: proof
  note: 分子殻合同類、分母の素因数付値、二点三点上界、固定分母2での鋭さ。
- path: research/experiments/rational-radius-numerator-shell-20261231/verify.py
  role: verifier
  note: 2610有理半径で全弦法と中心・点集合を照合。
- path: research/experiments/rational-radius-numerator-shell-20261231/audit.json
  role: data
  note: 1536中心類・3544点 incidences、明示鋭さ族。
- path: research/experiments/rational-radius-numerator-shell-20261231/crosscheck.py
  role: verifier
  note: 格子三点の外心方程式による独立照合。
- path: research/experiments/rational-radius-numerator-shell-20261231/crosscheck.json
  role: data
  note: 10760非整数半径の三組、61半径186中心類と828点の包含照合。
scope: 既約半径二乗 A/B>0、合理外心の最小共通分母qを持つ真円、全格子点。二点の場合も合理外心を仮定。
evidence: Gaussian一意分解・合同式、外心分母の整数性、三角形の面積上界、明示無限族、独立計算。
---

c=C/d をGaussian既約外心とする。円が整数点を持てば N(d)=Bt、t の素因数は分裂素数のみ。α|d, Nα=t, gcd(barα,d)=1 と選べる。円周整数点 P は S_A={z∈Z[i]:|z|²=A} の単一単元合同類 z≡−C/barα mod d から P=c+(barα/d)z と過不足なく復元される。倍率は 1/√B。A,B がともに二平方和ノルムであることは、一点以上の有理中心円の存在と同値。

q=ord denominator(c)、κ=2 (v₂(B)が奇数) または1 (それ以外)。殻内の点差を Gaussian lcm(d,bar d) が割り、そのノルムは q²/κ。二点以上なら q²≤2A (q奇数), q²≤4κA (q偶数)。三点以上なら q³≤(3√3/2)gcd(q,2)κA≤6√3 A。B|q² も常に成立。固定B=2で q=floor√(8A) の無限二点族、q³/A→8 の三点族を得る。三点指数は固定非整数Bでも鋭い。一般有理半径の四点についても K8251 の固定B=29族で指数鋭さ。

2610既約半径、1536類3544点で独立弦法との完全一致。三点外心からの10760三組の別監査（61半径186類828点包含）も一致。整数半径だけの[先行分類](../../experiments/integer-radius-shell-classes-20261231/README.md) を厳密に一般化した。最適三点定数、学術的初出、固定盤ゲーム速度は未主張。

[証明と監査](../../experiments/rational-radius-numerator-shell-20261231/README.md)
