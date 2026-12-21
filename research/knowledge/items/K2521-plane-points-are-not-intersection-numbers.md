---
id: K2521
title: "blow-up 模型の incidence は平面の有理点を数えてはいけない — q=4 では 210 対のうち 30 対（すべて (L_ij, C_i) 型）が食い違い、それは接するからで、Bézout と |C|=q+1 から強制される。q=7,8,9,11 では 12・6・6・4 対と体で変わるのに、因子類から出る交点数のグラフは 5 体すべてで srg(27,10,1,5)。不一致は必ず L-C 型で、L-L 型は 0 対"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- counting common plane points is not the blow-up's intersection number
- at q=4 every line P_iP_j is tangent to the conic through the other five at P_j
- the tangency count changes with the field while the intersection graph does not
- why the 27-line model has to be computed from divisor classes
- 平面の有理点を数える規則は使えない
- 接する対と交点数
relations:
- type: depends_on
  target: K2520
  note: "K2520 の 27 直線模型の incidence をどう計算するかの根拠。本項はその計算規則の正当化と、代用規則が壊れる仕組みを与える"
- type: related
  target: K2512
  note: "K2512 の rank lemma と同じ「Gram 形式の退化が幾何を決める」構図。本項では接する方向が例外因子上の 1 点として現れる"
artifacts:
- path: research/experiments/w3q-cubic-lines-20261216/cubic.py
  role: solver
  note: "divisor_classes が因子類、rational_meet が平面の有理点を数える代用規則、tangency_census が両者の照合"
- path: research/experiments/w3q-cubic-lines-20261216/output/model.json
  role: data
  note: "boards 節の tangency_disagreements と tangency 節。digest eddfd9f466c967fb9d7a9909f3b9cf08ef0960a7634f0bafb90a20749b441885"
- path: research/experiments/w3q-cubic-lines-20261216/test_cubic.py
  role: verifier
  note: "TestBridge.test_tangency_census が 210 対・30 不一致・不一致がすべて L-C であることを固定する"
scope: "PG(2,q) の 6 点 blow-up で作る 27 直線模型。q = 4, 7, 8, 9, 11。平面曲線どうしの対 210 のうち、例外因子を含まないもの（L-L 90 対と L-C 90 対と C-C 15 対）。"
evidence: "不一致数: GF(4) 30/210、GF(7) 12/210、GF(8) 6/210、GF(9) 6/210、GF(11) 4/210。すべて L-C 型で、L-L 型の不一致は 5 体すべてで 0（ゲート no-line-line-disagreement-*）。一方、因子類から出るグラフは 5 体すべてで srg(27,10,1,5) かつ互いに同型（ゲート blowup-*-is-srg27-10-1-5、same-graph-*）。q=4 で全 30 対が接する理由: 非退化二次曲線は F_q 有理点をちょうど q+1 個持ち、q=4 ではそれが印を付けた 5 点で埋まる。直線と二次曲線は閉包で 2 点（重複度込み）で交わり、既知の 1 点が有理なら他方も有理である（直線のパラメータについての 2 次式が F_q 係数で 1 根を持つから残る根も F_q）。行き場が無いので 2 点は一致し、接する。接する 2 本の固有変換は同じ接方向で例外因子 `E_j` の同一点に出会うので、交点数は因子類の式で 1 のまま正しい。"
---

## 主張

6 点 blow-up で 27 直線模型を作るとき、交わりを「`PG(2,q)` の共通有理点を数える」規則で
決めてはいけない。因子類 `D = aH − Σ_k b_k E_k` から `D·D' = a a' − Σ_k b_k b'_k` で
計算する。両者の食い違いは次のとおり。

| 体 | 平面曲線対 | 不一致 | 型 |
| --- | --- | --- | --- |
| GF(4) | 210 | 30 | すべて L-C |
| GF(7) | 210 | 12 | すべて L-C |
| GF(8) | 210 | 6 | すべて L-C |
| GF(9) | 210 | 6 | すべて L-C |
| GF(11) | 210 | 4 | すべて L-C |

L-L 型（直線と直線）の不一致は 5 体すべてで 0 である。平面の有理点を数える規則は
直線どうしでは正しい。壊れるのは直線と二次曲線の間だけである。

そして不一致の数は体で変わるのに、**因子類から出る共線グラフは 5 体すべてで
`srg(27,10,1,5)` で、互いに同型である**。つまり平面模型の「接するかどうか」は体依存の
artifact で、曲面の incidence は体に依らない。

## q=4 で全 30 対が接する理由

非退化二次曲線は `F_q` 有理点をちょうど `q+1` 個持つ。`q = 4` では `q+1 = 5` で、
それは `C_i` に印を付けた 5 点（`P_j`, `j ≠ i`）でちょうど埋まっている。

直線 `L_ij = P_iP_j` と `C_i` を考える。`P_j` は両方に載り、`P_i` は `C_i` に載らない。
直線と二次曲線は閉包で 2 点（重複度込み）で交わる。直線を `P_i + t·P_j` とパラメータ
付けすると、交点は `F_q` 係数の 2 次式の根になる。1 根（`t = 0`、つまり `P_j`）が有理
なので、定数項が 0 であることからもう 1 根も `F_q` に入る。他の有理点は `C_i` の 5 点しか
無く、直線上のそれは `P_j` だけなので、2 点は一致する。よって `L_ij` は `P_j` で
`C_i` に接する。15 個の対 `{i,j}` について `C_i` 側と `C_j` 側の 2 つずつ、計 30 が
すべて接する。

接する 2 本の固有変換は同じ接方向を持つので、例外因子 `E_j` の同一点で出会う。だから
平面上の有理点を数えると 0 に見えるが、曲面上の交点数は因子類の式で 1 である。

## q ≥ 7 では接する対が減る

`q+1 ≥ 6` になると二次曲線には印の付いていない有理点が余るので、`L_ij` と `C_i` の
第 2 交点はそこへ行ける。したがって不一致は「たまたま接している対」だけになり、
12・6・6・4 という体依存の数になる。数が体で変わること自体が、この規則が幾何ではなく
模型の偶然を見ている証拠である。

## q=5 では模型自体が無い

`PG(2,5)` の 6-arc は 3100 個あるが、そのすべてが二次曲線上にある（3100/3100、ゲート
`F5-every-six-arc-is-a-conic`）。奇数 `q` では `(q+1)`-arc は二次曲線であるという Segre の
定理の `q = 5` の場合で、一般位置の 6 点が存在しない。`q = 4` で条件が空になるのは
逆の理由（二次曲線が 5 点しか持たない）である。模型が存在するのは `F_4` と `F_7` 以上。

## 限界

* 本項は「接する対の個数を `q` の式で与える」ことをしない。5 体の実測値と、`q = 4` で
  30 になる証明だけである。
* 不一致の個数が configuration に依らないことは、`q = 7` で一般位置の 6 点を 20 個
  サンプルして 12 のままであることを見ただけで、証明ではない（artifact には入れていない）。
* 曲面の存在（滑らかな三次曲面）は K2520 が Fermat 三次で別に示す。本項は incidence の
  計算規則だけを扱う。
