---
id: K1889
title: "cap 層の関係代数：orbital 数 r を 9 層で厳密決定（最大 446、交差サイズは 8 種類しかない）、9 層中 4 層が非可換で association scheme でない — GQ(2,4) の 216 は 174 個の非可換三つ組と非自己双対 orbital 対を持つ"
kind: computation
status: computed
topics: [geometry, reconfiguration, verification]
aliases:
- centralizer algebra of a cap stratum
- orbitals of a cap stratum
- cap strata are not association schemes
- non-commutative cap relation algebra
- non-self-dual orbital pair in GQ(2,4)
- 交差サイズは orbital を分離しない
relations:
- type: extends
  target: K1881
  note: "K1881 は交差サイズの fibre 数（p-vector が区別できる数）を測り、2 層だけが交差正則と結論した。本項は orbital 数 r を厳密に与える。fibre 数 ≤ r が成り立ち、5 層で一致・2 層で狭義（H(3,4) 7-cap は 194 ≤ 446、W(3,3) 7-cap は 64 ≤ 392）"
- type: depends_on
  target: K1880
  note: "層の頂点集合と最小分離の値を K1880 と照合する（両実装で一致）。本項の構造定数と可換性は K1880 が測っていない量"
- type: depends_on
  target: K1879
  note: "H(3,4) の 9-cap 層が 40+160 の 2 軌道であることを使う。本項の r は各軌道ごとに定義される"
- type: related
  target: K1888
  note: "K1888 は最大交差 orbital の連結性から ed = sep を証明する。本項の orbital 分解がその検査の土台で、W(3,3) の層にサイズ 1 の最大交差 orbital が存在することが any 判定の必要性の根拠になる"
artifacts:
- path: research/experiments/cap-relation-algebra-20261209/algebra.py
  role: solver
  note: "orbital 分解、transporter の BFS、16 bit の class table、構造定数、可換性判定。小さい層は全 k、大きい層は stride 標本"
- path: research/experiments/cap-relation-algebra-20261209/output/algebra.json
  role: data
  note: "9 層の r・orbital サイズ・交差・自己双対性・可換性の判定と反例・不交差 orbital のサイズ"
- path: research/experiments/cap-relation-algebra-20261209/test_algebra.py
  role: verifier
  note: "構造定数を 0/1 行列の密な積と比較（doily 20 頂点）、可換性を密な積で再判定、GQ(2,4) 216 の非可換性と非自己双対性、H(3,4) 216 の可換性"
- path: research/experiments/cap-relation-algebra-20261209/README.md
  role: source
  note: "定義（coherent configuration と association scheme の区別）・結果表・較正・限界"
