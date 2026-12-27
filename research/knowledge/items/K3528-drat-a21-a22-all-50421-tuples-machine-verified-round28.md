---
id: K3528
title: "Round28 DRATをa21・a22へ拡張: 各全16,807 tuple（合計33,614）のexact direct-selection CNFをCaDiCaL195 proof logging→deletion-free DRAT→独立drat-trimで全件s VERIFIED（0 SAT/0 proof fail/0 missing、RAT core0）。Integrity再hash a21/a22各16,807 bad0、fresh sample a21 204/204・a22 206/206、controls/audit合格。K3524 a23と合わせpartial-spread a21–a23全50,421 tupleが個別DRAT機械検証済み。a23込みsolve合計9,523.9秒・conflicts65,355,125、raw proof4.482GiB→xz1.0498GiB、drat23,515.5秒"
kind: verification
status: verified
topics: [geometry, verification, search-methods]
aliases:
- all 50421 normalized a21/a22/a23 tuples DRAT verified
- machine-checked a21 and a22 exclusions
- a21 a22 per-tuple UNSAT certificates drat-trim
relations:
- type: extends
  target: K3524
  note: "Round27でa23全16,807 tupleをDRAT検証。Round28同じpipelineをtarget21/22へ一般化し各16,807件追加。3 target計50,421行DRAT VERIFIED"
- type: depends_on
  target: K3484
  note: "Round24 a21/a22 homogeneous backtracking negativesを別経路のexact CNF UNSAT proofで全件機械検証。a23 K3524と合わせる"
- type: related
  target: K3517
  note: "Min trade24 conditional computational。Partial a21/a22/a23全norm tuplesがDRAT verifiedとなったがa20・nonpartial・Lean end-to-endは別。"
- type: related
  target: K3527
  note: "Round28別成果: S0-contained extendable tradesの7|a rigorous restricted theorem。DRAT機械検証とは独立"
- type: related
  target: K3531
  note: "Round29 a20全16807追加→4target67,228 tuples DRAT closure。K3528はa21/a22部分"

artifacts:
- path: research/experiments/w37-drat-a21-round28-20261227/README.md
  role: source
  note: "round28 a21最終要約:全16807 DRAT VERIFIED、target21 bounds20/13、controls/preflight/postaudit/recovery/scope"
- path: research/experiments/w37-drat-a21-round28-20261227/REPORT.md
  role: source
  note: "a21詳細報告:encoded CNF対応、実行、controls、aggregate/integrity/reverify、limits"
- path: research/experiments/w37-drat-a21-round28-20261227/results_summary.json
  role: certificate
  note: "a21 compact summary:16807 verified,drat16807,zero failures,RATcore0,integrity16807/0,reverify204/204,sorted SHA9f2672a0…0139d"
- path: research/experiments/w37-drat-a21-round28-20261227/full/results_summary_all.json
  role: certificate
  note: "a21 full aggregates+integrity checked16807 bad0 elapsed226.71s, xz407253428/raw1720181349"
- path: research/experiments/w37-drat-a21-round28-20261227/full/results_sorted.tsv
  role: certificate
  note: "a21 authoritative16807 rows idx昇順、raw/xz/CNF SHA・drat-trim stats。SHA9f2672a009dfa3cb084f49af826bc1f0c09f28487ebe9c4f80ea84080520139d"
- path: research/experiments/w37-drat-a21-round28-20261227/full/reverify_sample.json
  role: certificate
  note: "fresh drat-trim sample204/204 VERIFIED bad0 elapsed92.59s"
- path: research/experiments/w37-drat-a22-round28-20261227/README.md
  role: source
  note: "Root-curated a22 durable report: full16807 DRAT VERIFIED、target22 bounds21/14、controls、subagent transport failure後のroot resume、scope"
- path: research/experiments/w37-drat-a22-round28-20261227/full/results_summary_all.json
  role: certificate
  note: "a22 full aggregates+integrity checked16807 bad0 elapsed286.04s, xz344657648/raw1464129199"
- path: research/experiments/w37-drat-a22-round28-20261227/full/results_sorted.tsv
  role: certificate
  note: "a22 authoritative16807 rows idx昇順、hashes/drat stats。SHA c5e74b75848246bf3b27ed7e4717b304714d031a9462dc94446bd75e80b8e9ac"
- path: research/experiments/w37-drat-a22-round28-20261227/full/reverify_sample.json
  role: certificate
  note: "fresh drat-trim sample206/206 VERIFIED bad0 elapsed95.48s"
- path: research/experiments/w37-drat-a22-round28-20261227/encode.py
  role: verifier
  note: "target22 exact encoder x sum21,y sum14、target23 regression/target24 control対応"
- path: research/experiments/w37-drat-a22-round28-20261227/run_all.py
  role: solver
  note: "a22 chunked proof runner、parent-managed fresh pools chunk300 retry、proof-logged CaDiCaL195→drat-trim requirement"
