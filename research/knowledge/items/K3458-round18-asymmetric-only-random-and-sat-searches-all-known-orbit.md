---
id: K3458
title: "Round18 非対称解のみを標的とした探索も既知pseudo orbitのみ: 完全未seed randomリスタートtabuが297 distinct新explicit2covers（H_A206/H_B50/Y0type41）、297/297がknown10080へSp walk命中（2M cap,min12/median9224/max103407）・terminal literal297。ランダム化PySAT列挙も11 distinct新explicitモデル全件H_A8/H_B1/Y0type2・Aut完全分類order4×8/order16×3・walk11/11既知1428命中・trivial Aut0。asymmetric/new profile候補0"
kind: computation
status: computed
topics: [geometry, verification, search-methods]
aliases:
- 297 novel random-restart 2covers all Sp transports of known10080 family
- randomized SAT finds11 new explicit models all nontrivial Aut order4 or16 in known orbit
- asymmetric-only search round18 negative bounded
relations:
- type: depends_on
  target: K3446
  note: "round17で全対称2coverが既知pseudo orbit内と分類。本項は非対称解のみが新規候補となるfrontierで、random297+SAT11の新explicit covers全件が既知orbit内・非自明Autと確認された追加bounded evidence"
- type: related
  target: K3426
  note: "round14 random multistart62→round18は297 distinct、いずれも既知orbit。random basinが既知pseudo orbitに強く引き寄せられる再現的証拠"
- type: related
  target: K3445
  note: "round18の非対称探索と並行してa18 tradeを消去→一般下界a≥19computational。非対称2cover非存在・固定Y0非存在は本項から出ない"
artifacts:
- path: research/experiments/w37-asym-random-round18-20261226/README.md
  role: source
  note: "完全未seed random multistart297 distinct hits要約:profiles/directmatches0/297membership/terminal literal"
- path: research/experiments/w37-asym-random-round18-20261226/REPORT.md
  role: source
  note: "詳細報告:randwalk2 rt/SA/descent設定、hits/steps、membership、限界"
- path: research/experiments/w37-asym-random-round18-20261226/results_summary.json
  role: certificate
  note: "summary:raw298→distinct297,profiles HA206/HB50/Y0type41,newprofile[],direct known10080/1428両方[],allvalid true,overlapY0 12..40"
- path: research/experiments/w37-asym-random-round18-20261226/out/final_classified.json
  role: data
  note: "297各のprofile/mask/分類、summary+masks"
- path: research/experiments/w37-asym-random-round18-20261226/logs/spwalk_final_2M.tsv
  role: log
  note: "297/297 hit known10080,cap2M,steps min12 median9224 mean14078.1 p90 35942 max103407,zeros0"
- path: research/experiments/w37-asym-random-round18-20261226/logs/classify_final.log
  role: log
  note: "全297検証/profile/direct match/membership集計"
- path: research/experiments/w37-asym-sat-round18-20261226/summary.json
  role: certificate
  note: "11 distinct valid models,profiles Y0type2/HA8/HB1,exact Aut complete line/bip order16x3 order4x8,trivialAut[],walk11/11 known1428,max150162,outsideknown[]"
- path: research/experiments/w37-asym-sat-round18-20261226/results_summary.json
  role: data
  note: "各モデルhex/profile/Aut/walk/source詳細"
- path: research/experiments/w37-asym-sat-round18-20261226/models/g42_pool1621_s1102.models.jsonl
  role: data
  note: "randomized PySAT solverが出力した生models.jsonlの代表。他solver/seed分も同modelsディレクトリに保存"
- path: research/experiments/w37-asym-sat-round18-20261226/src/ir_aut_m2.c
  role: verifier
  note: "exact Aut line/coloured bip C実装。全11でcomplete"
scope: "bounded heuristic samplingとsolver列挙。random297/SAT11の全件が既知orbit・非自明Autと正の移送/walkで確定したが、非対称2coverが存在しない証明ではない。固定Y0・a<24trade・新profile非存在は意味しない。"
evidence: |
  **(1) 完全未seed random multistartで新explicit297個、全件known10080移送**
  worker asym-random18はround14 randwalkをrestart付きrtabu等に拡張。完全random
  100-line初期化から既知coverをseedせず探索。16 threads。
  - 全生E0 rows **298→297 distinct valid2covers**（唯一の重複はround14 pilotの
    即時再訪、cross-run重複0）。全件100相異なる直線・全400点load2・8正則
    line交差graph400辺を検証。
  - profiles **H_A206・H_B50・Y0_type41**、新profile0、Y0 overlap12..40。
    direct literal matches known10080=0、known1428=0（新explicit masks）。
  - spwalk target明示known10080（K3446完全census）、cap2,000,000、seed180300:
    **297/297 hit、0 miss**。hit steps min12/median9,224/mean14,078.1/
    p90 35,942/max103,407。独立terminal再parseで297/297がliteral known10080
    （37個はold1428にも属す）。walk-resistant0、Aut個別計算不要。
  - 主batch3×1536 tasks×1秒 tenure8–12 cap.25s seeds190001/190501/190777で
    75+67+57=199 distinct。全21完了rtabu runs:20,691 restarts中278 hit restarts
    (1.34%)、43.64M accepted steps。greedy initは弱く11 hits。bounded sampleで
    297は数千でなく共有CPU/timeboxの制約。それでも全件既知pseudo orbit。
  - 既知pseudo orbitのbasinがrandom初期化からも極めて優勢である再現証拠。

  **(2) ランダム化PySAT列挙で新explicit11個、全件非自明Aut既知orbit**
  worker asym-sat18はexact2of8 CNFをcadical153/glucose42/maplesat/maplecm等で
  randomized phases/permutation/shuffle・既知pool block等の設定で列挙。
  - **11 distinct validモデル**。全件100lines/loads2、profile
    **H_A8・H_B1・Y0_type2**。direct known1428/10080/1621 membershipいずれも0
    （新explicit masks）。
  - exact Aut line graph/coloured bipartite両方complete（tracked ir_aut_m2.c）:
    **order16が3モデル、order4が8モデル**。trivial Aut1は0、非対称候補0。
  - 全11がrandom Sp walkでknown1428へ命中: steps
    `[4855,25699,31416,36477,37522,42732,81405,105252,126770,141829,150162]`。
    overlapY0 21..35。よって既知pseudo orbit移送で、共役非自明stabilizer保持。
  - CP-SAT random objective/feasibilityやXOR/hash SATも試行したが制限時間内
    追加モデルなし（UNKNOWN）。PySAT側の11のみが最終証拠。
  - Round14 random multistart62→今回random297・SAT11と、多様な方法の新explicit
    coversがすべて既知orbitに落ちる経験的証拠が蓄積。K3446分類と整合するが、
    非対称2cover非存在の証明ではない。探索はbounded、既知orbitが巨大で
    solverが近傍を返しやすいbiasも残る。
---

## 要約

Round17分類で残る新2-cover標的は非対称解のみとなりました。Round18は
完全未seed randomリスタート探索で**297 distinct新explicit2-covers**、
ランダム化SAT列挙で**11 distinct新explicitモデル**を得ましたが、random297は
全件known10080へSp移送命中（max103,407/2M）、SAT11は全件walkで既知1428へ命中し
exact Autがorder4×8・order16×3の非自明対称性持ちでした。新profile・
trivial Aut・orbit外候補は0。非対称解のみを狙った広範なbounded探索でも
既知pseudo orbit海に留まる経験的証拠が強まりましたが、非対称2coverの
非存在証明ではありません。
