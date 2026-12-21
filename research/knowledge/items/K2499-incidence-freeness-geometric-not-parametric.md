---
id: K2499
title: "四元数の接続行列の torsion-free 性はパラメータの産物ではなく幾何の産物: 同じ v,b,k,r,λ≤1 を持つ 40 個の非四元数部分線形空間のうち doily のパラメータでは 32 個が torsion を持つ（GQ(2,4) では 40/40）。AG(2,q) は full row rank で torsion を持つので対照として妥当、PG(2,q) は可逆性で失敗が強制されるため不当"
kind: proposition
status: computed
topics: [geometry, verification]
aliases:
- parameter-matched scramble of a partial linear space
- freeness of the incidence Smith form is geometric not parametric
- why PG(2,q) is an unfair control for the incidence Smith form
- AG(2,q) carries incidence torsion with full row rank
- パラメータ一致スクランブル
- PG(2,q) は対照として不当
- 接続行列の torsion は幾何由来
relations:
- type: depends_on
  target: K2498
  note: "本項が「幾何の産物」と呼ぶ性質は K2496 の判定法が 6 盤で閉じた事実。本項はその事実がパラメータだけでは出ないことを示す"
- type: related
  target: K2476
  note: "doily・GQ(2,4)・W(3,3)・H(3,4) の盤定義と (s,t) の向きをここから取っている"
- type: related
  target: K2488
  note: "同じ点グラフの Laplacian の cokernel は大きな torsion（W(3,3) で 2^81·5^23）を持つ。同じグラフで接続行列の cokernel は自由。torsion は演算子の性質であるという対比だが、本項のスクランブルが示すのは接続行列側の torsion-free 性がパラメータでは説明できないことまでである"
artifacts:
- path: research/experiments/w3q-incidence-20261216/incidence.py
  role: solver
  note: "scramble_switches（2 線交換トレードで k, r, λ≤1 を保つ）と affine_plane / projective_plane（対照）。トレードは無効な候補を棄却するので、生成器が自分自身を返していないことを distinct 数で記録する"
- path: research/experiments/w3q-incidence-20261216/output/incidence.json
  role: data
  note: "スクランブル 2 組（各 40 標本、到達 40、doily は自由 8 / torsion 32、GQ(2,4) は自由 0 / torsion 40）と対照 6 盤の Smith 不変量。sha256 0708ca00955529e4 で byte 一致"
- path: research/experiments/w3q-incidence-20261216/test_incidence.py
  role: verifier
  note: "生成器が実際にデザインを動かすこと（distinct > 0）、スクランブルが決定論的であること、AG(2,q) が本当に線形空間（各 2 点がちょうど 1 本の線に乗る）であること、AG(2,q) が torsion を持つこと"
---
## 主張

`GQ(s,t)` の点-線接続行列の Smith 標準形が自明である（`K2496`）とき、それが
「`v, b, k, r` と `λ ≤ 1` というパラメータの産物」なのか「四元数の公理の産物」なのかは
別に決めなければならない。本項はそれを 2 種類の対照で決める。

**(1) パラメータ一致スクランブル.** 盤の線集合から出発し、互いに素な 2 本の線を同じ 6 点上の
別の 2 本に置き換える操作（2 線交換トレード）をランダムに繰り返す。この操作は

- 線上の点数 `k = s+1` を保つ（6 点を 3 + 3 に分け直すだけ）、
- 各点を通る線数 `r = t+1` を保つ（6 点は同じ 6 点）、
- `λ ≤ 1` を保つ（新しい 2 本の対が既存の対と重ならない場合だけ受理する）

が、四元数の公理（2 点が高々 1 本の線に乗る、2 線が高々 1 点で交わる、など）は保たない。
よって結果は「四元数と全パラメータを共有し、幾何を共有しない」部分線形空間である。
自由度がないので、40 標本は 40 個の相異なるデザインになる（`distinct` 数で確認）。

| 出発盤 | 到達 | torsion-free | torsion あり |
|---|---|---|---|
| doily | 40 | 8 | 32 |
| GQ(2,4) | 40 | 0 | 40 |

`GQ(2,4)` のパラメータを持つ 40 個の隣人のうち**自由なものは 1 個もない**のに、
`GQ(2,4)` 自身は自由である。したがって torsion-free 性はパラメータでは強制されない。
torsion の例は `[3, 6]`、`[3]`、`[54]` など。

**(2) 対照の妥当性.** 当初 `PG(2,q)` を対照にしていたが、これは不当である。射影平面の接続行列は
正方・非特異で

    |det A| = q^{(v−1)/2} (q+1) > 1

だから、その形の 0/1 行列は**どれも**全不変量 1 にはなりえない。失敗は可逆性で強制されていて、
四元数の接続行列が決して可逆でない（`nullity = g > 0`）ことと条件が違う。公平な対照は
`AG(2,q)` で、こちらは横長（`q² × q(q+1)`）かつ full row rank なので自明な不変量が
排除されていない。それでも torsion を持つ。

| 対照 | 形 | rank | 非自明な不変量 | 正方か |
|---|---|---|---|---|
| PG(2,2) | 7x7 | 7 | 2, 2, 6 | yes |
| PG(2,3) | 13x13 | 13 | 3, 3, 3, 3, 3, 12 | yes |
| PG(2,5) | 31x31 | 31 | 5 x 14, 30 | yes |
| AG(2,2) | 4x6 | 4 | 2 | no |
| AG(2,3) | 9x12 | 9 | 3, 3, 3 | no |
| AG(2,5) | 25x30 | 25 | 5 x 10 | no |

`AG(2,q)` は各 2 点がちょうど 1 本の線に乗る（テストで機械確認）ので、四元数との差は
公理の差であってパラメータの差ではない。

**(3) シェリング.** 点を 1 個と、それを通る線をすべて落としても自由のままである
（doily 14x12 rank 9、GQ(2,4) 26x40 rank 20、いずれも非自明因子なし）。
本 round は当初「点を落とすと壊れる」を予想してゲートにしたが、測定が予想を否定したので
予想を記録せず測定だけを残した。torsion-free 性は殻をむいても残る。

## 検証

- ゲート 89 個、失敗 0。本項の数値はスクランブル 2 組（各 40 標本）と対照 6 盤。
- スクランブルは種を固定した `random.Random(117)` で決定論的であり、同じ入力で同じ結果を
  返すことをテストで確認。生成器が自分自身を返していないことは `distinct` 数で確認する
  （これが無いと「全部自由」という偽の肯定的結果を見逃す）。
- 変異 17 件、17 捕捉、生存 0。うち `affine-plane-loses-a-parallel-class` と
  `switch-returns-the-identity` は本項の主張を直接壊す変異。

## 限界

- 標本は各 40 個で、パラメータ族の全数ではない。したがって「パラメータでは強制されない」は
  反例の存在として示されただけで、torsion を持つ割合に意味はない。
- トレードは 2 線交換に限っている。より広い変形で自由なデザインが増える可能性は排除していない。
- `W(3,3)`・`H(3,4)` のパラメータ（`k = 4`、`k = 5`）ではスクランブルを走らせていない。
- `K2488` との対比（同じグラフで Laplacian は torsion を持ち接続行列は持たない）は
  事実の併記であって、機構の説明ではない。
