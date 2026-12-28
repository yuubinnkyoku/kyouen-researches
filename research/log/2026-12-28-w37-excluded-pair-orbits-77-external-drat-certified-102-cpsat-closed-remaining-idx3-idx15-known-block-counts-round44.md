# log: Round44 最終段 — 外部DRAT証明がk5追加10で**77/104 excluded orbits・weight2870/3948=72.695%**、multi-seed CP-SATがidx5,14,32新規closed→**102/104・weight3864/3948=97.872%**、残るは**idx3(k2)・idx15(k3)の2 orbits・weight84のみ**。Known blocks内部counts DRAT exact（idx57=8,idx16=14,idx18=14）だがno-new-block未証明。Muse成功4 ideas・ball projection dead — 2026-12-28 round44

開始時HEADcb54767087（origin同一）。Round43で外部DRAT67・CP-SAT99/104・残り5
[3,5,14,15,32]まで到達。Round44は残り5へmulti-seed長run、CP-SAT-only k5へ
長時間CaDiCaL DRAT証明、known8 small orbits独立countへ既知block blocking、
two-block色構造からの解析排除を並行。新規 **K3591**、既存 **K3585,K3589**更新。
最大成果：外部DRAT k5追加10→合計**77/104 weight2870/3948**、CP-SAT new3
closures→合計**102/104 weight3864/3948=97.872%**、残り**idx3(k2),idx15(k3)の
2 orbits・weight84（2.128%）のみ**。Known blocks内部はDRAT exactだが完全
fixed-P count・T=37296未確定。AI Muse成功4 ideas（DeepSeek失敗）、Museの
orbit-stabilizer前置きの誤りは不採用。Teammate commitせずroot独立curate。

注：新規Round44項目は当初K3590と仮採番したがoriginに別レーンK3590-off0-d10-law-mod6-spine-reductionが追加済みだったため、本lane項目を**K3591**へ再採番し自身のrelation/log参照を更新。既存main番号不変更。

## 1. K3591前半: 長時間CaDiCaL proof-logでk5追加10 orbits外部DRAT証明

Worker pair-proof44（task-211）。Tracked residual.cnf+12 pair unitsへPySAT
CaDiCaL195 with_proof、wave1 solve tlim660秒。Full raw DRAT with deletionsを
fresh drat-trimがexit0 `s VERIFIED`したもののみ計上。新規**10 k5 orbits**
`[11,24,28,37,44,45,49,53,58,61]`全件合格：
```
 idx size solve_s conflicts raw_bytes xz_bytes drat_s
 11  12 592.352 956,880 128,495,175 33,095,764 93.616
 24  36 568.298 998,242 135,102,364 34,382,660 169.075
 28  36 528.446 914,771 119,287,039 30,489,348 237.517
 37  24 606.740 1,003,430 132,029,729 33,854,960 242.931
 44  72 375.062 726,717 91,564,392 23,655,524 174.426
 45  72 395.850 699,302 86,268,695 22,224,396 58.282
 49  12 396.113 674,359 81,253,663 20,920,704 124.072
 53  12 322.041 648,924 77,807,608 19,968,172 148.159
 58  72 389.751 689,529 90,786,558 23,671,336 167.053
 61  12 455.145 904,823 114,196,838 29,354,644 80.682
 合計 weight360 solve4629.798 conflicts8,216,977 raw1,056,792,061 xz271,617,508 drat1495.813
```
Proof lines16,547,056=additions8,300,583＋deletions8,246,473。All10
drat_exit0・`s VERIFIED`、raw proofs temporary scrub後xzのみ保持。Posthoc
all10 xz再decompressでxz hash・raw SHA・raw bytes全件matches bad0
（reverify_hash_only.json）。Drat-trim fresh runはcompression前rawに対して
実施、stored xzを再度drat-trimしたわけでない旨明記。New xz proofs10件
tracked `w37-pair-proof-round44-20261227/proofs/idxNNN_cad195_w1/proof.drat.xz`
合計271.6MB、REPORT/summary/SHA256SUMS/verified CSV/reverify tracked。
- Wave1 16jobs中10 verified、6件solve660秒timeout：k5 idx59,25,46,47・
  k4 idx7,10。Wave2は10 workers起動されるも結果なし、root CPU確保のため
  operator停止（10 launched stopped＋6 queued unlaunched）。No SAT/known-feasible
  誤証明なし、pre-benchmark32orbits×3solvers20秒は全timeout uncertified。
