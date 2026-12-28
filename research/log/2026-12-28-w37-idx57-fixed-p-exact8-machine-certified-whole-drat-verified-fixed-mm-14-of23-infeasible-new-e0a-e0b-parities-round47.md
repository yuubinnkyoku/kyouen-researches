# log: Round47 **idx57 fixed-P exact count=8をwhole-formula DRATでmachine-certified** — CaDiCaL195 full proof640MB/fresh drat-trim `s VERIFIED`738.323秒・root独立739.030秒、known blocks内部4+4 DRAT exactと合わせ完全機械検証。Fixed-MMはenh2長runで**new6 INF→14/23 INF・9UNKNOWN**、new sound E0A/E0B even等。K4 DRAT全timeout external84/104不変、AI zero — 2026-12-28 round47

開始時HEAD2588857842（origin同一）。Round46 external DRAT84、fixed-MM8/23 INF・
15UNKNOWN、idx57はMapleChrono solver-reported条件付きexact8。Round47は残り15
fixed-MMへenh2長時間CP-SAT、idx57 whole proofへ専用CPU、k4未挑戦idx20/21/32へ
DRAT、fixed-MM新cutsを並行。新規 **K3606**（verification/verified）、**K3607**
（computation/computed）、既存K3608更新。最大成果：**idx57 fixed-P mask387の
total completion count=8が完全machine-checked**。Whole no-new-block formulaを
CaDiCaL195 proof=TrueがUNSAT、640MB full raw DRATをfresh drat-trim二系統が
`s VERIFIED` exit0。Idx16/18 totals・T=37296未達。

## 1. K3606: idx57 whole no-new-block DRAT machine-certified→exact count8

Worker noblock47（task-227）。Round45 tracked artifactsからformula独立rebuild：
tracked residual.cnf SHA cf599…＋idx57固定P12 pair-unit clauses＋2 short known-
singleton-block clauses＋8 full-model blockers(length96)。
**372 vars・20,734 clauses・365,078B、SHA256
7d255484e583427f09d7e4ad5cf9eca776631c7b68f2cf9c52cee387b40f7303**。
（注：tracked Round46 formula_rebuild.jsonは両modeのhashがshort/full ordering誤りで
記録されていた。Round47は正しいshort-before-full順で再構築し、Round45報告の
indexed hashと全件一致。Round46 REPORT/summaryの主要主張には影響なし。）

PySAT CaDiCaL195 `with_proof=True`、CPU4 High pin、dedicated run：
- **UNSAT** solve elapsed**1,601.287秒**、process CPU1,533.953秒。
- restarts86,953、conflicts**3,972,375**、decisions4,966,916、propagations234,050,403。
- Raw proof **7,967,096 lines＝additions3,987,228＋deletions3,979,868**。
- additions-only316,344,382B SHA256`b738669b…b2bed`。
- **full raw DRAT640,265,514B SHA256`066dbf30…60ceb`**。

Fresh drat-trim（official marijnheule source gcc-O3 MinGW UCRT64，getc_unlocked→
getc patch、binary SHA e803d0c7…392a）。Additions-only verificationはinternal
240秒timeoutで未完（failureでない；default backward on huge proofはCPU推定~1h）。
Worker parent suspendでfull-proof child存続、full raw proofを検証：
- **exit0・`s VERIFIED`**、drat-trim verification time**738.323秒**（subprocess792.39秒）。
- Parsed372vars20,734clauses→detected empty clause→backward checking。
- **12,592 of20,734 clauses in core**。
- **2,342,222 of3,987,229 lemmas in core using64,356,946 resolution steps**。
- **0 RAT lemmas in core**、redundant literals1,879,423。
- Root独立untimed fresh drat-trim実行も**exit0・`s VERIFIED`・739.030秒**、same core。
  root_full_verify.log tracked。二つの独立verification run成功。
- Full proofをrootがxz preset1で圧縮：**174,767,724B**、decompress rawSHA
  066dbf…60ceb一致確認。tracked `w37-noblock-round47-20261227/
  idx57_cadical195_both_proof.full.drat.xz`。Raw full proof scratch削除。

