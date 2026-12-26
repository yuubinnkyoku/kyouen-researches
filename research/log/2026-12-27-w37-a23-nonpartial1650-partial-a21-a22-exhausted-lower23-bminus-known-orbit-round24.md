# log: a23 nonpartial1650全解決→nonpartial下界a≥24、partial a21/a22各16,807 tuples homogeneous exact消去→general下界a≥23 conditional（a24未満はpartial a23のみ）、B-minus候補はwalkでknown orbitと判明 — 2026-12-27 round24

開始時 main 70dbe7fb1c。Round24新規 **K3483**（a23 nonpartial compact330×5=1650
全解決INFEASIBLE→conditional nonpartial下界a≥24）、**K3484**（partial-spread
a21/a22各16,807 tuples homogeneous fully-fixed exact backtracking found0→
partial-spread下界a≥23、general all-trade下界a≥23 conditional、a24未満残存は
partial a23のみ）。既存 **K3390** canonical下界、**K3458** B-minus known-orbit
transport追記、**K3481** reduced系/非Bfixed≠新orbit追記、**K3475** Y0 capacity2
bounded探索追記。K3473/K3476/K3478/K3480 titleへ後続最終下界注記。
Teammate/AIはcommitせずrootが検証・curate。

## 1. K3484: partial-spread a21・a22をhomogeneous exact backtracking全消去

- Round23 pback_generalをTARGET a=21 NN=a−8=13、a=22 NN14へ一般化。
  Round22 WLOG P0=line0,N1,N13,N19固定。Crossers残り5本各7→7^5=16,807 tuples。
  Z0=off-line0 56点、CがZ0 exact cover pairwise skew k本、D=a−1−k本を
  line0・全crossers skewなC12から選択、NC=8k−56、R=8d、
  Z1=NC∪R=8(a−8)点をNN=a−8本のN-extraがexact partitionする完全分解。
  実装は全C-covers→D subsets→N exact-cover。exactCoverN関数呼出しは
  early rejects含むinvocations a21 2,266,614・a22 15,294,132だが、
  early reject後MRV再帰engineへ進むexactCalls/exactNodesは両run全行0。
- 単一fully-fixed `pback_general.exe`（binary sha256 18e3a1ea…b966、
  source sha2564b2c6ef3…bdd4、dmask.zero/exactCoverN rem pointer/foundP line0
  修正込み、MAXT24）によるhomogeneous run。Round23 a20のような混成でない。
- **a21** TARGET21 NN13、16threads、elapsed **1008.82秒（16.81分）**:
  - tuples16,807/16,807、missing0、capped0、found0。
  - nodes **14,270,914,021**（min789,639@6320,max1,854,350@9219）
  - leaves k16:126,k18:8820,k19:45360,k20:215712=**270,018**、
    completions270,018、D-leaves **2,050,902**、exactCalls/Nodes0/0。
  - rows with leaves11,046、rows with k<20 leaves/Dleaves6,342。
  - progress_final SHA256 7acc56b6…89e2、raw progress_a21 sha519c977f…a787。
- **a22** TARGET22 NN14、16threads、elapsed **892.773秒（14.88分）**:
  - tuples16,807/16,807、missing0、capped0、found0。
  - nodes **15,270,782,727**（min844,862@6320,max2,321,980@9219）
  - leaves a21分＋k21:**1,075,788** =**1,345,806**、completions1,345,806、
    D-leaves **14,218,344**、exactCalls/Nodes0/0。
  - rows with leaves16,758、rows with k<21 leaves/Dleaves11,046。
  - progress_a22_final SHA256 ce74adc2…4736、raw progress_a22 shaa91c54b…f147。
- Combined nodes29,541,696,748、D-leaves16,269,246。
- Controls/audit: fresh a24 TARGET24 NN16 tuple7890 control FOUND nodes45,617、
  leaves k20:4,k21:14,k22:47,k23:75、completions140、Dleaves8,593、
  exactCalls1/exactNodes16、found1、verified common sizes24/24 hist{0:208,1:192}。
  Round23 refと一致。Generalized a20 regression idx0..11+7890がround23
  progress_finalと全field一致（idx4/7 Dleaves7、idx7890 nodes808803 Dleaves588）。
  Single-thread rerun same13 indices vs16-thread full一致。Independent
  audit_round24.py ok=true: geometry==common.get_geom、16807 tuples skew/cross、
  raw==final、logs==summaries、cross-target leaf構造、control以外FOUND0。
