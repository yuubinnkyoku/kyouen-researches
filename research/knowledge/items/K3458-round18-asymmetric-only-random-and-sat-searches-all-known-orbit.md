---
id: K3458
title: "Round18-19 非対称解のみを標的とした探索も既知pseudo orbitのみ: 完全未seed random297 distinct新explicit（H_A206/H_B50/Y0type41）全件known10080へSp walk命中・terminal literal297。ランダム化PySAT11 distinct新explicit全件Aut order4×8/order16×3・walk既知1428命中。Round19 CEGAR stabilizer NAE＋XOR-hash SATは2 distinct新explicit H_A・exact Aut4・walk既知1428・明示stabilizer gBg^-1回収、round18 11モデルのstabilizerも全回収。trivial Aut・asymmetric・new profile候補は一貫して0"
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
- type: related
  target: K3479
  note: "round22の新規代数構成quadrics242450 formsは単一tangency type100本の候補自体0。CEGAR8既知orbitと合わせても非対称2cover非存在の証明ではない"
- type: related
  target: K3481
  note: "round24 B-minus探索がvalid nonBfixed k82 coverを発見したがSp walk step34540でknown1428命中=既知orbit transport。非B-fixedはknown Sp orbit外の十分条件でないことを示す追加明示例"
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
- path: research/experiments/w37-cegar-asym-round19-20261226/results_summary.json
  role: certificate
  note: "round19 CEGAR/XOR:2 distinct valid models H_A each exact Aut line/bip order4 complete,walk known1428 hit, recovered stabilizer h=gBg^-1 verified; Aut1=0"
- path: research/experiments/w37-cegar-asym-round19-20261226/out/round18_transports.json
  role: certificate
  note: "round18 11モデル各 walk経路・transporter g・h=gBg^-1 permutation、11/11 h(D)=D/h²±I/8fixed/196pairs"
- path: research/experiments/w37-cegar-asym-round19-20261226/REPORT.md
  role: source
  note: "詳細: NAE clause196aux/785clauses per h、CEGAR1 iteration、XOR-hash solver results/censored logs、限界"
- path: research/experiments/w37-cegar-asym-round19-20261226/src/cegar_worker.py
  role: solver
  note: "CEGAR SAT worker: exact2of8+XOR hash+blockers+NAE stabilizer avoidance"
- path: research/experiments/w37-cegar-asym-round19-20261226/out/quick_check.json
  role: log
  note: "2 model独立validation/Aut/walk/stabilizer recovery"
- path: research/experiments/w37-asym-round22-20261227/REPORT.md
  role: source
  note: "round22 CEGAR multi-iteration:8 distinct models全既知orbit、Y0_type Aut16×5・H_A Aut4×3、2 arms各2 iterations完了、quadrics別項"
- path: research/experiments/w37-asym-round22-20261227/results/results.json
  role: certificate
  note: "8各hex/lines/profile/exact Aut16 or4/stabilizer h²=-I/8fixed/196pairs用walk transport steps等"
- path: research/experiments/w37-asym-round22-20261227/results/arms.json
  role: log
  note: "17 launched configs・6 active cap・arm別solve時間/status/censored・DONE interrupted3"
- path: research/experiments/w37-asym-round22-20261227/src/cegar_worker.py
  role: solver
  note: "round22 CEGAR multi-iteration worker: exact no-good+785 NAE clauses per recovered stabilizer"
- path: research/experiments/w37-bminus-round24-20261227/REPORT.md
  role: source
  note: "round24 corrected report: nonBfixed k82 candidateはknown1428 Sp transport、root walk hit step34540、no new orbit/profile。Reduced M0 rank112/null84、K rank113/null91、ternary e k24/k28 incumbents"
- path: research/experiments/w37-bminus-round24-20261227/root_check/spwalk_candidate.tsv
  role: log
  note: "root independent tracked spwalk candidate→known1428 hit_step34540 cap20M seed180300 threads16、terminal literal known1428確認"
