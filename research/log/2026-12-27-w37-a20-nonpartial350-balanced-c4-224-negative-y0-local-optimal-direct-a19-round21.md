# log: a20 nonpartial compact350/350 INFEASIBLE→nonpartial下界a≥21 conditional（partial a20はUNKNOWN openでgeneral a≥20のまま）、balanced C4 224/224両solver負、Y0 plateau exact局所最適性、direct a19 14/55 — 2026-12-27 round21

開始時 main 29792a6ca4。round21新規 **K3476**（a20 nonpartial compact
70 patterns×5 reps=350/350 INFEASIBLE・audit/regression合格→conditional
nonpartial lower a≥21、partial a20 openのためgeneralはa≥20のまま）、
**K3477**（C4 balanced slice8明示order4元素×28=224/224 CP-SAT＋独立HiGHS両方負、
known10080 balanced0 each）。既存 **K3473** direct a19再確認14/55・partial a20
UNKNOWN追記、**K3474** C4 relation、**K3475** round21 exact局所CP-SAT追記、
**K3390** canonical trade下界をround21のnonpartial/general区別付き更新。
teammate/AIはcommitせずrootが検証・curate。

## 1. K3476: a20 nonpartial compact350/350 INFEASIBLE、partial a20はOPEN

- a19 general化: a≤23 k≤2、H8 normalization同じ。固定4直線Gamma次数positive、
  各次数≤a−15=5、隣接same-side和≤a−14=6、S∈[4,a−12]=[4,8]。
  Pc `a0=r0−1,a1=r1d−1,r1=6+s1,r2=6+s2,none=a−12−S`、
  Nc `a0=6+r0,a1=6+r1d,r1=s1−1,r2=s2−1,none=a−12−S`、OTHER=a−2=18。
- **70 patterns**（S4:1,S5:4,S6:10,S7:20,S8:35）×reps{23,24,26,27,46}
  =**350 cases**。S=8でnone=0境界35 patternsを両side許容。
- 独立audit pass: brute=derived70、700 class-count checks、350/350 geometry
  universes（nP/nN98..392,shared49..343,vars603..1135,cons3731..21998）。
  a21用一般化auditも126patterns×5=630 pass（solver未実行）。
  a18/a19回帰: tracked patterns/counts/universes/geometry完全一致
  （a18 75/75,a19 175/175,common sha256一致、wall7.94秒）。
- OR-Tools CP-SAT9.15.6755、tag c120_w1_p8、parallel8×w1、internal120秒、
  seed2026122620、n2≤14 tracked bound（固定せず）。
  **350/350 INFEASIBLE、FOUND/FEASIBLE/OPTIMAL/UNKNOWN/timeout/error全て0**。
  driver wall **740.56秒**（約12.34分shared load）。raw solve0.147–64.559秒
  median1.410 sum1453.045、build0.174–12.145 sum545.658、
  wall0.323–74.697 median2.771 sum2001.386、process wall4.74–134.68。
  conflicts max782 sum24,593、branches max14,187 sum700,024。
  最長D1111_46 solve64.559秒(conf96/br14,187)、D1111_23 62.843秒、
  D1111_26 59.800秒。
- 実装事故: worker初回driverは記録dict `a=...` と `**meta`（metaにもa）の
  duplicate keyword TypeErrorで全件JSON書込前にcrash。rootがrc1 anomaly検知し
  workerへ通知、worker修正・smoke後clean再実行し上記350正常JSON。crash attempt
  は結果不使用。rootも独立一般化scriptでaudit350 pass＋smoke D1111_23
  INFEASIBLE solve15.575秒を確認。初回に問題視した範囲は最終全件正常。
- Partial-spread a20 n2=0: tracked round9 partial_a20 UNKNOWN90.246秒・
  partialL_a20 UNKNOWN180.275秒。Round21 direct-trade21が2 encodings再試行:
  round9原encoding w8/450秒 UNKNOWN solve450.282、conflicts526,075、
  branches3,810,019。round21 channel+implied coverage model w4/360秒 UNKNOWN
  solve360.282、conflicts744、branches170,451。a24 partial hint正control
  OPTIMAL1.86秒0conflicts・独立verify ok hist{0:208,1:192}。UNKNOWNは
  time-limitで負でない。よって **partial-spread a20はOPEN**。
- 帰結: **a20 nonpartial不存在conditional computational→nonpartial下界
  a≥21 conditional**。ただし **general all-trade下界computationalはa≥20のまま**
  （partial a20が残る）。general open partial a20・a21..23、partial opena20..23。
  a21 solver未実行、direct full400 a20未実行、DRAT/独立SAT engineなし。
  厳密a≥15不変。新2cover/Y0非存在を意味しない。
- tracked `w37-a20-trade-round21-20261227`0.85MB README/REPORT/scripts/
  output results_summary/a20・a21 audit/regression/350 JSONs/logs。

## 2. K3477: balanced C4 224/224 CP-SAT＋HiGHS両方INFEASIBLE

- worker balanced-c4がtracked round19 order4_elements.jsonを再検算。
  8/8明示elementでpoints **4^100**、lines **2^4 4^98**（98 size4 orbits=392 long
  lines、4 size2 orbits=8 short lines）。round19の16shortの可能性は不採用、
  実際はshort pool8本でchoices C(8,2)=28/element。
  8 short linesはpairwise skewで64点=16 full point orbitsを覆い、どのshort pairも
  residual load16点で1・384点で2、bound pruning0。
