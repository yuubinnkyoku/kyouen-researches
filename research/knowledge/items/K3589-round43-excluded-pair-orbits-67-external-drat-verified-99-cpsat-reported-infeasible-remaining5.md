---
id: K3589
title: "Round43 excluded pair-subset orbit排除の大幅前進：**67/104 excluded H-orbits（重み2,510/3,948 subsets）が外部machine-checked DRAT UNSAT証明**——tracked residual CNF＋12 pair-unit clausesへPySAT CaDiCaL195 full raw DRAT（deletion lines含む）→tracked-source drat-trim exit0 `s VERIFIED`、全67 xz decompress後raw SHA一致。k6 22/22,k7 17/17,k8 15/15,k9 7/7,k10 4/4,k11 1/1,k12 1/1（全excluded k≥6）。CP-SAT長runはRound43さらに14 orbits INFEASIBLE→合計99/104・重み3768/3948=95.441%、**残り5 orbits [3(k2),5/14/15(k3),32(k4)]・重み180のみ**。残り5は未証明、8 known orbitsの独立exact counts未達、T=37296未確定。Invalid reversed XOR CP-SAT結果は除外"
kind: computation
status: computed
topics: [geometry, verification, search-methods]
aliases:
- 67 excluded pair orbits externally DRAT certified round43
- 99 of104 excluded pair subset orbits CP-SAT infeasible remaining5 weight180
- k6 k7 k8 k9 k10 k11 k12 all DRAT verified
relations:
- type: extends
  target: K3585
  note: "Round42 CP-SAT reported85/104 excluded orbits solver-status only. Round43 externally DRAT verifies67 (all k>=6) against tracked CNF+12 units via full raw DRAT+drat-trim; long CP-SAT closes14 more new including k5 idx34,k3 idx6/8,k4 etc→combined99/104 solver-reported, remaining5. K3585 pattern remains empirical on known only"
- type: depends_on
  target: K3582
  note: "Known census37296/286 H-orbits fixed; excluded pair-orbit proofs conditional on tracked residual model and pair-line orbit table. Known8 orbit counts still census frequencies not independently re-enumerated"
- type: related
  target: K3586
  note: "T>=37296 lower bound only; SharpSAT-TD Round43 no count. If all104 excluded orbits refuted and known8 exact counts independently confirmed then T=37296 and completeness follows; neither completed yet"
- type: related
  target: K3591
  note: "Round44 follow-up: long CaDiCaL proof runs add10 external DRAT k5 certs→77/104 weight2870/3948; multi-seed CP-SAT closes idx5,14,32→102/104 weight3864/3948=97.872%, remaining only idx3(k2),idx15(k3) weight84. Known block internal counts DRAT-exact idx57/16/18, no-new-block open"
artifacts:
- path: research/experiments/w37-pair-verify-round43-20261227/REPORT.md
  role: source
  note: "Final externally DRAT certification report:67/104 reps weight2510, by-k counts, full raw DRAT with deletions correction, solve/verify aggregates, timers/timeouts, invalid CP-SAT proof caveat, own engine exploratory"
- path: research/experiments/w37-pair-verify-round43-20261227/summary.json
  role: certificate
  note: "Overall certified counts67/weight2510/by-k k6 22,k7 17,k8 15,k9 7,k10 4,k11 1,k12 1; total raw509262125B,xz109314964B,conflicts4470907,solve894.649s,drat511.307s; engine full raw DRAT with deletions verified drat-trim"
- path: research/experiments/w37-pair-verify-round43-20261227/SHA256SUMS.txt
  role: certificate
  note: "76 entries hash manifest checked bad0 incl67 compressed proofs and metadata"
- path: research/experiments/w37-pair-verify-round43-20261227/verified_orbits.csv
  role: data
  note: "Per verified idx/k/mask/pairs/orbit size/raw proof hash/xz hash/times/conflicts"
- path: research/experiments/w37-pair-verify-round43-20261227/proofs/summary_k6.json
  role: certificate
  note: "k6 all22/22 verified incl idx12 retry144.55s; raw proof hashes/xz sizes/drat VERIFIED tails"
- path: research/experiments/w37-pair-verify-round43-20261227/proofs/summary_k7.json
  role: certificate
  note: "k7 all17/17 verified"
- path: research/experiments/w37-pair-verify-round43-20261227/proofs/summary_k8.json
  role: certificate
  note: "k8 all15/15 verified"
- path: research/experiments/w37-pair-verify-round43-20261227/proofs/summary_k9plus.json
  role: certificate
  note: "k9 7,k10 4,k11 1,k12 1 all13 verified"
- path: research/experiments/w37-pair-verify-round43-20261227/proofs/summary_k5.json
  role: log
  note: "k5 pool17 timed out180s solve with proof, idx12 k6 verified144.55s; bounded negative no k5 certificates from this pool"
