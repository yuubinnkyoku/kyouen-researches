# log: B_pseudo固定2cover全census=10080・normalizer移送で全対称2cover既知pseudo orbit確定、a17 trade全25正規化CP-SAT UNSAT→一般下界a≥18 computational — 2026-12-26 round17

開始時 main f42a79c3b3。round17新規は当初K3438・K3439としたが統合時originでK3438–3440が他lane使用済み・max3440まで先行していたため **K3445・K3446** へ再採番。
**K3445**（a17 trade nonpartial全25ケース
CP-SAT INFEASIBLE＋独立compact25/25→一般下界a≥18 computational）、**K3446**
（B_pseudo固定2cover完全census10080、明示normalizer order5376 orbit closure
10080と完全一致→全対称2cover既知pseudo orbit内・新2coverは必然非対称）。
既存 **K3435** をK3446統合結論で更新、**K3437**・**K3390** をa≥18で更新、
**K3427** にround17固定Y0追記。teammate/AIはcommitせずrootが検証・curate。

## 1. K3446 capstone: B固定完全census10080 & 全件既知pseudo orbit

- **exhaust census** worker bfixed: tracked round7 quotient_search.c再構築
  gcc -O3、system B_pseudo204vars(196対+8固定)/201eq。R1 nodecapでround7
  cube000の1614・conflicts29,851,200・profile572/504/538・min overlap5完全再現。
  cube000を8 long runs（1200秒上限、20:04までに自然終了）。**R2..R9全件
  status exhausted・solution exactly2800**、R2..R9のsolution集合一致、R1は
  その先頭1614subset。3 distinct trees:
  R2 nodes30,348,402 elapsed820.9s; R3 nodes43,095,479 elapsed799.7s;
  R4/R5/R8/R9 nodes43,090,043 elapsed863–927s。全て2800。
  round7の6 exact cubes7280+2800=**10080 total exact**（下限でなく全数）。
  旧1428含む、新8652、round7 partial union8894比+1186。
- 全2800 direct validate:100 lines/loads2/B不変 bad0。profiles cube000
  H_A1056/H_B848/Y0type896。全体 **H_A4032/H_B3024/Y0type3024**のみ、
  新profile0。Y0 overlap min5/max45 among cube000; total10080 min5/max51。
- **orbit membership** spwalk20M cap: beyond1614 1186/1186 hit known1428
  steps min33 median41080 max711892; all2800 2800/2800 hit steps min8
  median40844 max767639。walk-resistant0。
- **independent normalizer closure** worker alt17: 明示symplectic行列群
  N_Sp(<B>) order5376（9 generators、commuting/anti-commuting、matrix closure
  exact、random samples all inside）。旧1428 coversへ作用させexact orbit BFS:
  **18 orbits=14×672+4×168=10080 distinct**、旧1428全包含、新8652。
  全10080独立検証 ok/bad0/B不変失敗0。profiles/overlapはbfixedと完全一致。
  fixed-line数はf=2が1344（全Y0type）、f=4が8736（HA4032+HB3024+Y0type1680）
  のみ。closure単独は≥10080だが、独立exhaust census total10080とexact一致
  することで全B固定解がN移送（従って既知Sp orbit）と確定。
- K3435非pseudo対称類全負と合わせ、**非自明stabilizerを持つ2coverは全て既知
  pseudo orbit内**、**既知orbit外の新2coverは必ず非対称**。非対称解は未取得・
  未排除、固定Y0解は存在すれば非対称（K3293）。B固定内disjointなしは全数確認
  （観測min5は非対称側の下限ではない）。
- 条件付き: K3435はsolver-reported negatives（outer nonsplit root CP-SAT1実装
  のみ、DRATなし）。B固定完全性はC enumerator/cube partition soundness依存、
  normalizer closureはexact行列検証。非対称2cover非存在は意味しない。
- tracked `w37-bfixed-census-round17-20261226`10.18MB src/out/logs raw R1-R9
  sols/hex/walk、`w37-bfixed-normalizer-closure-round17-20261226`4.45MB
  src/out closure/analysis/reports。

## 2. K3445: a17 trade全25正規化ケースINFEASIBLE→一般下界a≥18 computational

