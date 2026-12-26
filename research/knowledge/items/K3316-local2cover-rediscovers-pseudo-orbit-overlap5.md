---
id: K3316
title: "2-cover局所探索の新候補は既知pseudo_involution不変族のsymplectic移送だった: 最初の2個はランダムSp移送で既知1428 maskに完全一致、グラフprofileも既知3型のみ。round5移送でY0重なり5、round6は重み付き罰則tabuが重なり2のH_B型・Y0型証人を発見したが同じく既知族移送。対称安定化群を持つためK3293により素にはなり得ない。重なり0の非cover残差I=408（100直線・荷重{1:8,2:384,3:8}）も記録"
kind: computation
status: computed
topics: [geometry, verification, search-methods]
aliases:
- new local-search 2-covers are symplectic transports of pseudo-involution invariant family
- explicit 2-cover with overlap 5 with Y0 from symplectic transport
- 2.65 million symplectic orbit samples minimum Y0 overlap 5 observed
- 14 newly generated 2-cover certificates lie in two known histogram profiles
- near-disjoint load residual I=408 squared deviation 16 outside Y0
- no new asymmetric 2-cover or disjoint 2-cover found
relations:
- type: depends_on
  target: K3294
  note: "追跡pseudo_full_240.logの固定B疑似不変2-cover1428個をrootが復元し3 profile(H_A586,H_B428,Y0型414)を得た。局所探索の14候補はH_A/H_B型。最初のHtabu0,Hils0はランダムSp移送が既知1428 maskに一致し、既知族の移送と確定"
- type: depends_on
  target: K3293
  note: "Y0と素な2-coverはAut安定化群が自明でなければならない。既知pseudo族の移送は共役な位数2安定化群を持つので、重なり5の証人を含むこの軌道から素なZは出ない。近傍の重なり5は固定族min9の改善だが固定Y0拡張の解決ではない"
- type: related
  target: K3290
  note: "Y0自身のGSp軌道 min overlap2。本項のpseudo族移送軌道は観測最小5。Y0の移送と異なり対称安定化群を持つ別族で、どちらも素な対を持たない"
- type: related
  target: K3292
  note: "K3292はoverlap2 seed近傍≤40編集で素な2-coverなし。本項は新たに重なり5の有効2-coverと重なり0非cover残差I408を与えるが、残差はまだ2-coverでない。素な新coverは未発見"
- type: related
  target: K3314
  note: "m4対称coverの大規模国勢調査と対照的: 直線側2-coverでは新規に見えた局所探索解が既知対称族の移送だった。新しいm4 cover群から非分割性で新2-coverは出ず、別族の非対称2-coverが必要"
artifacts:
- path: research/experiments/w37-orbit-local2cover-20261226/README.md
  role: source
  note: "rootによる1428 family復元・Sp移送一致・2.65M orbit sampling・histogram表・重なり5証人・adaptive hill・限界"
- path: research/experiments/w37-orbit-local2cover-20261226/orbit_search.py
  role: solver
  note: "2400 symplectic transvections T_v,t(x)=x+t<x,v>vを構成しM^TJM=J assert。ランダムwalk、重なり5..10 hit収集、adaptive hill。全画像は自動的にloads2"
- path: research/experiments/w37-orbit-local2cover-20261226/output/best_orbit_candidate.json
  role: certificate
  note: "Y0重なり5の明示的2-cover。100直線,H_B profile,seed1重なり32,seed2重なり25。root独立検証済み"
- path: research/experiments/w37-orbit-local2cover-20261226/output/orbit_random.json
  role: data
  note: "主250k samplesのhistogram（ov5=5,6=1,7=18,8=40,9=94,10=235）とbest"
- path: research/experiments/w37-orbit-local2cover-20261226/output/orbit_random_s7.json
  role: data
  note: "600k samples seed7、best5、tail counts"
- path: research/experiments/w37-orbit-local2cover-20261226/output/orbit_hits.json.gz
  role: data
  note: "主runの重なり≤10の全hit明示直線とhash。他seedはorbit_hits_s7..s10.json.gz"
- path: research/experiments/w37-orbit-local2cover-20261226/output/Htabu0_in_pseudo_orbit.json
  role: certificate
  note: "Htabu0のランダムSp画像が既知1428 maskに一致（反復77,312）。これで既知族移送を証明"
- path: research/experiments/w37-orbit-local2cover-20261226/output/Hils0_in_pseudo_orbit.json
  role: certificate
  note: "Hils0のSp画像が既知1428 maskに一致（反復18,796）"
