---
id: K3391
title: "任意の素な2-cover対を直接狙う二色探索は候補0: CP-SAT800変数・x0=1は300秒UNKNOWN（92万衝突）、独自C二色焼き鈍しは重なり2既知cover対の初期E=16から改善できず、balanced探索の最小到達E=24。単一色固定でもE≥28。候補なし・有界負で非存在証明ではない。既知75個の2-cover対の最小重なり2（6対≤3は全てY0絡み）"
kind: computation
status: computed
topics: [geometry, verification, search-methods]
aliases:
- direct two-colour search finds no disjoint pair of 2-covers
- coupled CP-SAT for disjoint 100-line 2-covers UNKNOWN after300 seconds
- two-colour energy E=sum squared load deviations minimum balanced E24
- overlay of two overlap-2 covers gives E16 local near-cover not valid pair
- pairwise overlaps among75 known 2-covers have minimum2 and no zero
relations:
- type: depends_on
  target: K3350
  note: "K3350の低重なり2証人を重なり2既知cover対として重ねるとE=16の初期near-coverになる。任意の素な対を直接探す二色探索では有効候補0、重なり最小2は既知75個の監査値"
- type: related
  target: K3293
  note: "Y0と素な2-coverは自明安定化群を持つ必要がある。本項は任意の素な2-cover対を対称性なしで直接探したが候補0。非存在・対称族以外の有無は未決"
- type: related
  target: K3314
  note: "対称m4 cover27,426個は全て分割不能だった。任意の分割可能m4=素な2-cover対の直接探索でも今回は見つからず、既知catalogの分割不能性と整合する有界負"
- type: related
  target: K3350
  note: "K3350は既知対称族の移送証人周囲の局所Hamming距離壁を示した。本項は任意のソースから二色で素な対を直接探す別アプローチだがE0未到達。両者とも非存在証明ではない"
artifacts:
- path: research/experiments/w37-two-color-round7-20261226/README.md
  role: source
  note: "直接CP-SAT・二色Cエンジン・overlay seed・E16局所解析・pilot結果・単一色固定結果・限界"
- path: research/experiments/w37-two-color-round7-20261226/REPORT.md
  role: source
  note: "詳細表・エネルギー定義・検証・失敗ログ・候補なしの明記"
- path: research/experiments/w37-two-color-round7-20261226/twocolor.c
  role: solver
  note: "色0/X/YのC二色局所探索。E=Σ[(loadX−2)^2+(loadY−2)^2]。same-colour swap,cross-colour swap,add/remove/recolour。増分energyをfull rebuildで照合"
- path: research/experiments/w37-two-color-round7-20261226/cpsat_direct.py
  role: solver
  note: "800 BoolVar x_l,y_l,各点各色sum2,各直線x+y≤1,冗長cardinality100,Sp推移性でx0=1。12workers300秒UNKNOWN"
- path: research/experiments/w37-two-color-round7-20261226/output/cpsat_direct_x0.json
  role: log
  note: "UNKNOWN,300.239s,solve,conflicts921,543,branches3,407,351,propagations103,727,820,restarts3055、候補なし"
- path: research/experiments/w37-two-color-round7-20261226/output/summary.json
  role: data
  note: "直接CP-SAT、overlay E16、pilot12 runs、単一色固定I/E、既知75 cover対重なりの集計"
- path: research/experiments/w37-two-color-round7-20261226/output/transitivity.json
  role: certificate
  note: "Sp(4,7) transvection群による直線0のorbit400全体。x0=1の存在保存正規化を計算確認"
- path: research/experiments/w37-two-color-round7-20261226/candidates/NONE.md
  role: log
  note: "候補なしの明示。CANDIDATES.jsonl不在"
scope: "W(3,7)直線側2-coverの任意素な対X,Y。CP-SAT直接モデルはx0=1制約付き1run300秒の結果で非存在証明でない。二色SA/tabuは有限runの探索記録。既知75coverの重なり分布はその収集集合のみ。新2-cover・splittable m4・fixedY0解は得ていない。"
evidence: |
  **(1) 直接CP-SAT**
  OR-Tools CP-SAT9.15.6755: 800 BoolVars x_l,y_l(l=0..399)。各点pで
  Σ_{l∋p}x_l=2,Σ_{l∋p}y_l=2、各直線x_l+y_l≤1、冗長Σx=Σy=100、x_0=1。
  色swapだけではx0=1は言えないがSp(4,7)は直線上推移的（transvection軌道400を
  計算確認）なので存在に限りWLOG。12workers,seed1,300秒:
  **UNKNOWN 300.239秒**、921,543 conflicts、3,407,351 branches、
  103,727,820 propagations、restarts3,055。FEASIBLE/INFEASIBLE/OPTIMALなし。
  候補なし。x0固定を外したモデルや長時間runは未実行。UNKNOWNは非存在証拠でない。

  **(2) 二色エネルギー局所探索**
  各直線の色∈{0,X,Y}、LX/LYは各点のX/Y本数。
  `E=Σ_p[(LX−2)^2+(LY−2)^2]`はE=0 iff X,Yが互いに素な有効2-cover対。
  C実装は増分energyを定期full rebuildで照合しmismatch0。
  既知75 unique covers（round6 summary/round5/Y0）を再検証: H_A49,H_B15,Y0型11。
  全2775対の重なり最小2、3以下は6対で全てY0絡み、素な対0。
  - Y0と重なり2 H_B証人、Y0と重なり2 Y0型証人を重ねたoverlayは初期E=16の
    near-cover（サイズ100/98または99/99）。E=16 seedの全49,796 balanced moveは
    非改善（最小Δ+10）。有効な2-cover対ではない。
  - greedy paddingで100/100にした744 seedsは最小E24。pilot12 runs×25秒
    （tenure20±8,seed101..112）は全部完了しbestEは10runで24、2runで28。
    最終Eは74..102へ drifted、E0なし。初期E26/28からE24へ改善したrunは9/12。
  - 独立な単一色固定tabu: round5由来10既知coverをXに固定しYをY0外300直線から探索。
    25秒×10、`I(Y)`最小414→E_total=2(I−400)=28（0解）。round6のI407/E14は
    この短波では再現せず、自runのみ主張。

  **(3) 解釈** 任意の素な2-cover対を直接探す二経路はいずれもE0/有効候補0。
  E16は平衡でないnear-cover、balanced最小E24で、ENERGY下限や非存在証明ではない。
  既知catalog27,426 m4が全て分割不能だった事実と整合するが、一般の非対称
  splittable m4や素な2-coverの非存在は依然未決。候補なし。
---

## 要約

素な2-cover対を直接得るため、(a)800変数CP-SATを300秒実行しUNKNOWN（候補なし）、
(b)独自C二色局所探索で重なり2既知cover対から初期E=16、balanced探索は最小E=24に
留まりE0なし。既知75個の2-cover間最小重なりは2で素な対なし。いずれも有界な負の
探索記録で非存在証明ではなく、新しい2-coverや固定Y0解は得ていない。

詳細は [two-color README](../experiments/w37-two-color-round7-20261226/README.md)。
