---
id: K8254
title: 分子殻の角度配分と円内接四角形の面積ギャップから外心分母上界を精密化できる
kind: proposition
status: proved
topics: [geometry, verification]
aliases: []
relations:
- type: extends
  target: K8252
  note: 三点面積上界を点数とGaussian強制因子に応じて強化。
- type: related
  target: K8253
  note: 高次行列式とは独立な角度・面積法。特に四点係数を改善。
artifacts:
- path: research/experiments/angular-denominator-20261231/README.md
  role: proof
  note: 円周角間隔、整数化した三角形行列式と四角形面積。
- path: research/experiments/angular-denominator-20261231/verify.py
  role: verifier
  note: 四窓全非共線三点から幾何と合同式を直接検証。
- path: research/experiments/angular-denominator-20261231/audit.json
  role: data
  note: 210442三点、119175円窓、8824四点以上非半整数中心。
scope: K8252の合理外心、既約半径二乗A/B、相異なるm≥3整数点。係数最適性・全円点数の確定は対象外。
evidence: Gaussian分子殻の強制因子、円周角の鳩ノ巣原理・面積、独立厳密計算。
---

κとFをK8253同様とし、q奇数ならT=2q²、q'=2q、q偶数ならT=q²/κ、q'=q とする。k=q'/2 とおく。

kT ≤ 4 sin²(π/m) sin(2π/m) F ≤ 8π³F/m³。

さらに m≥4, q>2 なら 3kT≤4F。奇数qで三点は q³≤3√3 F/4、四点以上かつq>2では q³≤2F/3。四角形の全三角形面積が最小単位なら平行四辺形すなわち長方形となり、整数化した外心分母は2以下となることからの矛盾である。

5×5、6×7、8×8、10×10窓で210442非共線三点、119175円窓記録を独立に照合。m≥5は三角関数の有理数**下界**よりも強い不等式を確認。四点以上かつq>2は8824件。点数に応じた角度係数、四点の定数改善であり学術的初出やゲーム高速化は主張しない。

[証明と再現](../../experiments/angular-denominator-20261231/README.md)
