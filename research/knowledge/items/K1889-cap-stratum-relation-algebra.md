---
id: K1889
title: "cap 層の関係代数：orbital 数 r を 9 層で厳密決定（最大 446、交差サイズは 8 種類しかない）、可換な association scheme になるのは 9 層中 5 層だけ — GQ(2,4) の 216 は可換でなく対称でもない（0-based orbital 7 と 8 が転置対）"
kind: computation
status: computed
topics: [geometry, reconfiguration, verification]
aliases:
- centralizer algebra of a cap stratum
- orbitals of a cap stratum
- cap strata are not commutative association schemes
- non-commutative cap relation algebra
- non-self-dual orbital pair in GQ(2,4)
- 交差サイズは orbital を分離しない
relations:
- type: extends
  target: K1881
  note: "K1881 は交差サイズの fibre 数（p-vector が区別できる数）を測り、2 層だけが交差正則と結論した。本項は orbital 数 r を厳密に与える。fibre 数 ≤ r が成り立ち（同じ orbital の 2 元は G 同値なので p-vector が一致する）、5 層で一致、W(3,3) 7-cap 層では 64 ≤ 392 で狭義、H(3,4) 7-cap 層では K1881 の 194 が 50-cap 標本の下界なので 194 ≤ 446 としか言えない。H(3,4) の 9-cap 2 軌道は K1881 が層全体（40+160）で数えているため比較から除く"
- type: depends_on
  target: K1880
  note: "層の頂点集合と min_separation の値を K1880 と照合する（同一の 7 層で一致）。構造定数と可換性は K1880 が測っていない量"
- type: depends_on
  target: K1879
  note: "H(3,4) の 9-cap 層が 40+160 の 2 軌道であることを使う。本項の r は各軌道ごとに定義される"
- type: related
  target: K1888
  note: "K1888 は最大交差 orbital の連結性から ed = sep を証明する。本項の orbital 分解がその検査の土台で、W(3,3) の層にサイズ 1 の最大交差 orbital（非連結）が存在することが any 判定の必要性の根拠になる"
artifacts:
- path: research/experiments/cap-relation-algebra-20261209/algebra.py
  role: solver
  note: "orbital 分解、transporter の BFS、16 bit の class table、構造定数、可換性判定。r ≤ 10 の層は全 k、r > 24 の 2 層は反例が出るまで k を走査"
- path: research/experiments/cap-relation-algebra-20261209/output/algebra.json
  role: data
  note: "9 層の r・orbital サイズ・交差・自己双対性・可換性の判定と反例・不交差 orbital のサイズ・k_tested（実測）と k_planned（計画）"
- path: research/experiments/cap-relation-algebra-20261209/test_algebra.py
  role: verifier
  note: "構造定数を 0/1 行列の密な積と比較（doily 20 頂点、全数）、可換性を密な積で再判定、GQ(2,4) 216 の非可換性と非自己双対性、H(3,4) 216 の可換性"
- path: research/experiments/cap-relation-algebra-20261209/README.md
  role: source
  note: "定義（coherent configuration と可換な association scheme の区別）・結果表・較正・限界"
