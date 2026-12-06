---
id: K1771
title: "W(3,7) の 2-ovoid は対合不変なものが実際に存在する: 擬対合不変が 47040 個、外部対合不変が 13104 個、第 4 の類で 16464 個、3 族は点集合として互いに交わらない。よって 2-ovoid は少なくとも 3 軌道で、K1710 が引用する「1 軌道 69148800 個」という記録は棄却される"
kind: computation
status: computed
topics: [geometry, verification, provenance, search-methods]
aliases:
- "47040 two-ovoids of W(3,7) are invariant under a fixed pseudo-involution, 13104 under the outer involution and 16464 under the fourth class, with pairwise empty intersections"
- "the two-ovoid count of W(3,7) is at least 76608"
- "the recorded single orbit of size 69148800 for the two-ovoids of W(3,7) is refuted: the two families have non-conjugate stabilisers, so they lie in different orbits"
- "m=2 is the value where the involution cells are non-empty, unlike m=3"
relations:
- type: depends_on
  target: K1770
  note: "対合の 3 類（内部・擬対合・外部）と、擬対合・外部の行列・軌道型・模型を本項はそのまま使う。K1770 は同じ 2 セルを m=3 で回して 0 解を得ており、本項は同じセルを m=2 で回す。したがって m だけを変えた対照になっている。"
- type: related
  target: K1710
  note: "K1710 の 96 行目は「2-ovoid の個数は 1 軌道で 69148800（別 lane の BFS 記録）」という前提を引用している。本項はその前提を棄却する（K1710 自身の三角形台帳の主張は棄却しない）。棄却の理由は、69148800 = |G|/2 の単一軌道ならすべての 2-ovoid の安定化群が位数 2 で互いに共役になるが、実際には擬対合を安定化群に含む 2-ovoid と外部対合を含む 2-ovoid が存在し、その 2 つの位数 2 群は共役でないから。"
- type: related
  target: K1749
  note: "K1749 の点側 m=2 の表は位数 3・5・7 のセルだけで、位数 2 は「実行できていない」として外されていた（その理由として挙げられた −I の議論は K1770 が訂正する）。本項が位数 2 の 2 セルを埋める。K1749 が p5_02 で見つけた解は位数 5 のセルなので、本項の族とは別である。"
- type: related
  target: K1653
  note: "4 個の互いに素な 2-ovoid（位数 25 の元で不変）は本項の族に入るか未検査である。本項は位数 2 の元で不変な族だけを数える。"
- type: related
  target: K1717
  note: "直線側（Q(4,7) の 2-ovoid = W(3,7) の 2-cover）の存在を K1717 が明示構成で示している。本項は点側の 2-ovoid の個数を位数 2 の部分について数える。両側で m=2 が実現するという意味で整合する。"
- type: related
  target: K1754
  note: "K1754 は群を平均する議論が盲目であることを示した。本項の 47040・13104 は平均ではなく軌道商の全数探索であり、群平均では出ない量である（平均は |S| しか与えない）。"
- type: related
  target: K1782
  note: "本項の 3 軌道という下界を K1782 が 6 に強める。K1782 は極線スペクトル（非等方直線との交点数分布）を群を使わない軌道不変量として使い、相異なる 6 つのスペクトルを示す。本項の 3 族（47040/13104/16464 個）がそのスペクトル類のどれに入るかは未検査。"
artifacts:
- path: research/experiments/w37-involution-classes-20261207/output/runs/pseudo-m2.log
  role: log
  note: "擬対合不変 m=2: status exhausted, solutions 47040, nodes 7035052, capped 0。全 47040 解のビット列が入っている。sha256 34d643556c8e27ec0236ed4366e1facc202c702acc3d598edb0fade9cc8e49c0。"
- path: research/experiments/w37-involution-classes-20261207/output/runs/outer-m2.log
  role: log
  note: "外部対合不変 m=2: status exhausted, solutions 13104, nodes 3522789, capped 0。"
- path: research/experiments/w37-involution-classes-20261207/output/runs/class4-m2.log
  role: log
  note: "第 4 の類 (D) 不変 m=2: status exhausted, solutions 16464, nodes 983655, capped 0。sha256 f5c1246ee15f8ed36eebb98d0fe40a35f7cf8948a7e1ed11ec471ffa36c5a3bd。"
- path: research/experiments/w37-involution-classes-20261207/verify.py
  role: verifier
  note: "全 47040 + 13104 解を展開し、100 点・全 400 直線でちょうど 2 点・g-軌道の和であることを bitmask で検査する。さらに 2 族を点集合に展開して交わりが 0 であること、合計が 60144 であることを検査する。51 検査、0 失敗、2 回の実行が byte 一致。"
- path: research/experiments/w37-involution-classes-20261207/output/verify_run1.txt
  role: log
  note: "67 検査の生ログ（sha256 e1a8a7e1c0d501d559936d28bdc8fb8e033539ec0921fba868a473080e05ee8e）。"
