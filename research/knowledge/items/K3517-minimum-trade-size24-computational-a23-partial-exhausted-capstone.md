---
id: K3517
title: "CAPSTONE: partial-spread a=23も単一fully-fixed exact backtracking TARGET23 NN15でhomogeneous全16,807 tuples完走（581.982秒、nodes16,191,092,792、leaves4,399,290、D-leaves67,606,812、exactCalls0/capped0/found0、controls/regression/audit合格）→a≤23全trade conditional computationalに不存在。既知明示a24 trade実例と合わせ、W(3,7) incidence tradeの最小volumeはexactly24 conditional computational（strict組合せ下界a≥15は不変）"
kind: computation
status: computed
topics: [geometry, verification, search-methods]
aliases:
- all incidence trades of volume below24 excluded conditional computationally
- minimum incidence trade volume exactly24 computational capstone
- partial-spread a23 exhaustive normalized crosser backtracking found0
- W(3,7) trade lower bound a>=24 conditional computational
relations:
- type: depends_on
  target: K3484
  note: "round24一般化pback_general TARGET a/NN=a−8によるa21/a22 homogeneous exhaustiveの次段TARGET23 NN15。同sourceにa23 mode追加、controls/regression一致"
- type: depends_on
  target: K3482
  note: "round23 a20 partial exhaustive、round9 a15..19 partial CP-SATと合わせpartial-spread a15..23全消去"
- type: depends_on
  target: K3483
  note: "round24 a23 nonpartial1650全解決、K3476 a20/K3478 a21/K3480 a22と合わせnonpartial a≤23全消去。本項partial a23消去と合わせ全trade a<24消去"
- type: related
  target: K3390
  note: "canonical trade知識。round9厳密a≥15・既知明示a24 trade実例を保持。本項で最小trade size24 conditional computational capstone。新2cover/Y0非存在は意味しない"
artifacts:
- path: research/experiments/w37-partial-a23-round25-20261227/results_summary_a23.json
  role: certificate
  note: "homogeneous fully-fixed集約:16807/16807、elapsed581.982秒、nodes16,191,092,792、leaves4,399,290、Dleaves67,606,812、exactCalls0/capped0/found0、binary/source/raw/final SHA256"
- path: research/experiments/w37-partial-a23-round25-20261227/progress_final.tsv
  role: certificate
  note: "a23 authoritative16807行 idx0..16806 contiguous、sha256 ac34c4fb…1528e9"
- path: research/experiments/w37-partial-a23-round25-20261227/progress_a23.tsv
  role: data
  note: "raw per-tuple progress、sha256 ca2316bb…e0962c0a。run_a23.logとfinalizeでprogress_finalへ"
- path: research/experiments/w37-partial-a23-round25-20261227/pback_general.cpp
  role: solver
  note: "round24 sourceにa23 mode TARGET23 NN15追加。source sha256 a47c4581…a7eb4、binary sha256 e78bbcc6…75cdfee。dmask.zero/exactCoverN rem pointer/foundP line0修正込み"
- path: research/experiments/w37-partial-a23-round25-20261227/run_a23.log
  role: log
  note: "single fully-fixed 16-thread homogeneous run elapsed581.982秒、nodes16,191,092,792、leaves k16:126,k18:8820,k19:45360,k20:215712,k21:1,075,788,k22:3,053,484、Dleaves67,606,812、exactCalls0、found0,capped0"
- path: research/experiments/w37-partial-a23-round25-20261227/audit_report.json
  role: verifier
  note: "ok=true: geometry==common、16807 tuples skew/cross、raw==final、stdout log==summary、control a24 tuple7890 counts exact、a20/a21/a22 13-row regressions exact、a23 singlethread determinism、cross-target leaves、control以外FOUND0"
- path: research/experiments/w37-partial-a23-round25-20261227/control24_progress.tsv.FOUND.json
  role: certificate
  note: "positive control TARGET24 NN16 tuple7890 found valid a24 P/N24/24 hist{0:208,1:192}、nodes45617,Dleaves8593,exactCalls1/exactNodes16"
- path: research/experiments/w37-partial-a23-round25-20261227/README.md
  role: source
  note: "完全性・一般分解・controls・audit・homogeneous provenance・scope"
