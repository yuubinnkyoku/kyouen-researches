---
id: K3591
title: "Round44 excluded pair-subset orbit決着の最終段：CaDiCaL195長時間runがk5の**追加10 orbits [11,24,28,37,44,45,49,53,58,61]をfull raw DRAT＋drat-trim `s VERIFIED`で外部証明**→外部証明済み**77/104 orbits・重み2,870/3,948=72.695%**（k≥6全67＋k5 10）。Multi-seed CP-SATが**idx5,14,32を新規INFEASIBLE**→solver-reported合計**102/104・重み3,864/3,948=97.872%**、残るは**idx3(k2,size12)とidx15(k3,size72)の2 orbits・重み84(2.128%)のみ**。Known small orbits idx57/16/18は既知singleton block内部のcountを独立DRAT証明（idx57 2blocks×4=8,idx16 14×1=14,idx18 14×1=14）だがno-new-block未証明でfixed-P total未確定。T≥37296のまま"
kind: computation
status: computed
topics: [geometry, verification, search-methods]
aliases:
- round44 77 excluded pair orbits externally DRAT verified102 CP-SAT closed remaining2
- k5 ten new DRAT certificates idx11 24 28 37 44 45 49 53 58 61
- idx5 idx14 idx32 CP-SAT infeasible remaining idx3 idx15
- known singleton block internal exact counts DRAT certified idx57 idx16 idx18
relations:
- type: extends
  target: K3589
  note: "Round43 67 external DRAT certs(all k>=6) and99/104 CP-SAT closed remaining5. Round44 adds10 external DRAT k5 certs→77 total weight2870/3948; adds CP-SAT closures idx5,14,32→102/104 weight3864/3948=97.872%; remaining only idx3(k2),idx15(k3). Still not complete classification"
- type: depends_on
  target: K3585
  note: "Pair-subset orbit reps/weights and known census frequencies. Round44 independently validates all37296 census masks satisfy raw CNF/loads zero violations and proves internal counts per known singleton block for idx57/16/18; no-new-block exclusion open"
- type: related
  target: K3586
  note: "Exact total T remains unknown; T>=37296 only. Pair-count44 refines independent counts: within-known-block exactness DRAT certified for idx57/16/18, but total fixed-P exactness not established"
- type: related
  target: K3594
  note: "Round45 follow-up: external DRAT adds k5 idx22,34,35,59 weight324→81/104 weight3194/3948=80.902%; extended CP-SAT16 runs idx3/15 allUNKNOWN stays102/104; MapleChrono idx57 no-new-block UNSAT solver-reported→conditional exact8; E0=12 identity validated"
- type: related
  target: K3600
  note: "Round46 follow-up K3600: external DRAT new k5 idx25,46,47→84/104 weight3302; CP-SAT102/104 unchanged; fixed-MM8/23 INF; idx57 conditional exact8 remains no whole DRAT"
artifacts:
- path: research/experiments/w37-pair-proof-round44-20261227/REPORT.md
  role: source
  note: "Final worker report:10 new external DRAT k5 certs,per-idx table,raw/xz/conflicts totals,proof lines16,547,056=add8,300,583+del8,246,473,6timeouts,wave2 10 launched stopped+6queued, no other claims"
- path: research/experiments/w37-pair-proof-round44-20261227/SHA256SUMS.txt
  role: certificate
  note: "Hash manifest for10 xz proofs/result/cnf and verification metadata"
- path: research/experiments/w37-pair-proof-round44-20261227/reverify_hash_only.json
  role: certificate
  note: "Posthoc all10 stored xz re-decompressed matched raw SHA/length; original fresh drat-trim verification was pre-compression, not rerun second time"
- path: research/experiments/w37-pair-proof-round44-20261227/summary.json
  role: certificate
  note: "Long CaDiCaL195 proof runs:10/10 solved UNSAT_VERIFIED k5 idx [11,24,28,37,44,45,49,53,58,61], all drat-trim s VERIFIED exit0, raw proof total1056792061B,xz271617508B,conflicts8216977,solve4629.798s,drat1495.813s;6 timeout660s;wave2 stopped"