- known10080 calibration: 各8元素で98 long orbit weights全て1のbalanced cover
  **0/10080**、old1428 subsetも0/1428。deviant long orbits最小29–38・最大76–98、
  distinct weight-multisets783–1816/element、hist全保存。C4 balanced sliceも
  既知censusと交わらない新規領域。
- CP-SAT:392 long binaries、98 orbit sum=1、400 residual point eqs、
  8元素×28=**224/224 INFEASIBLE**、0FEASIBLE/UNKNOWN/timeout/solutions。
  per-case wall0.149–2.511秒、limit15秒未到達、main symbreakなし。
- 独立SciPy/HiGHS MILP: 同じ224全件 **224/224 INFEASIBLE**（status2）、
  feasible/timeout0。round19はe0のみ、round21でe0–e7全てcrosscheck。
  両solver stack全件一致。manifest27 artifacts hash mismatch0。
- feasible0なのでprofile/Aut/orbit候補解析対象なし。8明示order4元素のslice限定で、
  全order4元素/共役類・非balanced選択は対象外。新2cover・非対称2cover・
  固定Y0非存在の証明でない。DRATなし。
- tracked `w37-balanced-c4-round21-20261227`6.46MB scripts/output224 CP+MILP/
  calibration/reports。

## 3. K3473更新: direct full400 a19が14/55 INFへ、partial a20はUNKNOWN

- worker direct-trade21がw8/300秒中心に追加6件解決:
  n2r23 INF168.46秒(7773conf/580711br)、n2r46 INF151.26秒(6995/553004)、
  n3r23 INF126.72秒、n3r24 INF243.42秒、n3r26 INF121.74秒、
  n3r46 INF288.50秒。n3r27はUNKNOWN300.59秒。
- 最終 **14/55 INFEASIBLE、41 UNKNOWN、FOUND0**、**n2≤3全15件direct INF**。
  残りはn3r27＋n4..11全40件。Direct全数確認は未完でcompact175負への依存不変。
- partial a20上記2encodings UNKNOWN、partial control等は§1参照。a19 partial
  はround9既知UNSAT。
- tracked `w37-direct-trade-round21-20261227`0.12MB scripts/reports/direct/
  partial summary/logs。

## 4. K3475更新: fixed-Y0 exact局所CP-SATはE16/E24局所最適を証明、新E24 masks3

- worker y0-plateau21: energy exact linearization load∈0..6でΣep=(load−2)²。
  fixedF=seed SからF本free、残り固定し候補Cから|F|本選び直す近傍。
  exchange=selected除去t・unselected追加tのfull t-swap ball。
  全戻りhex独立decode/E再計算一致。valid46 rows（harness pre-fix error2除外・rerun）:
  OPTIMAL31・FEASIBLE5・INFEASIBLE5・UNKNOWN5、solver wall sum1210.2秒、
  max70.655秒、E0 hit0、min returnedE16。
- **E16全4 distinct masks** touch k28: 各 **OPTIMAL objective=bound=16**。
  E=0 decision **INFEASIBLE4/4**（0.23–0.41秒）、E≤14 decision INFEASIBLE1.87秒。
  Wider fixedF touch+extras n2,4,8,16,24,32,40（k30..68、最小32lines固定）:
  全てOPTIMAL16/16。n48,56,64,72（k76..100）はFEASIBLE16/bound10,0,0,0
  28秒で未証明。**k100は全問題**で未証明。E16 exchange k3,6,10 OPTIMAL16/16、
  k8 FEASIBLE16/bound4 inconclusive。
- **E24 17 seeds**（round19 D外例1＋round18系8＋GLS outside-D8）touch
  k29..43: **17/17 OPTIMAL24/24**、近傍E<24なし。exchange k3..6のE≤22
  decision4 rows UNKNOWN70秒、改善未発見。
- 副産物: exact再最適化が14 alternate E24 masksを返し、**3 masksがround19
  2937 census外の新観測**（0Δ1-line swap2・2-line swap1）、E24/hist一致。
  例 `0c248886013009129015009404d260824040b2019402908608248c201282218129202403422b014108a0900e430131040a04`。
  観測distinct E24 **≥2940**（大域分類でなく観測数）。
- GF(2)/mod primes rank probe: full/free rank225、kernel dims175/75。
  単純linear uniquenessではE0を排除できず。
- 帰結: E16 valley局所最適性をexactに強化、E24 plateau新観測点追加。
  ただし限定近傍のみ・E<16/E0観測0・global非存在証明なし、固定Y0未解決。
- tracked `w37-y0-plateau-round21-20261227`0.3MB reports/results/raw/jsonl。

## 5. AI・副次・容量

- AI round21: Muse成功127.81秒・305語。DeepSeekはattempt1 240秒設定が18.57秒で
  ETIMEDOUT接続失敗・retry210秒設定が18.48秒ETIMEDOUT、text0。数学的負でなく
  接続transport失敗。Muse提案: partial-spread a20 exact backtracking（Stab(A1)・
  B-completion pruning）、Sp(4,7)-congruence symplectic forms/quadrics slices、
  Y0-seeded WL quotient pair-LP、C4-character meet-in-middle。Active taskが
  partial a20・C4を直接扱い、未検証提案として記録のみ。tracked
  `w37-ai-scouting-round21-20261227`。
- C8/C4 balanced両方既知census外sliceで有効解0。新非対称2cover・固定Y0
  disjoint witnessは依然未取得。a21 solver・a22/23未探索、partial a20未決。
- K3390/K3473/K3474/K3475/K3476/K3477 validate、scratch/cache削除後commit/push。
