---
id: K3558
title: "Known-orbit非B-fixed covers間の高overlap third-completion census: OO全760,324,510・orbit-literal全393,079,680 pairsを完全overlap走査、max OO76(7pairs)・OK非同一76(8pairs)。Covers BOTHでoverlap≥53の全26,762 coresをCP-SAT残差列挙し **全件exact INFEASIBLE（追加completion0、endpointsのみ）**。overlap52は18,860 cores中31 OPTIMAL・18,829 INFEASIBLE、endpoints超え追加37 covers＝7 literal known＋30 sampled orbit39000外。30件ともclean-room loads2・非B-fixed、profile20 H_A+10 Y0_type、tracked spwalk全30/30がknown1428へhit→既知Sp-orbit transports、new orbit/asymmetric0。Sampled外の新explicit known-orbit covers30件"
kind: computation
status: computed
topics: [geometry, verification, search-methods]
aliases:
- high-overlap known-orbit third completions all known orbit
- thirty explicit nonB known-orbit covers outside sampled49069
- overlap53plus only endpoints exact
relations:
- type: depends_on
  target: K3550
  note: "Literal known10080 pair cores third-completionはc52付近でoutside literal known-orbit3件。本項はround27 nonB known-orbit transports39000を含むOO/OK pairsへ拡張し30件の追加outside sampled known-orbit covers、全overlap≥53 endpointsのみ"
- type: depends_on
  target: K3542
  note: "Known pair overlap spectrum/third-completion文脈。本項はliteral known10080に限定せずorbit39000 regularity mix pairsを含む"
- type: related
  target: K3290
  note: "Known Sp orbit of Y0等の既知orbit。30件はspwalk known1428 transportで既知orbit内、新規orbit/asymmetric発見でない"
- type: related
  target: K3554
  note: "Single exchange trade sidesはどの2coverにも含まれない。本項は既知orbit coversの高overlap third-completion recombinationで、得たcoversも全て既知orbit。新2cover orbitなし"
- type: related
  target: K3566
  note: "Round36 six-orbit census: 30 outside transports split O1:4,O2:6(Y0_type10),O4:10,O6:10(H_A20). Positive spwalk known1428 hits mean membership in one of six disjoint known PSp orbits, not one common orbit; new orbit0 conclusion unchanged"
artifacts:
- path: research/experiments/w37-orbit-exit-round34-20261227/root_orbit_exit_summary.json
  role: certificate
  note: "Root parsed compact counts: full OO760324510 max76 seven, OK393079680 literal identical7/nonidentical max76 eight; per-overlap cores c76..53 total26762 allINF; c52 18860=18829INF+31OPTIMAL;30 outside candidates profiles20H_A+10Y0_type; spwalk30 hits steps4106..435179 mapping"
- path: research/experiments/w37-orbit-exit-round34-20261227/summary.json
  role: certificate
  note: "Worker final compact summary headline no new orbit/asymmetric; scan counts; per-overlap CPSAT solved_total OO/OK and statuses; c52 extras37 classes;30 outside candidates spwalk hits known1428; limitations"
- path: research/experiments/w37-orbit-exit-round34-20261227/README.md
  role: source
  note: "Final worker summary: no new orbit/asymmetric; all26762 overlap≥53 INF endpoints only (17719 OO+9043 OK); c52 extras37=7literal+30known-orbit; 30/30 spwalk hits steps4106..435179 median61004; independent verifier passed; superseded intermediates removed"
- path: research/experiments/w37-orbit-exit-round34-20261227/REPORT.md
  role: source
  note: "Detailed methods/counts by overlap/profiles B diagnostics/spwalk certificates/positive controls/independent verification/limits"
- path: research/experiments/w37-orbit-exit-round34-20261227/independent_verification.json
  role: certificate
  note: "Independent verifier verifiedtrue elapsed85.805s: clean-room loads all orbits/literals, full ge48 pairs counts OO206921 OK106289 match C++ hist, top500 recomputed, main_records45622 status INF45591/OPTIMAL31 by overlap/source, candidates lines48..148, solution records31 classes outside-sampled30+literal known7, control433 all exactly endpoints"
- path: research/experiments/w37-orbit-exit-round34-20261227/verify_orbit_exit.py
  role: verifier
  note: "Independent clean-room wplane load checks, NumPy subset histogram, raw JSON/class/control validation"
- path: research/experiments/w37-orbit-exit-round34-20261227/scan_hist.tsv
  role: data
  note: "Full overlap histograms OO/OK for overlaps30..100 from C++ scan, e.g OO76=7,72=24,70=18,68=10,67=26,65=33,64=52,63=43,62=25,61=13,60=152,59=497,58=588,57=1278,56=1723,55=2956,54=4131,53=6098"
- path: research/experiments/w37-orbit-exit-round34-20261227/scan.stdout
  role: log
  note: "C++ scan summary totalOO760324510 maxOO76 maxOK100 totalOK393079680"
