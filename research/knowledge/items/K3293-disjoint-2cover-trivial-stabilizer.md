---
id: K3293
title: "Y0 と素な直線側 2-cover Z が存在すれば Stab_{Aut(W(3,7))}(Z) は自明: 素数位数 2,3,5,7 の全14代表元で、Y0 と交わる直線軌道を強制0にした軌道商 0/1 系が全て解なし（p=5,7 は根の容量矛盾、p=2 の4類と p=3 の2類は HiGHS infeasible、C全数器も exhausted0）。存在すれば Aut 軌道は 276,595,200 個。Z の非存在は未証明の条件付き定理"
kind: proposition
status: computed
topics: [geometry, verification, search-methods]
aliases:
- any 2-cover disjoint from Y0 has trivial stabilizer in Aut(W(3,7))
- no involution-invariant line-side 2-cover is disjoint from Y0
- no prime-order invariant 2-cover is disjoint from Y0
- a disjoint 2-cover orbit would have size 276595200
- involution orbit-forcing closes symmetry for Y0-disjoint 2-covers
relations:
- type: depends_on
  target: K1770
  note: "Aut(W(3,7)) の対合4類（内部 A、擬対合 B、外部 C、第4類 D）の分類と代表元を使う。A は非中心 Sp 対合の代表2個、B,C,D は K1770 の明示行列。各行列のシンプレクティック相似性・射影位数・直線軌道は本項で再計算"
- type: depends_on
  target: K1735
  note: "素数位数の完全な類表（位数3が2類、5が1類、7が6類）と代表行列を使う。奇数位数元は指数2の部分群 PSp に属するので Sp の9代表で尽きる"
- type: related
  target: K1749
  note: "K1749 は位数3,5,7の元に不変な直線側2-coverが0であることを既に全数確認している（対合は未実行）。本項はそれを再確認したうえで、4対合類すべてについて Y0 と素という条件を課した軌道商が全数0であることを加え、安定化群自明まで閉じた"
- type: related
  target: K3290
  note: "Y0 の射影像の安定化群は次数16（自明でない）。本項は射影像に限らない任意の素な Z の安定化群が自明であることを示す。両者を混同しない"
- type: related
  target: K3292
  note: "K3292 は最良 overlap-2 seed から編集距離≤40の近傍排除。本項は球内・球外を問わず素な Z の対称性を排除する。どちらも Z の大域的非存在は示さない"
- type: related
  target: K3294
  note: "擬対合不変の直線側2-coverは存在し、240秒で1428個見つかる。しかしY0と素なものは強制素の全数テストで0。存在する対称2-coverと素な対称2-coverを区別する"
- type: related
  target: K1610
  note: "点側3-ovoidの安定化群自明（K1610/K1741）の直線側2-cover・Y0素条件版。手法は軌道商と素数位数類の全数排除で同型、対象と条件は別"
artifacts:
- path: research/experiments/w37-disjoint-2cover-trivial-stabilizer-20261226/README.md
  role: source
  note: "14代表元の監査表、群論的帰結、縮約式、pseudo族の対照、限界、再現"
- path: research/experiments/w37-disjoint-2cover-trivial-stabilizer-20261226/trivial_stabilizer_audit.py
  role: verifier
  note: "代表行列の M^T J M=cJ・射影位数・直線軌道を再計算し、Y0交差軌道を強制0にした縮約0/1式を生成。根容量矛盾または scipy.optimize.milp(HiGHS) で判定。Cとは独立なPython実装"
- path: research/experiments/w37-disjoint-2cover-trivial-stabilizer-20261226/output/independent_audit.json
  role: certificate
  note: "14代表元の行列・位数・c・軌道長分布・強制0数・自由変数/容量・根矛盾行・HiGHS status、all_zero=true"
- path: research/experiments/w37-disjoint-2cover-trivial-stabilizer-20261226/output/independent_audit.log
  role: log
  note: "独立監査の全行ログ。6セルはHiGHS infeasible、8セルは根容量矛盾、exit0"
- path: research/experiments/w37-disjoint-2cover-trivial-stabilizer-20261226/output/c_quotient_enumeration.json
  role: data
  note: "既存C全数器 quotient_search による同じ14セルの参考結果: 全件 status exhausted, solutions0, capped0（根矛盾セルは nodes0、他は255–482ノード）"