- path: research/experiments/w37-pair-proof-round44-20261227/reverify.json
  role: certificate
  note: "Independent xz decompress raw hashes matched results all10; reverify did not redo drat, original certify pipeline ran drat-trim VERIFIED each"
- path: research/experiments/w37-pair-proof-round44-20261227/verified_orbits.csv
  role: data
  note: "New10 verified k5 orbits per-idx mask/sizes/times/conflicts/proof hashes"
- path: research/experiments/w37-pair-proof-round44-20261227/proofs/idx011_cad195_w1/proof.drat.xz
  role: certificate
  note: "Example new k5 compressed full raw DRAT proof; all10 retained tracked under proofs/idxNNN_cad195_w1/proof.drat.xz total271,617,508B"
- path: research/experiments/w37-pair-hard-round44-20261227/manager_status.json
  role: log
  note: "Multi-seed manager status; agent transport failed but background children/results retained. Final completed results19 captured; closed_idxs[5,14,32]"
- path: research/experiments/w37-pair-hard-round44-20261227/runs/idx5_s2_w1_lin1_sym2/idx5/result.json
  role: certificate
  note: "idx5 INFEASIBLE seed2 time517.1s; seeds3/4 also INFEASIBLE; representative multi-seed result files tracked"
- path: research/experiments/w37-pair-hard-round44-20261227/runs/idx14_s2_w1_lin1_sym2/idx14/result.json
  role: certificate
  note: "idx14 INFEASIBLE seed2 time1083.0s; other completed seeds3/4/5 UNKNOWN"
- path: research/experiments/w37-pair-hard-round44-20261227/runs/idx32_s2_w1_lin1_sym2/idx32/result.json
  role: certificate
  note: "idx32 INFEASIBLE seeds2/3/4/5 times843.1/914.6/818.1/746.4s"
- path: research/experiments/w37-pair-count-round44-20261227/REPORT.md
  role: source
  note: "Independent census validation zero violations; exact known singleton blocks idx57=2×4,idx16=14×1,idx18=14×1 DRAT verified; no-new-block exclusion unfinished,full fixed-P exactness not claimed"
- path: research/experiments/w37-pair-count-round44-20261227/blocks_exact_summary.json
  role: certificate
  note: "30 known singleton blocks internal counts and proof statuses; sum known completions8/14/14"
- path: research/experiments/w37-pair-count-round44-20261227/proof_manifest.json
  role: certificate
  note: "Per known-block fixed CNF/DRAT proof files hashes, all30 drat-trim VERIFIED"
- path: research/experiments/w37-pair-theory-round44-20261227/REPORT.md
  role: source
  note: "Sound aggregate identities/cuts, Muse ball-projection negative, no closure of idx3/15, honest no analytic theorem"