- path: research/experiments/w37-drat-a22-round28-20261227/control_verify.log
  role: log
  note: "a24 idx7890 target24 control SAT decoded P/N24 tracked verify_found VERIFIED"
- path: research/experiments/w37-drat-a22-round28-20261227/control_audit.log
  role: log
  note: "forced tracked witness projection accepted、target23 byte regression identical、target22 metadata全m、CONTROL AUDIT OK16checks"
- path: research/experiments/w37-drat-a22-round28-20261227/audit_tuples.log
  role: log
  note: "all16807 tuple geometry/crossers tracked round24/25 zero mismatch、C12 identity/C12 m dist"
scope: "Round28 target21/target22 normalized partial-spread全16,807 tuplesずつのmachine-checked DRAT UNSAT。K3524 a23全16,807と合わせ3 target50,421 tupleがexact direct encodingの下でdrat-trim VERIFIED。符号化のsoundness/completeness・WLOG正規化・tuple生成・drat-trim/checkerはpaper proof+finite audit/controlsでtrusted、Lean end-to-end formal proofではない。Proof bodies計1.0498GiB xzはcapacity管理でscratch-only削除、trackedにはcompact ledger+全raw/xz/CNF SHA・summary・sources・controls・reverifyのみ。a20 DRAT・nonpartial CP-SAT・a≥25・新2cover/Y0非存在は対象外。"
evidence: |
  **(1) Target一般化exact direct-selection CNF**
  Round27 target23 encoder/runnerを一般化。For fixed tuple K8 crossers,
  x_l over343 Skew0 lines=P\{line0}, y_l over C12 m lines=N_extra。
  A Z0 exact-one x、B Σx=a−1、C outside336点AMO/双方向含意（Yp空は
  unit ¬x）、D C12で¬(x∧y)、E Σy=a−8 redundant。
  - **a21 (TARGET21,NN13)**: Σx=20,Σy=13。Preflight target23 generalized
    encoderがround27 CNF SHAと22/22 sample一致、a21 cardinality semantic tests
    x count20(19UNSAT/20SAT/21UNSAT)・y count13(12/13/14)全m値10種通過。
    a24 idx7890 SAT decoded P/N24 tracked verify_found合格、tracked witness
    forced projection SAT、同projection target21ではUNSAT。Round24/25 a21
    tuple map zero mismatch、all16807 identity audit合格。
  - **a22 (TARGET22,NN14)**: Σx=21,Σy=14。m10値96,98,99,100,101,102,103,104,
    111,126でCNF counts検証。target24 control idx7890 SAT decoded P/N24
    tracked verify_found合格、forced tracked witness projection一致、
    target23 idx16806 byte regression identical、CONTROL AUDIT OK16 checks。
    Geometry/crossers tracked round24 a22 progress・round25 progress zero mismatch、
    all16807 identity/C12 audit合格。
  - Both target CNF totals: variables84,698,737/base_nv69,495,861 range
    nv4,985..5,317/base4,131..4,161。Clauses a21611,666,783、a22611,662,247
    （base clauses各205,193,024）、range35,991..38,339。m分布両target同一
    `{96:504,98:2016,99:3864,100:5292,101:3402,102:672,103:504,104:504,
    111:48,126:1}`。各target全16,807 geometry-derived tuples。
  
  **(2) a21全16,807 DRAT VERIFIED**
  Fresh single clean run17:27:24→18:12:12 JST、12workers/chunk300/
  retry-rounds2。CaDiCaL195 with proof→additions-only deletion-free DRAT
  xz-6→fresh drat-trim exit0かつ`s VERIFIED`必須。ROUND28 END:
  verified_this_run16,807,bad_attempts0,bad_rows0,still_missing[],elapsed
  **2,687.4976秒**、57 pool generations、xz407,253,428B、raw1,720,181,349B。
  ```
    a21 ledger                         16,807 UNSAT_VERIFIED, drat VERIFIED16,807 exit0
    SAT/fail/missing                  0/0/0
    solve_s sum                       3,517.4025 (mean.2093,min.036,max33.3474@idx9219)
    conflicts sum                     23,231,358 (mean1382.243,min292,max216,241@idx9219)
    decisions/propagations/restarts   27,019,291 /6,240,194,824 /199,454
    proof trace lines                 147,199,744 (add69,719,565/del77,480,179)
    additions-only raw/xz bytes       1,720,181,349 /407,253,428
    drat-trim time sum                8,403.383秒 (mean.5,min.157,max41.532@idx9219)
    drat_lemmas/core/res steps        69,736,372 /16,019,944 /634,849,627
    RAT core positive rows            0
  ```
  Heavy idx9219: solve33.3474秒/conflicts216,241/raw19,066,180B/xz3,948,192B/
  drat41.532秒。次点xz259,768B/solve2.5765秒で残り小さい。
  Integrity `summarize.py`226.71秒: **checked16,807 bad0**、xz/raw size/SHA・
  deletion-free末尾0・line count・unexpected0。fresh sample204/204 VERIFIED
  bad0（92.59秒）。Postaudit所有16807 rows/preflight CNF snapshot184 rows/
  metadata per m constant/errors[]合格。Root-authored/worker docs tracked
  w37-drat-a21-round28 README19KB/REPORT35KB、ledger hash9f2672a0…0139d。
  
  **(3) a22全16,807 DRAT VERIFIED（subagent障害からのroot recovery含む）**
  Target22 runner 12workers/chunk300。Worker subagent drat-a22-28が17:22頃
  開始し、17:33頃制御transport failureで終了したが**4,088 verified rows
  とproof filesは保持**。Rootが同じunmodified runnerを17:33:23 `--resume`で
  detached再開、残り**12,719件を2,116.1366秒**で完遂（bad_attempts0/
  bad_rows0/missing[]）。合計4,088+12,719=16,807。
  ```
    a22 ledger                         16,807 UNSAT_VERIFIED, drat VERIFIED16,807 exit0
    SAT/fail/missing                  0/0/0
    solve_s sum                       3,133.0025 (mean.1864,min.0389,max35.3782@idx9219)
    conflicts sum                     20,124,285 (mean1197.375,min316,max225,003@idx9219)
    decisions/propagations/restarts   24,549,324 /5,551,139,161 /467,318
    proof trace lines                 145,525,833 (add66,753,929/del78,771,904)
    additions-only raw/xz bytes       1,464,129,199 /344,657,648
    drat-trim time sum                8,551.312秒 (mean.5088,min.161,max49.582@idx9219)
    drat_lemmas/core/res steps        66,770,736 /15,979,640 /628,444,441
    RAT core positive rows            0
  ```
  Heavy idx9219: solve35.3782秒/conflicts225,003/raw20,746,286B/xz4,373,464B/
  drat49.582秒。Rootがsummarize実行:integrity286.04秒 **checked16,807 bad0**。
  Rootがfresh reverify206/206 VERIFIED bad0 95.48秒（CNF再生成SHA/xz/raw一致）。
  Ledger sorted SHA c5e74b75…8e9ac。Root-curated tracked
  w37-drat-a22-round28 README。
  
  **(4) Three-target総括とscope**
  ```
    target   tuples verified   solve_s sum   conflicts sum   raw proof bytes   xz bytes   drat-trim s
    a21      16,807            3,517.4025    23,231,358      1,720,181,349     407,253,428  8,403.383
    a22      16,807            3,133.0025    20,124,285      1,464,129,199     344,657,648  8,551.312
    a23 K3524 16,807           2,873.5125    21,999,482      1,627,356,324     375,222,968  6,560.811
    合計     50,421            9,523.9175    65,355,125      4,811,666,872     1,127,134,044 23,515.506
  ```
  50,421/50,421 tuples each independently drat-trim VERIFIED, RAT core0 all,
  no SAT/proof failure/missing。Round26–27の別C++ enumerator全数一致と合わせ、
  normalized partial-spread a21/a22/a23は二系統（separate enumerator full
  reproduction＋per-tuple DRAT machine check）で確認。a20はfull独立再現済みだが
  DRAT未実施、nonpartialはcompact CP-SAT依存。Encoding equivalence/WLOG/
  tuple生成/checkerは信頼前提でLean end-to-end formalizationでない。
  Proof bodiesはintegrity後にscratch削除、trackedにはcompact ledgers
  （results_sorted.tsv等）・hashes/summary/source/controls/reverifyを保持。
---

## 要約

Round27でa23全16,807 tupleをDRAT検証したpipelineを、Round28はtarget21と
target22へ一般化し、各全16,807 tupleを個別にmachine-checkしました。
a21は一続きのrunで2,687.50秒、a22はsubagent transport failure後rootが
resumeし計16,807件完遂。両targetとも**16,807/16,807 UNSAT_VERIFIED・
drat-trim VERIFIED exit0、0 SAT/0 proof failure/0 missing、RAT core0**。
全xz+raw再hashは各16,807件checked bad0、fresh sampleはa21 204/204・
a22 206/206 VERIFIED。K3524のa23と合わせ**50,421 tupleすべてが個別DRAT
機械検証済み**。Solve合計9,523.92秒、conflicts65,355,125、raw proof4.482GiB
→xz1.0498GiB、drat-trim23,515.51秒。Trusted baseはencoding完全性/WLOG/
tuple生成/checkerで、Lean formalization・a20 DRAT・nonpartial・新2cover/Y0
非存在は範囲外です。
