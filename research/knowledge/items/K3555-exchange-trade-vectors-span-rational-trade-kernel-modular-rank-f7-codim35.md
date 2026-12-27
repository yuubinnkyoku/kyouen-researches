---
id: K3555
title: "Spread-exchange trade vectors z=1_R−1_A=1_U−1_Vの線形span: incidence N400×400はmod primes2,3,5,7,11,13,~10⁶,998244353及びSVDでrank225・kernel dim175。Exchange vectorsはF2・F3・F5・F13・F257でrank175=full kernel（pair1029で到達）、modular rank boundよりover Qもfull175。一方F7では全690,900 pairs完全streamでspan rank exactly140・codim35、support25 dual wが全exchange vectors直交・全tracked spreadでw·1_U≡3・w·D_row0≡4。Known10080 diffs10079/10080・tracked K3430 D rows1620/1620がF7 span外。整数latticeはround35でexact解決：**L_ex⊊K_Z, [K_Z:L_ex]=7^35=378818692265664781682717625943、K_Z/L_ex≅(Z/7)^35、1175×400 spread-difference generator Rのnonzero Smith invariants=1^140,7^35（zero225）、7·K_Z⊆L_ex**。D_row0はexchange familyの整数結合でないexplicit integer trade。任意tradeは有理係数でexchange vectorsの線形結合、F2 known masks全てspan内。F7 obstructionは非負/conformal生成や新coverを示さない"
kind: computation
status: computed
topics: [geometry, verification, search-methods]
aliases:
- exchange vectors span rational trade kernel175
- mod2 mod3 mod5 mod13 mod257 full exchange span
- mod7 exchange rank140 codimension35 kernel
relations:
- type: depends_on
  target: K3553
  note: "Exchange trades R=U\\D,A=V\\D yield line coefficient vectors v=1_R−1_A=1_U−1_V. All restricted exchanges used as generating set"
- type: related
  target: K3430
  note: "Integer trade lattice saturated index1 rank225 incidence.本項はfield/rational linear span of exchange vectors vs full kernel175; F7 span140. Integer lattice equality/ nonnegative generationは未主張"
- type: related
  target: K3554
  note: "Full PSp orbits on trades.本項は同じexchange vector生成空間の代数的構造; F2/F3/F5/F13/F257/Q full, F7 proper codim35"
- type: related
  target: K3560
  note: "Round34 exact F7 quotient module K/E dim35 PSp irreducible unipotent Jordan5+4^2+3^3+2^4+1^5; dual fingerprints separate sampled known covers; w25 decomposition constant+35 coords"
artifacts:
- path: research/experiments/w37-kernel-circuits-round33-20261227/results/incidence_ranks.json
  role: certificate
  note: "Tracked N.npy/H.npy sha, shape400×400 rowcol8 nonzeros3200,H exact; rank_mod_p225 for2,3,5,7,11,13,1000003,1000033,1000037,998244353; kernel_dim175; SVD rank225 singular gap3.7417 vs1.285e−14"
- path: research/experiments/w37-kernel-circuits-round33-20261227/results/f2_exchange_span.json
  role: certificate
  note: "Fixed partner scans1175 pairs→oriented2350 counted; rank_F2 exchange span175=kernel dim175 full true, reached at oriented2058;0.024s"
- path: research/experiments/w37-kernel-circuits-round33-20261227/results/odd_char_exchange_span.json
  role: certificate
  note: "F3,F5,F13,F257: unoriented1030 pairs/oriented2060 represented, each rank_Fp exchange span175=kernel dim175 full true, reached at pair1029;9.7s"
- path: research/experiments/w37-kernel-circuits-round33-20261227/results/f7_exchange_span_full.json
  role: certificate
  note: "F7 exact all690900 pairs streamed: first5000 basis rank140, checkpoints rank plateau1000 onward140; full stream residual_nonzero_rows0, rank exactly140, kernel175, codim35, float integrality note;26.9s"
- path: research/experiments/w37-kernel-circuits-round33-20261227/results/f7_known_vs_lattice.json
  role: certificate
  note: "F7 RREF140×400; known10080 diffs relative mask0:10079 outside exchange span; tracked K3430 D rows1620 rankF7 175 but all1620 outside; dual witness w support25 freecol27, B w=0 mod7 and w·D_row0=4 mod7; float err0"