Known-block internal exactness：Round44 pair-count44がknown8=2blocks各4を
CaDiCaL195 UNSAT＋drat-trim additions-only VERIFIED、全30blocks合格。Round45で
30/30再検証、Round47 rebuild hash一致。Whole no-new-block DRAT verified＋内部4+4
exact→**idx57 fixed-P（mask387,k4,pairs0,1,7,8）total count exactly8が完全
machine-checked**。Round45 MapleChrono912.581秒solver-reportedは先行evidenceとして
歴史的に保持、もはや条件付きでない。
Idx16/18：MapleChrono both High pinned idx16 TIMEOUT_INTERNAL2320.028秒/CPU2086.125/
conflicts5,873,586、idx18 TIMEOUT_INTERNAL2322.611秒/CPU2246.062/conflicts6,366,824。
結果なしtotal未確定。CaDiCaL300 idx57 proof worker internal interrupt不奏功で
13:38:01 force-stop wall2657.5秒/CPU2564.156、proofなし。
Tracked `w37-noblock-round47-20261227`~175MB REPORT/summary/certificate/formula
CNF+manifest/result+log/full xz/root verify log。

## 2. K3607(1): Fixed-MM enh2長run new6 closures→14/23 INF・9 UNKNOWN

Worker mm-cases47（task-225）。Tracked Round44 cuts_cpsat.py＋Round45 E0/balances＋
Round46 owner-targetからenh2 model再構築。Round46 fingerprint exact一致（idx3 MM0
5419/131、idx15 MM1 7525/182、idx3 MM18 13342/709、k5 control588/0）。
verify.out全37,296 known masks zero failures、5known fixed models OPTIMAL。
Singleworker seed1 tlim1150秒、new INFEASIBLE：
```
 idx MM  time_s branches conflicts
 3   2  109.47   70,344   5,266
 3  16  449.51  332,171  19,591
 15  3  143.77   79,764   6,924
 15  5  948.77  612,425  39,771
 15 11  223.27   92,802  10,723
 15 15  213.54  147,172   9,785
```
Round46 closed8（idx3 MM0,18,20,22／idx15 MM1,17,19,21）と合わせ
**14/23 fixed-MM CP-SAT-reported INFEASIBLE、9/23 UNKNOWN**。
残UNKNOWN：**idx3 MM[4,6,8,10,12,14]（6 cases）**、**idx15 MM[7,9,13]（3 cases）**。
Baseline UNKNOWN@1150：idx3 MM4 880636br/48005cf、MM6 511001/47023、MM8 643858/45422、
MM10 429354/49017、MM12 459533/50116、MM14 596210/47646；idx15 MM7 665053/47927、
MM9 552680/50367、MM13 910003/50366。Alternate seeds retries all UNKNOWN：
idx3 MM4 s3 625409/37803、MM14 s2 481125/38923、MM6 s4 446151/39102、
MM12 s3 488048/37579；idx15 MM13 s3 632327/38781、MM7 s2 ~596s283961/27512。
21 runs total、FEASIBLE target model0、no outside witness。Enh2 only；mmtheoryの
r47new cutsは本portfolio未使用、closure寄与なし。CP-SAT statusはsolver-reportedで
target全体UNSAT proof/DRATでない。Original manager WindowsPermissionErrorで
status更新停止したが8children生存・全result intact、recover.py追跡。Caveat F2
parity liftsはRound44 rowspace由来で本lane独立再certifyせず。
Tracked `w37-mm-cases-round47-20261227`~55KB REPORT/summary/model/verify/results。

## 3. K3607(2): New sound cuts E0A,E0B even・degree8 subset identities