scope: "Bounded computational/formal-proof progress. External DRAT certificates10 new k5 orbits conditional on tracked CNF+pair units, full raw proofs with deletions, drat-trim VERIFIED. CP-SAT closures (3 new+previous32 etc) solver-reported not all independently proof-logged. Remaining2 idx3/idx15 unproved. Known-block internal counts exact under fixed singleton block but no-new-block exclusion missing. Exact total T unknown; T>=37296."
evidence: |
  **(1) Additional10 k5 excluded orbits externally DRAT-certified**
  Worker pair-proof44：PySAT CaDiCaL195 `with_proof=True`、tracked residual CNF＋
  当該excluded pair repの12 pair unit clauses。Wave1 tlim660秒 solve、full raw
  DRAT with deletionsをtracked-source drat-trimで検証し`s VERIFIED` exit0のみ計上。
  ```
    idx k5 orbit size solve_s   conflicts  raw proof bytes  xz bytes   drat_s
    11     12          592.352    956,880    128,495,175     33,095,764   93.616
    24     36          568.298    998,242    135,102,364     34,382,660  169.075
    28     36          528.446    914,771    119,287,039     30,489,348  237.517
    37     24          606.740  1,003,430    132,029,729     33,854,960  242.931
    44     72          375.062    726,717     91,564,392     23,655,524  174.426
    45     72          395.850    699,302     86,268,695      22,224,396   58.282
    49     12          396.113    674,359     81,253,663     20,920,704  124.072
    53     12          322.041    648,924     77,807,608     19,968,172  148.159
    58     72          389.751    689,529     90,786,558     23,671,336  167.053
    61     12          455.145    904,823    114,196,838      29,354,644   80.682
    合計   360       4,629.798  8,216,977  1,056,792,061    271,617,508 1495.813
  ```
  raw total **1,056,792,061B**、xz **271,617,508B**、conflicts8,216,977、
  solve合計4,629.798秒、drat合計1,495.813秒。Per-row raw bytes exact from
  results.json。All10
  drat_exit0・`s VERIFIED`。xz decompress後raw SHA256全件recorded
  raw_proof_sha256と一致bad0（reverify.json、drat自体は再実行せず原verification
  記録を使用）。圧縮proof bodies10件tracked。
  Wave1 timed out solve660秒：idx7,10,25,46,47,59の6件。10 solved orbitsは
  それぞれ proof verification pipelineを経て全件合格。Wave2 CaDiCaL300等は
  大proof検証CPU確保のためoperator停止、新certなし（bounded negative）。
  Round43 external67（weight2510,k≥6）＋本10（weight360）＝
  **77/104 excluded orbits・weight2870/3948=72.695%が外部machine-checked
  DRAT UNSAT証明済み**。内訳 k6 22,k7 17,k8 15,k9 7,k10 4,k11 1,k12 1,k5 10。
  k5残7 orbitsとk2–4は未外部証明。
  
  **(2) Multi-seed CP-SAT：new3 closures→102/104・残り2のみ**
  Worker pair-hard44のbackground manager（agent transport failure後も子プロセス
  継続、rootが19 result files回収・10:32:38残worker停止）。OR-Tools CP-SAT
  9.15 single-worker、lin1=1,presolve1,sym2, varied random seeds。
  ```
    idx k rep_pairs     size  INFEASIBLE seeds/times(s)             other completed
    5   3 0,1,2          24    s2 517.1; s3 642.0; s4 558.8         none
    14  3 0,1,6          36    s2 1083.0                           s3/s4 1100 UNKNOWN,s5 1500 UNKNOWN
    32  4 0,2,6,7        36    s2 843.1;s3 914.6;s4 818.1;s5 746.4 none
  ```
  New closed orbits **3**、weight `24+36+36=96`。
  Round42 85＋Round43 14＋Round44 3＝**102/104 excluded orbits solver-reported
  INFEASIBLE**、weight `3176+592+96=3864/3948=97.872%`。
  **残るは2 orbitsのみ**：
  ```
    idx  k  rep_mask12  rep_pairs  orbit_size  weight fraction excluded
    3    2       5       0,2          12         12    0.304%
    15   3      69       0,2,6        72         72    1.824%
   合計                                      84    2.128%
  ```
  idx3はcompleted seeds2,3,4,5すべてUNKNOWN1100秒、idx15 seeds2,3,4 UNKNOWN
  1100秒・seed5 UNKNOWN1500秒。他queued seedsはroot停止まで未完了、bounded
  negative。FEASIBLE/outside modelなし。
  Round43 external certs67＋Round4410＝77。CP-SAT-reported102のうち外部DRAT
  証明77件、外部未監査のCP-SAT-only25件は `k3 closed4(idx5,6,8,14)＋k4全14＋
  k5残7`。External77の内訳はk≥6全67＋k5 10。残り2(idx3 k2,idx15 k3)は
  CP-SAT-reportedでも未closed。External77 weight2870、CP-SAT-only25 weight994、
  未closed2 weight84、合計3948。
  
  **(3) Exact fixed-P counts：known singleton block内部は外部DRATで完全**
  Worker pair-count44：
  - Independent parser tracked residual.cnf SHA cf599…、all37,296 census masks
    がexact96 vars・raw20,712 clauses violations0・demand/loads violations0。
    148 distinct P、pairs frequencies knownと一致。
  - Known singleton-block decomposition：idx57 P={0,1,7,8} known8 distinct masks
    =2 singleton blocks×4 neutral completions each。idx16 known14=14 blocks×1、
    idx18 known14=14 blocks×1。
  - 各known blockでpair vars＋singleton vars（選択/非選択）を固定し、既知neutral
    completionsをblockingしたCNFをCaDiCaL195で解き、UNSAT→tracked-source
    drat-trim `s VERIFIED`。**全30 blocksで成功**：
    idx57 2blocks×4=**8 exact within known blocks**；
    idx16 14blocks×1=**14 exact within known blocks**；
    idx18 14blocks×1=**14 exact within known blocks**。
    Per-block proofs/manifest tracked `blocks_exact`~11.8MB。
  - **未達**：no-new singleton blockが存在しない証明。全known blocksを除外した
    残差式のUNSATはidx57 full-block portfolio8solvers150秒全timeout、blocks-only
    5solvers190秒全timeout; 他idxもtimeout。SAT excess modelなし。よって
    「fixed-P total completion countが8/14/14」は**まだ証明されていない**。
    Within-known-block countsのみ独立DRAT exact。K3585 counts全体は未独立である
    旨維持。
  
  **(4) Analytic/cuts lane**
  Worker pair-theory44：
  - Sound aggregate identities：各pair-line D2点6個の点式合計から
    `6x_q+S_q+N_q=12`。故に `E_A+MM=30−3kA+kB`、
    `E_B+MM=30−3kB+kA`、`Z+E_A+E_B+MM=72+k`、colour identities等。
    Parity E_A,E_B,Z even、MM≡k mod2。Valid cutsとしてCP-SATへ追加、known
    feasible controlsで誤排除なし。idx3/idx15 140秒tests UNKNOWN（cutsのみでは
    未closure）。
  - Muse ball-projection literal：d=1 interior（selected pair-lines上の点）
    部分系は全5でFEASIBLE/OPTIMAL即、d≥2は全400点（GQ diameter）でwhole
    instance。Greedy point-projection core idx3は0 INFEASIBLE、小さいUNSAT
    subsystem証書なし。No partial combinatorial theorem proved。
  - Tracked `w37-pair-theory-round44-20261227`~92KB REPORT/results/scripts。
  
  **(5) 意義・残り**
  - External DRAT **77/104 orbits weight2870/3948=72.695%**、CP-SAT-reported
    **102/104 weight3864/3948=97.872%**。残る壁は**idx3(k2)とidx15(k3)の2
    orbits・重み84のみ**。k≥4 excludedはCP-SAT-reported全closed、k≥6 external全。
  - 完全性には依然：(a)idx3/idx15のUNSAT証明、(b)CP-SAT-only closuresの外部
    proof監査、(c)known8 orbits（少なくともidx0..）のno-new-block込み独立
    exact counts、(d)exact total T。T≥37296のまま、outside witnessなし。
  - Tracked `w37-pair-proof-round44-20261227`~272MB（新10 xz proofs271.6MB）、
    `w37-pair-hard-round44-20261227`~?KB results19/status/scripts、
    `w37-pair-count-round44-20261227`~12MB REPORT/blocks proofs/manifest、
    `w37-pair-theory-round44-20261227`~92KB。AI Muse成功4 ideas（ball-project
    検証済みnegative等）、DeepSeek失敗。
---

## 要約

Round44、excluded pair-subset orbitsの決着は大きく進みました。CaDiCaL195の
長時間proof-log runがk5の**追加10 orbits**
`[11,24,28,37,44,45,49,53,58,61]`をfull raw DRAT＋drat-trim `s VERIFIED`で
外部証明。Raw proofs1,056,792,061B→xz271,617,508B、conflicts8,216,977。
既存67件と合わせ**77/104 excluded orbits・重み2,870/3,948=72.695%が外部
machine-checked UNSAT**。Multi-seed CP-SATはidx5・idx14・idx32を新たに
INFEASIBLEとし、solver-reported合計**102/104・重み3,864/3,948=97.872%**。
**残るはidx3(k2,size12)とidx15(k3,size72)の2 orbits・重み84（2.128%）のみ**。
一方、known small orbits idx57/16/18は既知singleton block内部のcountを
独立DRAT証明（idx57=2blocks×4=8、idx16=14×1=14、idx18=14×1=14）しましたが、
no-new-blockのUNSATは未取得でfixed-P totalの完全独立確認は未達です。
Exact total T=37296も未確定（T≥37296のまま）。Outside witnessなし。