- path: research/experiments/w37-kernel-circuits-round33-20261227/results/f7_exchange_rref.npz
  role: data
  note: "Saved F7 RREF exchange basis140×400 modulo7 for dual check"
- path: research/experiments/w37-kernel-circuits-round33-20261227/scripts/06_f7_known_vs_lattice.py
  role: verifier
  note: "Reduces known10080 diffs and tracked K3430 D rows mod7 against saved exchange RREF, constructs dual w orthogonal to basis separating D row"
- path: research/experiments/w37-kernel-circuits-round33-20261227/README.md
  role: source
  note: "Worker final summary: ranks full all except F7, integer lattice strict index divisor7^35, dual invariant w weight3 on spreads weight4 on D0, known diffs F7 outside"
- path: research/experiments/w37-kernel-circuits-round33-20261227/REPORT.md
  role: source
  note: "Detailed report field rank tables, lattice index lower bound, dual invariant, known differences ranks91 at2/3/5, exact vs conditional scope"
- path: research/experiments/w37-kernel-circuits-round33-20261227/results/summary.json
  role: certificate
  note: "Machine summary: span ranks F2/3/5/13/257/Q175,F7 140; lattice L_ex rank175 strict,7^35 divides index, primes2,3,5,13,257 not dividing index, exact SNF not computed; known diffsF7 outside10079/10080; w support25"
- path: research/experiments/w37-kernel-circuits-round33-20261227/results/known_containment_partial.json
  role: certificate
  note: "Partial F2/F3/F5 known differences containment: rank known diffs91 each, full exchange span prefix -> all in span; full JSON rerun of04 not run"
- path: research/experiments/w37-kernel-circuits-round33-20261227/results/f7_full_run.log
  role: log
  note: "F7 seed rank checkpoints to140 and full stream stage log"
- path: research/experiments/w37-kernel-circuits-round33-20261227/scripts/04_known_containment.py
  role: verifier
  note: "Known10080 differences containment across primes; F7 full scan superseded by06"
- path: research/experiments/w37-kernel-circuits-round33-20261227/scripts/01_ranks_incidence.py
  role: verifier
  note: "Independent N/H check rank mod primes and SVD"
- path: research/experiments/w37-kernel-circuits-round33-20261227/scripts/02_f2_exchange_span.py
  role: solver
  note: "F2 incremental bitset exchange span"
- path: research/experiments/w37-kernel-circuits-round33-20261227/scripts/03_odd_char_span.py
  role: solver
  note: "Modular row-echelon exchange span over F3,F5,F13,F257"
- path: research/experiments/w37-kernel-circuits-round33-20261227/scripts/05_f7_full_span.py
  role: solver
  note: "Exact full F7 all690900-pair span via seed echelon plus streamed BLAS residual check"
- path: research/experiments/w37-snf-lattice-round35-20261227/results/index_snf_certificate.json
  role: certificate
  note: "Round35 exact index/SNF: R1175×400 spread-difference generator rank175,N R^T0; explicit175minor Δ=-2^2*3^2*5^3*7^35*13*119993*66694912729; modular ranks fullR q7=140, other primes2,3,5,13,119993,66694912729,1000003 all175 => d=gcd minors7^35 exact; nonzero Smith invariants1^140,7^35,zero225; quotient(Z/7)^35,7K_Z subset L_ex"
- path: research/experiments/w37-snf-lattice-round35-20261227/results/sampled_minors_seed20261228.json
  role: certificate
  note: "12 random exact175 minors v7 min35 max36 (11at35,one36), gcd2*7^35; first greedy minor7^70; corroborating weaker than single-minor+ranks proof"
- path: research/experiments/w37-snf-lattice-round35-20261227/scripts/04_build_certificate.py
  role: verifier
  note: "Builds/validates R,N R^T0,rank,exact GMP Bareiss minor,modular ranks all prime factors,SNF conclusion"
- path: research/experiments/w37-snf-lattice-round35-20261227/REPORT.md
  role: source
  note: "Full exact index/SNF proof chain and scope; also F7 fingerprints30 candidates"
- path: research/experiments/w37-snf-lattice-round35-20261227/README.md
  role: source
  note: "Final summary exact index7^35 quotient (Z/7)^35 Smith invariants1^140,7^35,candidate fingerprints30 distinct"