- Round43 external67（weight2510）＋本360＝**77/104 excluded orbits・
  weight2870/3948=72.695%が外部machine-checked DRAT UNSAT証明済み**。
  External内訳：k6 22,k7 17,k8 15,k9 7,k10 4,k11 1,k12 1,k5 10。

## 2. K3591後半: Multi-seed CP-SAT new3 closures→102/104・残り2のみ

Worker pair-hard44のbackground multi-seed manager。Agentはtransport failureで
終了したが、子プロセス・result filesは残存、rootが管理status/19 result filesを
回収し10:32:38残workersを停止。OR-Tools CP-SAT9.15 single-worker,lin1=1,
presolve1,sym2、seed変動、tlim1100秒/waveその後1500秒。
- **idx5(k3,size24)**：seed2 **517.1秒**、seed3 **642.0秒**、seed4 **558.8秒**
  すべてINFEASIBLE。Rep pairs0,1,2。
- **idx14(k3,size36)**：seed2 **1083.0秒** INFEASIBLE。Other completed
  seed3/4 1100秒UNKNOWN,seed5 1500秒UNKNOWN。Pairs0,1,6。
- **idx32(k4,size36)**：seed2 **843.1秒**、seed3 **914.6秒**、seed4 **818.1秒**、
  seed5 **746.4秒** すべてINFEASIBLE。Pairs0,2,6,7。
New closed3 orbits・weight96。Round42 85＋Round43 14＋Round44 3＝
**102/104 excluded orbits solver-reported INFEASIBLE**、weight3176+592+96=
**3864/3948=97.872%**。
**残るは2 orbits**：
```
 idx k rep_mask12 pairs orbit_size weight excluded%
 3   2      5      0,2     12        12     0.304%
 15  3     69      0,2,6   72        72     1.824%
 合計                          84     2.128%
```
idx3 completed seeds2,3,4,5全UNKNOWN1100秒、idx15 seeds2,3,4 UNKNOWN1100秒・
seed5 UNKNOWN1500秒。他queued seedsはroot停止まで未完了。FEASIBLE model・
誤INFEASIBLE controlなし。INFEASIBLEはsolver-reportedで外部proof-log未監査。
CP-SAT-reported102の内訳：外部DRAT済77＋未監査CP-SAT-only25
（k3 closed4 idx5,6,8,14＋k4全14＋k5残7）。残り2 weight84は未closed。
Root tracked `w37-pair-hard-round44-20261227` manager_status/scripts/results19。
Reportはagent failureで生成されず、rootがstatus/resultsを一次資料として保存。

## 3. Known small orbit counts：known singleton-block内部は独立DRAT exact、no-new-block未証明

Worker pair-count44（task-212）。
- Independent parser tracked residual.cnf SHA cf599…、全37,296 census masksが
  exact96vars・raw20,712 clauses violations0・geometry loads violations0、
  148 distinct P、frequencies table一致を独立確認（lower bound T≥37296再確認）。
- CensusからfixedPのknown masks抽出：idx57 P{0,1,7,8} **8 distinct**、
  idx16 P{1,2,6} **14 distinct**、idx18 P{0,3,6} **14 distinct**。
