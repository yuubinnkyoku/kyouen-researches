---
id: K8009
title: 三角剪断モーメント曲線の不変量全射・任意2d点共球実現と禁止辺パッキング
kind: proposition
status: proved
topics: [geometry, variants, maximal-safe, statistics, verification]
aliases: []
relations:
- type: extends
  target: K2242
  note: 不変量階梯の許容係数にtのd−1次項を追加し任意不変量の逆構成とパッキングを証明する
- type: related
  target: K8006
  note: 正対角変換の鋭い交点上界は一般三角剪断では2dまで増える
- type: extends
  target: K2240
  note: 全d−1モーメントを保持した禁止辺の部分Steiner性から飽和局面の新上界を導出する
artifacts:
- path: research/experiments/moment-curve-inverse-ladder-20261229/README.md
  role: proof
  note: 三角逆構成と球面存在、Newton恒等式・パッキングの全称証明
- path: research/experiments/moment-curve-inverse-ladder-20261229/scripts/verify.py
  role: verifier
  note: 直接整数共球行列式、モーメント条件、極大安全集合の有限照合
- path: research/experiments/moment-curve-inverse-ladder-20261229/output/audit.json
  role: data
  note: d=2..6再現監査
- path: research/experiments/moment-curve-inverse-ladder-20261229/MANIFEST.sha256
  role: manifest
  note: 内容ハッシュ
scope: "d≥2、γ(t)=(t,...,t^{d−1},t^d+Σ_{j=1}^{d−1}c_j t^j)、2d点共球禁止、任意有限実パラメータ盤。"
evidence: "三角係数比較による全称逆構成とNewton恒等式による辺交叉上界。有限整数行列式監査で補助検証。"
---

任意の実数モーメント指定 (M_1,...,M_{d−1}) に対して、2d個の相異なるパラメータが共球となる条件を Σ t^k=M_k (1≤k≤d−1) に厳密一致させる単一の三角剪断が存在し、この形の剪断係数は一意。有理指定なら有理剪断、有限有理パラメータ盤なら整数座標に等比拡大可能。特に任意の2d相異有理パラメータを同時に共球化でき、2dという交点上界は一般剪断族で鋭い。

固定モーメントの禁止辺は相異なる二辺の交叉が高々d点となる。従って盤サイズN、極大安全集合サイズkについて N−k≤C(k,d+1)/C(2d−1,d+1)。全モーメントを課した場合の上界であり、二モーメントのみのd≥4包絡ゲームには適用しない。

[証明と再現監査](../../experiments/moment-curve-inverse-ladder-20261229/README.md)