- path: research/experiments/w37-bminus-round24-20261227/out/CANDIDATE_maxmix_fix2_s1.json
  role: data
  note: "valid nonBfixed known-orbit transport candidate100 lines k82、direct CP maxmix72.1秒。Aut4 complete moved96/fixed4、Y0 overlap32、profile H_A。新orbitではない"
scope: "bounded heuristic samplingとsolver列挙（round18 random/SAT、round19 CEGAR/XOR-hash、round22 CEGAR8 models、round24 B-minus1 candidate）。random297/SAT11/CEGAR・XOR各1/round22 8/round24 nonBfixed1の全件が既知orbit・非自明Autと正の移送/walkで確定したが、非対称2coverが存在しない証明ではない。固定Y0・a<24trade・新profile非存在は意味しない。"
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
  **(3) round19追記: CEGAR stabilizer avoidance＋XOR-hash SATも2新explicit既知orbit**
  worker cegar19はround18の11モデル各についてtransvection walk経路を記録し、
  行列積transporter gから h=gB_pseudo g^-1を明示回収。11/11でh(D)=D、
  h²=±I、fixed lines8/pairs196、Dの具体的stabilizerを検証した。
  これをNAE clause（h軌道pair196のXOR gadget196 aux+785 clauses per h）で
  禁止し、round18の11 stabilizer constraints付きでSAT再探索（CEGAR）。
  - XOR-hash SAT（Glucose42ランダムparity hash付きexact2of8）が
    **新explicitモデル1個**、100linesloads2、profile H_A、overlapY0=33、
    既知1428/1621/10080 literal非member。exact Aut line/bip complete order4。
    random walk既知1428 hit（step5266/24673）、h回収検証済。
  - CEGAR SAT（Glucose42、pool10080 block、NAE constraints）が
    **新explicitモデル1個**、H_A、overlapY0=23、Aut line/bip order4 complete。
    walk known1428 hit step80324/66219、h回収検証済。
    model0をexact no-good＋h NAEでblockしclauses45112へ更新後継続したが
    追加モデルなし（session interruptionでcensored、UNSATでない）。
  - 8 CEGAR arms中モデル生成1、他はDONE行なしcensored。XOR8 arms中
    Glucose42 3 armsが自己780秒到達（h1×200が上記1モデル、他2 zero-model）、
    他5 Cadical armsはstartupのみでcensored。XOR parity独立再検証pass。
  - よってround19もAut1/asymmetric/neworbit/Y0-disjoint候補0。CEGARは
    1 stabilizer subsetを除外しただけで既知orbit全体のごく一部、bounded evidence。
    tracked `w37-cegar-asym-round19-20261226`2.38MB。
  **(4) round22追記: CEGAR multi-iterationで8 distinct、なお全件既知orbit**
  worker asym-round22がGlucose42/CaDiCaL153/MapleSAT計17 configsを起動
  （active<=6に調整、init_h=0/1等）。**8 distinct valid100-line 2covers**、
  loads全て{2:400}、既知1428/10080 literal非member。
  - Exact complete ir_aut_m2 line/bip両方: **Y0_type Aut16が5モデル、
    H_A Aut4が3モデル**。trivial Aut1=0、新profile/orbit=0、Y0-disjoint0。
  - 全8のrandom transvection walkがknown1428へ命中（steps18267,132418,
    481620,12800,29570,84687,38354,65992）、各transportからh=gBg^-1を
    回収し独立検証: h²=-I mod7、h_perm=行列、h(D)=D、8fixed lines/196pairs。
  - 2 armsが各2 CEGAR iterations完走: s6109 solves56.4秒・558.7秒（2nd modelも
    Y0_type Aut16系）、s6110 solves65.1秒・270.6秒。各iterationで復元stabilizerの
    exact no-good+785 NAE clauses（+196 aux）を追加。他productive arms s6111
    231.8秒、s6112 360.4秒、s6103 687.8秒、s6104 866.8秒。
  - 3 arms own1200秒deadline interrupted、zero-model arms externally stopped/
    censored、UNSATを返したarmは0。Bounded sampling negative。
    6 model-producing armsは全てinit_h=0だが因果とは限らない。
  - 新explicit検証の内訳（各round内distinct）: round18 random297（全件Sp walkで
    known10080移送、Aut個別不要）、round18 randomized SAT11（exact Aut4×8/
    16×3）、round19 CEGAR1+XOR1（各Aut4）、round22 CEGAR8（Aut16×5/Aut4×3）。
    計318件で、いずれも既知pseudo orbit・非自明Aut。TrivialAut/asymmetricは
    依然0。Round22 tracked `w37-asym-round22-20261227`0.22MB。
  **(5) round24追記: B-minus探索のnonBfixed k82候補も既知orbit transport**
  Worker bminus24が固定BでnonB-fixedな条件を課したdirect CP-SAT maxmixで
  valid100-line2coverを発見（solve72.1秒）。Root独立検証:
  - loads全2、connected8-regular line graph400edges、selected fixed4・mixed B-pairs82・
    both-selected7・neither107（4+14+82=100）、e=s−Bsは+1:82/−1:82/0:236。
    Y0 overlap32、literal known10080 nonmember。
  - しかしroot tracked spwalk（2400 transvections,cap20M,seed180300,threads16）が
    **step34,540でliteral known1428へ命中**、terminal maskもroot再parseで
    known1428と確認。よってknown-orbit transport g(K)であり新orbit/profileでない。
  - Exact line-graph Autはroot NetworkX completeでorder4（id+3各moved96/fixed4、
    95.23s）。known transportのconjugate pseudo-involution gBg^-1とconsistent、
    Aut1/asymmetry witnessでない。Skew-CN histogramは既知H_Aと完全一致。
  - 教訓: literal B-fixed10080の外＝nonBfixedでもknown Sp orbit内transportは
    普通にnonBfixed。現時点で明示検証した新規cache外モデルは累計**319件**
    （318+本round1）、全件既知orbitへpositive transport/walk、trivialAut0。
    B-minus系のrank/ternary結果はK3481参照。新非対称候補・新profileは依然0。
    tracked `w37-bminus-round24-20261227` corrected REPORTとroot_check logs。