- ⇒ **partial-spread a≤22 computationalに消去**（a≤19 round9、a20 K3482、
  a21/a22本項）。**partial-spread下界a≥23 conditional**。
- tracked `w37-partial-general-round24-20261227`3.25MB README/REPORT/
  pback_general.cpp/pback_ctrl.cpp/progress raw+final/results a21/a22/combined/
  controls/regression/audit/diff/logs。

## 2. K3483: a23 nonpartial compact1650全解決INFEASIBLE→nonpartial下界a≥24

- a≤23 k≤2、H8正規化同じ。OTHER21、MAX_DEG8、EDGE_SUM9、S∈[4,11]。
  **330 patterns** Sdist4:1,5:4,6:10,7:20,8:35,9:56,10:84,11:120 ×5=1650。
  S11 none=0境界120 patterns両side許容。tracked pattern_bounds n2≤26。
- Fresh audit PASS: brute=derived330、maxentry8/maxpair9、3300 class-count checks、
  1650/1650 geometry、wall10.33秒。a18/a19回帰75/75・175/175 exact。
  Core scripts tracked round23とbyte-identical。Independent checks ok=true errors[]:
  brute recheck、audit/regression、8 script hashes、raw+summary metadata/row、
  16 PIDs、resolution target、combined1649+1=1650、found0。Finalize PASS。
- Persistent16 pool primary `c120_w1_p16`、w1/internal120/seed2026122620/n2≤26:
  pool wall **1569.31秒（26.16分）**、**1649 INFEASIBLE＋1 UNKNOWN**、
  FOUND/FEASIBLE/OPTIMAL/WORKER_ERROR/timebox0。16 PIDs各85–127 cases。
  Sole UNKNOWN `D1111` rep(2,3): solve120.018秒/internal limit、build1.609、
  wall121.632、conflicts1,452、branches13,060。
- Same encoding/seed/n2upper26 retry `c600_w4_p4` w4/internal600秒:
  **INFEASIBLE solve90.505秒**、build1.366、wall91.877、conflicts1,513、
  branches21,461、pool wall97.74秒。Combined **1650/1650 resolved INFEASIBLE**、
  unresolved0（単一passでなく二段）。Driver walls合計1569.31+97.74=1667.05秒。
- a20 350/a21 630/a22 1050/a23 1650全解決⇒**nonpartial a<24全消去conditional
  computational→nonpartial下界a≥24 conditional**（a24実例既知）。
- tracked `w37-a23-trade-round24-20261227`3.23MB README/REPORT/scripts/
  primary1650 raw/resolution/audit/regression/independent/finalize logs。

## 3. 下界の最終整理（round24時点）

```
  strict combinatorial lower bound       a≥15 unchanged
  conditional nonpartial lower bound     a≥24  (a20-23 all excluded)
  conditional partial-spread lower bound a≥23  (a15-19 round9,a20 K3482,a21-22 K3484)
  conditional general all-trades lower   a≥23
  only possible type below a=24          partial-spread a=23 (round9 UNKNOWN, not run here)
  a≥24                                   outside searched range; explicit a24 examples known
```

General a≥23はcustom C++ exhaustive backtrackingとORTools CP-SAT statusesに
conditioned computational。a20 K3482は二段sound mix、a21/a22 K3484は単一
fully-fixed homogeneous run、nonpartial a20-23はcompact CP-SAT conditional。
DRAT/Lean/独立第二実装/formal proofなし。新2cover・非対称2cover・固定Y0非存在を
意味しない。

## 4. K3481/K3458更新: B-minus探索のnonBfixed候補はknown-orbit transportで突破でない

- Worker bminus24がexplicit B再構成、reduced行列を計算:
  M0 200×196 signed Ne系 rank_R112/nullity84（E_-84一致）、mod primes
  2,3,5,7,1e6+等も112。K 200×204 B-invariant w_+系 rank_R113/nullity91、
  mod同113。SVD gaps M0 3.74 vs2.6e-15、K3.16 vs3.9e-15。
  Ternary CP-SATでnonzero e∈{-1,0,1}^196 M0e=0がk24/k28 FEASIBLE
  （rootがM0.npyとbest_xでM0e=0 exact・support24再確認）、bound9で最小性未証明、
  lift未検証。既知外orbitの存在は意味しない。
- Direct CP-SAT maxmix_fix2_s1（8workers）72.1秒でvalid100-line2cover発見。
  Root独立検証 loads全2、connected8-reg graph400edges、literal known10080非member、
  Y0 overlap32。Fixed B: selected fixed4,mixed82,both7,neither107、size100、
  e=s−Bsは+1:82,−1:82,0:236。w_+ entries{-1:218,+1:164,3:18}、norm²544=
  1200−8×82。Reduced M0/K exact kernelもworker/independent check。
