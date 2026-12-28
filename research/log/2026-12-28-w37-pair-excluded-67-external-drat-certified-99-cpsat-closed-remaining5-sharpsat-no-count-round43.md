# log: Round43 pair-subset除外の rigor breakthrough — **67/104 excluded H-orbitsを外部DRAT証明**（all k≥6, weight2510/3948）、CP-SAT長runで合計**99/104・weight3768/3948=95.441% closed**、残るは5 orbits・weight180のみ。Invalid XOR bug除外。SharpSAT-TD exact count未達・T≥37296のまま。AI失敗 — 2026-12-28 round43

開始時HEAD424ca70cd1（origin同一）。DRATはtarget8でa8–a23完了境界。Round43は
CPUを研究本体へ集中し、Round42 hard19 pair-subset除外orbitの決着とexact countに挑戦。
最大成果 **K3589**：67 excluded H-orbits（weight2510/3948）をPySAT CaDiCaL195
full raw DRAT proof→tracked-source drat-trim exit0 `s VERIFIED`で**外部機械検証**。
全excluded k≥6閉鎖。CP-SAT lin1長runでhard19中14 orbits追加INFEASIBLE
（Round42分と合計99/104 weight3768=95.441%）、残り5 orbits
[3(k2),5(k3),14(k3),15(k3),32(k4)] weight180のみ。CP-SAT-only32件は未DRAT監査、
残り5未証明、8 known orbits独立count未達、T=37296未確定。Invalid reversed XOR
CP-SAT結果は全totalsから除外。Exact count: SharpSAT-TD専用run no count、
T≥37296 sole lower bound。新規 **K3589**、既存 **K3585,K3586**更新。AI両provider
HTTP429・提案0。Teammate commitせずrootが独立curate・検証。

注：新規Round43項目は当初K3588と仮採番したがoriginに別レーンK3588-d9-slice-law-off0d9-reduction-d8-implicationが追加済みだったため、本lane項目を**K3589**へ再採番し自身のrelation/log参照を更新。既存main番号不変更。

## 1. K3589前半: 67 excluded pair orbitsの外部DRAT UNSAT証明

Worker pair-verify43（task-208）。
- Engine：PySAT CaDiCaL195 `with_proof=True`、tracked residual.cnf372vars20,712clauses
  ＋そのexcluded pair-line repの専用pair variables12本をunit clausesで固定。
- 各証明をlocally compiled tracked-source drat-trimで検証、**exit0・`s VERIFIED`**
  のみ計上。full raw DRAT **WITH deletion lines**：total lines10,248,211、
  deletion lines5,377,984。**Correction**：途中statusのadditions-only/deletion-free
  は誤り、drat-trimはraw full proofを検証。K3587 target8 stored additions-onlyとは別。
- Raw proof bytes **509,262,125B**→xz **109,314,964B**。全67 xzをdecompressしraw
  SHA256 recorded hashと再照合bad0、SHA256SUMS76entries bad0。Proof bodies tracked
  `w37-pair-verify-round43-20261227/proofs/idxNNN/proof.drat.xz`（合計~110MB tracked）。
- Aggregates conflicts4,470,907、solve894.6488秒、drat-trim511.3065秒。
- Verified by k：
  ```
    k excluded externally verified weight verified
    6   22         22/22             924
    7   17         17/17             792
    8   15         15/15             495
    9    7          7/7              220
    10   4          4/4               66
    11   1          1/1               12
    12   1          1/1                1
    合計67         67/67            2510 /3948 excluded subsets
  ```
  **全excluded k≥6が外部証明済み**。idx12 k6は初回90秒timeout→retry solve144.55秒/
  conflicts580,959でVERIFIED。
  Verified ids：
  k6 [12,26,29,36,38,39,48,50,51,54,60,62,63,66,67,68,70,74,85,87,90,99]、
  k7 [30,40,52,55,64,69,71,72,75,78,80,86,88,91,95,100,102]、
  k8 [41,56,65,73,76,79,81,82,89,92,94,96,101,103,105]、
  k9 [77,83,93,97,104,106,107]、k10 [84,98,108,109]、k11[110]、k12[111]。
- k5 pool17はproof logging付きsolve180秒全timeout（bounded negative、proofなし）。
  k2–4はDRAT pool未着手。Own C++ exactcover exploratoryはcontrolsでsoundness bug2件
  （uint8 truncation/stale state）修正後、既知control idx57 SAT15.36秒等、exploratory
  UNSAT少数あるがcounted certificateでない。Raw CaDiCaL idx11 proofなしUNSAT123.6秒、
  proof付き>180秒timeout。No SAT/outside witness。

