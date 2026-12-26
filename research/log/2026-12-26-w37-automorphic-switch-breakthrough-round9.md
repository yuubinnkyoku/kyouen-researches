# log: 自己同形a24トレードスイッチで既知catalog外の新m4 cover 1,670個・76新profile — 2026-12-26 round9

開始時 main c5c5c26435 クリーン同期。round9は**K3393新規**（自己同形trade switchに
よる新m4 cover大量発見、本lane最大の正の突破口）、**K3394新規**（anchored2cover
多様体・最小重なり10）、**K3390更新**（trade一般下界a≥15厳密/a≥16、部分spread
a≥20計算的）。K3350–52等不変。teammate・AIともcommitせずrootが独立検証。

## 1. 主成果: random symplectic imagesによるtrade switchで新m4 cover 1,670個（K3393）

- root/worker auto-switchはround7/8のa24トレード2種を、Sp(4,7) random walk16回の
  symplectic画像gに写し、maximal既知catalog27,480（五源closed27426+known48+zero2+
  p3 invariant complements2）の各cover Cへ適用。R^g⊂C,A^g∩C=∅なら
  C'=(C∖R^g)∪A^g、逆向きも同様。
- **100,000 random images（seed20261226）: 1,714 valid switch events、
  1,670 distinct new masks=835相補対**。eventsすべてC'はcatalog外（0 in catalog）。
  異なるsource cover1,058個。trade1 998/trade2 716。R_in_C/A_in_C各857。
  source p3_01 1122,p5 216,p3_00 200,known48 176。B/C/zero/inv witnessesから0。
  identityはvalid0。固定画像適用0だったround7/8と対照的に、random conjugateでは
  高頻度で包含が起きる。
- 全event root独立: 200相異なる等方直線・全400点loads4。graph2400辺・24正則・
  1600三角形、隣接共通近傍2、skew pair17500の厳密CN histを計算。
- **root profile全数比較**: maximal既知27,480個を8プロセスで再計算→既知profileは
  **383種のみ**。最終新1,670個は**76種**に分かれ、**76種全て既知383種に不在**。
  新1,670個全件がNEW-ONLY profile。collinearity graph非同型なので少なくとも76の
  相異なる新graph型・射影軌道群。既知保存対称catalogのどのGSp orbitとも異なる
  新m4 cover群を初明示。K3351「新exact m4なし」は局所swap探索の範囲に限定された。
  探索法: a24 trade switchingは局所スワップでなく離散的自己同形操作。
- **非対称性は未証明**: canonical first new cover `e7362bd1...` のgraph automorphismを
  NetworkX GraphMatcherで列挙→identity＋196頂点移動4固定の非自明元、計2個。
  少なくともそのcoverは非対称でない。全1670のstabilizer/aut分類は未実行。
  「新profile」は保存catalogとの比較であり、未保存の対称族所属の可能性は残る。
- **全1,670個分割不能**: rootが最終全1670 unique Cへdirect exactly-2-of-4 CNF
  （200vars,4000clauses）をCaDiCaL195で判定。1670/1670 UNSAT,sat0,36.1秒。
  相補対も集合内なので両側網羅。新しい2-coverは得られず。
- Y0重なり最終min28/max72（39値）、overlap100=0。Y0包含なし、素でもない。
  新m4 cover正例だが新しい2coverや固定Y0拡張は未達。
- 成果物 tracked `w37-automorphic-switch-round9-20261226` 約1.34MB:
  REPORT、root README、compact canonical835 gzip、all1670 masks gzip、
  hits1714 gzip、profile script/JSON/log、root split JSON、first aut JSON、sweep scripts。
  giant catalog npy/raw intermediateはworkerが削除。

## 2. Anchored residual2coverと第二tradeの差（K3394）

- a24 tradeの片側を固定した残差2cover: 第一trade R含みA避けるCP-SATは
  **OPTIMAL0.38秒**、A含みR避ける **OPTIMAL0.29秒**。352自由変数、S上残差1・外2。
  第二tradeは両向き **INFEASIBLE0.15/0.18秒**。よって第二tradeは2cover差に非らず、
  第一tradeは2cover差として実現。
- root初期4解: R-anchor D ovY0=17,twin18; A-anchor D16,twin15、全てH_A。
  4証人ともSp移送が既知固定1428 masksに一致（反復10840/1938/390910/47024）。
- root random-objective24 trials→20 unique（H_A17,Y0_type3）。
  rootはY0重なり最小化も実行: R-anchor total最小**14**（free10+R中4）、
  A-anchor total最小**15**（free10+A中5）、各33.6/36.4秒OPTIMAL。最適解・twinも
  Sp移送既知1428一致。