- path: research/experiments/w37-orbit-exit-round34-20261227/scan_OO_top.tsv
  role: data
  note: "Top OO pairs overlap76 seven pairs indices; next72 etc"
- path: research/experiments/w37-orbit-exit-round34-20261227/scan_OK_top.tsv
  role: data
  note: "Top orbit-literal pairs; seven overlap100 identical literal hits then overlap76 nonidentical pairs"
- path: research/experiments/w37-orbit-exit-round34-20261227/c52_outside_candidates.json
  role: data
  note: "30 outside sampled-orbit/literal candidates at overlap52: full100-line mask hex, residual lines, sha256, manual size100/load2/raw popcount/notinsampled/notliteral true, profiles20 H_A+10 Y0_type exact distributions, skew pairs, B diagnostics"
- path: research/experiments/w37-orbit-exit-round34-20261227/c52_outside_hex.txt
  role: data
  note: "30 candidate masks hex inputs to tracked spwalk"
- path: research/experiments/w37-orbit-exit-round34-20261227/spwalk_5m.stdout
  role: certificate
  note: "SPWALK_DONE covers30 wall0.338s; SPWALK lines candidate index, hit step4106..435179, cap5000000, terminal100-line masks; all30 hit known1428"
- path: research/experiments/w37-orbit-exit-round34-20261227/summarize_c52.txt
  role: log
  note: "Per-core c52 classification:31 OPTIMAL nontrivial cores,37 additional solutions,7 literal known+30 outside sampled; six cores have2 extras"
- path: research/experiments/w37-orbit-exit-round34-20261227/log_extract_candidates.txt
  role: log
  note: "Candidate extraction validation/profile matches:20 H_A,10 Y0_type, nonB-fixed; wrote30"
- path: research/experiments/w37-orbit-exit-round34-20261227/parse_masks.py
  role: verifier
  note: "Independent NumPy mask parser for validation/orbit distinct files and histogram match"
- path: research/experiments/w37-orbit-exit-round34-20261227/scan_top.cpp
  role: solver
  note: "C++ uint64 popcount full overlap census OO/OK and top lists"
- path: research/experiments/w37-orbit-exit-round34-20261227/solve_cores_orbit.py
  role: solver
  note: "CP-SAT residual third-completion enumerator for orbit/literal cores, endpoint exclusions, classification"
- path: research/experiments/w37-orbit-exit-round34-20261227/extract_candidates.py
  role: verifier
  note: "Extracts outside-sampled candidates, validates size/loads/profile/B diagnostics, prepares spwalk input"