- 当初workerは「new nonBfixed cover breakthrough」と報告したが、**rootが
  tracked spwalk.c＋tracked orbit_search2400 transvections＋tracked known1428
  （pools.json.gz keyB）で独立membership walk**。cap20M/seed180300/16threadsで
  **step34,540にknown1428命中**、terminal100-linemaskもroot再parseでliteral
  known1428一致。Candidate=g(K) known-orbit transport、新orbit/profileでない。
- Root NetworkX exact line-graph Aut complete: order4（id＋3各moved96/fixed4、
  95.23s）。Conjugate geometric pseudo-involution gBg^-1（400上8fixedのうち
  selected4）とconsistent、Aut1/asymmetry witnessでない。Worker profile
  skew-CN histogramは既知H_A {0:2356,1:1664,2:456,3:72,4:2}と完全一致。
- Workerに即時訂正指示、最終REPORT/README/results/out/membership_walk_correction.jsonは
  breakthrough撤回・known-orbit transportへ修正。Root追加
  `ROOT_MEMBERSHIP_CORRECTION.md`/root_check spwalk・Aut logs保持。
- **教訓**: 固定B nonB-fixed（e≠0）はliteral B-fixed census10080外の必要だが
  known Sp orbit外の十分条件でない。Known Kのgeneric g transport gKは通常fixedBに
  対しnonB-fixed。Orbit判定はknown targetへのpositive walk transportが必要。
  B-minus84次元は新orbitのみを含む探索空間でない。明示検証累計319件
  （round18 random297＋SAT11＋round19 2＋round22 8＋round24本候補1）は
  全件既知orbitへwalk移送、trivialAut/asymmetry候補は依然0。
- Run status: maxmix初回callback TypeError~103秒、fix1 UNKNOWN45秒、
  fix2 FEASIBLE180秒incumbent k82 t72.1秒。PySAT初回encoding bug破棄、
  修正版verdictなし/hung。新cover/nonexist証拠でない。
- tracked `w37-bminus-round24-20261227`corrected REPORT/README/results/root_check/
  out ranks/ternary/candidate/profile/scripts（npy含む）。

## 5. K3475更新: Y0 independent capacity2 exact-cover branchingもwitnessなし

- Worker y0-cover24がcustom C++ generalized Algorithm-X capacity2 solver実装:
  line free/selected/forbidden、point need/avail propagation（need>avail fail、
  need0→free forbid、0<need=avail→force）、positive-need pointでneed-subset分支
  （need1 k children,need2 C(k,2)≤15）、7 heuristics×randomized restarts。
  14 processes×99秒（1,386 CPU-s）bounded portfolio:
  nodes **58,281,984**、deadends **24,183,663**、propagation failures
  **117,365,001**、branch attempts175,654,336、restarts167、max depth40/100 lines、
  found false all14。Best depths h0 38,h1 39,h2 40,h3 34,h4 38,h5 39,h6 39。
- Time-truncated restart searchで非網羅・UNSAT証明でなくE0 witnessなし。
- GF2 free300×400 incidence rank225/nullity75、mod2,3,5,7,11,13,1009もrank225
  一貫でmodular contradictionなし。Known10080全件loads2だがY0 overlap5..51で
  disjoint0、既知orbitからE0 witnessなし。Validator positive controls valid、
  negative arbitrary first100 E652 rejected。FixedY0 residual依然open。
- tracked `w37-y0-cover-round24-20261227`0.09MB REPORT/README/table/results/
  source/logs/validation。

## 6. AI・検証・容量

- AI round24両モデルともtransport失敗で提案0。Muse exit1 wall11.47秒、
  DeepSeek exit1 wall11.44秒、両方timed_out=false・text events0・answer空・
  stdout894B error event。数学的負でない。Runner subagentはTRANSPORTで終了したが
  artifacts永続、rootがREADME保存 `w37-ai-scouting-round24-20261227`。
- K3390/K3458/K3473/K3475/K3476/K3478/K3480/K3481/K3483/K3484 validation
  err0/warn0、artifact欠落なし。
- 新非対称cover・固定Y0 witnessは依然未取得。Trade **general a≥23 conditional
  computational**、nonpartial a≥24 conditional、partial a≥23 conditional、
  a24未満の唯一残存型partial-spread a23。
- 全worker停止・scratch/cache削除後commit/push。Round24 final commit/pushは
  下記実行で確定。