- path: research/experiments/w37-audit-backtrack-round25-20261227/README.md
  role: verifier
  note: "round25独立audit: WLOG再構成、C/D/N分解両方向、C++早期prune/Rec/race/overflow精査でsoundness bugなし。独立C++ enumeratorがa21/a22/a23各12/12 rows全8fields一致（計36/36 mismatch0）、hash/aggregate再計算一致。Scope warnings明記"
- path: research/experiments/w37-audit-backtrack-round25-20261227/audit_a23_report.json
  role: certificate
  note: "a23 independent raw aggregate/hash/source diff checks ok=true、nodes16,191,092,792ほかsummary/log一致"
- path: research/experiments/w37-audit-backtrack-round25-20261227/independent_row_comparison.json
  role: certificate
  note: "独立enumerator vs worker rows: a21/a22/a23各12行 all_fields_equal true mismatches[]。idx0,4,7,6278,6320,7890,9219+random4079,2264,12042,3917,7323"
- path: research/experiments/w37-audit-backtrack-round25-20261227/normalization_check_result.json
  role: certificate
  note: "独立geometry/transvection再計算: G order138,297,600、stabilizers345744→6174→126→3、orbits400/22400、C1 size49=K1orbit13、C2 size42=K2orbit19"
- path: research/experiments/w37-audit-full-round26-20261227/full_independent_a23_comparison.json
  role: certificate
  note: "round26 full independent re-enumeration a23: tracked16807 vs independent16807 rows, mismatches0 all_fields_equal true, aggregates/extrema/classes/hash一致"
- path: research/experiments/w37-audit-full-round26-20261227/progress_all_a23.tsv
  role: data
  note: "separate unmodified tracked indep_enumerator.cpp compiled independentlyが出力したa23全16,807行、sha256 4318903e…f42"
- path: research/experiments/w37-audit-full-round26-20261227/compare_a23.log
  role: log
  note: "wall326.359秒16workers(all exit0 err空)、worker wall sum5112.32秒、zero mismatches、independent totals equal"
- path: research/experiments/w37-audit-full-round26-20261227/full_independent_a21_comparison.json
  role: certificate
  note: "同じ独立実装でa21も全16807行 zero mismatches。wall303.264秒16workers"
- path: research/experiments/w37-audit-full-round26-20261227/full_independent_a22_comparison.json
  role: certificate
  note: "同じ独立実装でa22も全16807行 zero mismatches。3target計50,421行完全再現"
- path: research/experiments/w37-audit-full-round26-20261227/results_full_round26.json
  role: certificate
  note: "全集約: a23/a21/a22各16807=50,421行全8fields+capped zero mismatches、totals exact、wall a23326.359秒/a21303.264秒/a22追加"
- path: research/experiments/w37-audit-a20-round27-20261227/results_a20_round27.json
  role: certificate
  note: "round27 full independent a20:16807/16807 rows zero mismatches、nodes13,200,615,552/leaves54,306/Dleaves161,532/invocations206,892 exexact一致、sound mix provenanceも独立再現"
- path: research/experiments/w37-audit-a20-round27-20261227/compare_a20.log
  role: log
  note: "wall292.516秒16workers、all_fields_equal true、raw provenance8294+1890+6623一致、Dleaves old111852→new161532"
- path: research/experiments/w37-partial-general-round24-20261227/REPORT.md
  role: source
  note: "一般TARGET分解の完全性証明とa21/a22前段exact negatives、round23 bug修正監査の詳細"