### 除外したinvalid CP-SAT XOR証明
- CP-SAT `output_drat_proof=True`のdrat.txt213,039Bは内部linear encoding基準。
  tracked residual.cnf+pair unitsへdrat-trimすると `s NOT VERIFIED`（line1 RAT fail）、
  certificateとして数えない。純SAT clause model再encode idx11はUNKNOWN90秒/189,492
  conflicts。
- Early CP-SAT XOR追加でidx3が0.03–0.06秒INFEASIBLEを返したが**INVALID**：
  `run_xor.py`草稿の`AddBoolXOr` constant literal polarity反転でモデルを無条件矛盾に
  していた。Invalid dirsは`INVALID_DO_NOT_CITE_*`へrename、summary_all19・全totals
  から除外。Corrected XOR idx0 controlはINFEASIBLEにならずUNKNOWN、idx3も130秒
  UNKNOWN。**本log/K3589の99/104にinvalid XOR結果は一切含まれない**。

## 2. K3589後半: CP-SAT long-runで追加14 orbits closed→合計99/104・残り5

Worker pair-hard43（task-205）。
- Input tracked residual.cnf SHA cf599b…＋pairline_orbit_census_round42.tsv再構成。
  OR-Tools CP-SAT9.15.6755、1worker、fixed pair vars12、exact400 point equations。
- Round42 hard19 all UNKNOWN@30秒から、Round43 `lin1_default_540`
  （lin=1,presolve=True,sym=2,seed1,1worker,540秒）中心で**14 orbits新規
  INFEASIBLE**：
  ```
    idx  k  rep_pairs     orbit size  time(s) branches conflicts
    6    3  0,2,3          12         292.14   195,947  15,147
    8    3  1,2,4           4         378.53   136,460   9,940  seed3 final run
    9    4  0,1,2,4        12          60.01    44,519   2,933
    17   4  0,1,2,6        72         269.21   161,813  15,095
    19   4  0,1,3,6        72         167.26    95,256   8,843
    20   4  0,2,3,6        36         301.01   215,976  17,531
    21   4  1,2,3,6        36         265.21   228,655  14,903
    23   4  1,2,4,6        12          51.26    31,389   1,864
    27   4  0,3,5,6        12          57.70    41,515   2,242
    31   4  0,1,6,7        36         159.25   123,481   8,255
    33   4  1,2,6,7        72         271.87   192,535  15,583
    34   5  0,1,2,6,7     144          49.95    38,320   2,688
    42   4  0,1,6,8        36          99.87    71,730   4,409
    43   4  1,2,6,8        36         167.41   116,482   7,351
  ```
  idx8はseed1 540秒UNKNOWN後、seed3 final runでclosed（duplicate seed3 780秒も
  499.82秒同一branches/conflictsでclosed）。New closed weight592。
- Round42分85/104（weight3176）と合わせ **combined INFEASIBLE99/104、
  weight3768/3948=95.441%**。CP-SAT-reported closedのうち外部DRAT証明は67件
  （全k≥6）のみ。残り32件（k3 idx6,8、k4 13件、k5全17件）はsolver-reportedで
  未DRAT監査。k≥5 excludedはCP-SAT-reported全closed。
- **残り5 UNKNOWN orbits**（weight180/3948=4.559%）：
  ```
    idx  k  rep_mask12  rep_pairs  orbit size  best540s branches/conflicts
    3    2       5       0,2          12       217,964 /27,493
    5    3       7       0,1,2        24       422,389 /26,139
    14   3      67       0,1,6        36       364,100 /25,825
    15   3      69       0,2,6        72       269,550 /28,008
    32   4     197       0,2,6,7      36       416,879 /27,707
  ```
  Final seed2/3/w4 extra jobsでidx8以外はkillまでresultなし、bounded negatives。
  FEASIBLE modelは一度も得られず、known modelを誤ってINFEASIBLEとしたcontrol例なし。
- Performance：`lin=0`180秒parallel waveは完了16件すべてUNKNOWN（~1.3–1.9M
  branches/0.4–0.5M conflicts each）、`lin=1`は分岐数少なくてもclosureに有効。
  Milp HIGHS idx3 status85/即、CBC/SCIP NOT_SOLVED60秒。No additional closure。
