---
id: K3351
title: "m=4直線coverの対称性なし局所探索は新しい解を出さず: 2.35B swap提案のSA/tabu/ILS最大到達はI=2412（E=Σ(load−4)^2=24、loads{3:12,4:376,5:12}）、この近傍m4状態は全396,010,000個の2-swapで改善・同値移動なし、CP-SATで既知解まで距離≥34/42/42、ランダムk-swap+descent 63,389回全て元の既知coverへ。exact m4の新しい/非対称例は依然未発見"
kind: computation
status: computed
topics: [geometry, verification, search-methods]
aliases:
- unfixed local search for asymmetric m=4 line covers finds no new cover
- near-m4 I=2412 local minima are strict 1-swap and 2-swap traps
- exact m4 covers are at Hamming distance at least 34 42 42 from near states
- greedy basin hopping from known m4 covers returns to the seed every time
- random SA 2.35 billion proposals best I=2414 no exact hit
relations:
- type: depends_on
  target: K3314
  note: "既知の対称m4 covers closed27426を出発点・比較catalogとし、非対称一般m4をswapエネルギーI=ΣC(load,2)最小化で発見しようとした。対称catalog外の新exact解は0。NP完全風の局所トラップを実測"
- type: related
  target: K3310
  note: "K3310は素数位数対称性を仮定したMILPが新m4を発見した。本項は対称性を仮定しない局所探索は既知解以外に到達できず、対称MILPと対照的。新exact解の非存在は主張しない"
- type: related
  target: K3350
  note: "直線側2-coverでは重なり2明示証人から素解まで距離≥82の局所壁。m4では既知exact解からk-swap->descentが全て元へ戻り、近傍m4状態から既知exact解まで距離≥34–42。両エネルギー系で局所探索の盆地閉塞が観測された"
- type: related
  target: K3296
  note: "K3296のunfixed大域SAT/CP-SATは新m4を見つけられずtimeout。本項は局所探索で2.35B swapを試し新exact解0、かつ近傍m4状態の距離下限をCP-SATで与える補完的負結果"
artifacts:
- path: research/experiments/w37-m4-local-round6-20261226/README.md
  role: source
  note: "全実験表・目的関数・swap公式・SA/tabu/ILS・basin hopping・2-swap全数・CP-SAT距離証明・catalog検証・限界"
- path: research/experiments/w37-m4-local-round6-20261226/ls4.c
  role: solver
  note: "loadベース増分deltaで|S|=200の交差対I=ΣC(load,2)を管理するC SA/tabu/ILS/penalty探索。exact m4 iff I=2400"
- path: research/experiments/w37-m4-local-round6-20261226/repair_cpsat.py
  role: solver
  note: "400 Bool vars,400点load=4等式,Hamming≤D制約でnear-m4状態からexact m4 coverを探すCP-SAT距離モデル"
- path: research/experiments/w37-m4-local-round6-20261226/verification.json
  role: certificate
  note: "C探索の32 HIT記録を独立Pythonで再検証: 0 errors、重複除去後8 unique valid m4 mask、8/8既知catalog内、新規0"
- path: research/experiments/w37-m4-local-round6-20261226/seed_near_t202_best.txt
  role: data
  note: "near-m4 I=2412 loads{3:12,4:376,5:12}の一つ。t301/t305も同様"
- path: research/experiments/w37-m4-local-round6-20261226/cpsat_repair_near_t202_d40.json
  role: certificate
  note: "t202近傍 Hamming≤40 INFEASIBLE（34.22秒）。距離は偶数なので≥42"
- path: research/experiments/w37-m4-local-round6-20261226/cpsat_repair_near_t301_d32.json
  role: certificate
  note: "t301近傍 Hamming≤32 INFEASIBLE（16.54秒）。距離≥34"
- path: research/experiments/w37-m4-local-round6-20261226/cpsat_repair_near_t305_d40.json
  role: certificate
  note: "t305近傍 Hamming≤40 INFEASIBLE（67.47秒）。距離≥42"
- path: research/experiments/w37-m4-local-round6-20261226/unique_hits.json
  role: data
  note: "重複除去後の8 unique exact coversが全て既知seed由来である監査"
