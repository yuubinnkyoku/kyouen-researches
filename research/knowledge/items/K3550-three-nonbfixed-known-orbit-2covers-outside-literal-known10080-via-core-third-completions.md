---
id: K3550
title: "High-overlap known10080 pair coresのthird-completion探索でliteral known10080外のvalid 100-line2cover 3件をexplicit取得: いずれも非B-fixed・profile H_A、size100 distinct・loads{2:400}・manual/matrix/clean-room独立検証済み。Core c23 pair(0,68)の2件とc8 pair(0,2522)の1件。Tracked Sp transvection walkがknown1428へsteps42888/82018/177752で到達→既知Sp orbitのtransportでありnew orbit/asymmetric coverではない。Literal known10080が既知orbitのB-fixed部分集合に過ぎないことを明示。Top10 cores c76..60はexactly2 endpointsのみ、全69 cores49 exact/20 bounded、追加12件中9件はliteral known既知"
kind: computation
status: computed
topics: [geometry, verification, search-methods]
aliases:
- three valid non-B-fixed covers outside literal known10080
- known-orbit covers missing from B-fixed known10080 sample
- core third completions c23 c8 outside known list
relations:
- type: depends_on
  target: K3542
  note: "Lex-first69 known10080 pair witnesses/core overlapsを使用。Core C=s∩t固定の残余completion探索。追加found12件の分類・独立検証"
- type: related
  target: K3522
  note: "Known10080 pair差/B-fixed censusはliteral B-fixed10080のみの既知集合。本項の3件はその外だがSp orbit既知transport、new orbit0。既知pair countsや新しい非対称orbit非存在は不変"
- type: related
  target: K3536
  note: "Global spreads1176/no spread-decomposable2coverとは独立。一般non-decomposable2coverは既知orbit内にもliteral B-fixed sample外が存在"
- type: related
  target: K3558
  note: "Round34 extends high-overlap third-completion census to orbit39000 nonB transports: all c>=53 endpoints only, c52 additional37 all known orbit,30 outside sampled transports (20H_A+10Y0_type)"
- type: related
  target: K3566
  note: "Round36 full BFS census: K3550 A1,A2 in O4 size34,574,400 stabilizer4; A3 in O6 same size. Known PSp orbits, not new/asymmetric; positive spwalk known hits consistent. Earlier known orbit wording corrected to one of six disjoint PSp orbits"
artifacts:
- path: research/experiments/w37-core-completion-round32-20261227/README.md
  role: source
  note: "Final summary:top10 exactly2, c76 bipartite proof, all69 statuses43INF/6OPT/2FEAS/18UNKNOWN, 12 additional=9literal known+3 outside non-Bfixed H_A all known1428 walk hits, pilot caution"
- path: research/experiments/w37-core-completion-round32-20261227/REPORT.md
  role: source
  note: "Detailed methods/controls/c76 proof/status tables/candidate certificates/limits"
- path: research/experiments/w37-core-completion-round32-20261227/results/summary.json
  role: certificate
  note: "Compact verdict+counts+3 candidates id/hit steps/mask SHA; no new orbit/profile/asymmetric cover; outside covers valid non-B-fixed known-orbit transports"
- path: research/experiments/w37-core-completion-round32-20261227/results/candidates_new_explicit.json
  role: data
  note: "3 outside literal known10080 covers: full100-line lists,residualX,hex100digits,mask SHA256,B diagnostics,H_A profile,spwalk hits"
- path: research/experiments/w37-core-completion-round32-20261227/results/validation_raw.json
  role: certificate
  note: "All12 returned completions validated manual/matrix loads,distinct,C inclusion,residual;3 outside known with B-fixedFalse/profileH_A exact and walk hits"
- path: research/experiments/w37-core-completion-round32-20261227/results/independent_verification.json
  role: certificate
  note: "Clean-room wplane.build7 re-verification:verifiedtrue,candidates3,additional-known9,controls138 allchecks true;4 geometry routes;hash records"