scope: "doily 点 2 層、H(3,4) 点 4 軌道、GQ(2,4) 線 2 層、W(3,3) 点 1 層の 9 層。可換性は r ≤ 10 の 7 層では全 k について厳密、r = 446 と 392 の 2 層では k を 21/22 本標本化した検査（反例が出たので非可換は厳密、可換側は未決）。W(3,4) は群を列挙できないため未計算。"
evidence: |
  層 `F` を単一 `G`-軌道、`H = Stab_G(C0)` とする。`End_G(C[F])` は `H` の `F` 上の軌道
  （orbital）が張る。対角関係は orbital なので orbital は coherent configuration を作り、
  構造定数 `p_ij^k` を `A_i A_j = Σ_k p_ij^k A_k` で定めると
  **可換（`p_ij^k = p_ji^k`）⟺ association scheme** である。

  **結果 1（orbital 数）。**

  ```
  盤          k    N    |H|     r    交差サイズの種類（対角含む）
  doily 点    3    20    36     4        3
  doily 点    5     6   120     2        2
  H(3,4) 点   5   216   240     7        4
  H(3,4) 点   7  4320    12   446        8
  H(3,4) 点   9    40  1296     3        3
  H(3,4) 点   9   160   324     8        5
  GQ(2,4) 線  5   216   240    10        5
  GQ(2,4) 線  6    72   720     5        4
  W(3,3) 点   7  2880     9   392        8
  ```

  交差サイズは 8 種類しかない層に orbital が 446 個ある。`K1881` の fibre 数は orbital 数の
  下界で、`H(3,4)` 7-cap 層の 194、`W(3,3)` 7-cap 層の 64 に対し本項の `r` は 446 と 392。
  5 層では両者が一致する（`H(3,4)` の 216 は `1+(2+3+1) = 7`、`GQ(2,4)` の 216 は
  `1+(4+3+1+1) = 10`、`GQ(2,4)` の 72 は `1+(2+1+1) = 5`、doily は `1+(2+1) = 4` と `1+1 = 2`）。
  fibre 数 ≤ `r` は「同じ orbital の 2 元は `G` 同値なので p-vector が一致する」ことから従う。

  **結果 2（可換性）。** 9 層のうち 5 層が可換、4 層が非可換。

  ```
  非可換の層                 反例 (i, j, k)   非可換な (i, j, k) の数   検査範囲
  H(3,4) 点 9-cap の 160       (2, 3, 1)               72             全 k（r = 8）
  GQ(2,4) 線 5-cap の 216      (3, 7, 2)              174             全 k（r = 10）
  H(3,4) 点 7-cap の 4320      (1, 4, 8)            未計算            k を 21 本標本
  W(3,3) 点 7-cap の 2880      (2, 3, 1)            未計算            k を 22 本標本
  ```

  「非可換な (i, j, k) の数」は 3 つ組すべてを走査した層だけの値。標本化した 2 層は
  最初に見つかった反例だけを記録する（反例の存在自体は厳密）。

  `GQ(2,4)` の 216 は完全な反例で、10 個の orbital のうち **7 と 8 が非自己双対**
  （互いに転置の相手）である。したがってこの層の関係代数は
  (a) 可換でなく、(b) 対称でもない。Delsarte 型の線形計画法をそのまま適用できない。

  **結果 3（相補対合）。** 2 層は「不交差」関係の中にサイズ 1 の orbital を持つ。

  ```
  doily 点 3-cap (20):   不交差の相棒は 10 個 = サイズ 9 の orbital + サイズ 1 の orbital
                         サイズ 1 の相手は相補三角形（残り 3 頂点の三角形）で、10 対の完全マッチング
  GQ(2,4) 線 6-cap (72): 不交差の相棒は 21 個 = サイズ 20 の orbital + サイズ 1 の orbital
                         サイズ 1 の orbital は 36 成分（サイズ 2）からなる完全マッチング
  H(3,4) 点 5-cap (216): 不交差の相棒は 120 個 = サイズ 60 + サイズ 60、サイズ 1 は無い
  ```

  **較正。** (a) 密な 0/1 行列の積との一致（`A_i A_j = Σ_k p_ij^k A_k` を 20 頂点で全数）。
  (b) 全群走査で作った class table との一致。(c) `Γ_i` の成分を素朴 BFS と一致。
  (d) `W(3,4)` の 120 ovoid は交差 `{1,5}` のみで不交差対 0 個（`K1820` の双対の q=4）。
  (e) 行和 = orbital サイズ、`p^k` 列の和 = `N`、対角 orbital の行と列、を assert で検査。
  (f) ドライバ 2 回でバイト一致。

  **誤りの記録。** 最大交差 orbital を「サイズ ≥ 2」で選んでいたため、`W(3,3)` の
  サイズ 1 の最大交差 orbital を対角と混同して落とした。直接数え上げとの assert を入れて修正。
---

# cap 層の関係代数

## 動機

round 50–58 は層を集合として扱ってきた（個数・軌道・交換距離）。本項は層が持つ**代数**、
すなわち置換加群の centralizer 代数を見る。層が単一軌道ならこれは orbital が張る有限次元代数で、
次元（orbital 数）・構造定数・可換性が基本量になる。

## 読み方

* **orbital 数 `r` は「層の対称性が区別できる関係の数」**。`r` が大きいほど交差サイズという
  粗い統計では捉えられない構造がある。`H(3,4)` の 7-cap 層は交差が 8 種類しかないのに
  `r = 446` で、`K1881` の fibre 数 194 の 2 倍以上ある。
* **可換性は association scheme かどうかの判定**。非可換なら Delsarte 理論の入口が閉じる。
  `GQ(2,4)` の 216 が非可換かつ非対称であることは、この層を「距離的正則グラフの族」として
  扱えないことを意味する。
* **サイズ 1 の不交差 orbital** は「相補」という座標も群も使わない同定を与える。doily では
  相補三角形、`GQ(2,4)` では 6-cap の相補相手で、いずれも完全マッチングになる。

## 限界

* `r > 24` の 2 層は `k` を標本化して可換性を検査した。反例が出たので「非可換」は厳密だが、
  「可換」側は未決（`commutative: null`）。
* 大きい層では最大交差 orbital の連結性しか計算していない。
* `W(3,4)`（位数 652800）は群を列挙できず未計算。