- path: research/experiments/w37-involution-classes-20261207/output/census_involutions.json
  role: data
  note: "5 セルの nvars・軌道型・重みと rhs の分布・solutions・nodes。"
---

## 主張

`W(3,7)` の点側 `m = 2`（100 点で全直線がちょうど 2 点）を、位数 2 の 2 つの類で全数探索した。

| 対合の類 | `g^2` | 相似倍率 | 変数 | 方程式 | 不変 2-ovoid の個数 | ノード |
|---|---|---|---|---|---|---|
| 擬対合 (B) | `-I` | `+1` | 200 | 205 | **47040** | 7035052 |
| 外部 (C) | `+I` | `-1` | 208 | 206 | **13104** | 3522789 |
| 第 4 (D) | `-I` | `-1` | 200 | 226 | **16464** | 983655 |

3 セルとも `exhausted`、`capped = limited = timeout = 0`。

**(1) 3 族は点集合として互いに交わらない.** それぞれを展開して交わりを取ると 3 対すべて `0`。よって `N_2 ≥ 47040 + 13104 + 16464 = 76608`。

**(2) 2-ovoid は少なくとも 3 軌道.** `|Aut(W(3,7))| = 276595200` なので `69148800 = |G|/4` であり、「1 軌道 69148800 個」はすべての 2-ovoid の安定化群が位数 4 で互いに共役であることを意味する。位数 4 の部分群に含まれる対合はすべて同じ共役類に入る（`Z/4` なら対合は 1 個、`V_4` なら 3 個で、`V_4` の内部で互いに共役なので `G` でも共役）。ところが 3 つの族の代表はそれぞれ (B)(C)(D) の対合を安定化群に含み、K1770 の不変量（`g^2` の平方類と相似倍率）が 3 族で異なるので、その位数 2 の元は `G` で共役でない。よって 3 族は異なる軌道にあり、単一軌道ではあり得ない。

**(3) 系.** K1710 が引用する「2-ovoid は 1 軌道で 69148800 個」という記録は棄却される。また、`m=3` では対合不変解が 0 だったが `m=2` では非空なので、「2-ovoid の安定化群はつねに奇数位数」という類推も成り立たない（それは `m=3` に固有の事実である）。

## 論法

1. 模型は K1770 と同じ（`quotient.model_for(..., side="points")`、変数 = 点軌道、方程式 = 直線軌道の代表元の点数和）。係数行列は `m` に依存せず右辺だけが変わるので、`m=3` の 0 と `m=2` の非 0 は同じ模型の同じセルでの対照である。
2. 47040 と 13104 は `capped = limited = timeout = 0` の完走値であり、上限に当たった打ち切りではない。
3. 交わりの計算は両族を整数 bitmask に展開して集合交わりを取るだけである（軌道の和としての表示が一意なので、点集合としての比較が意味を持つ）。
4. 軌道の議論は安定化群の類だけを使う。(2) の論法で「単一軌道」の仮定が矛盾する。

## 検算

`verify.py` の 67 検査が `67 checks, 0 failures`、2 回の実行が byte 一致。

- 47040 + 13104 + 16464 解すべて: 100 点、全 400 直線でちょうど 2 点、その類の `g`-軌道の和。
- 3 族の交わりが 3 対すべて `0`、合計 `76608`。
- ログの解の個数と報告値の一致、`output/systems/*.txt` と `model_for` の全方程式の一致。
- sha256: `runs/pseudo-m2.log` は `34d643556c8e27ec0236ed4366e1facc202c702acc3d598edb0fade9cc8e49c0`、`runs/outer-m2.log` は `5e3c297afe98ff631419dc39076230333df3465082df653efb4ac068d58cea7e`。

## 範囲と限界

- **`N_2` の全数は分からない。** 分かったのは下界 `76608` と「3 軌道以上」だけである。69148800 という数が「1 軌道の大きさ」として誤りであることは示したが、`N_2` が 69148800 でないことまでは示していない（たまたま総数が一致する可能性は排除していない）。棄却したのは「1 軌道である」という構造の主張である。
- 位数 3・5・7 のセル（K1749）と、位数 25 の不変 2-ovoid 4 個（K1653）との重なりは検査していない。本項は位数 2 の 3 族だけを数える。
- 第 4 の類 (D) が複数の共役類に分かれる可能性は K1770 の限界として残る。本項の 16464 は構成した代表元 1 個についての数である。
- 直線側（`Q(4,7)` の 2-ovoid = `W(3,7)` の 2-cover）は K1717 の明示構成があり、本項は触らない。K1749 は直線側で位数 3・5・7 のセルが 0 解だったと記録しており、点側と直線側で不変解の有無が違う。
- Q9.1（`m=3`）には何も主張しない。