scope: "Round22でcomputationalに確立したWLOG P0=line0,N1,N13,N19下のcustom C++ exact crosser-backtracking computer-assisted exclusion。a23 homogeneous fully-fixed single binary全16807 tuples found0/capped0、a24正control・a20–22回帰・single/multi-thread determinism・audit合格。Round26は別実装indep_enumerator.cppでa23・a21・a22各全16,807行、Round27は同別実装mode a20でa20全16,807行を完全独立再列挙し4 target合計67,228行zero mismatches（a20 sound mixの8294+1890+6623やDleaves増加まで一致）。さらにRound27–42 K3524/K3528/K3531/K3543/K3552/K3556/K3559/K3562/K3568/K3572/K3574/K3577/K3580/K3583/K3587がa23/a21/a22/a20/a19/a18/a17/a16/a15/a14/a13/a12/a11/a10/a9/a8全268,912 tupleをproof-logged DRAT→独立drat-trimでVERIFIED（RATcore0）。Round31 K3541がrestricted S0-contained explicit a42 trade3件をanalyticに構成→restricted exact minimum42 attained（一般trade最小24は不変）。Normalization/GQ decomposition/early necessary pruning/C++実装正しさに依存し、DRATは符号化対応conditionalのmachine-checked UNSATでLean end-to-end formal proofではない。A≤23 nonpartialはcompact CP-SAT conditional、partialはexhaustive conditional。よって全trade a<24不存在・最小volume exactly24はconditional computational。Strict combinatorial下界a≥15不変。新2cover/非対称2cover/固定Y0非存在を意味しない。"
evidence: |
  **(1) TARGET23 NN15 homogeneous run**
  Round24 generalized solverの一般分解（a=23）:
  WLOG P0=line0,N1,N13,N19（points0,1,2でline0交差）。残りpoints3..7の
  N-crossers各7候補⇒7^5=16,807 tuples。Z0=off-line0 56点をpairwise-skew
  C-linesがexact cover（k本）。D=a−1−k=22−k本をline0・全crossers skewな
  C12から選びNC=8k−56とR=8dの合計Z1=8(a−8)=120点をNN=15本のN-extra lines
  がexact partitionする。pback_general.cppへa23 mode追加（TARGET=23,NN=15,
  MAXT24配列内）。Round23–24で修正したdmask.zero、exactCoverN local rem2
  pointer、foundP line0を含む。
  Binary `pback_general.exe` SHA256
  `e78bbcc624d977d7cae939c0d2aae6001ad784e9cdf9b60903666d40375cdfee`、
  source SHA256 `a47c4581bbea741cb91a3e9e310c3eb6a853ca130f616909aeed49fde43a7eb4`
  （round24 reference source SHA256 4b2c6ef3…b3dd4からの限定diff）。
  TARGET23 NN15、threads16、raw progress_a23.tsv→final progress_final.tsv:
  ```
    tuples completed              16,807 /16,807  missing0
    elapsed                       581.982秒 (9.70分)
    C-DFS nodes                   16,191,092,792  min895,789@6320 max2,983,765@9219
    capped tuples                 0
    leaves by k                   k16:126 + k18:8,820 + k19:45,360 + k20:215,712
                                  + k21:1,075,788 + k22:3,053,484
                                  = 4,399,290
    completionsTried              4,399,290
    D-leaves                      67,606,812
    d0 leaves (k=a−1=22)          3,053,484
    exactCoverN invocations       70,660,296 (early necessary checks含む)
    recursive exactCalls/Nodes    0 /0
    found                          0
    rows with leaves              16,806
    rows with k<22 leaves/Dleaves 16,758
    rows with only k22 leaves      48
  ```
  raw SHA256 ca2316bba15681772c5fefec000f9d2698ee56a7191b8248e5b08c93e0962c0a、final SHA ac34c4fba7916097e4b35bb00217603c871b3d9d739847115713590c0a1528e9。
  全row invariants ok、violations[]。Homogeneous fully-fixed single binary
  （round23 a20の混成でない）。exactCoverN関数呼出し70,660,296回は候補不足等の
  early necessary checksを含む；early reject後MRV再帰engineへ到達したexactCalls
  とexactNodesは全行0。

  **(2) Controls・regression・determinism・audit**
  - Fresh a24 positive control（同exe TARGET24 NN16）tuple7890:
    found valid P/N24/24、hist{0:208,1:192}、nodes45,617、D-leaves8,593、
    exactCalls1/exactNodes16。round23/24 refと全counts一致。
  - a20/a21/a22 regressions各13 indices exact一致:
    a20 idx4/7 Dleaves7、idx7890 nodes808,803/Dleaves588。
    a21 idx0 nodes927,404、idx7890 nodes877,895/Dleaves7,618。
    a22 idx0 nodes994,707、idx7890 nodes943,753/Dleaves51,960。
  - a23 single-thread reruns（prefix12+hint7890）が16-thread full rowsと全一致。
    Single-thread control totals: prefix12 nodes11,840,531, leaves k18:2,k19:8,
    k20:56,k21:368,k22:1,341, completions1,775,Dleaves2,470；
    hint idx7890 nodes1,005,314, leaves k18:26,k19:108,k20:366,k21:920,k22:1,802,
    completions3,222,Dleaves231,106。
  - Audit ok=true: geometry==common.get_geom、全16,807 tuples skew/cross、
    raw==final、stdout log==summary、row counts/集計一致、
    control以外FOUND fileなし、a23 FOUND certificateなし。
  **(2b) Round25 independent audit（別worker audit-backtrack25）**
  独立にF7 symplectic formからgeometry再生成しtracked/scratch geomとbyte一致。
  Explicit transvections+sympyで|G|138,297,600、安定化群345,744→6,174→126→3、
  K1 orbit13=C1(49)・K2 orbit19=C2(42)・line400/pair22400を再確認。
  C/D/N分解を両方向検査し、C++ sourceのearly `nc<NN`・uncovered Z1点rejectは
  necessary、Rec local rem2によるskew enforcement、dmask.zero、foundP line0、
  counters/OpenMP/overflow/output labelsにsoundness bugなし。
  独立single-thread C++ enumerator（別実装std::bitset）が
  **a21・a22・a23各12 rows（計36 rows）で全8 fields完全一致、mismatch0**。
  Sample idx0,4,7,6278,6320,7890,9219＋seed random4079,2264,12042,3917,7323。
  a24 control counts/exact P,N lists、a20 idx4/7/7890も一致。
  Early-reject bypass sampleでa21 8,298・a22 54,292 rejected invocationsを
  追加探索しsolution0（necessityとconsistent）。
  Independent raw aggregationがa21/a22/a23 totals/log/summaryと一致、
  全hash一致。Warnings: 独立再列挙は全16,807ではなくsample12、formal proofでなく
  computational certificate、binary byte-identical recompileなし。Disjoint-side
  partial-spread tradeが対象で、overlap-allowed一般tradeは共通line cancellationで
  より小さいdisjoint tradeに帰着し、global boundはprior a≤20 exclusionsを併用。
  **(2c) Round26 full independent re-enumeration — a23全16,807行zero mismatches**
  Worker audit-full26がtracked `indep_enumerator.cpp`を一切patchせずcompile
  （exe sha63b39a45…9b25、source sha9bc623c7…0e22、geom sha2678e285…d88）。
  各workerに明示idx listを渡す16process poolで**a23全16,807 tuples**を
  独立実装により再列挙。Wall **326.359秒**、worker wall合計5112.316秒、
  全exit0・stderr空。
  - Tracked16807行 vs independent16807行: **mismatches0、
    all_fields_equal true、col0–9 text mismatches0、tuple mismatch0**。
  - Independent aggregate: nodes16,191,092,792、leaves
    k16:126,k18:8820,k19:45360,k20:215712,k21:1075788,k22:3053484
    total4,399,290、Dleaves67,606,812、invocations70,660,296、
    exactCalls/Nodes0、found0、capped0、rows_with_leaves16,806。
    Summary/log/extrema/row-leaf-distribution全一致。Independent output
    sha4318903e…f42。
  - 同じunmodified独立実装で**a21も全16,807行zero mismatches**（wall303.264秒、
    nodes14,270,914,021等）、さらに**a22も全16,807行zero mismatches**。
    3 target合計 **50,421/50,421 rows all equal、mismatch0**、
    combined nodes45,732,789,540、leaves6,015,114、D-leaves83,876,058、
    invocations88,221,042、found/capped/exactCalls/exactNodes0。
    results_full_round26.json/3 comparison JSON/compare logs/hashes保持。
  - これによりcapstoneのa23否定はtrusted custom backtrackingだけでなく、
    構造の異なる別実装のfull再列挙とも完全一致。ただしbinary/sourceは
    mathematical proofやDRATではなく、両実装が共有し得るWLOG/GQ分解の
    数学的前提・geometry/hash系は依然conditional/computational。
  **(2d) Round27 full independent a20 reproduction — 4 targets合計67,228行zero mismatches**
  Round27はa20 sound-mix certificate（K3482）も同unmodified独立実装mode a20で
  全16,807行再列挙。Wall292.516秒16workers、nodes13,200,615,552、
  leaves54,306、Dleaves161,532、invocations206,892、exactCalls/found/capped0。
  Tracked finalと全field zero mismatches、source mix
  `{prefix exactCalls0_proven8294, fixed affected rerun1890, resume fixed6623}`、
  affected Dleaves111,852→161,532（increased1721/equal169/decreased0）まで独立一致。
  よってpartial-spread a20/a21/a22/a23 **全4 target・合計67,228行**が
  構造の異なる独立実装により完全再現。Capstoneのcomputational基盤は
  単一実装依存ではなくなった。依然DRAT/Lean/formal proofではなく、
  共有されるWLOG/GQ分解の数学的前提はconditional。

  **(3) Capstone: all a<24 excluded → minimum volume exactly24 conditional computational**
  Round24 K3484までにpartial-spread a15..22消去（a15..19 round9 CP-SAT、
  a20 K3482 exhaustive、a21/a22 K3484 homogeneous exhaustive）。本項が
  **partial-spread a23をexhaustiveに消去**したので partial-spread下界はa≥24 conditional。
  Nonpartialはa20 K3476(CP-SAT350)、a21 K3478(630)、a22 K3480(1050)、
  a23 K3483(1650全解決)ですでにa≤23全消去 ⇒ nonpartial下界a≥24 conditional。
  したがって **W(3,7) incidence tradeでa<24のものは存在しないconditional
  computational**。一方tracked K3390の通り **明示的valid a24 incidence trade
  （部分spread型、両辺24直線が同じ192点を各1回cover）が実際に複数構成・
  検証済み**（24-spread分解rigid等）。よって
  **trade minimum volume = exactly 24 conditional computational**。
  これはcapstone computational classificationであり、strict combinatorial
  lower bound a≥15は不変。DRAT/Lean/独立第二実装/formal proofなし。
  Round23–24でbugが複数見つかったためcode監査・a24正control・a20–22回帰・
  determinism・独立実装sample監査（別C++ enumerator36/36一致・soundness bug0）を
  重ねたが、custom C++ exhaustive certificateの
  soundnessはnormalization/GQ分解/early pruning/実装正しさにconditional。
  K3482 a20は二段sound mix、a21/a22/a23はhomogeneous fully-fixed single run。
  Nonpartial a20–23はOR-Tools CP-SAT status依存でdirect full400/独立SAT engine/
  DRATなし。新2cover・非対称2cover・固定Y0非存在は意味しない。
  Tracked `w37-partial-a23-round25-20261227`3.92MB README/REPORT/scripts/
  progress raw+final/results/audit/controls/regressions/logs。