- **Known singleton block内部のneutral completion countsを独立DRAT exact化**：
  各known blockでpair vars12＋singleton vars144を固定（選択/非選択、156 units）、
  そのblockの既知neutral completionsをblocking clauseで禁止→CaDiCaL195 UNSAT、
  独立compile drat-trim `s VERIFIED` exit0（blocksはadditions-only DRAT）。
  - idx57：2 known blocks（sizes4,4 labels O4×4,O6×4）→**合計8 exact within known blocks**。
  - idx16：14 known blocks各**exactly1**→合計14。
  - idx18：14 known blocks各**exactly1**→合計14。
  - 全30/30 blocksでUNSAT VERIFIED。`blocks_exact/`（CNF/drat/json）、
    proof_manifest.json、blocks_exact_summary.json、REPORT tracked~12MB。
- **未達**：no-new singleton blockが存在しないことの証明。全known modelsを
  blockしたfixed-P式はidx57 full-model8solvers150秒全timeout、blocks-only
  5solvers190秒全timeout、tuned7configs285秒all timeout；idx16/18 plain4solvers
  150秒all timeout。Capacity-only pruningはidx574,156,420 capacity-feasible blocks
  で未尽（5M-node limit）。SAT excess/outside modelなし。
- よって「固定P total completion count=8/14/14」は**未証明**。Known block内部の
  countsのみ独立DRAT exactで、総数は依然census frequencies。K3585 counts独立
  列挙済みへ更新しない。Tracked `w37-pair-count-round44-20261227`~12MB。

## 4. Analytic/cuts・AI

- Worker pair-theory44（task-213）：Sound aggregate identities `6x_q+S_q+N_q=12`、
  `E_A+MM=30−3kA+kB`、`E_B+MM=30−3kB+kA`、`Z+E_A+E_B+MM=72+k`、colour identities、
  parity E_A,E_B,Z even・MM≡k mod2を導出。Valid cutsをCP-SATへ追加、known feasible
  controls誤排除なし。idx3/idx15 140秒tests UNKNOWN、cutsのみでは未closure。
  Muse ball-projectionはliteral d=1 interior subsystems全5 FEASIBLE/OPTIMAL即、
  d≥2は全400点（GQ diameter）でwhole instance；one-sided d1 relaxationもidx3/5
  OPTIMAL。Greedy point-projection core idx3は0 INFEASIBLE、小さいUNSAT
  subsystem証書なし。3 pairs in one block等の部分的combinatorial theoremも未証明。
  Honest negative/valid cuts tracked `w37-pair-theory-round44-20261227`~92KB。
- AI round44：**Muse成功** exit0 30.37秒・2031chars/256words・4 ideas。DeepSeek
  attempt1 HTTP429 free-limit（retryAfter~64min）、retry10:00:50はTransport
  ETIMEDOUT・zero answer。Muse ideasは(1) ball-projection UNSAT（上記検証済み
  否定）、(2) PB RoundingSat→VeriPB（未試行・ツール可用性未確認）、(3) cube-and-
  conquer DRAT（未試行）、(4) frontier plug-DP（未試行・≤10%）。Muse前置きの
  |Stab_H(S)|=12,6,4,4,2は誤り（正しくは12,6,4,2,4）、orbit-stabilizer算術
  エラーとして不採用。**AI出力は未検証ideaのみで成果に含めない**。raw/meta/
  answers/README tracked `w37-ai-scouting-round44-20261227`~26KB。

## 5. 検証・容量・最終commit

- K3585/K3589/K3591 validation等最終確認。K3591 computation/computed。
  External DRAT77とCP-SAT-reported102の区別、CP-SAT-only25内訳、残り2、
  known-block partial exactness、T不明を明記。
- **Round44主成果**：external DRAT **77/104 weight2870/3948=72.695%**、
  CP-SAT-reported **102/104 weight3864/3948=97.872%**、残り**idx3(k2)・idx15(k3)
  の2 orbits・重み84のみ**。Known block内部counts DRAT exact idx57=8/16=14/18=14、
  no-new-block・fixed-P total・T=37296未達。Outside witnessなし。
- 全worker停止・scratch/cache削除後commit/push。Final commit/push下記。
