---
id: K3570
title: "Known-orbit recombination c47 exact third-completion census: BOTH少なくとも片側nonliteral全180,434 cores=INFEASIBLE180,310＋OPTIMAL124・各1追加→124 occurrences/122 unique。Literal known10080内4occ=2unique（各重複）、sampled orbit39000のみ1 unique(Y0_type非B-fixed, OO[5782,23797], spwalk step28,746→O2)、outside119 unique（H_A105＋Y0_type14、H_B0、all nonB）→tracked spwalk119/119 positive hit known1428（steps739..674460 median68276,wall.834s）、六軌道分類O1:6,O2:8,O4:42,O6:63。New orbit/asymmetric0。Independent raw replay verifiedtrue"
kind: computation
status: computed
topics: [geometry, verification, search-methods]
aliases:
- c47 third completions 122 unique 119 outside known six orbits
- orbit-exit c47 exact 180434 cores
- Y0_type outside c47 transports O1 O2 O4 O6
relations:
- type: extends
  target: K3561
  note: "K3561/round36 c52–c48 known-orbit third completions.本項はc47へ下方延長：180434 cores,124 extra occ/122 unique,119 outside all known in six orbits"
- type: depends_on
  target: K3566
  note: "Six disjoint PSp orbits O1–O6 known union. c47 all new outside transports spwalk-positive and classified O1:6,O2:8,O4:42,O6:63, profiles consistent; no seventh orbit"
- type: related
  target: K3290
  note: "Known PSp orbit O2 outer partner ofY0. c47 orbit-only extra maps toO2; outside Y0_type14 also O1/O2"
artifacts:
- path: research/experiments/w37-orbit-exit-c47-round37-20261227/REPORT.md
  role: source
  note: "Final detailed report exact counts, per-stratum, classification, execution caveats hung launch/optimized equivalence/shard recovery, extraction/spwalk/six-orbit audit, independent verification, limits"
- path: research/experiments/w37-orbit-exit-c47-round37-20261227/summary.json
  role: certificate
  note: "Worker compact c47 summary exact counts/timings/classifications/spwalk/six-orbit mapping/limits"
- path: research/experiments/w37-orbit-exit-c47-round37-20261227/independent_verification.json
  role: certificate
  note: "Final verify_c47.py verified:true, clean_expected_outcome:true; replayed180434 raw records/scan exact/residual profiles/spwalk/maps,119 hits0 misses0 unmatched0 outsideBfixed"
- path: research/experiments/w37-orbit-exit-c47-round37-20261227/c47_all_additional.json
  role: data
  note: "124 occurrences flattened unique masks/checks/classification/profile"
- path: research/experiments/w37-orbit-exit-c47-round37-20261227/c47_outside_candidates.json
  role: data
  note: "119 unique outside sampled candidates full hex/mask/SHA/profile H_A105/Y0_type14/nonB"
- path: research/experiments/w37-orbit-exit-c47-round37-20261227/c47_orbitonly_candidates.json
  role: data
  note: "1 sampled-orbit-only Y0_type cover full hex/SHA; OO[5782,23797]"
- path: research/experiments/w37-orbit-exit-c47-round37-20261227/spwalk_membership_c47.json
  role: certificate
  note: "119/119 outside positive known1428 hits steps739..674460 median68276 wall.834s misses0; six-orbit map O1:6,O2:8,O4:42,O6:63"
- path: research/experiments/w37-orbit-exit-c47-round37-20261227/spwalk_membership_c47_orbitonly.json
  role: certificate
  note: "Orbit-only extra spwalk positive hit step28746 terminal maps O2 known sampled orbit39000"
- path: research/experiments/w37-orbit-exit-c47-round37-20261227/all_additional_occurrences.tsv
  role: data
  note: "124 occurrence rows flattened classification"
- path: research/experiments/w37-orbit-exit-c47-round37-20261227/outside_candidates_membership.tsv
  role: data
  note: "119 outside candidates with spwalk steps/terminal/six-orbit map"
- path: research/experiments/w37-orbit-exit-c47-round37-20261227/log_extract_c47.txt
  role: log
  note: "Extraction validation full candidates"
- path: research/experiments/w37-orbit-exit-c47-round37-20261227/verify_c47.py
  role: verifier
  note: "Independent raw shard replay/audit"