scope: "Known-orbit covers: round27 random transports39000 rows/38996 distinct + strict literal B-fixed known10080. High-overlap pairs where at least one orbit cover nonliteral; all c>=53 tested exact CP-SAT statuses; c52 exact statuses31OPTIMAL+18829INFEASIBLE, raw additional beyond2 endpoints total37. All30 outside-sampled are clean-room valid nonB known-orbit transports via spwalk to known1428; NOT new orbit/asymmetric discovery. c51以下・未検査, other third completions, fixedY0/new2cover非存在は対象外。Spwalk positive hit range steps≤435179 cap5M. No DRAT/Lean."
evidence: |
  **(1) Full exact overlap census known-orbit nonB transports vs literal**
  Tracked round27 `orbit_covers_main_validation.tsv`39000 occurrence covers
  （38,996 distinct masks、4 duplicates; 38993 nonliteral occurrences）＋literal
  known10080。All loads2 verified earlier K3527. Worker C++uint64 full scan
  （rootもraw JSON直接集計）。Independent verifier
  `verified:true`（85.8秒）：clean-room loads全orbit/literal、ge48
  OO206921/OK106289件のNumPy再計算C++ hist一致、top500再計算、main records
  45622=INF45591+OPTIMAL31、candidate lines48..148、solution records31
  （outside sampled30+literal known7）、positive controls433全endpoints一致。
  - **Orbit-orbit occurrence pairs**：全**760,324,510**=C(39000,2)。Max overlap
    **76（7 pairs）**、次72:25,70:18,68:10,67:26,66:45,65:33,64:52,63:43,
    62:25,61:13,60:152,59:497,58:588,57:1278,56:1723,55:2956,54:4131,
    53:6098 etc。Overlap100 OOなし（distinct covers）。
  - **Orbit-literal pairs**：全**393,079,680**=39000×10080。Overlap100
    **7**（orbit sample中のliteral duplicate occurrences）、nonidentical max
    **76（8 pairs）**、next values histogram scan_hist.tsv。Union distinct
    known-orbit covers literal+orbit=49,069。
  
  **(2) Exact third-completion enumeration high overlaps**
  Each pair core C=s∩t size c; residual r=100−c lines. CP-SAT excludes two
  known endpoint residuals and enumerates all additional completions（one
  worker enumeration,K3550 controls, positive control include-known c61..76:
  all433 OPTIMAL exactly two endpoints classes literal/orbit）。Only pairs
  with at least one nonliteral orbit source BOTH examined.
  **overlap≥53：全26,762 cores exact INFEASIBLE（追加completion0）**：
  ```
    c   cores      status          c   cores     status
    76    9        INF             60   221       INF
    61-72 424      INF             59   727       INF
      (incl 63:65,64:74,65:50,   58   924       INF
       66:70,67:40,68:15,        57   1943      INF
       70:24,72:25)              56   2607      INF
    62:37,61:24                  55   4424      INF
                                  54   6205      INF
                                  53   9278      INF
  ```
  Sum c≥53 **26,762/26,762 INFEASIBLE**、0 extras、0 UNKNOWN/timeout。
  Hence these known-orbit high-overlap pairs have exactly the two original
  endpoints as completions. This extends K3550 literal-pair exactly-two
  phenomenon to nonB transported covers down to overlap53.
  
  **(3) Overlap52: 18,860 cores, 31 with extras, 37 additional covers**
  c52 BOTH pairs：**18,860 cores**、statuses **18,829 INFEASIBLE＋31 OPTIMAL**。
  31 OPTIMAL cores:25 cores1 additional solution、6 cores2 additional→
  **additional completions合計37** beyond two endpoints。Classification：
  - **7件はliteral known10080内の別cover**（OK cores:10215,20313,27549,
    30822,32600,34155,38958 pairs等）。Known10080内のthird completions。
  - **30件はsampled orbit39000にもliteral10080にも不在**のexplicit valid covers。
    OO cores18（12 cores1件＋6 cores2件=24）＋OK cores6（各1件）＝30 distinct。
    （Raw extract log candidates count30。Worker message total37 additional。）
  
  **(4) 30 outside-sampled covers: valid nonB known-orbit transports**
  30件とも clean-room/manual validation：
  - full100-line mask hex、size100 distinct、raw popcount100、**manual loads
    {2:400}**、not in literal known10080、not in sampled orbit39000。
  - 全て**非B-fixed**。Profiles：**20件 H_A** exact `{0:2356,1:1664,2:456,
    3:72,4:2}`、**10件 Y0_type** exact `{0:2422,1:1592,2:416,3:104,4:16}`。
    K3550の3件は全てH_A/非Bだったが、本項でY0_type型transportも明示取得。
  - Tracked `w37-cegar-asym-round19` spwalkをscratch compile、
    tracked transvections＋known1428_hexへ30 masks入力：
    `SPWALK_DONE covers=30 wall=0.338s`、**30/30がknown1428へ正hit**、
    hit steps **4,106〜435,179**（cap5,000,000、全positive、terminal masksも
    100-line loads2確認）。よって30件は全て**既知Sp orbitのtransports**、
    new orbit/新profile/asymmetric/trivial-stabilizer coverの発見ではない。
  
  **(5) 意味・限界**
  Known-orbit sampleから出発するhigh-overlap recombination third-completion
  探索は、overlap≥53でendpoint以外一切生まず、overlap52で37追加見つかったが
  全て既知orbit内（literal known7＋sampled外known-orbit transports30）。
  K3550の「literal known外だが既知orbit」現象がnonB transports間・OK pairにも
  広がり、sampled49,069ではknown orbitを網羅しないことを30件の新explicit例で
  示す。New orbit/asymmetric cover0、新2cover orbit0。既知orbit full membership
  はspwalk positive hitsに依拠、negative membership（未hit）は主張しない。
  CP-SAT statuses exact solver answers（DRAT未export）。c51以下・other pairs、
  fixedY0 E0、new orbit非存在は対象外。大容量raw per-pair JSONはscratchで集計後
  削除、trackedにはcompact root summary/hist/top/c52 candidates/spwalk/
  independent_verification/scripts。Tracked `w37-orbit-exit-round34-20261227`。
---

## 要約

Known-orbit nonB transports39000＋literal10080の全overlapを走査し、高overlap
pair coresのthird-completionをCP-SAT exact列挙しました。Orbit-orbit全
760,324,510 pairs max76（7 pairs）、orbit-literal全393,079,680 pairs max
nonidentical76（8 pairs）。少なくとも片側nonliteralのoverlap≥53全**26,762
cores**は**全件exact INFEASIBLE＝追加completion0（endpointsのみ）**。Overlap52は
18,860 cores中31 OPTIMAL・18,829 INF、追加**37 covers**＝7 literal known内＋
**30 sampled外explicit covers**。30件とも100 distinct/loads2/非B-fixed、
profile **20 H_A＋10 Y0_type**。Tracked spwalkが全30/30をknown1428へhit
（steps4,106〜435,179）させ、既知Sp-orbit transportsと確認。New orbit/
asymmetric coverは0、new2cover orbitなし。ただしsampled49,069が既知orbitの
一部に過ぎないことを30件の新explicit known-orbit coversで明示しました。