scope: "Linear/field span and integer sublattice L_ex=row_Z(V_ex) of signed exchange vectors v=1_R−1_A in Z^400; incidence rank/kernel. Computed full spans F2,F3,F5,F13,F257,Q, proper F7 span140. Round35 exact integer lattice: L_ex⊊K_Z, [K_Z:L_ex]=7^35 exactly, K_Z/L_ex≅(Z/7)^35, nonzero Smith invariants of R are1^140,7^35, zero225, 7·K_Z⊆L_ex; explicit D0 integer trade outside L_ex. Does not claim nonnegative/conformal generation by exchange trades or existence of new covers; D0 already known tracked K3430 trade, not new. F11 etc not probed. Proof computational linear algebra (GMP Bareiss exact determinant＋modular ranks), not Lean."
evidence: |
  **(1) Incidence N rank225・kernel dim175**
  Tracked `w37-bminus-round24/out/N.npy` sha5c409e6d…, H sha e534635d…、
  H=N^T N exact再計算、shape400×400,row/col sums8,nonzeros3200。
  Modular Gaussian rank：p=2,3,5,7,11,13,1000003,1000033,1000037,998244353
  全て **rank225、kernel dimension175**。Q上SVDも rank**225**
  （singular values gap 3.741657… vs1.285×10−14）。K3430 rank225と整合。
  
  **(2) Signed exchange vectors and full span over F2,F3,F5,F13,F257,Q**
  Tracked spreads U,V intersectionD8or1に対しR=U\D,A=V\D。
  z=1_R−1_A=1_U−1_V∈{−1,0,1}^400、Nz=0（両spread各点load1）。
  - **F2**：fixed partner exchanges1175 pairsからoriented2350 vectors（±同一
    mod2を含む）をincremental bitset span。**rank175=kernel dim175、full span
    true**、oriented count2058で既に175到達。Elapsed0.024秒（rank計算はrootも
    全global oriented1,381,800でrank175・kernel dim175独立確認）。
  - **F3,F5,F13,F257**：unoriented1030 pairs（oriented2060 represented）を
    row-echelon。各primeで**rank175=kernel dim175、full span true**、
    unoriented pair1029で既に175到達。9.7秒。
  - **Q**：modular rank175 attainment⇒Q上も同じ175 minorがnonzero⇒
    span_Q exchange vectors rank≥175。Kernel_Q N dim=400−225=175だから
    **rank_Q exactly175＝full rational kernel**。
  従って任意のrational/integer trade vector（M z=0）はexchange trade vectorsの
  Q-linear combination。F2では`N1_C=2·1=0 mod2`なので全known10080 cover
  masksもkernelに属し、exchange span=full kernel故に全てF2 span内（rootも
  all10080 in span確認）。F3/F5/F13/F257でもkernel全体と一致。
  
  **(3) F7例外：exchange span rank140・kernel内codim35**
  F7はincidence kernel dim175だが、fixedS0 partnerだけではrankが伸びず、
  workerが**全1176 spreads unordered pairs690,900（oriented1,381,800 vectors）**
  をstream検査。最初5000 pairsのscalar row-echelon basis rank**140**
  （checkpoints100→72,250→114,500→133,1000→139,1029→140,以降2000/3000/5000も140）。
  全690,900 pairsをRREF basisへreduceし残差非零row **0**。故に
  **rank_F7 exchange span exactly140**、full kernel175に足りず
  **codimension35**。Exact integer trade checks48件。26.9秒。
  Float BLAS residual integrality maxabs714は注意書きで、zero residual判定/整数
  検算記録あり；exact rank lower140, upper residualallzeroで140。
  **F7 dual witnessとknown/tracked lattice分離**：saved RREF140×400に対する
  null functional `w∈F7^400`を構成。Support size**25**、free column27、
  all exchange basis `B w=0 mod7`、tracked K3430 D row0（entries +1:77,−1:77,
  0:246）に対し `w·D_row0≡4 mod7`。Tracked known10080 masksのmask0との
  differences10080件をreduce：**10079/10080がexchange F7 span外**
  （差0の自明1件のみin）。Tracked K3430 D rows1620件もF7 rank175だが
  **1620/1620全てexchange F7 span外**。Float rounding error known/Dとも0。
  これはexchange vectorsがF7でknown cover-difference latticeやtracked saturated
  lattice rows全体をspanしない明示dual certificate。
  Dual w support25の非零列はvalues `[3,6,5,4,3,2,1,0,4,1,5,2,6,3,0,1,2,3,4,5,6,0,6,5,4,3,2,1]`
  （先頭列0..27のうち列7,14,21,28..等0；summary.jsonに全25 pairs）。
  全tracked spread Uで`w·1_U≡3 mod7`、全exchange vectorsは差なので`w·v=3−3=0`。
  `w·D[0]≡4≠0`。Known diffs F2/F3/F5では全てexchange span内（known diffs
  自体のrankは各91）、F13/F257/Qはfull kernel spanから従う。
  
  **(4) 意味・限界**
  DeepSeek round33#1「general line-trade circuits / kernel span」のcheap first
  step。Exchange tradesはrestricted modelの全trades（K3553）だが、その線形spanは
  characteristic≠7の検査fieldではambient trade kernelを完全生成、F7では
  35次元欠落しknown diffs10079/10080・tracked D rows1620/1620を分離する
  dual wが存在する特徴依存obstructionを示す。更に整数sublattice
  `L_ex=row_Z(V_ex)`はrank175、`K_Z=ker_Z(N)`にstrict包含。**Round35でexact
  index/SNFを確定**：1175×400 integer generator
  `R[i]=1_{spread i+1}−1_{spread0}`（rowsが全exchange differences L_exを生成、
  `N R^T=0`,rank mod1000003=175⇒rank_Q175）。`d=gcd(all175 minors of R)`は
  `|tors(Z^400/L_ex)|=[K_Z:L_ex]`（K_Z primitive）。Explicit sampled175-minorの
  GMP Bareiss exact determinant
  `Δ=−177351916805817681374485757301340217669878940953500`
  `=−2²·3²·5³·7³⁵·13·119993·66694912729`。故`d|Δ`、
  `v7(d)≤35`、他prime候補は2,3,5,13,119993,66694912729に限定。
  Full Rのexact modular ranks：q=7→**140**、q=2,3,5,13,119993,66694912729
  （and1000003）→**175**。他primeはdを割らず、rank mod7=140は
  最低35個のSmith factorsが7で割れる⇒`v7(d)≥35`、上界と合わせ`v7(d)=35`、
  **d=7^35=378818692265664781682717625943** exactly。
  Exactly35 factors divisible7で7-valuations合計35⇒各7、残り140は7と互いに素で
  積が7^35を割る⇒各1。**Rのnonzero Smith invariants=`1×140,7×35`（zero225）、
  `K_Z/L_ex≅(Z/7)^35`、`7·K_Z⊆L_ex`**。Corroboration random12 minors v7∈{35,36}
  （11 at35,1 at36）gcd2·7^35；first greedy minorは7^70で上界改善が必要だった。
  よってtracked K3430 D[0]は**exchange tradesの整数線形結合で表せないexplicit
  integer trade**。ただしD[0]は既知tracked tradeで新規trade/circuitではない。
  これは**linear/lattice spanの話**であり、arbitrary integer tradeがexchangeの
  非負/conformal整数結合で書けること、新しいcoverの存在、F7 dual invariantが
  cover構成を妨げることは主張しない。Rational span fullはZ-lattice equalityや
  非負coneを意味しない。
  F11等未検査、F7 rank140のdual構造/fingerprintはK3560で展開。
  Tracked `w37-kernel-circuits-round33-20261227`results/scripts/README/REPORT、
  round35 exact lattice certificate `w37-snf-lattice-round35-20261227`。
---

## 要約

AI提案のkernel span probeを実行しました。Incidence Nはrank225・kernel dim175
（many primes＋SVD）。Spread-exchange trade vectors `z=1_R−1_A=1_U−1_V`は
fixedS0 partner exchangeだけでも **F2・F3・F5・F13・F257でrank175=full kernel**、
Q上もrank175でfull rational kernelを張ります。F2ではknown10080 masksも全て
kernel内なのでexchange vectorsのF2 spanに含まれます。一方**F7では全690,900
spread pairsをstreamしてもspan rank exactly140**、kernel内codim35という
特徴依存の欠落を示しました。Round35で整数latticeも完全確定：
**`[K_Z:L_ex]=7^35` exactly、`K_Z/L_ex≅(Z/7)^35`、nonzero Smith invariants
`1^140,7^35`（zero225）、`7·K_Z⊆L_ex`**。F7 fingerprint/dual構造はK3560で展開。
これは線形span/rank/latticeの計算であり、整数非負生成・
新circuit/trade/coverの発見やF7 invariantによるcover非存在を主張しません。