scope: "W(3,7)直線側m=4 cover |S|=200。ランダム/既知シードのswap局所探索、C探索の既知catalog照合、3つのnear-m4状態の全2-swapとCP-SAT Hamming近傍。CP-SAT INFEASIBLEは有限モデルの完全判定だが独立DRAT証明なし。新m4の非存在・対称性のないm4が全く無いことは示さない。"
evidence: |
  **(1) 目的関数** 200直線Sの点load l_pに対しI(S)=交差する選択直線対=ΣC(l_p,2)。
  Σl=1600なので Σ(l_p−4)^2=2I−4800。exact m=4 iff I=2400。
  ランダム200直線の期待Iは56·C(200,2)/399≈2793。
  既知exact coverは各選択直線が8点で各点他3本と交わるのでI=200·24/2=2400。

  **(2) ランダム局所探索は新exact解0**
  - SA16 schedules・1,113 cooling cycles・**2.35 billion swap proposals**、最良I=2414。
  - tabu最良I=2418、ILS最良I=2425。exact I=2400到達なし。
  - 既知8 exact coversをseedにk=1..40 random swaps→steepest descentを
    **63,686 trials**実行。I=2400に到達した63,389回は**全て初期seed自身**に戻り、
    他の有効coverは0。Cの32 HIT記録は重複除去後8 unique mask（=既知8 seed）、
    Python独立検証で8/8既知catalog・新規0。

  **(3) near-m4 I=2412は深い局所トラップ**
  root scratchのtabuが得たt202,t301,t305およびworker探索のbestは全て
  I=2412、E=24、loads `{3:12,4:376,5:12}`。
  - 各状態の全40,000 single-swap近傍に改善なし。
  - **全396,010,000個のunordered 2-out/2-in swap**をexactly評価:
    t202最小ΔI=+4、t301/t305最小ΔI=+3。負もゼロもなし→狭義2-swap局所最小。
  - t301からk=0 warm SA861 cooling cycles（T0=0.8..4）は毎回ちょうどI=2412へ回帰。
    zero-delta plateau walks118,464 moves、サンプル93状態の全2-swap検査もminΔ+3/+4で
    出口なし。kick k=2..6では別の局所min2415..2427へ行くがexactなし。

  **(4) exact m4までのCP-SAT Hamming距離下限**
  400 binaries、各点load=4、`d_H(x,state)≤D`を固定してfeasibility:
  ```
    near state   INFEASIBLEな最大D  判定時間     結論（距離は偶数）
    t301         D=32               16.54s       ≥34
    t202         D=40               34.22s       ≥42
    t305         D=40               67.47s       ≥42
  ```
  より大きいDはUNKNOWN（t301 D≥40、t202/t305 D≥42/44）。既知exact targetsを
  seedにno-goodを付けても新規は無く、自明な相補cover distance400のみ（90秒×2）。
  これらは有限モデルのCP-SAT INFEASIBLEで、独立DRAT/LRATは未生成。

  **(5) 結論と限界** 対称性を仮定しない単純swap局所探索はexact m4の新しい
  （まして非対称な）解を1個も得られず、near-m4の壁は1-swap/2-swapで脱出不能と
  距離下限で定量化された。既知exact解のgreedy basinは非常に広く、random kickの
  ほぼ全てがseed自身へ戻る。ただしこれは**アルゴリズム・近傍の有界負**であり、
  非対称m4 coverや別構造の探索可能性を否定しない。新exact解が出なかったため
  分割テストは対象なし。既知exact hitsのoverlapY0は45..56。
---

## 要約

対称性を仮定しない m=4 cover のエネルギー局所探索は、2.35B swap提案・63,686回の
seeded basin hopping・全396,010,000個の2-swap検査を行っても新しい exact cover を
1個も得なかった。到達した近傍 m=4 状態は I=2412（E=24）の厳格な1-/2-swap局所
最小で、CP-SATはそこから任意の exact m4 coverまでHamming距離≥34/42/42であると
示した。有用な負の地形データであり、新規非対称 m4 の非存在証明ではない。

詳細・再現コードは [m4-local README](../experiments/w37-m4-local-round6-20261226/README.md)。