scope: "doily 点 2 層、H(3,4) 点 4 軌道、GQ(2,4) 線 2 層、W(3,3) 点 1 層の 9 層。可換性は r ≤ 10 の 7 層では全 k について厳密。r = 446 と 392 の 2 層は計画 21/23 本の k 標本のうち実際に評価したのは 2 本ずつ（最初の反例で停止）で、反例が見つかったので『非可換』は厳密、可換と判定した層は無い。W(3,4) の関係代数は群を列挙できないため未計算（120 ovoid の交差 {1,5} という較正のみ計算）。"
evidence: |
  層 `F` を単一 `G`-軌道、`H = Stab_G(C0)` とする。`End_G(C[F])` は `H` の `F` 上の軌道
  （orbital）が張る。対角関係は orbital なので orbital は coherent configuration を作る。
  構造定数を `A_i A_j = Σ_k p_ij^k A_k` で定めると、本項では **可換な association scheme**
  を「`p_ij^k = p_ji^k` がすべての添字で成り立つ coherent configuration」と定義する
  （非可換な association scheme を許す流儀もあるので、ここでは常に「可換な」を付ける）。

  **結果 1（orbital 数）。** 添字はすべて 0-based。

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
  下界で、5 層では一致する（`H(3,4)` の 216 は `1+(2+3+1) = 7`、`GQ(2,4)` の 216 は
  `1+(4+3+1+1) = 10`、`GQ(2,4)` の 72 は `1+(2+1+1) = 5`、doily は `1+(2+1) = 4` と `1+1 = 2`）。
  `W(3,3)` 7-cap 層は `K1881` の 64 に対し 392 で狭義。`H(3,4)` 7-cap 層は `K1881` の 194 が
  50-cap 標本の下界なので `194 ≤ 446` としか言えない（真の fibre 数が 446 より小さいかは未決）。
  `H(3,4)` の 9-cap 2 軌道（`r = 3` と `r = 8`）は、`K1881` が層全体 200 で数えているため
  比較に含めない。

  **結果 2（可換性）。** 9 層のうち 5 層が可換（全 k を走査）、4 層が非可換。非可換は
  すべて具体的な反例 `(i, j, k)` で示すので厳密で、未決の層は無い。

  ```
  非可換の層              反例 (i, j, k)   非可換な (i, j, k) の数   走査した k
  H(3,4) 点 9-cap 160        (2, 3, 1)              72            全 k（r = 8）
  GQ(2,4) 線 5-cap 216       (3, 7, 2)             174            全 k（r = 10）
  H(3,4) 点 7-cap 4320       (1, 4, 8)           未計算           2 本（計画 21）
  W(3,3) 点 7-cap 2880       (2, 3, 1)           未計算           2 本（計画 23）
  ```

  非可換な三つ組の数は順序付き `(i, j, k)` の個数で、`(i,j,k)` と `(j,i,k)` を別に数える
  （`GQ(2,4)` の 174 は無順序では 87）。「走査した k」が 2 本なのは実装が最初の反例で
  止まるためで、`k_tested`（実測）と `k_planned`（計画）を分けて記録してある。

  `GQ(2,4)` の 216 は完全な反例で、10 個の orbital のうち **0-based で 7 と 8 が非自己双対**
  （互いに転置の相手）である。したがってこの層の関係代数は
  (a) 可換でなく、(b) 対称でもない。可換な Bose–Mesner 代数としての Delsarte 型線形計画法は
  この層にそのままは適用できない（非可換・非対称でも別の手法が使える可能性は排除しない）。

  **結果 3（サイズ 1 の不交差 orbital）。** 2 層は「不交差」関係の中にサイズ 1 の orbital を持つ。

  ```
  doily 点 3-cap (20):   不交差の相棒は 10 個 = サイズ 9 の orbital + サイズ 1 の orbital
                         サイズ 1 の相手は残り 3 頂点の三角形（集合としての相補）で、
                         10 対の完全マッチングになる。ラベルだけから作って確認済み
  GQ(2,4) 線 6-cap (72): 不交差の相棒は 21 個 = サイズ 20 の orbital + サイズ 1 の orbital
                         サイズ 1 の orbital は 36 成分（サイズ 2）からなる完全マッチング
                         ただし「集合としての相補」であることは確認していない
  H(3,4) 点 5-cap (216): 不交差の相棒は 120 個 = サイズ 60 + サイズ 60、サイズ 1 は無い
  ```

  **較正。** (a) 密な 0/1 行列の積との一致（`A_i A_j = Σ_k p_ij^k A_k` を doily 20 頂点で全数）。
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
  `r = 446` で、`K1881` の fibre 数（同一層では 50-cap 標本の下界 194）を大きく上回る。
* **可換性は「可換な association scheme か」の判定**。可換でなければ Bose–Mesner 代数を
  前提にした Delsarte 理論の入口が閉じる。`GQ(2,4)` の 216 が可換でなく対称でもないことは、
  この層の orbital 関係が距離的正則構造の候補にならないことを意味する（別の構造の不在は
  示さない）。
* **サイズ 1 の不交差 orbital** は、群を使わずに「1 つだけ特別な不交差相手」を同定できる
  ことを意味する。doily では相補三角形、`GQ(2,4)` では 6-cap の相手で、いずれも完全マッチング。

## 限界

* `r > 24` の 2 層は可換性を標本で見た。反例が出たので「非可換」は厳密だが、走査したのは
  2 本ずつで、可換と判定した層は無い（`k_tested` と `k_planned` を分けて記録）。
* 大きい層では最大交差 orbital の連結性しか計算していない。
* `W(3,4)`（位数 979200 = `|PSp(4,4)|`、`|PΓSp(4,4)| = 1958400`。2026-12-09 訂正、旧文の 652800 は誤り）は群を列挙できず関係代数は未計算。120 ovoid の交差 `{1,5}` という
  較正のみ計算済み。