- CP-SAT INFEASIBLEは外部proof log未監査。DRAT external verified67件と区別して記録。

### 残り課題
完全性には(a)残り5 excluded orbitsのUNSAT証明、(b)8 known orbitsのexact counts
独立確認（pair-count43未達、後述）、(c)CP-SAT-only32件の独立監査が必要。
Outside witnessなし、完全分類未達。Tracked pair-verify≈110MB
REPORT/summary/SHA256SUMS/verified_orbits.csv/proofs k summaries/logs＋67 xz
proofs、pair-hard≈86KB REPORT/summary_all19/scripts/lin1 results。K3589新規、
K3585 relation更新。

## 3. Exact count follow-up — SharpSAT-TD no count・T≥37,296のまま

Worker sharpsat43（task-206）＋pair-count43（task-207）。
- SharpSAT-TD upstream `Laakeri/sharpsat-td@0c234c11` Windows/MinGW再build成功、
  小さなCNF smokeはexact count4正解。Dedicated residual run：
  - Upstream default FPVSEGV：F/P preprocessingはmillisecondsで完了（途中statusが
    PP:Pで停止と誤認したがstage lineは完了後print）、その後BackBone(V)へ入り
    ~23分後`c o SAT`をprintしたがV完了せず、1800秒wrapper kill、CPU~1252秒、
    countなし。
  - Hedge `SHARPSAT_PP_TECH=F`（exact countingに影響なし）：preprocess0.099秒、
    flowcutter TD width315、solving開始~12秒。Config A decow100は17–18分で
    decisions1,388,321/conflicts1,388,289/conflict clauses16,189、Config B TD-dominant
    ~16分でdecisions1,198,046/conflicts1,198,016/clauses18,676、何れも
    conflicts≈decisionsでcount/cache finalなし、手動停止。Cache limit1000MB未接近。
  - Ganak2.12 Windows releaseはlibflint-24/openblas不足でrunnableでなく放棄。
  - **Exact total T未取得、approximation estimateなし、T≥37,296が唯一の独立bound**。
- Pair-count43はknown8固定P countsの独立列挙未完成（completionなし）：
  CP-SAT single-worker idx57 4/8@30秒、C++ DPLL idx57 4/8@30秒(3.37M nodes~112k/s)、
  CaDiCaL incremental3/8@34.8秒、hierarchical CaDiCaLで実際に検証したmodel lower
  bounds：**idx57≥7/8**（expected8）, idx16≥2/14, idx18≥2/14, idx2≥2/132,
  idx4≥2/72, idx13≥1/80; idx0/idx1 none independently enumerated。SharpSAT fixed reps6本
  各~300秒kill/PPのみcount0。No mismatch/excess/outside model。
  Linear exploratory：neutral incidence rank191/nullity25 overR,F2,F5、full396×372
  rank221/nullity151。**K3585のknown countsを独立列挙済みへ更新しない**。
- Tracked `w37-sharpsat-round43-20261227`~47KB REPORT/summary/count/patch/logs、
  `w37-pair-count-round43-20261227`~35KB REPORT/results/scripts。K3586へ追記。

## 4. AI・検証・容量・最終commit

- AI round43両provider失敗：Muse・DeepSeek attempt1→retry1の4 calls全てHTTP429
  `provider.free-limit`、exit1・wall9.2–12.4秒・text events0・answer0B。
  retryAfterMs3.74M–4.23M（~62–71分）。**モデル提案0件**。raw/meta/zero answers/
  README tracked `w37-ai-scouting-round43-20261227`~22KB。
- K3517/K3580/K3582/K3583/K3584/K3585/K3586/K3589 validation等最終確認。
  K3589 computation/computed（67 external DRAT＋99 CP-SAT-reported/残り5を明確に区別）。
- **Round43主成果**：**67 excluded pair orbits（weight2510/3948）の外部machine-checked
  full DRAT UNSAT証明**、全k≥6 closed、raw509MB→xz109MB tracked。CP-SAT long-runで
  追加14 orbits INFEASIBLE→合計99/104・weight3768/3948=95.441%、残り5 orbits・
  weight180のみ。Invalid reversed XOR結果除外。Exact countはSharpSAT-TD専用runも
  no count、T≥37296のまま。Outside witnessなし、完全性未証明。
- 全worker停止・scratch/cache削除後commit/push。Final commit/push下記。