- path: research/experiments/w37-local-2covers-round5-20261226/README.md
  role: source
  note: "C tabu/SA/ILS/penalty探索の全表、14有効2-cover cert、profile分類、aut監査、near-disjoint残差、境界と限界"
- path: research/experiments/w37-local-2covers-round5-20261226/ls.c
  role: solver
  note: "増分swapでI(S)=sum C(load,2)をO(1)更新するSA/tabu/ILS/penalty-tabu。100変数固定サイズ局所探索"
- path: research/experiments/w37-local-2covers-round5-20261226/near_disjoint_I408.json
  role: data
  note: "Y0外100直線、重なり0・loads{1:8,2:384,3:8}、I=408、二乗偏差16の非cover残差。有効2-coverではない"
- path: research/experiments/w37-local-2covers-round5-20261226/candidates/probe_tabu_0_candidate.json
  role: certificate
  note: "最初の有効C局所探索2-cover。loads{2:400}、Y0重なり17、H_B profile。既知族移送とrootが照合"
- path: research/experiments/w37-new2covers-round6-20261226/README.md
  role: source
  note: "round6: ランダムm4半分seed・wpenなどで60個の新規生成有効2-cover、全て既知3 profile H_A41/H_B9/Y0-type10。最小重なりはH_B・Y0型とも2。第4profile・素解・非対称新軌道0"