- path: research/experiments/w37-core-completion-round32-20261227/results/spwalk_membership.tsv
  role: certificate
  note: "Tracked spwalk walk positive hits for all3 outside covers to known1428 at steps42888/82018/177752 with terminal100-line masks"
- path: research/experiments/w37-core-completion-round32-20261227/results/status_by_core.tsv
  role: data
  note: "All69 lex-first cores statuses/timings/additional classification"
- path: research/experiments/w37-core-completion-round32-20261227/results/outside_known_covers_hex.txt
  role: data
  note: "3 outside-known candidate 400-bit masks hex; root independently parsed each bitcount100/manual loads{2:400}/not literal known10080"
- path: research/experiments/w37-core-completion-round32-20261227/scripts/solve_cores.py
  role: solver
  note: "CP-SAT residual solver with enumerate_all_solutions single worker, exclusions, validates returned solutions"
- path: research/experiments/w37-core-completion-round32-20261227/scripts/c76_colorproof.py
  role: proof
  note: "Independent elementary c76 proof: eligible residual48 lines connected bipartite192edges colour24+24→exactly2 completions"
scope: "Literal tracked B-fixed known10080 pair cores（K3542 lex-first witness per overlap）のthird-completion探索。Found 3 additional explicit covers outside literal known10080; all valid and non-B-fixed but positive spwalk hits known1428 ⇒ existing known Sp orbit transports, NOT new orbit/asymmetric/trivial-stabilizer discovery. All69-core extension bounded for20 cores; top10 negative exact. Known-orbit full classification/Y0/新非対称orbitは対象外。"
evidence: |
  **(1) 背景・問題設定**
  K3542の各nonzero overlap cについてlex-first known pair(s,t)、core C=s∩t size c。
  Known residuals s\C,t\Cは2解。Cを含む任意の100-line2cover U=C∪Xは
  X residual r=100−c lines、各点load 2−inc_C。X known2 residualsを除いた
  third completionsをexact CP-SATで探索。Top10 overlaps
  c=76,72,68,67,65,64,63,62,61,60：**each exactly2 completions only s,t**。
  Exclude-both statuses INFEASIBLE（0.002–0.006秒）。Positive controls
  include-known returns exactly2 distinct known residuals OPTIMAL、exclude-one
  returns only other。Early pilotは`enumerate_all_solutions=True`忘れで偽重複/
  即INF、rootが指摘・diagnose後superseded pilotsは結論から除外。
  c=76は独立elementary proof：eligible residual48 linesがconnected bipartite
  graph（192edges,colours P,N24+24）⇒恰2 completions。
  
  **(2) All69 cores extend**
  c=59..1の残り59 coresへ15秒single-worker enumerate拡張。全69 cores：
  `INFEASIBLE43, OPTIMAL6, FEASIBLE2, UNKNOWN18`。Exact statuses**49/69**、
  bounded/unknown20。Cores with additional completions8個
  `c=52,35,32,28,25,23,21,8`、追加completion合計**12**。
  - **9件はliteral known10080内の別cover**（追加known其他）：c52→known indices
    (421,2)、c35→80、c32→(9,2)、c28→62、c25→2、c23→20、c21→2。
  - **3件はliteral known10080外**、下記。残りcoresのUNKNOWN/FEASIBLEは
    bounded statusで非存在証明ではない。
  
  **(3) Three valid covers outside literal known10080**
  All3: **100 distinct lines、全400点load exactly2、既知literal10080 masksに不在、
  B-fixed False、profile skew-cn H_A exact `{0:2356,1:1664,2:456,3:72,4:2}`**。
  Root independently mask parse/manual load confirmed all3 valid & not in literal
  known10080。Worker validation manual/matrix/residual/contains core、clean-room
  `wplane.build(7)` independent verification **verified:true, candidates3,
  additional-known9, controls138 known residuals, all checks true**。
  
  **A1**：core c23 lex pair(0,68)、residual r77 lines（Xはcandidate artifact）。
  400-bit mask hex：
  `02105219141204111112182610028233009288020a908621181014300a30182805140543220201380605241680c820d16024`
  mask SHA256 `4d8fb36941db84ec70720c5c5f3c1942592784b7150a1602b3f34c3ac6fc6a6f`。
  Full100 linesはcandidates_new_explicit.json。
  
  **A2**：core c23 lex pair(0,68)、residual r77。Hex：
  `02406415048308045110982500828461209280820a9084a1120114500630182025051149204042230903c0321240b050e0c0`
  mask SHA256 `6a48c6bd7ca646c616efe5374aa55f2b3f16d275074540f88a774895005dbcd2`。
  
  **A3**：core c8 lex pair(0,2522)、residual r92。Hex：
  `8204424a088a60021092882512020340c600a860049019811841023082a08c22004a0949822080249211c1121280a8513014`
  mask SHA256 `7505fb9be1704fcc136b3a86042be00954169b262b8592b324b5db5019b63fa4`。
  
  Root independently decoded lines/loads for all3：100 distinct each、loads hist
  `{2:400}` manual incidence全点min=max2、既知10080 int set不在。
  A1/A2は同じcore(0,68)の異なる2 outside completions、A3別core。
  
  **(4) Orbit membership: known Sp-orbit transports, not new orbit**
  Tracked w37-cegar-asym-round19 spwalk.cをscratch compileし、tracked
  transvections.bin＋known1428_hex.txtへ上記3 masksをwalk（cap20,000,000,
  seed180300, threads16）。Three all positive hit known1428：
  - A1 hit step **42,888**
  - A2 hit step **82,018**
  - A3 hit step **177,752**
  Terminal100-line masks also passed size/distinct/load2 checks。よって3件は
  既知known1428からSp transvectionで到達する**existing known orbit transports**。
  New orbit/新profile/非対称/trivial-stabilizer coverの発見ではない。
  Literal tracked known10080は全てB-fixedだが、既知Sp orbitはそれより広く
  non-B-fixed membersを含むことを明示。これら3件は新規orbitでなくとも、
  literal B-fixed listの外にあるexplicit valid coversであり、third-completion
  として初取得・独立検証された。
  
  **(5) 意味・限界**
  New2cover探索の観点：既知orbit内の未リストexplicit coversを得たがnew orbit0。
  既知10080はB-fixed sampleであり、一般の既知orbit membership判定にはspwalk
  が必要。Core top10のexactly-two-onlyはexact negatives、全69は49 exact/20 bounded。
  Y0-disjoint E0、新非対称orbit非存在、既知orbit完全列挙は未解決/対象外。
  Solver-status evidenceはDRAT proof-loggedでない。Tracked
  `w37-core-completion-round32-20261227`454KB README/REPORT/results/scripts
  （superseded pilot logs除外）。AI round32もtrade-switch/core third completionsを
  独立提案しており探索方向の一致を記録。
---

## 要約

K3542のknown10080 pair cores固定third-completion探索で、**literal known10080外の
valid 100-line 2covers 3件**を明示的に取得しました。いずれも100 distinct lines、
全400点load exactly2、非B-fixed、profile H_A。Core c23 pair(0,68)からA1,A2の2件、
core c8 pair(0,2522)からA3の1件。Rootもmask/manual load/literal membershipを
独立検証し、worker clean-room独立verificationも3/3・controls138全て合格。
Top10 cores c76..60はexactly2 endpointsのみ（c76はconnected bipartite elementary
proof）。全69 coresは49 exact/20 boundedで、追加completion12件中9件はliteral
known内の別cover、3件が上記outside。

重要：3件ともtracked Sp-walkがknown1428へsteps42,888/82,018/177,752で到達し、
**既知Sp orbitのtransportで新orbit/asymmetric発見ではありません**。ただし
literal known10080がB-fixed部分集合に過ぎないことを明示し、known orbit内の
未リストexplicit valid coversを第三完了として初検証した意義があります。
New2coverの既知orbit外発見・Y0 E0は依然openです。