- path: research/experiments/w37-pair-verify-round43-20261227/proofs/idx111/proof.drat.xz
  role: certificate
  note: "Example compressed full raw DRAT proof for excluded k12 idx111; all67 compressed proofs retained tracked under proofs/idxNNN/proof.drat.xz total109,314,964B, raw total509,262,125B, decompressed raw SHA matched recorded hashes bad0"
- path: research/experiments/w37-pair-verify-round43-20261227/certify_pool.py
  role: solver
  note: "PySAT CaDiCaL195 with_proof on residual.cnf+12 pair units, full raw DRAT xz, tracked-source drat-trim verify exit0 s VERIFIED"
- path: research/experiments/w37-pair-verify-round43-20261227/exactcover.cpp
  role: solver
  note: "Independent C++ exact-cover exploratory engine; two soundness bugs found via controls and fixed; not used for counted certificates"
- path: research/experiments/w37-pair-hard-round43-20261227/REPORT.md
  role: source
  note: "Final CP-SAT long-run report:14 of hard19 newly INFEASIBLE in main runs,5 UNKNOWN, invalid reversed-XOR bug explicitly excluded, lin0-vs-lin1 rates, no completeness"
- path: research/experiments/w37-pair-hard-round43-20261227/summary_all19.json
  role: certificate
  note: "Per-idx all19 runs/statuses. Round43 new14 INFEASIBLE weight592; combined with round42 99/104 weight3768 pct95.441; remaining [3(k2,12),5(k3,24),14(k3,36),15(k3,72),32(k4,36)] weight180; excludes invalid XOR runs"