scope: "W(3,7) の固定 K2903 2-cover Y0 と素な直線側2-cover Z の存在を仮定したときの、Aut(W(3,7))=PGSp(4,7) 内の安定化群。素数位数2,3,5,7の全共役類代表14個の g-不変かつ Y0 と素な縮約0/1系を全数判定する。Z 自体の存在・非存在、非対称な Z の列挙、Y0 と素でない対称2-coverの全数は対象外。"
evidence: |
  **(1) 群論的枠組み**
  `Aut(W(3,7)) = PGSp(4,7)`、位数 `276,595,200 = |Sp(4,7)| = 2^9·3^2·5^2·7^4`
  （q=7 は素数体なので体自己同型なし）。`PSp(4,7)` は指数2。
  Z が Y0 と素な2-coverで Stab(Z)≠1 なら、Cauchy の定理で Stab(Z) に素数位数
  p∈{2,3,5,7} の元 g が存在する。p が奇数のとき g∈PSp。PSp=Sp/{±I} の
  位数 p 元は Sp の位数 p 元に持ち上がり（g^p=-I なら -g が位数 p）、
  p=2 は K1770 の4類。これで全素数位数元が代表元の共役で尽きる。

  **(2) 縮約系**
  g の直線への作用の軌道を O_k とする。g-不変な2-coverは x_k∈{0,1} で
  `Σ_k |O_k∩p| x_k = 2`（各点p、軌道代表で足りる）かつ `Σ_k |O_k| x_k=100`。
  `Z∩Y0=∅` なら O_k∩Y0≠∅ の x_k は0。強制後、自由変数について
  各行の最大寄与が右辺未満なら根で不可能、そうでなければ0/1 MILP。

  **(3) 14代表元と結果** 全代表で `M^T J M=cJ` (c∈{1,2,4,6}) と射影位数を独立検証。
  ```
    cell              pord c  line_orbits(sizes)   forced0 free/cap root_rows verdict
    A_inner_diag_a      2  1  232 (1:64,2:168)        94     138/228     0     HiGHS infeasible
    A_inner_diag_b      2  1  232 (1:64,2:168)        94     138/228     0     HiGHS infeasible
    B_pseudo            2  1  204 (1:8,2:196)         81     123/240     0     HiGHS infeasible
    C_outer             2  6  205 (1:10,2:195)        87     118/228     0     HiGHS infeasible
    D_class4            2  6  225 (1:50,2:175)        88     137/233     0     HiGHS infeasible
    p3_00               3  1  140 (1:10,3:130)        79      61/167     0     HiGHS infeasible
    p3_01               3  1  144 (1:16,3:128)        81      63/165     0     HiGHS infeasible
    p5_02               5  1   80 (5:80)              62      18/90     28     root contradiction
    q7_211a              7  1   64 (1:8,7:56)         58       6/6     106     root contradiction
    q7_211b              7  1   64 (1:8,7:56)         58       6/6     106     root contradiction
    q7_22a               7  1   58 (1:1,7:57)         50       8/50     53     root contradiction
    q7_22b               7  1   70 (1:15,7:55)        51      19/67     38     root contradiction
    q7_4a                7  1   58 (1:1,7:57)         53       5/35     52     root contradiction
    q7_4b                7  1   58 (1:1,7:57)         53       5/35     52     root contradiction
  ```
  全14セルで解0。独立検算は (a) 既存 C 全数器 quotient_search: 全14
  `status exhausted, solutions0, capped0, timeout0`（ルート矛盾セルは nodes0、
  他は255–482ノード）、(b) C を使わない NumPy/SciPy HiGHS 0/1 監査:
  6セル infeasible、8セルは明示的根容量矛盾。出力は
  `output/independent_audit.json` と `output/c_quotient_enumeration.json`。

  **(4) 帰結** Stab(Z) は素数位数元を持たず `Stab(Z)=1`。よってその
  `Aut(W(3,7))`-軌道は276,595,200個の相異なる2-coverからなる。
  Aの2行列は同じ縮約系を与えた（非中心Sp対合は1類）。C,Dのc=6は非平方=外側coset。

  **限界** 条件付き命題であり、素な Z が存在することも存在しないことも証明しない。
  非対称 Z の探索・非存在、任意2-coverの分類は未決。K3292 の近傍排除とも独立で、
  球外の対称解も本項が排除するが、非対称解は残る。
---
+
+## 要約
+
+固定 `Y0` と素な直線側 2-cover が存在するなら、その `Aut(W(3,7))` 安定化群は
+自明である。素数位数 2,3,5,7 の全14代表元について、`Y0` の直線を含む軌道を
+0に強制した軌道商 0/1 系が全数で解なしとなる。奇数位数の不変2-coverが
+存在しないこと（K1749）と合わせると、非自明な安定化群の素数位数元が必ず
+引っかかる。よって解の軌道は最小でも 276,595,200 個。ただしこれは条件付きの
+構造定理で、素な 2-cover の存在・非存在は決めない。
+
+詳細な監査表と再現は
+[実験 README](../experiments/w37-disjoint-2cover-trivial-stabilizer-20261226/README.md)。
*** End Patch