---

## 要約

最後に残っていたpartial-spread a=23を、単一fully-fixed `pback_general.exe`
TARGET23 NN15のhomogeneous 16-thread runで全数探索しました。**16,807/16,807
tuples完走、elapsed581.982秒、nodes16,191,092,792、leaves4,399,290
（k16:126,k18:8,820,k19:45,360,k20:215,712,k21:1,075,788,k22:3,053,484）、
D-leaves67,606,812、capped0、found0**。Recursive exactCalls/exactNodesは全行0。
Fresh a24 positive control tuple7890はvalid tradeをFOUND、a20/a21/a22回帰・
single-thread determinism・independent auditすべて合格しました。さらにround26は
構造の異なる独立実装（unmodified tracked indep_enumerator.cpp）で**a23・a21・a22
各全16,807行＝計50,421行を完全再列挙し、tracked全行とzero mismatches**
（a23 wall326.359秒16workers、a21 wall303.264秒、a22もfull一致）。

これでpartial-spread a≤23（a15–19 round9、a20 K3482、a21–22 K3484、a23本項）と
nonpartial a≤23（K3476/K3478/K3480/K3483）がすべてconditional computationalに
消去され、**a<24のtrade不存在→最小trade volumeはexactly24 conditional
computational**。既知の明示a24 trade実例が下界を達成します。Strictな
組合せ下界a≥15は不変で、custom C++ exhaustive/CP-SAT status依存・formal proofなし。
新2cover・非対称2cover・固定Y0非存在を意味しません。