scope: "W(3,7)直線側2-coverのC局所探索有効証明書と、固定pseudo族1428のSp移送同定・round6 wpen探索。round5の2.65M samples最小5は移送サンプリングの観測値で非存在下限ではなく、round6はより低い重なり2証人を得たが同じ既知族移送。重なり2/3/4/5証人は既知族移送なのでK3293により素になり得ない。非対称一般2-cover、新Aut軌道、固定Y0の拡張、near-disjoint残差の完成は主張しない。"
evidence: |
  **(1) 局所探索が有効2-coverを多数生成**
  C実装 `ls.c` は100直線部分集合Sに対し
  `I(S)=Σ_p C(load_p,2)=交差する選択直線対の数` を増分O(1)で管理。
  `Σ_p(load_p−2)^2=2(I(S)−400)≥0`、I=400 iff全点load2。
  SA/tabu/ILS/penalty-tabuで有効2-coverを14個生成し、全件を独立Pythonで
  100相異なる等方直線・loads{2:400}・交差グラフ8正則400辺と検証。
  profileは既知pseudo族の3型のうち2型だけ:
  ```
    H_A {0:2356,1:1664,2:456,3:72,4:2} : 8 covers (ILS0, general_tabu s2001,2002,2003, general2 s3000,3001,3002,3006)
    H_B {0:2296,1:1744,2:476,3:32,4:2} : 6 covers (tabu0, s2000,2005, general2 s3003,3004,3005)
    Y0型 {0:2422,1:1592,2:416,3:104,4:16} : 新候補0件
  ```
  重なりY0は有効解で17..32程度。SA8×10秒は有効解0（I418..422）。

  **(2) 新候補は既知族のsymplectic移送—新軌道ではない**
  追跡 `w37-disjoint-2cover-trivial-stabilizer-20261226/output/pseudo_full_240.log` の
  1428解を `quotient.model_for('B_pseudo',m=2,side='lines')` で復元し、
  グラフprofileを計算: H_B型428、H_A型586、Y0型414。14候補は全てH_A/H_B。
  さらにrootが2400 symplectic transvectionsから作るランダムSp(4,7)移送で:
  - `probe_tabu_0` H_Bの移送が反復77,312で既知1428 maskに完全一致。
  - `probe_ils_0` H_Aの移送が反復18,796で既知1428 maskに完全一致。
  出力は `Htabu0_in_pseudo_orbit.json`, `Hils0_in_pseudo_orbit.json`。
  元の2候補は固定B_pseudo不変でない（g(H)∩H=29,28）が、既知族の別symplectic
  移送である。したがって既知pseudo不変coverの移送が新規2-coverに見えただけで、
  新Aut軌道・非対称2-coverの証拠ではない。安定化群は共役な位数2元を含む。
  workerのCP-SAT graph automorphism監査もH_Aのgeneral_tabu_s2001に非自明
  自己同型（4固定・96移動、全隣接保存）を発見。H_Bは30秒UNKNOWN。
  K3293より、対称安定化群を持つcoverの移送軌道はY0と素になれない。

  **(3) Sp移送でY0重なり5の明示2-coverを観測**
  Htabu0(H_B型)にランダムなsymplectic transvection積を作用させた。
  各画像は自動的に2-coverでprofile H_Bを保つ。観測:
  ```
    samples/walk          best   ov5 ov6 ov7 ov8 ov9 ov10
    initial 20k           8      0   0   0   3  13   27
    seed20261226 250k     5      5   1  18  40  94  235
    seed7 600k            5      5  12  42 109 279  610
    seed8 600k            5      3  10  28  98 288  632
    seed9 600k            5      4  16  30  99 277  611
    seed10 600k           5      2   7  29  99 246  611
    合計2.65M                  19  46 147 445 1184 2699
  ```
  重なり4以下は観測0。`best_orbit_candidate.json`は重なり5の明示有効2-cover
  （100相異なる等方直線・loads{2:400}、seed1重なり32、seed2重なり25）。
  追加adaptive hill150秒でも最小5のまま。最小5は**観測値**で、この移送軌道や
  一般2-coverの下限証明ではない。重なり5証人は既知対称族の移送ゆえK3293で
  素になり得ない。ただし固定B疑似族の最小9（K3294）を移送が5まで下げたことは
  明示的低重なり記録。Y0自身の移送min2(K3290)は別軌道。

  **(4) 重なり0の非cover残差 I=408**
  penalty-tabuをrootの重なり8移送証人（後に重なり5も判明）からwarm-startし、
  Y0外300直線に制限して重なりに罰則。`near_disjoint_I408.json`:
  100相異なる直線、全件Y0外（重なり0）、loads `{1:8,2:384,3:8}`、
  不足点8 `[14,85,140,188,236,284,332,380]`、過剰点8
  `[16,86,143,200,208,265,322,372]`、I=408、Σ(load−2)^2=16。
  **有効2-coverではない**。I=400がcover条件なのでI408は近傍残差。warm restricted
  tabu8×150秒では改善せず、純Y0-complement tabu8×120秒も有効解0（best I412..420）。
  MILP HiGHS min-overlap30s/random20sはprimalなしtime limit。全局探索の非存在証明なし。

  **(6) round6追記: 観測最小は重なり5→2へ、ただし全証人既知族移送（詳細K3350）**
  worker new2coversは既知m4 coverのランダム100直線半分からwarm tabu/kick、および
  random-start weighted penalty tabu `J=I+λ|S∩Y0|`を実行。新しい有効2-cover
  60個（他5は既知再発見）を得たが、profileは**H_A41・H_B9・Y0-type10のみ**で
  第4profile0・非対称新軌道0・素解0。round5がH_A/H_Bのみだったのに対し新basinは
  Y0-typeも生成したが、既知3型の枠を出ない。最小Y0重なり:
  ```
    ovY0  profile     wpen証人
    2     H_B         lam5_r1_ten12_bestJ
    2     Y0-type     lam5_r7_ten12_bestJ
    3     H_A         lam2_r4_ten12_bestJ
    3     Y0-type     y0_lam2_r3_bestJ
    4     H_A         y0_lam4_r2_bestJ
  ```
  rootは重なり2 H_B/Y0-type、重なり3 Y0-type、重なり4 H_Aの証人を独立に
  100等方直線loads2・profile一致で検証し、ランダムSp移送が既知固定1428 maskに
  一致することを確認（反復832、37,716、86,132、24,100）。従ってov2証人も
  既知pseudo不変族の移送であり新軌道・非対称ではなく、K3293より素になり得ない。
  移送で観測最小は2に達し、K3290のY0自身の移送軌道の最小2と同じ水準。
  これらの近傍のexact repair距離下限（重なり2証人でHamming≤80内に素な解なし、
  残差S0から距離≥82）はK3350。
---

## 要約

2-coverのC局所探索は14個の有効な新証明書を量産したが、グラフプロファイルは既知の
疑似対合不変2-cover族の2型だけだった。最初の2候補はランダムなsymplectic移送が
既知1,428個のmaskに完全一致し、**既知族の移送であって新軌道・非対称ではない**。
ただしそのSp移送を2.65Mサンプルすると、固定Y0との重なりが**5**まで下がる明示的
2-coverが19件見つかった（4以下は0件、観測最小）。これは固定B疑似族の最小9を改善する
が、移送族は共役位数2安定化群を持つのでK3293により素にはなり得ない。
重なり0の100直線残差はloads `{1:8,2:384,3:8}`・I=408で有効coverではない。
真に非対称な新2-coverは未発見。round6も新しい生成60個は全て同じ既知3型で、
wpenが重なり2のH_B/Y0型移送証人まで下げたが、やはり既知族移送（K3350）。

詳細は [orbit README](../experiments/w37-orbit-local2cover-20261226/README.md) と
[local search README](../experiments/w37-local-2covers-round5-20261226/README.md)。