---

## 要約

Round17分類で残る新2-cover標的は非対称解のみとなりました。Round18は
完全未seed randomリスタート探索で**297 distinct新explicit2-covers**、
ランダム化SAT列挙で**11 distinct新explicitモデル**を得ましたが、random297は
全件known10080へSp移送命中（max103,407/2M）、SAT11は全件walkで既知1428へ命中し
exact Autがorder4×8・order16×3の非自明対称性持ちでした。新profile・
trivial Aut・orbit外候補は0。非対称解のみを狙った広範なbounded探索でも
既知pseudo orbit海に留まる経験的証拠が強まりましたが、非対称2coverの
非存在証明ではありません。Round19はCEGARでround18 11モデルの明示stabilizer
h=gBg^-1をNAE禁止し、XOR-hash SATと合わせて更に2つの新explicit H_Aモデルを
得ましたが、両方exact Aut4・walk既知1428命中・h回収済みで、やはり候補0でした。
Round22 CEGARを複数iterationへ拡張し8 distinct新explicitモデル（Y0_type Aut16×5、
H_A Aut4×3）を追加しましたが、全件walkで既知1428へ移送・h回収・非自明Autで、
trivialAut/asymmetric候補はやはり0でした。Round24はB-fixedでないことを条件に
direct CP-SATが新explicit H_A k82モデルを返しましたが、rootのSp walkが
step34,540でknown1428へ命中し、これも既知orbit transportと確定。NonB-fixedは
known Sp orbit外の十分条件ではないことが明示的に確認されました。明示検証累計
319件すべて既知orbit、trivialAut/asymmetry候補は依然0です。