scope: "Bounded computational completeness progress on excluded pair-line subset H-orbits. 67 orbits have portable externally verified full DRAT UNSAT proof bodies (deletion lines included) checked by drat-trim against tracked residual.cnf+12 fixed pair unit clauses; conditional on tracked CNF/model and correct orbit table. Remaining CP-SAT INFEASIBLE statuses (32 beyond DRAT subset) are solver-reported, not externally proof-logged. 5 excluded orbits still UNKNOWN; 8 known feasible orbit counts not independently re-enumerated; T exact unknown. Not a complete classification proof, no outside witness."
evidence: |
  **(1) Externally machine-checked DRAT refutations：67 excluded orbits**
  Engine：PySAT CaDiCaL195 `with_proof=True`、tracked w37-c4-sat-enum-round40
  residual.cnf372vars20,712clauses＋当該専用pair-line variables12本のunit clauses。
  各excluded orbit representativeについてraw **full DRAT WITH deletion lines**を出力、
  locally compiled tracked-source drat-trimが**exit0・`s VERIFIED`**を返したもののみ
  計上。Total proof lines10,248,211、deletion lines5,377,984。Raw proof bytes
  **509,262,125B**、xz **109,314,964B**（tracked proofs/idxNNN/proof.drat.xz）。
  All67 xz decompressed後raw SHA256 recorded raw_proof_sha256と全件一致 bad0、
  SHA256SUMS76entries bad0。
  ```
    k    excluded orbits   externally DRAT-verified   weighted subsets verified
    6         22                   22/22                    924
    7         17                   17/17                    792
    8         15                   15/15                    495
    9          7                    7/7                    220
    10         4                    4/4                     66
    11         1                    1/1                     12
    12         1                    1/1                      1
    合計      67                    67/67                  2,510 /3,948 excluded subsets
  ```
  k6 idx12は初回90秒timeout後retry solve144.55秒/conflicts580,959でVERIFIED。
  Verified idx：
  k6 `[12,26,29,36,38,39,48,50,51,54,60,62,63,66,67,68,70,74,85,87,90,99]`、
  k7 `[30,40,52,55,64,69,71,72,75,78,80,86,88,91,95,100,102]`、
  k8 `[41,56,65,73,76,79,81,82,89,92,94,96,101,103,105]`、
  k9 `[77,83,93,97,104,106,107]`、k10 `[84,98,108,109]`、k11 `[110]`、k12 `[111]`。
  Aggregates：conflicts4,470,907、solve time894.6488秒、drat-trim511.3065秒。
  **全excluded k≥6 orbitsが外部DRAT証明済み**。k5 pool17はproof logging付き
  solve180秒で全timeout（idx12はk6）。k2–4はDRAT pool未着手。
  **Correction**：初期statusの「additions-only/deletion-free」は誤り。proofsは
  削除行を含むfull raw DRAT、drat-trimはraw全体を検証。Round42 K3587の
  routine target8 proofsとは別物（あちらはcleanup d行をdropしたproof）。
  
  **(2) CP-SAT long-run progress：combined99/104 excluded orbits solver-reported INFEASIBLE**
  Round42 85/104 solver-reported status（未DRAT監査）から、Round43 lin1 default
  540秒中心の長runでhard19のうち**14 orbits新たにINFEASIBLE**：
  ```
    idx  k   new-closed-by           status/time
    6    3   round43_lin1_default_540 INFEASIBLE
    8    3   round43_lin1_final_s3_900 INFEASIBLE
    9    4   round43_lin1_default_540 INFEASIBLE
    17   4   ... INFEASIBLE269.2s
    19   4   ...167.3s
    20   4   ...301.0s
    21   4   ...265.2s
    23   4   ...51.3s
    27   4   ...57.7s
    31   4   ...159.3s
    33   4   ...271.9s
    34   5   ...50.0s
    42   4   ...99.9s
    43   4   ...167.4s
  ```
  Newly closed weight592。Round42分と合わせ **combined INFEASIBLE99/104、
  weight3768/3948=95.441%**。By k残り：k2 1 orbit、k3 3 orbits、k4 1 orbit、
  k≥5は全excluded closed（CP-SAT-reported）。ただしDRAT外部証明があるのは
  上記67件（全k≥6）のみで、残りCP-SAT-closed32件（k3 idx6,8・k4 13・k5全17）は
  solver-reported integer status、独立proof-log未監査。
  
  **残り5 UNKNOWN orbits（重み180/3948=4.559%）**：
  ```
    idx  k  rep_mask12  orbit_size
    3    2      5          12
    5    3      7          24
    14   3     67          36
    15   3     69          72
    32   4    197          36
  ```
  CP-SAT default `linearization_level=0` 180秒parallel waveは完了16件すべてUNKNOWN
  （~1.3–1.9M branches/0.4–0.5M conflicts each）、`lin=1` 長runが有効と判明。
  Remaining6から idx8が追加seed900秒でclosedし最終5。
  CP-SAT INFEASIBLEは外部DRAT監査なし、UNKNOWNはbounded negativeのみ。
  
  **(3) 除外したinvalid run・批判的注意**
  - Early XOR追加 CP-SATがidx3を0.03–0.06秒INFEASIBLEと返したが、**INVALID**。
    最初の`run_xor.py`草稿でOR-Tools `AddBoolXOr`のconstant literal polarityが
    反転しており、未飽和の整数等式モデルへ誤った制約を追加していた。Bugs/invalid
    runsとしてsummary_all19・全totalsから除外。Corrected XOR controlはidx0を
    INFEASIBLEにせずUNKNOWN（161k branches/67k conflicts15秒）、idx3も130秒
    UNKNOWN。**これら無効XOR結果は本Kの99/104に含まれない**。
  - CP-SAT `output_drat_proof=True`が出力するDRATは内部linear encoding基準で、
    tracked residual.cnf+pair unitsへdrat-trimすると `s NOT VERIFIED`（line1 RAT
    fail）。従ってCP-SAT proof-logは外部certificateとして数えない。純SAT clause model
    への再encodeはidx11 UNKNOWN90秒/189k conflicts。Own C++ exactcoverはcontrolで
    soundness bugs2件を発見・修正後 exploratory UNSAT少数のみ、counted proofでない。
  
  **(4) 意義・残り**
  - 104 excluded H-orbits中**67件は第三者検証可能なDRAT証明付き**、CP-SAT長runで
    solver-reported合計99件closed、残り5 orbits・重み180のみ。K3585 zero-mismatch
    patternが実在解に適用される範囲が大幅に広がった。
  - だが完全性には：(a)残り5 excluded orbitsのUNSAT証明、(b)8 known orbitsの
    exact countsの独立確認（現状census frequenciesのみ）、(c)CP-SAT-only32件の
    独立監査、が必要。Outside witnessなし、完全分類未達。
  - Round43 exact countは不成功：Tracked `w37-pair-verify-round43-20261227`≈110MB
    REPORT/summary/hash list/verified CSV/proofs k summaries +67 xz proof bodies、
    `w37-pair-hard-round43-20261227`≈86KB REPORT/summary/scripts/lin1 results。
---

## 要約

Pair-subset除外104 H-orbitsのうち、**67件（重み2,510/3,948 excluded subsets）**に
ついてPySAT CaDiCaL195のfull raw DRAT証明を生成し、tracked-source drat-trimが
全件exit0 `s VERIFIED`。k6 22/22・k7 17/17・k8 15/15・k9 7/7・k10 4/4・k11 1/1・
k12 1/1で、**excluded k≥6は全件外部機械検証済み**。Raw proofs509MB→xz109MB tracked。
長run CP-SATはhard19からさらに14件をINFEASIBLEとし、Round42分と合わせ
**99/104・重み3,768/3,948=95.441%**がsolver-reported closed。残るは
`idx3(k2), idx5/14/15(k3), idx32(k4)`の**5 orbits・重み180**のみ。ただし
DRAT外部証明67件以外のCP-SAT-only32件は未監査、残り5未証明、8 known orbitsの
独立count未達、T=37296未確定。初期XOR反転bugのidx3 INFEASIBLE等は無効として
全totalsから除外しています。No outside witness.
