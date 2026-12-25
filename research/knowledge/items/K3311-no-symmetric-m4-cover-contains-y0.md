---
id: K3311
title: "固定 Y0 を含む m=4 直線 cover は素数位数 2,3,5,7 のどの対称性も持てない: 全14代表元で Y0 交差軌道を強制1にした g不変m4軌道商0/1系が解なし（5セル HiGHS infeasible、9セル根容量矛盾）。よって対称な容器Cから非対称Z=C∖Y0を生む道も全て閉じた。非対称容器は未決"
kind: computation
status: computed
topics: [geometry, verification, search-methods]
aliases:
- no prime-order invariant m=4 line cover contains Y0
- Y0 is contained in no symmetric m=4 cover under any prime-order class of Aut(W(3,7))
- symmetric container loophole for a disjoint 2-cover is closed
- forced-one orbit quotient for Y0-containing m=4 covers
relations:
- type: depends_on
  target: K1770
  note: "対合4類（A内部×2代表,B疑似,C外部,D第4類）の代表行列を使う。各行列のシンプレクティック相似性・位数・軌道はK3293/READMEで検証済み"
- type: depends_on
  target: K1735
  note: "位数3が2類、5が1類、7が6類の完全類表と代表行列。奇数位数元はPSpに属するのでSp代表で尽きる"
- type: related
  target: K3293
  note: "K3293は『Y0と素なZがg不変』なら矛盾することを示した。本項はより弱い条件『Y0を含むm4容器Cがg不変』も全素数位数類で不可能と示す。K3293の直接の系ではなく追加の有限計算"
- type: related
  target: K3310
  note: "K3310で対称g不変m4 coverは実在する（疑似,位数3×2,位数5）。本項はそれらを含め、素数位数不変m4でY0を含むものは存在しないと全数監査。K3310の4個のY0重なりは51–58で含まない"
- type: related
  target: K2947
  note: "固定Y0のm=4拡張のうち、容器C=Y0∪Zが素数位数対称を持つ場合は完全に排除。任意の非対称m4容器・非自己同型Zが残る唯一の一般ケース"
- type: related
  target: K3292
  note: "K3292の最良seed近傍≤40排除とは独立。本項はY0を含む任意の対称m4容器を排除するが、非対称容器は排除しない"
artifacts:
- path: research/experiments/w37-symmetric-m4-covers-20261226/README.md
  role: source
  note: "強制1の定義、14セル監査表、非対称容器が残ることの明示、再現"
- path: research/experiments/w37-symmetric-m4-covers-20261226/solve_invariant_m4.py
  role: solver
  note: "--mode contain: Y0の直線を含むg軌道を全て1に強制し、残り荷重式をHiGHS 0/1 MILPで判定。--mode solutionsはK3310の有界探索"
- path: research/experiments/w37-symmetric-m4-covers-20261226/output/contain_Y0_audit.json
  role: certificate
  note: "14代表元全件の nvars・forced1数・自由変数・status。A×2,B,C,Dの5セル infeasible、p3×2,p5×1,p7×6の9セル root_contradiction、solutions0"
- path: research/experiments/w37-symmetric-m4-covers-20261226/output/contain_Y0_audit.log
  role: log
  note: "強制1監査の実行ログ"
scope: "W(3,7) の固定 K2903 Y0 と、素数位数2,3,5,7の全14代表元gについて、Y0を含むg不変な直線側m=4 cover（200直線、各点4本）の存在。非対称なm=4容器、g不変でないZ、任意の素な2-coverの存在・非存在は対象外。"
evidence: |
  **(1) 条件** C を g-不変な直線側m=4 cover（200直線、各点4本）とする。
  g不変なので C は直線上の <g>-軌道 O_k の合併で、変数 x_k∈{0,1}。
  Y0⊂C なら、O_k∩Y0≠∅ の全 x_k は1に固定される。残りの自由変数について
  ```
    Σ_{k自由} |O_k∩p| x_k = 4 − Σ_{k強制1} |O_k∩p|   （各点p; 軌道代表）
    Σ_{k自由}|O_k| x_k = 200 − Σ_{k強制1}|O_k|
  ```
  をHiGHS 0/1 MILPで解く。右辺が負または自由変数の最大寄与を超える行があれば
  根で直ちに不可能。

  **(2) 結果（全14代表元）**
  ```
    cell                 nvars forced1 free  status             time_s
    A_inner_diag_a        232     94    138  infeasible           2.2
    A_inner_diag_b        232     94    138  infeasible           3.2
    B_pseudo              204     81    123  infeasible           3.3
    C_outer               205     87    118  infeasible           2.8
    D_class4              225     88    137  infeasible           2.6
    p3_00                 140     79     61  root_contradiction    2.4
    p3_01                 144     81     63  root_contradiction    2.5
    p5_02                  80     62     18  root_contradiction    2.5
    q7_211a                64     58      6  root_contradiction    2.3
    q7_211b                64     58      6  root_contradiction    2.6
    q7_22a                 58     50      8  root_contradiction    2.3
    q7_22b                 70     51     19  root_contradiction    2.0
    q7_4a                  58     53      5  root_contradiction    2.2
    q7_4b                  58     53      5  root_contradiction    2.2
  ```
  全14セルで0解。5セルは HiGHS status2 INFEASIBLE（models with free138,
  138,123,118,137）。9セルは右辺4に対し自由寄与最大が0/1/7等または
  サイズ右辺に自由容量が不足する明示的な根容量矛盾。

  **(3) 帰結**
  固定Y0を含むm4 line cover Cが素数位数の自己同型gを持つことはない。すなわち
  「Z=C∖Y0 は非対称でも、容器Cが対称」という抜け道は素数位数gについては無い。
  もしそのようなg不変Cが存在すればK3311の強制1系に0/1解が存在するはずで矛盾。
  一方、非対称なm4容器C（Aut安定化群自明）がY0を含む可能性は排除しない。
  Z自身が素ならK3293でStab(Z)=1、容器Cも本項でStab(C)=1でなければならず、
  Y0拡張が存在するならC,Zとも完全非対称でなければならない。

  **限界** 素数位数の対称性についての有限計算。合成位数のみを安定化群に持つ容器
  （それでも素数位数部分群を含むので、対称性を持つなら素数位数元を持つ点に注意:
  非自明な有限群は常に素数位数元を含むため、実は本項の14代表元全数で「任意の
  非自明対称性を持つg不変m4容器」を排除したことになる。ただし非自明な自己同型を
  持たない容器は残る）。Zの存在・非存在、非対称m4の分類、固定Y0拡張は未決。
---

## 要約

固定 `Y0` を含む直線側 m=4 cover が、素数位数2,3,5,7のどの対称性も持てないことを
14代表元の軌道商で全数確認した。`Y0` を含むなら `Y0` の直線を含む全 `g`-軌道が
選ばれるので、それらを1に固定して残りをHiGHSで解くと全件解なし（5セルinfeasible、
9セル根矛盾）。したがって「対称な容器 `C` の中に非対称な `Z=C∖Y0` が隠れる」道も
全て閉じた。残るのは容器も `Z` も完全非対称な場合のみだが、その存在は未決。

詳細は [実験 README](../experiments/w37-symmetric-m4-covers-20261226/README.md)。
