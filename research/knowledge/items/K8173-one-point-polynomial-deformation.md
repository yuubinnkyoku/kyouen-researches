---
id: K8173
title: 一点の多項式軌道に沿う共円禁止四組の例外時刻数は鋭く2d binom(n,3)
kind: proposition
status: proved
topics: [geometry, variants, grundy, verification]
aliases: []
relations:
- type: depends_on
  target: K0434
  note: 4点共円・共線の整数行列式同値。
- type: related
  target: K8022
  note: 曲線全体と円の交点上界とは異なり、固定n点の外接円と移動1点の例外時刻を扱う。
artifacts:
- path: research/experiments/one-point-deformation-20261231/proof.md
  role: proof
  note: 一点変形、一般位置鋭さ、Chebyshev時刻数、勝敗の反転。
- path: research/experiments/one-point-deformation-20261231/verify.py
  role: verifier
  note: n=5の有理円係数と四・七点通常ゲームの検算。
- path: research/experiments/one-point-deformation-20261231/sharp.py
  role: verifier
  note: 独立n=6整数座標、全20二次式とペア190 resultant。
- path: research/experiments/one-point-deformation-20261231/polynomial.py
  role: verifier
  note: d=1..6の厳密Sturm根数とgcd確認。
- path: research/experiments/one-point-deformation-20261231/polynomial.txt
  role: data
  note: 40..240相異なる例外時刻。
- path: research/experiments/one-point-deformation-20261231/MANIFEST.sha256
  role: manifest
  note: 証明と検算出力SHA256。
scope: 相異なる固定実平面n点と、座標が次数d以下の多項式となる追加1点。衝突は除外。共線も禁止。恒等辺と孤立零点を区別。固定格子の探索改善とは別。
evidence: 行列式次数の全称上界、単位円近傍の一般位置・直線横断による鋭さ、Chebyshev軌道の鋭さ、SG反転の証明、独立整数 n=5,6 有理検査。
---

固定三点Tと移動点pの禁止四組判定は各座標を多項式とする持ち上げ行列式である。pの座標の次数が高々dなら行列式次数は高々2dで、恒等零は恒久辺、非零なら実根高々2d。衝突を除いた孤立例外時刻は合併をとって2d binom(n,3)以下。例外でない時刻の間では離れた区間であっても全ラベル付き禁止四組に差がなく、全局面通常SGが一致する。

鋭さ：単位円上の相異n点の十分小さい一般位置摂動で全三点外接円を単位円の近傍に保ちつつ全半径/中心を有限個同時に制御、共線・共円の退化多項式を避ける。全円が相異なり、中心付近の直線を有限の相互交点・固定点を避けて取れば各円と2交点、交点位置は全て相異なる。固定四点の禁止辺はなく各例外位置の追加禁止辺はただ1つ。この4点成分のSG1と残るn−3孤立のxorにより根SGはn mod2、非例外では(n+1) mod2。全例外で根の勝敗が反転する。直線をy=0として全交点のxを(-L,L)に収め、x=L*T_d(t)（t∈[-1,1]）とすれば各交点に相異なるd時刻があり、時刻上界も鋭い。位置数と時刻数、ラベル付きゲーム族の数は別。鋭さ構成のラベル付き禁止族は1+binom(n,3)種類である。

整数の固定n=5例で20交点、別の整数n=6例で40交点（20正判別式、190非零pair resultant）。n=6多項式d=1..6でSturm実根数と各190 pair gcdを確認、40〜240時刻。7点49整数位置と4点の勝敗反転も直接mexで独立確認。実移動座標が常に整数という定理ではない。kinetic Delaunayの共円イベントという既存関連に照らした初等幾何の遊戯への応用で、学術的新規性は主張しない。固定11×11探索の高速化・勝敗は未解決。

[証明・再現](../../experiments/one-point-deformation-20261231/proof.md)
