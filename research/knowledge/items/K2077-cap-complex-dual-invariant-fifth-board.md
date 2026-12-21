---
id: K2077
title: "cap complex は双対不変量で、4 盤 census は (3,3) の片側だけを持っていた。欠けていた第 5 盤 Δ(Q(4,3))（= W(3,3) の partial spread complex）は f = (40,540,3240,9450,13824,10800,5400,1755,360,36)、χ = 283。doily 自己双対（明示的全単射）と GQ(2,4)↔H(3,4) の 2 つの双対性 control が一致し、W(3,3) 側だけが layer 6 で分岐する"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "the cap complex is invariant under the duality of generalized quadrangles"
- "the four-board census was missing exactly one board, the dual of W(3,3)"
- "the partial-spread complex of W(3,3) is the cap complex of Q(4,3)"
- "Delta(Q(4,3)) has f-vector (40,540,3240,9450,13824,10800,5400,1755,360,36) and chi = 283"
- "the two GQ(3,3) agree exactly through layer 5 and separate at layer 6"
- "the doily's two sides are isomorphic as complexes, by an explicit bijection on 15 vertices"
- "cap complex は双対で閉じている"
- "Q(4,3) が census の欠けた第 5 盤"
- "点側と直線側は layer 5 まで一致し 6 で分岐する"
relations:
- type: depends_on
  target: K1716
  note: "W(3,3) の spread は 36 個という全数。本項はそれを Δ(Q(4,3)) の top layer として独立に再計算し、36 で一致することを gate に使う（この数は本項の新規性ではない）"
- type: depends_on
  target: K2033
  note: "Δ(W(3,3)) の f-vector 7 layer。本項の点側 gate はこれを再計算して一致を確認する。mod 2 環 F_2[a]/(a⁴) は K2033 が M(W(3,3)) についての結果であり、Δ の環ではないので本項は使わない"
- type: related
  target: K2059
  note: "4 盤の π₁ census。本項は同じ 4 盤の双対側を作り、双対側もすべて π₁ = 1 であることを同じ edge-path 消去で確認した（K2078 が記録）"
- type: related
  target: K1732
  note: "Q(4,q) の m-ovoid spectrum。本項が読むのは m-ovoid（一様な被覆）ではなく cap complex 全体（部分 spread の複体）で、対象が違う"
- type: related
  target: K1827
  note: "W(3,q) の最大 cap 全数。dual 側の top layer は spread であり最大 cap ではないので、数を流用せず独立に数えた"
artifacts:
- path: research/experiments/q43-partial-spread-complex-20261210/dualside.py
  role: solver
  note: "line を点 graph の (s+1)-clique として構成し（GQ では pairwise collinear な点は 1 直線上にある）、builder が明示的な line table を持つ盤では集合として一致を assert する。双対盤の adjacency は line 同士の交わり。層別 cap 全数・境界 rank（F_2 は bitmask、F_p は (-1)^j 付き sparse）・nerve・purity/ridge/連結成分・graph 同型"
- path: research/experiments/q43-partial-spread-complex-20261210/run.py
  role: solver
  note: "駆動。点側は round 60 の spectrum・top layer・tau、round 62 の complexes.json（Δ と M）、round 70 の doily M に対して全て assert し、双対側は doily 自己同型・(2,4)/(4,2) 相互一致・K1716 の 36 で assert する。H(3,4) の点側は GQ(2,4) の双対と同一複体（builder の構成上）なので再計算せず、f-vector 一致を条件に再利用する"
- path: research/experiments/q43-partial-spread-complex-20261210/output/dualside.json
  role: data
  note: "8 複体すべての f-vector・reduced Betti・M と nerve・tau・coverage・π₁。sha256 f6b8af2a7ebd5a5a1bb93c77e849327fc119cb141e36eee806ef361a64890fac、2 回連続で同一"
- path: research/experiments/q43-partial-spread-complex-20261210/test_dualside.py
  role: verifier
  note: "24 tests。doily の line を 6 元集合の 3 分割として独立に構成して比較、双対盤の SRG パラメータ、2^15 全列挙との cap 一致、(2,4)/(4,2) 相互の f-vector、符号無し境界の rank が壊れること、nerve の幅を測ってから列挙を拒否すること"
---

# 何をしたか

GQ(s,t) の cap は「どの直線とも高々 1 点で交わる点集合」である。盤 b の直線は双対盤 b* の点であり、b の 2 直線が b* で collinear なのは交わるときそのものであるから

```
b* の cap complex  =  { b の pairwise skew な直線の集合 }
                   =  b の partial spread complex
```

であり、b → b* は involution である。よって **cap complex は双対不変量**である。一方、最大 cap が生成する部分複体 M は双対不変ではない（b と b* の最大 cap は別の集合族だから）。

