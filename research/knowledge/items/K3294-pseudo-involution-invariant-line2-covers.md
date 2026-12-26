---
id: K3294
title: "W(3,7) の直線側 2-cover は擬対合不変なものが実在する: round2で1428個を部分列挙、round7のcube全数探索でB疑似対合不変を少なくとも8894個（旧1428含む、新7466）に拡張。全件検証、profileは既知H_A/H_B/Y0型のみで最小Y0重なり5（旧1428では9）。一方、外部対合不変は全数0、Y0と素な擬対合不変2-coverは強制素の全数テストで0。A内部・D第4類は未決、位数3,5,7不変はK1749で全数0"
kind: computation
status: observed
topics: [geometry, verification, search-methods]
aliases:
- pseudo-involution invariant line-side 2-covers exist
- at least 1428 distinct line-side 2-covers invariant under the order-4 pseudo-involution
- no outer-involution invariant line-side 2-cover
- minimum overlap with Y0 among sampled pseudo-invariant 2-covers is 9
- order-2 line-side m=2 invariant census is non-empty for the pseudo class
relations:
- type: depends_on
  target: K1770
  note: "疑似対合 B（g^2=-I、相似倍率+1）の代表行列 g=[[0,0,-1,0],[0,0,0,-1],[1,0,0,0],[0,1,0,0]] を使う。行列位数4・射影位数2。同じ K1770 の外部対合 C 代表 diag(1,1,-1,-1) でも直線側2-coverを全数探索した"
- type: related
  target: K1749
  note: "K1749 は直線側 m=2 が位数3,5,7のどの代表元でも0解と記録し、位数2は未実行と明記した。本項は位数2のうち擬対合Bで多数の正例、外部対合Cで全数0、Y0と素な不変解はBでも全数0を加える。A,D不変の全数は未決"
- type: related
  target: K3293
  note: "擬対合不変2-coverは存在するが、その中にY0と素なものはない（強制素exhausted0）。従ってY0と素な任意の2-coverの安定化群は自明というK3293と整合し、その正例/対照を与える"
- type: related
  target: K3290
  note: "K3290 の overlap最小2は Y0 の射影像（GSp軌道）の話。本項の擬対合不変2-coverは非射影の別族で、Y0との最小重なりは部分列挙で9。自明でない安定化群を持つ点が射影像以外にも現れる"
- type: related
  target: K3291
  note: "Singer 不変の直線側2-coverは K1708 の census で0。別の対称性（擬対合）では正例が存在し、対称性次第で不変2-coverの有無が変わる"
artifacts:
- path: research/experiments/w37-disjoint-2cover-trivial-stabilizer-20261226/README.md
  role: source
  note: "擬対合不変族の定義、全件検証、重なり分布、外部対合Cの全数0、強制素0、限界、再現"
- path: research/experiments/w37-disjoint-2cover-trivial-stabilizer-20261226/analyze_pseudo_enumeration.py
  role: verifier
  note: "列挙ログの全1428解を独立に展開し、100直線・全400点荷重2・g不変・解の相異性・Y0重なりを再計算。all_verified=true"
- path: research/experiments/w37-disjoint-2cover-trivial-stabilizer-20261226/output/pseudo_full_240.log
  role: log
  note: "C全数器 quotient_search の240秒打ち切りログ。status time_limit、solutions1428、nodes10980138、capped0、timeout1。300484 bytes、SHA-256 5535e1b2a2d4d77a14d09c25174e20c57c2e2939ecdeb26b343accdb2fa7ce86"
- path: research/experiments/w37-disjoint-2cover-trivial-stabilizer-20261226/output/pseudo_involution_scan.json
  role: certificate
  note: "1428解の全件検証、軌道204（固定8・2元軌道196）、Y0重なりヒストグラム9..45、最小9は2解、最小witnessの直線と共有9直線"
- path: research/experiments/w37-disjoint-2cover-trivial-stabilizer-20261226/output/pseudo_involution_scan.log
  role: log
  note: "全1428解の独立検証ログ"
- path: research/experiments/w37-disjoint-2cover-trivial-stabilizer-20261226/output/outer_involution_unconstrained.log
  role: log
  note: "外部対合C不変の直線側m=2全数探索: status exhausted, solutions0, nodes1344285, capped0, elapsed26.6s"
- path: research/experiments/w37-sym2-round7-20261226/REPORT.md
  role: source
  note: "round7: B_pseudo m2をx0,x1,x2の8 cubeに分割し7 cubeを完全探索、最小cube000はtimeout。8894 unique coversの検証/profiles/min overlap、A/D CP-SAT・HiGHS UNKNOWNの詳細"
- path: research/experiments/w37-sym2-round7-20261226/output/B_fixed_census_union.json
  role: certificate
  note: "B疑似対合不変2-cover union8894個（6cube合計7280全exhausted+cube000 timeout1614）。旧1428全包含、新7466。profiles H_A3548,H_B2680,Y0type2666、min overlapY0=5"
- path: research/experiments/w37-sym2-round7-20261226/output/systems_m2_summary.json
  role: data
  note: "A_a,A_b,B,C,Dのm2軌道商 system情報（C_outerは先行実験でexhausted0）"