scope: "Known-orbit sample orbit39000 occurrences vs literal known10080, c47 pairs BOTH at least one nonliteral. Exact residual CP-SAT enumerated all180434 solved cores, each OPTIMAL one additional beyond endpoints; no timeout/UNKNOWN claimed. Outside candidates all within known six PSp orbits by positive spwalk hit and profile/six-orbit annotation. Does not classify seventh orbit, asymmetric or E0. No DRAT export."
evidence: |
  **(1) c47 exact enumeration**
  Same tracked residual CP-SAT model as c48: core C=s∩t size47, residual53 lines,
  point demand2−inc_C, candidates avoid saturated points, endpoint residuals excluded,
  enumerate all solutions, per-core cap5s. Pairs BOTH with ≥1 nonliteral source:
  raw scan at c47 OO119,183＋OK61,401=180,584、both-literal OK150除外→
  **180,434 solved cores**。
  ```
    stratum  solved   INFEASIBLE  OPTIMAL   notes
    OO       119183   119091      92        each OPT exactly1 extra
    OK kept   61251    61219      32        OK raw61401−bothliteral150
    total    180434   180310     124        124 OPT =>124 additional occurrences
  ```
  All16 shard sets complete/disjoint, errors0、UNKNOWN0、limit_hit0（per worker
  final verification）。Max per-core elapsed0.716秒、sum solver elapsed1,742.262秒、
  aggregate real solver wall1,381.1秒。124 occurrencesは**122 unique covers**：literal known10080内
  2 masksが各2回重複して4 occurrences。
  - literal duplicate1 `602048…` from OK[23056,7645]&[23056,7669]
  - literal duplicate2 `0460a0…` from OK[33496,566]&[33496,5746]
  Drivers：初期ProcessPoolExecutor launchがmanager wakeup stallでprogress0
  （CPUのみ消費、solver recordsなし）→16 independent shard processesで再起動。
  Atomic checkpoint os.replaceの共有違反3 shardsは新`.tmp`回収+retryで復旧。
  最終fast shards16完了、merge、independent replay。初期失敗runは結果に不算入。
  Tracked solverで94,400 cores、残り86,034はoptimized scratch solver
  （18 sampled coresでtracked solverと同等性確認、内12 actual c47 OPTIMAL含む）。
  3 shardsの`.tmp`最新checkpoint回収後残り6,031のみresume、全16 exit0・merge後
  全record independent replay。Optimizedはtracked CP-SAT modelとequivalence-check済み。
  
  **(2) New additional classifications：119 outside＋1 orbit-only**
  - **literal known10080**：4 occurrences=2 unique（上記重複）。
  - **sampled orbit39000 only（literal外）**：1 unique、hex
    `3088c0505042501490501280449482c010c050889118094040a190d0202840950521010c40c03141482480170060c46405c0`、
    OO pair[5782,23797]、profile **Y0_type**、non-B-fixed。Tracked spwalk
    positive hit step**28,746**、terminal maps **O2**（known sampled orbit39000 member）。
    これはc47で初めて出た「orbit-only」追加で、outsideでもliteralでもないが既知
    sampled orbit内。Known six orbit分類O2。
  - **OUTSIDE sampled orbit39000且literal10080**：**119 unique/119 occ**、
    全non-B-fixed。Profiles **H_A105＋Y0_type14＋H_B0＋unmatched0**。
    Sources OK28＋OO91。
  
  **(3) Membership all known six orbits**
  Tracked spwalk known1428 on119 outside：**119/119 positive hits**、
  steps min739/median68,276/max674,460、wall0.834秒、misses0。Terminal masks
  loads2/known1428確認、profile一致。Tracked six-orbit census hit-seed annotation：
  **O1:6, O2:8, O4:42, O6:63**（O3/O5:0）、合計119、profile一致119/119。
  Orbit-only extraはO2。よってc47追加は全てO1/O2/O4/O6の既知PSp軌道内、
  new/seventh orbit・new profile/asymmetric候補0。
  
  **(4) Cumulative lower-overlap known transports & limits**
  c52 outside30＋c51–49 outside81＋c48 outside117＋c47 outside119
  ＝**347 explicit unique outside-sampled known-orbit transports**。
  Profile内訳：H_A c52 20+c51–49 81+c48 97+c47 105=303；
  Y0_type c52 10+c48 20+c47 14=44；H_B0。All within O1/O2/O4/O6。
  直接の新規ordinary trade見出しではなくknown coversのthird completions。
  c47全cores CP-SAT exact statuses（DRAT済みでなくLive proofなし）、
  c46以下未検査、fixedY0 E0/new orbit非存在は対象外。REPORT/independent_verification
  final flags verified=true/clean_expected_outcome=true。
  Tracked `w37-orbit-exit-c47-round37-20261227`compact summary/candidates/
  spwalk/TSV/logs/scripts/REPORT。Raw per-core results大容量はscratchで集計後削除。
---

## 要約

c47でknown-orbit再結合third-completion censusを完遂しました。全180,434 coresが
INFEASIBLE180,310＋OPTIMAL124、各OPTIMALはちょうど1追加solution→124
occurrences/122 unique。内訳はliteral known10080内2 masks（各2回重複）、
sampled orbit39000のみ1件（Y0_type、spwalk step28,746→O2）、そして
**outside sampled/literal119 unique（H_A105＋Y0_type14、H_B0、all nonB）**。
119/119がspwalkでknown1428へpositive hitし、六軌道分類はO1:6,O2:8,O4:42,
O6:63。全て既知PSp六軌道内でnew orbit/asymmetric0。Cumulative outside
transportsは347件（H_A303＋Y0_type44）。Independent raw replay verified。
C46以下未検査、CP-SAT exact statuses、DRAT未export、E0/第七軌道非存在は未主張。