- Context K3437 a16不存在→a≥17comput。K3390: a≤23 k≤2、a17 n2≤5。
  partial-spread n2=0 a17はround9 CP-SAT UNSAT。残りnonpartial n2=1..5。
- H8 symplectic certificates round16: ordered intersecting A pairは単一orbit
  size22400=total400×56。local configs(p,a1,a2,{r1,r2})336000が
  size67200の5orbits、Rpair reps {2,3},{2,4},{2,6},{2,7},{4,6}。
  任意tradeをP0=P1=1,N_r0=N_r1=1へWLOG正規化。拡張可能性等の追加仮定なし。
- root direct full400-line model: binary P,N、sizes17、disjoint、
  kp=kn Int0..2、Bool z↔kp2、sumz=n2。25 cases。
  **25/25 CP-SAT INFEASIBLE、timeout0**。21件≤45秒、残4件を4workers300秒
  並列で: n2=4 rep26 INFEASIBLE163.31秒(168conf), n4 rep46 80.30秒(709conf),
  n5 rep26 108.10秒(94conf), n5 rep46 210.81秒(451conf)。n1全5≤.11秒、
  n2全5≤.22秒。root logs scratch/lead-r17→tracked root/。
- worker a17-trade独立compact pattern reduction: fixed4 linesのGamma次数が
  {1,2}⁴,sum≤5→A–E 5patterns×5reps=25。CP-SAT **25/25 INFEASIBLE**
  wall0.335–5.062秒conf0–204timeout0。独立direct normalized再実装n2=1全5
  INFEASIBLE0.169–0.425秒。独立CaDiCaL153 CNF n2=1全5 UNSAT3.3–6.2秒
  (45,944vars/181,271clauses)。normalization orbit certificate再実行一致。
  root/worker全25一致。DRAT外部検証なし。
- **partial a17既知UNSAT＋nonpartial全25負⇒a17 trade不存在computational、
  一般下界a≥18 computational**（厳密組合せ下界a≥15不変）。
  未決一般a18..23、partial a20..23。a18未探索、新2cover/Y0非存在は意味しない。
- tracked `w37-a17-trade-round17-20261226` README/REPORT/root logs/
  output compact/direct/CNF26件。K3437,K3390更新。

## 3. 固定Y0 round17: 16並列全cubes+SB1本を790秒、TIMEOUT UNKNOWN

- worker y0-sat17: round16のstatus telemetry競合を修正。初回attempt1
  19:54:19–19:58:14 234.88秒でPermissionError停止（clean kill0results）、
  attempt2 19:59:31–20:00:44はdeadline調整で停止、最終20:00:52開始wall790
  →20:14:02 hard deadline。**16 active single-thread CaDiCaL195全てTIMEOUT**:
  全15 plain point+plane point0 cubes＋full-instance SB1本。8 stable SB arms
  未起動。SAT0/UNSAT0/witness0/proof0。final CPU sampled8,436.64 CPU-s、
  perworker503.6–545.5、mean527.3。初回含む累積sampled9,596.81 CPU-s。
  固定Y0依然bounded UNKNOWN・非存在証明でない。K3427追記。
  tracked `w37-y0-sat-round17-20261226`264KB reports/final_summary。

## 4. AI・その他・容量

- AI round17両方成功: Muse36.18秒289語、DeepSeek plain110.05秒294語（timeout240、
  round16 timeoutのretry成功）。両者とも次はB固定完全census/orbit-stabilizer
  計算を最優先と提案。bfixed/alt17がまさに完成。tracked
  `w37-ai-scouting-round17-20261226`。
- alt17 SAT/CP-SATによるB固定全数enumerationは遅く不完全（CaDiCaL26models/26s,
  CP-SAT3/24s）でexact countには不使用、normalizer群軌道が成功。
  奇数fはSAT即UNSAT、f=0,6,8 first-model timeoutはUNKNOWN。
- 新しい非対称2cover・固定Y0 disjoint解は未取得。今回の分類で残る唯一の
  新2cover標的はtrivial stabilizer/asymmetricと確定。
- K3435,K3437,K3390,K3427,K3445,K3446 validate後commit/push。scratch/cache削除。