scope: "W(3,7) の直線側 m=2（100直線、各点2本）。round7でB疑似対合不変は少なくとも8894個（旧1428含む）と判明したがcube000 timeoutのため全数ではない。外部対合C不変は全数0。A内部・D第4類不変はCP-SAT210秒・HiGHS70秒ともincumbentなしのUNKNOWN。Y0と素な擬対合不変解は強制素テストで全数0（K3293）。Y0重なり最小5は観測値で非存在下限ではない。"
evidence: |
  **(1) 擬対合の行列と直線軌道**
  `g=[[0,0,6,0],[0,0,0,6],[1,0,0,0],[0,1,0,0]] (mod7)`。
  `g^T J g=J`、`g^2=-I`（行列位数4）、射影位数2（Aut(W)の対合）。
  直線への作用は固定直線8本＋2元軌道196個=204軌道。よってg不変2-coverは
  「固定8変数＋2元軌道196変数」の0/1系（各点軌道で被覆2、合計サイズ100）。
  これは K1749 が未実行としていた直線側m=2の位数2セル。

  **(2) 列挙と全件検証**
  既存 C 全数器 quotient_search（w37-quotient-exact-20261206）を
  node-cap 200,000,000、time-limit 240s で実行:
  ```
    status time_limit
    solutions 1428
    nodes 10980138
    capped 0
    limited 0
    timeout 1
    elapsed_s 240.002508
  ```
  打ち切りなので1,428は全数ではなく下界。`analyze_pseudo_enumeration.py` は
  出力された全1428ビット列を独立に展開し、各々について
  - 選択した直線がちょうど100本・相異なる
  - 全400点の被覆数がちょうど2（bad=0）
  - 線集合が g 不変
  を確認し、1428個すべてが相異なる線集合で `all_verified=true`。

  **(3) Y0 との重なり**
  重なりヒストグラム（overlap:count）:
  ```
    9:2  10:3  11:4  12:4  13:13 14:21 15:26 16:31 17:43 18:60 19:72
   20:100 21:73 22:86 23:95 24:91 25:90 26:97 27:72 28:83 29:66 30:61
   31:38 32:43 33:37 34:20 35:24 36:16 37:16 38:12 39:10 40:6 41:3
   42:4 43:4 44:1 45:1
  ```
  合計1428。最小は9（2解）、最大45。共有9直線のwitnessは
  `{0,66,78,120,188,247,263,363,397}`。重なり0は標本中0件。
  独立に、Y0の直線を含む軌道を全て0に強制したg不変0/1系は
  C全数器で `exhausted, solutions0`（0.03s、337ノード、K3293）。
  よって擬対合不変2-cover全体でY0と素なものは存在しない（全数）。

  **(4) 対照: 外部対合と他位数**
  外部対合C代表 `diag(1,1,-1,-1)`（g^2=I、相似倍率-1）の未強制直線側m=2系は
  26.6秒・1,344,285ノードで `status exhausted, solutions 0, capped0`。
  外側対合不変の直線側2-coverは存在しない。
  K1749 は位数3（2類）・5（1類）・7（6類）で直線側m=2不変解0を全数確認済み。
  内部対合A・第4類Dの未強制全数個数は本実験では未決（Y0と素なものは
  K3293で全数0）。素数位数で不変な直線側2-coverの現在の正例はB疑似対合族のみ。

  **限界** 1428は240秒時点の下界で、全数・軌道数は未決。重なり最小9も
  部分列挙の観測。B族のY0と素な解が全数0であることだけが強制素テストで厳密。
  点側m=2のK1771（多数の対合不変2-ovoid）と直線側の対称性は異なる。

  **(5) round7追記: B疑似対合不変censusを少なくとも8894個へ拡張（K3350・K3391参照）**
  worker sym2-censusがold logとbit-for-bit一致する204変数系を再構築し、root変数
  x0,x1,x2の8 cubeへ完全分割（root eq x0..x7=2、111の3 cubeは根でinfeasible）。
  6 cube（001,010,011,100,101,110）を全数exhaustedし、解数1808,2128,512,2128,
  512,192=7280。残るcube000は900秒timeoutで1614解・19,582,153 nodes。
  ```
    B_pseudo invariant 2-covers union >= 8894 distinct verified covers
    内訳: 旧round2の1428を全て含む / 新たに7466 masks
    全8894のprofile: H_A3548, H_B2680, Y0_type2666（第四型なし）
    新7466のみ: H_A2962, H_B2252, Y0_type2252
    min overlapY0: 全8894で5（cube000の新cover1個）。旧1428では9。
                   cube minima 000:5,001:8,010:8,011:11,100:8
  ```
  既定C探索1200秒もtimeoutで4430解（旧1428含む）。Y0重なり2のround6証人は
  固定B不変ではなくSp移送と同定済みなので、固定B族min5と矛盾しない。
  よって1428はもはや単なる240秒下界ではなく、**既知B不変族は少なくとも8894個**。
  しかし全解・全Aut軌道数は未決（cube000 timeout、総数はもっと多い可能性）。
  A内部2類・D第4類: CP-SAT210秒2workers0解UNKNOWN、HiGHS70秒incumbentなし。
  非存在は主張しない。C外部0は不変。

  **更新された限界** B疑似族は少なくとも8894個で全数未決。重なり最小5は観測値。
  他対称class A/Dは不明。非対称2-cover・Y0と素な一般解は未発見（round7の
  two-colour直接探索も候補0）。
---

## 要約

`W(3,7)` の直線側 2-cover（すなわち Q(4,7) の 2-ovoid）は、Singer 不変では
存在しないが、擬対合 `g^2=-I` 不変なものは存在する。round2で1428個を部分検証し、
round7のcube分割探索で**少なくとも8894個**（旧1428を含む、新7466）へ拡張した。
8894個のprofileは既知 H_A/H_B/Y0型のみ、Y0重なり最小5（旧1428では9）で、
強制素の全数テストにより擬対合不変族にY0と素な解は無い。
対照的に外部対合不変は全数0。8894はcube000 timeoutを含む下界で全数ではない。

詳細・再現は
[round7 census](../experiments/w37-sym2-round7-20261226/REPORT.md) と
[round2実験 README](../experiments/w37-disjoint-2cover-trivial-stabilizer-20261226/README.md)。
