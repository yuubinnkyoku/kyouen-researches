# log: 整数tradeラティス飽和[K_Z:L]=1を厳密証明、位数2 reflection不変2coverを2独立solverでINFEASIBLE・全対角類負、固定Y0 22workerもUNKNOWN — 2026-12-26 round15

開始時 main 535a3734eb クリーン（他lane dirty costchildは保持）。round15新規は当初K3428・K3429としたがorigin先行を避け余裕をもって **K3430・K3431** へ再採番。
**K3430**（整数tradeラティス指数1・D^T primitive・Smith不変因子全1）、
**K3431**（R-invariant2coverの厳密還元＋CP-SAT/HiGHS INFEASIBLE）。固定Y0の
round15強化SAT試行は既存K3427へ追記。teammate/AIはcommitせずrootが検証・curate。

## 1. K3430: 有理span full → 整数kernel全体へ（指数1の厳密証明）

- worker trade-lattice: tracked1621 pool再検証、A400×400・D=m_i−m0 1620×400、
  AD^T=0 exact。K_Z=ker_Z A primitive rank175、L=row_Z(D)⊂K_Z rank175。
- HNFはsympy純正・C++ともpivot39で85秒/6GB超に膨張し未完（bench/row_hnf.log）。
  しかし指数 `[K_Z:L]=|tors(Z^400/L)|=D^Tの全175×175 maximal minorsのGCD d`
  でHNF不要。
- GMP C++ Bareiss exact determinantで6個のexplicit175 minorsを計算しGCD
  ```
    G=11260921191492538648198114957579310560205790
     =2·3·5·7·13·257·22859·36847·8682694078311553·2194645036631
  ```
  （sympy factorint、積再確認、mod1000003 rank/det照合）。d|G。
- Gの全10素因数で `rank(D^T mod p)=175`（新規257,22859,36847,
  2194645036631,8682694078311553もGMP modular rank）。よってdを割る素数なし
  ⇒ **d=1 ⇒ [K_Z:L]=1 ⇒ L=K_Z**、175非零Smith不変因子すべて1、D^T primitive。
- **任意の整数balanced tradeは既知1621差分1620本の整数係数結合**。round14の
  有理span fullを整数飽和まで強化。{−1,0,1}係数、部分trade、a<24、新2cover、
  固定Y0の非存在は意味しない。LLL/CP-SAT低weight探索はtimebox未実行。
- tracked `w37-trade-lattice-round15-20261226`1.49MB scripts/REPORT/minors JSON/
  A,D,masks/logs。

## 2. K3431: R=diag(1,-1,1,-1)不変2cover不存在（solver-reported）

- worker r-invariant: R split reflection order2。固定点16（E+・E-各PG1(7)8点）、
  固定直線64、非固定line-pair orbits168、非固定点対192。固定点を通る8直線は
  全て固定なのでpair orbitsは固定点を通らない。
- 厳密還元: 固定点load2→選択固定直線yはK8,8の2-factor16本。総数100→非固定
  pair orbit xは42個。192非固定点対の各式は7個x＋1個yのexactly-2-of-8、
  16固定点式もexactly-2-of-8 over y。**232 Boolean vars/208 equations**。
  verify_reduction.pyが元400点式と400/400一致、係数0/1、K88二部性を監査。
- symmetry breaking: centralizer PGL2(7)×PGL2(7)（sharply3-transitive on8）で
  任意の2-factorをWLOG3辺 `(u0,v0),(u0,v1),(u1,v0)`→y-index[0,1,8]へ正規化。
  この3辺を含むHamiltonian16-edge2-factor witness明示、非vacuous。
- 結果:
  - OR-Tools CP-SAT16workers sym: **INFEASIBLE**122.592秒、7467 conflicts、
    1,979,060 branches（seed20261226）。
  - SciPy/HiGHS1.12 MILP sym: **Infeasible status2**、B&B tree100%完走
    27,145 nodes、251.725秒（600秒limit未達）、1,144,784 LP iters。
  - unbroken CP-SAT12workers symなし: **UNKNOWN timeout**600.968秒、0 conflicts、
    1,880 branches。独立再証明にはならず、負は2独立solver報告＋WLOG soundness
    証明＋還元監査に依拠。
  - PySAT direct corrected CNF13312/13315節（early pairwise at-most-1 bugは
    検出・撤回済み）CaDiCaL195/Glucose42/Minisat22時間内SAT/UNSAT未達。
    proof loggingもDRUP未完了で独立証明なし。fixed直線のみmod2/mod3 necessary
    y problemはSAT0.11秒→単純parityでなく整数結合。
- round14 K3427のorder3 4 partitions・order6 4 partitions INFEASIBLEと合わせ、
  **identity以外の全非自明対角symplectic類の不変2coverがsolver上不存在**。
  非対角semisimple/irreducible/unipotent一般・非可換部分群は未探索。非対称・
  固定Y0非存在は意味しない（不変coverはstabilizer非自明で非対称ではあり得ない）。
- tracked `w37-r-invariant-round15-20261226`~0.4MB scripts/REPORT/JSONs。

## 3. 固定Y0 SATのround15強化試行（K3427追記）

- worker y0-sat-long: Y0以外300vars。各点6自由直線exact2本のpoint-only10400節に
  加え、400平面p^perp（Y0 2本＋自由6本からexact2）の行を追加したpoint+plane
  20800節CNFを構築・監査（各自由線は8点・8平面）。
- 15 complete cubes（固定点0を通る6自由直線のうち2本選ぶ全C(6,2)=15通り）＋
  7 diversified solvers（CaDiCaL195/300 point_only/point_plane、Glucose42、
  MapleChrono等）計22実workerを18:57:23..19:07:38 JST=615秒並列稼働。
  rootがhard cutoffで全停止。**0 SAT・0 UNSAT・witness0・proof0、22/22
  TIMEOUT_HARDCUT=UNKNOWN**（残14 configs未起動）。calibrationでcadical195
  ~17k conflicts/sは確認、CPU contention下のbounded UNKNOWN。UNSATでも
  非存在証明でもない。固定Y0未解決。
- tracked `w37-y0-sat-long-round15-20261226`130KB scripts/configs/audit/
  summary/REPORT。K3427へ追記。

## 4. その他・AI・限界

- AI round15: Muse46.60秒307語、DeepSeek plain73.41秒315語、両方初回回答。
  非対角semisimple torus classes、整数ラティスSNF/LLL、graph Aut(m4)の幾何実現、
  整数tradeスペクトルLP等。K3430で整数ラティス指数1を確定、R専用還元でK3431。
  非対角semisimple類・geometric realization・LLL短trade列挙は未実行。
  tracked `w37-ai-scouting-round15-20261226`。
- trade-small: a16 n2=1 matching SAT encodingは構築できたが、初期totalizer過大
  メモリ→修正後CNF99,040vars/676,848clausesのsolveがtimeout内に完了せず、
  interrupt不具合で外部kill。完了したSAT/CP-SAT statusなし、a16..23はUNKNOWN。
  実質結果なしのためtracked化せず、scratch削除対象。
- 正の新知見はK3430整数飽和定理、K3431 R対称類の排除。新2cover orbit・
  非対称2cover・Y0-disjoint・a<24tradeは依然未取得。非対称m4 1962個は不変。
- K3430,K3431,K3427更新をtargeted validate後commit/push。scratch/cache削除。