- worker anchored2-diversity: 788 trial記録（518 FEASIBLE,3 OPTIMAL,267 UNKNOWN）、
  **118 unique anchored2covers=59 twin pairs**、twin-closed、profile **H_A94/Y0_type24**、
  H_B0/第4型0、ovY0 14..31。root証人含め119/119がランダムSp移送で既知1428 maskに
  到達（H_A95/95,Y0_type24/24）。全サンプル既知pseudo移送で新profile/非対称証拠0。
- **oppositely anchored disjoint pair** X(R含A避),Y(A含R避),X∩Y=∅:
  root CP-SAT **INFEASIBLE0.26秒**、worker独立704varsでも **INFEASIBLE0.295秒**
  （conflicts0）。anchor対は素になれない。
- rootは重なりμ=|X∩Y|を最小化: **μ=10でOPTIMAL115.52秒**（primal=dual10）。
  X,Y各100、union190直線loads `{4:320,3:80}`、共通10。初期任意解対はμ48。
- unionをm4へ10直線追加で完成するには欠損80点を各1回覆う10本が必要。80点内に
  完全包含される直線12本のうち10本は既にunion内、外側新規は[74,204]の2本のみ。
  10本必要→CP-SAT INFEASIBLE、直接完成不能。他のμやtrade追加は未探索。
- root固定D_R1個のanchorなし素な相棒CP-SATは16workers180秒UNKNOWN、候補なし。
- tracked `w37-anchored2-round9-20261226` 約0.1MB+REPORT。

## 3. トレード下界round9（K3390更新、trade-round9 worker）

- **a≥8j補題は再証明妥当**: k_p=jならpを通るj本同士の外部R隣接集合はGQ公理で
  相異なるA_p線間互いに素、a−j≥7j。a≤23→k∈{0,1,2}、a=15→k≤1のみ。
  adjacent line pairのcommon neighborsが他6本だけであることも全11200対で照合。
- **三重点不等式厳密**: R-line mのk=1+x、e3(1+x)≥56+21r_m、Σr_m=2I、
  左辺=skew triple common transversal pairs≥56a+42I、各skew tripleの全等方
  transversalは0/2本→≤2C(a,3)。a14で784>728不可能→**一般a≥15厳密**。
- **a15全滅**: k2はa≥16矛盾→k≤1 partial。partial fixed a15 CP-SAT
  **INFEASIBLE1.33秒**、別encoding **INFEASIBLE16.96秒**。一般**a≥16**
  （CP-SAT完全性依存）。a≤14は幾何厳密。
- partial k≤1 fixed a15..19 **INFEASIBLE**（1.33,2.26,19.33,35.31,46.33秒）。
  a20..23は90/180秒UNKNOWN。**部分spread型a≥20計算的**。
- 非partial k≤2: a16 n2=1..4、a17 n2=1..5各150秒UNKNOWN。精緻必要条件
  n3=n4=0、n2上限 a16..23=3,5,8,11,14,18,22,26。witness0。
- 現未決: **一般a16..23（k2必須）**、**部分spread型a20..23**。a24最小性未証明。
  tracked `w37-trade-round9-20261226` 590KB、runs_summary any_found false。

## 4. AI round9

- 最初のAI試行はtransport fail18秒。round8 runner方式で再試行し**Muse73.29秒・
  DeepSeek plain72.04秒、両方exit0**。tracked `w37-ai-scouting-round9-20261226`。
- 両者ともanchored D_Rの素な相棒探索を高優先提案。rootは既に実行し180秒UNKNOWN。
  random-objective anchored探索worker/rootで実行し既知族only。multi-overlap steering・
  LP gate・Farkas core・automorphism stabilizer分類等は未実行。
- AI提案は新m4正例を生んでいない。rootのautomorphic switch breakthroughは別系統。
  モデル推定オッズ・未検証主張は証拠にしない。

## 5. 状態と次の一手

- **新m4 cover 1,670個（76 NEW-ONLY profile）はround9の歴史的正例**。既知保存対称
  catalogに縛られない広大な新しいcover空間が存在。まだ全1670分割不能で2coverは
  出ていないが、非対称個体・新2cover近傍・trade適用可能ペアの探索が開けた。
- 新cover群のstabilizer/aut分類、別Sp画像・別trade・反復switchで更なるprofile、
  非対称coverの分割可能性、新cover同士の交差/tradeからの2cover生成が次課題。
- a24 trade最小性・anchored m4完成・固定Y0拡張・非対称2coverは未決。
- K3393/K3394新規・K3390更新、targeted validate後commit/push。scratch/cache削除。