Worker mm-theory47（task-228）。F2 rowspace rank221再現。Forced parity0：
E0A,E0B,EA,EB,Eo,S_A,S_B,S_XA,S_XB,S_YA,S_YB,S_tot,Z。**新規E0A,E0B each even**
（E0A+E0B=12だけでは強制せず）。Census E0A/E0B∈{2,4,6,8,10}。
O6A={(0,1),(2,5),(3,4)}、EoB_pairs={(6,7),(6,8),(6,10),(7,11),(8,9),(9,11)}等、
SA8=unique O6 neutral∈O6Aなるoff-pair degree8 D2点72、Z_SA=SA8中4点coverの
zero-meet neutrals36本、zA=Σx_j、zB=Z−zAとして：
**2E0A+EoB+2zA=48+2k**、block-B twin **2E0B+EoA+2zB=48+2k**、付随parity。
Weight assertions incidence上O6A neutral4/O6B0/EoA0/EoB2/singletons2/MM0/
Z36×4,36×0。全37,296census masks zero failures（newcuts_validation.json）。
r47new cuts own short tests：idx3 MM4 seed7 170秒UNKNOWN91722/7247、idx15 MM7
seed8 170秒UNKNOWN64924/7470。Bounded negativesのみ、mm-cases reported runs未使用。
Tracked `w37-mm-theory-round47-20261227`~50KB REPORT/validation/scripts。

## 4. K4 DRAT bounded timeout・AI

- Worker k4-proof47（task-226）：untried k4 idx20,21,32 cadical195 proof=True＋
  idx42 cadical300 retry、4parallel tlim2280秒wallmax2595。All4
  TIMEOUT_SOLVE wall2282.05/2282.09/2282.14/2282.18秒、proof/resultなし。No SAT/
  error。Fresh checker sanity tracked idx110 VERIFIED＋tiny cad195/300 controls pass。
  External coverage84/104・weight3302/3948=83.637%不変（k5全17＋k≥6全67）。
  Unverified20orbits weight646はk≤4。Tracked `w37-k4-proof-round47`~15KB。
- AI round47：Muse/DeepSeek attempt1 12:47 both HTTP429 free-limit、retryAfterMs
  ~4253–4320秒→reset13:58–59でtimebox外のためretryせず、zero answer・提案0件。
  Raw/meta/zeros/README tracked `w37-ai-scouting-round47`。
  
## 5. 検証・容量・最終commit

- K3591/K3608/K3606/K3607 validation等最終確認。K3606 verification/verified。
- **Important ID collision note**：Round46 merge後、origin別laneが`K3594-def1-d9-law.md`
  を追加し、既存own `K3594-round45-external-drat-81...`と**K3594番号が二重存在**。
  Origin既存main項目は変更せず、own新規K3606/K3607およびK3608の参照はambiguous
  K3594を避けown K3608/K3591へretarget。Own Round45ファイルはfull nameのまま保持。
- **Round47主成果**：idx57 exact count8 whole-formula DRAT machine-certified
  （worker738.323s/root739.030s s VERIFIED）＋known block内部4+4 DRAT exact。
  Fixed-MM **14/23 INF・9UNKNOWN**、new sound cuts E0A/E0B even等。
  External DRAT84/104・weight3302不変。CP-SAT-reported102/104 weight3864=
  97.872%不変、global T=37296/outside非存在未達。T≥37296。
- 全worker停止・scratch/cache削除後commit/push。Final commit/push下記。


追記（統合時）：originが別レーンK3600-def/K3601/K3602–K3605を追加済みだったため、owner項目を**K3606**(exact8検証),**K3607**(fixedMM),own Round46項目**K3608**へ再採番。既存origin項目は不変。旧番号K3600/1/2は本log文中履歴のみ残る。


追記（push容量対応）：tracked xz174,767,724BはGitHub単一ファイル上限100MBを超えpushがpre-receiveで拒否された（remote error File166.67MB exceeds limit）。Git履歴は書き換えず未pushのmerge commitだけをamendし、xzをtransport splitのみでpart00190,000,000B＋part00284,767,724Bへ分割し各100MB未満でtracked保持。concatで元xz SHA49bd9bf4…712bcに復元、decompress raw640,265,514B SHA066db…60ceb。PROOF_XZ_PARTS_SHA256.txt参照。容量節約で証明本体を破棄せず完全復元可能。