round 62–74 の 4 盤 census は (2,2), (2,4), (3,3), (4,2) という order を持っていた。これは (2,4)/(4,2) の両方と、自己双対な (2,2) を含む。ところが (3,3) は W(3,3) しか含まない。しかし GQ(3,3) は W(3,3) と Q(4,3) の 2 つで、互いに双対である。**census はちょうど 1 盤、W(3,3) の双対を欠いていた。**

# 結果

| 盤 | 点側 f-vector | 双対側 f-vector |
|:--|:--|:--|
| doily | (15,60,80,30,6) | (15,60,80,30,6) |
| GQ(2,4) | (27,216,720,1080,648,72) | (45,720,5280,19080,34200,29280,11520,1800,200) |
| W(3,3) | (40,540,3240,9450,13824,10080,2880) | **(40,540,3240,9450,13824,10800,5400,1755,360,36)** |
| H(3,4) | (45,720,5280,19080,34200,29280,11520,1800,200) | (27,216,720,1080,648,72) |

第 5 盤 Δ(Q(4,3)) は 45,445 faces、次元 9、χ = 283。

W(3,3) の両側は **layer 5 まで完全に一致し（40, 540, 3240, 9450, 13824）、layer 6 で分岐する**（10080 対 10800）。これは偶然ではなく、(s,t) だけで決まる層は (3,3) で両側同じで、幾何が違える最初の層が違う最初の層だというだけである。ただし「一致する範囲」を明示しておくことに意味がある。差が出る層より下では、双対性は何も区別しない。

dual 側の top layer は 36。これは W(3,3) の spread の全数で、K1716 の独立な全数と一致する。

# controls（実行前に固定した 3 つ）

1. **doily は自己双対**なので、両側は単に個数が等しいのではなく **複体として同型**でなければならない。15 頂点の明示的な全単射を構成し、face 集合が一致することを確認した（191 faces）。これは構成に依存しない本物の検査である。
2. **GQ(2,4) の双対は H(3,4)** なので、Σ(GQ(2,4))（= 45 点側）は H(3,4) の spectrum を再現する。f-vector 一致、reduced Betti も `(0,0,0,0,387,24,1,0,0)` で一致。**これが control 3 で、実際に独立な検査になる。**
3. 逆向き（Σ(H(3,4)) が GQ(2,4) の 27 点側になること）は**構成上そうなる**：builder は GQ(2,4) 盤を H(3,4) の直線側として作るので、両者は同一の複体である。この control は幾何の検査ではなく、実装の自己同一性の検査である（artifact も `reused_from` として開示している）。

点側の再計算は **3 盤**（doily, GQ(2,4), W(3,3)）について round 60（spectrum・top layer・tau）と round 62（Δ と M）に対して行い一致を確認した。H(3,4) の点側は GQ(2,4) の双対と同一複体なので再計算せず、f-vector 一致を条件に再利用している（`reused_from`）。round 70 の doily M に対する gate は**コードには無い**（doily M の gate は round 62 の定数に対するもの）。

# 双対側の最大 cap 部分複体と trapping

M(Q(4,3)) は 36 個の spread が生成する部分複体である（その f-vector と homology は K2078 が持つ。ここでは重複させない）。trapping depth は τ* = 4：大きさ 3 以下の partial spread はすべて spread に延長できるが、4-partial-spread は 9450 個のうち 7290 個しか延長できない。

点側の τ = 4 と数が一致するが、これは双対性の帰結ではなく偶然である（doily は 3 対 3、GQ(2,4) は 5 対 4、H(3,4) は 4 対 5 で一致しない）。

なお「j-cap 数が (s,t) だけで決まる」ことが従うのは j ≤ 2 までである：f₀ = (s+1)(st+1)、f₁ = C(f₀,2) − (t+1)(st+1)·C(s+1,2) は (s,t) の式だが、j = 3, 4 で 9450・13824 が一致するのは本項の観測であって (s,t) の恒等式ではない。j = 5 で 10080 と 10800 に分岐する。

# 限界

- 有限計算である。α は「st+1 以下で空層が出る」ことまで探索して確定させており（空層が出なければ raise する）、打ち切りはない。
- W(3,4) と H(3,9) の双対側は計算していない。W(3,4) の cap complex は最小 5 層だけで 2,497,797 faces あり、本手法の範囲外。
- 双対性は複体の同型として確認したのは doily だけである。(2,4)/(4,2) は f-vector と Betti の一致で確認しており、明示的全単射は構成していない。ただし GQ(2,4) 盤自体が extension.py で「H(3,4) の直線側」として構成されているので、この同一視は構成上の事実である。
