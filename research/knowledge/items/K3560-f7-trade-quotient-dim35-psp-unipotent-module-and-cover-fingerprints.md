---
id: K3560
title: "Exchange span EのF7商K/E（dim35）のPSp(4,7)加群とdual fingerprints: E rank140⊂K=kerN dim175⊂E⊥dim260、rowspace(N)=K⊥ dim225、E⊥=K+K⊥、E=K∩K⊥=rad(K) totally isotropic。全w∈E⊥は全tracked spreads上constant（c rank1,kernel259）、w25はK⊥非liftでsupport158のlift部分とD成分に分解。PSp五generatorsはK/E上order7 unipotent trace0・Jordan partition {5¹,4²,3³,2⁴,1⁵}、invariants/coinvariants/dual invariants0、cyclic vectors全35、生成algebra=M35(F7) dim1225。D座標fingerprint35はliteral10080全10080・orbit39000 distinct38996で各集合内injective、K3550三件は既知collectionと別fingerprint。K3430 D rows1620 distinct nonzero classesがspan35、known diffs span19でclass overlap0（round35: K3558 new30件も30/30 distinct・既知sampleとhit0）"
kind: computation
status: computed
topics: [geometry, verification, search-methods]
aliases:
- F7 trade quotient dim35 PSp unipotent module Jordan 5+4^2+3^3+2^4+1^5
- F7 dual fingerprints 35 separate known10080 and orbit39000
- exchange span dual constant on spreads
relations:
- type: depends_on
  target: K3555
  note: "E exchange span rank140 overF7, K=kerN rank175, quotient dim35 and dual E⊥/imN^T dim35. This item explicitly identifies module action, dual fingerprints, w25 decomposition"
- type: related
  target: K3554
  note: "PSp(4,7) five generators same as K3554; quotient K/E module dim35 is characteristic7 modular representation not seen in rational span full"
- type: related
  target: K3550
  note: "K3550 A1-A3 fingerprints distinct from sampled known literals/orbit39000 values, but all are known-orbit transports by spwalk; fingerprint distinguishes sampled sets not orbit membership"
- type: related
  target: K3566
  note: "Round36 known union comprises six disjoint PSp orbits total103,723,200 covers; fingerprints of sampled/known covers inject sampled sets only, known membership positive incl O4/O6 larger orbits"
artifacts:
- path: research/experiments/w37-f7-module-round34-20261227/results/dual_fingerprints.json
  role: certificate
  note: "Dims E140,K175,Eperp260,rowN225,quotient35; constant map c rank1 kernel259; w25 decomposition rlift support158 in imNT xsum3 constantpart6; w25 hist known/orbit/K3550; fingerprint injectivity counts; D rows/known diff classes"
- path: research/experiments/w37-f7-module-round34-20261227/results/psp_quotient.json
  role: certificate
  note: "Five quotient matrices35×35, all preserveE; each generator order7 trace0 ranks M-I 20,10,4,1,0; Jordan partition5:1,4:2,3:3,2:4,1:5; invariants0 coinvariants0 dualinvariants0; cyclic all35; generated algebra rank1225 fullM35"
- path: research/experiments/w37-f7-module-round34-20261227/results/bases_f7.npz
  role: data
  note: "Saved E K Eperp complementD bases and matrices overF7 for reproduction"
- path: research/experiments/w37-f7-module-round34-20261227/scripts/01_dual_fingerprints.py
  role: verifier
  note: "Exact F7 Gaussian RREF/nullspace; dual dims, constant maps, lift test, w25 decomposition,35 fingerprints on covers, class ranks"
- path: research/experiments/w37-f7-module-round34-20261227/scripts/02_psp_quotient.py
  role: verifier
  note: "Induced quotient matrices of five transvections, order/traces/Jordan ranks, invariants, cyclic spans, algebra dimension"
- path: research/experiments/w37-f7-module-round34-20261227/results/01_run.log
  role: log
  note: "Run stdout of dual/fingerprint computation ~26.6s"
- path: research/experiments/w37-f7-module-round34-20261227/results/02_run.log
  role: log
  note: "Run stdout of PSp quotient module computation"
- path: research/experiments/w37-f7-module-round34-20261227/README.md
  role: source
  note: "Worker final summary exact dims/module/fingerprints and limits"
- path: research/experiments/w37-f7-module-round34-20261227/REPORT.md
  role: source
  note: "Detailed report of F7 linear algebra/module/fingerprint computations and scope"

- path: research/experiments/w37-snf-lattice-round35-20261227/results/c52_f7_fingerprints.json
  role: certificate
  note: "Round35 extends F7^35 fingerprints to K3558 30 outside-sampled transports:30/30 distinct,0 hits literal10080/orbit39000/K3550 fingerprint sets or mask sets; w25 values hist{0:6,1:7,2:3,3:1,4:4,5:4,6:5}; combined known+orbit49069, +K3550 three=49072, +new30 all distinct sets"
- path: research/experiments/w37-snf-lattice-round35-20261227/scripts/01_fingerprints_c52.py
  role: verifier
  note: "Recomputes tracked F7 basis fingerprints and validates30 candidate masks size100/loads2"

scope: "Exact F7 linear algebra and computed matrices on line-coefficient space V=F7^400, E exchange span, K=kerN, dual E⊥. Fingerprints distinguish every cover in sampled sets literal10080/orbit39000 occurrences and K3550 three; not global injectivity theorem or orbit-membership classifier. Quotient module results from five generating transvections; full algebra=M35 proves irreducibility overF7, cyclic full samples not every vector exhaustive. No new trade/cover/SNF; fixedY0 open."
evidence: |
  **(1) F7 dimensions and constant functionals**
  Tracked round33 RREF basis/incidence N再読込、**exact F7 RREFによる最終結果**
  （workerの初期runは一部span-union dimsをreal matrix_rankで計算し誤り、
  final dual_fingerprints.jsonが全RREF値で上書き。下記はfinal SHA
  B33E1E2E…の正本値。初期のE∩E⊥=0/E+E⊥=400等は撤回済み）。
  ```
    ambient V=F7^400                  dim400
    E=exchange span                   dim140
    K=ker_F7 N                        dim175   （E⊂K）
    im N^T=K^⊥=rowspace N             dim225
    E^⊥=K⊕? K+K^⊥                     dim260
    quotient K/E                      dim35
    dual E^⊥/im N^T                   dim35
  ```
  **Exact structure：`E⊂K⊂E⊥`、`E⊂K⊥=rowspaceN`、`E⊥=K+K⊥`。
  `K⊥⊂E⊥`。`K∩K⊥=E=rad(K)` dim140、`E⊥∩K=K` dim175、
  `E∩E⊥=E` dim140、`E+E⊥=E⊥` dim260、`K+E⊥=E⊥` dim260、
  `K+rowspaceN=E⊥` dim260。Eはstandard dotでtotally isotropic
  （`B B^T=0 mod7`）、EはKに直交。`K∩rowspaceN=E`、E=Kのradical。
  K/EとE⊥/K⊥はcanonical dual。**
  任意w∈E⊥について全tracked spread Uで`w·1_U`はconstant
  （Eがspread differences全体を張る為）。map `c:E⊥→F7,w↦w·1_U`は
  **rank1・kernel dim259**。E⊥の260 basis中227個nonzero c、distribution
  `{0:33,1:47,2:40,3:42,4:30,5:38,6:30}`。imN^Tのbasisでは`c=Σx`、
  rowspace側57/225 nonzero。Complement D basis dim35ではc値全0
  （spreads上消える35 duals）。
  w25のconstant `c(w25)=3`。Dual lift test：`w∈imN^T=rowspaceN`必要十分。
  **w25∉imN^T**。E⊥ basis260中21個・D basis35中0個がimN^T。
  w25分解：`w25 = Σ coeff_i D_i + rlift`、coeff35 coords、
  rlift∈imN^T support158、x_lift sum mod7=3。任意2cover Cで
  `w25·1_C = coeff·F(C) + 2·3 = coeff·F(C)+6 mod7`。
  
  **(2) 35 fingerprints on covers**
  `D_rref`35 dual rows; cover Cのfingerprint `F(C)=D_rref·1_C∈F7^35`。
  - literal known10080 occurrences：**10080 distinct fingerprints**（全mask distinct）。
  - orbit39000 occurrences：**38996 distinct**（mask distinct数と一致）。
    Orbit39000∩known set7、outside-known38989。
  - K3550 A1,A2,A3：3 distinct fingerprints、known/orbit sampleいずれにも不在。
    （但しspwalkで既知orbit transportと既に判明。Fingerprint35はsampled
    集合を分離するがorbit membership完全分類子ではない。）
  - **Round35 extension**：K3558のoutside-sampled known-orbit transports30件も
    fingerprints **30/30 distinct**、literal10080/orbit39000/K3550の何れの
    fingerprint集合・mask集合にもhit0。30件のw25値hist
    `{0:6,1:7,2:3,3:1,4:4,5:4,6:5}`。Known∪orbit distinct49069、＋K3550 three
    49072、＋new30でそれらと別fingerprint。Finite sampled set分離の拡張。
  - w25単独の`w25·1_C` mod7分布：
    literal10080 `{0:1420,1:1492,2:1423,3:1423,4:1492,5:1420,6:1410}`、
    orbit39000 `{0:5468,1:5691,2:5717,3:5521,4:5635,5:5602,6:5366}`、
    K3550 A1,A2,A3 `[1,3,4]`。全値を取りほぼ均等で、非lift性と整合。
    Orbit39000 B-fixed/literal7件のw値 `{2:1,3:2,4:1,5:3}`。
  - Known10080 differences relative mask0：zero quotient classは差0のみ、
    nonzero classes10079 distinct（10080 masks distinctと一致）、
    w25 diff値 hist `{0:1423,1:1492,2:1420,3:1410,4:1420,5:1492,6:1423}`。
    Orbit39000 diffs distinct38996、zero1。Fingerprint image rank35。
  - Tracked K3430 D rows1620：quotient classes1620 distinct、zero0、
    image rank35、w25 nonzero rows1374/zero246。Known differences classesと
    K3430 D classes **overlap0**。Coordinate support size hist21..35。
    **Full35 fingerprintsは1620 D rows全て分離**。Known differences10080 classes
    （10079 nonzero+zero1）はspan rank **19**のみ、D rows span35、union span35。
    Orbit39000 diffsは38996 distinct（zero1）・span35。W25単独ではD rows
    collision最大246、35 coordsで全分離。
  
  **(3) PSp(4,7) quotient module K/E dim35**
  Five transvection line permutations induce exact35×35 matrices on K/E
  （all generators preserveE確認）。全5 generators：
  - quotient上 **order7**、trace mod7=**0**（unipotent）。
  - `M−I` rank20、powers ranks `20,10,4,1,0,0,0`。
  - eigenvalue1のJordan block sizes：
    **`1×5, 2×4, 3×3, 4×2, 5×1`**（partition `{5:1,4:2,3:3,2:4,1:5}`）、
    合計5+8+9+8+5=35、nilpotency index5。
  - Invariants `dim V^G=0`、coinvariants `dim V_G=0`、dual invariants0。
  - Cyclic submodule：standard basis全35 vectors・random各5/20/100本・
    structured ones/K3430_D first20/known diffs first20、全てspan dim**35**
    （sampled cyclic vectors full、全vector網羅ではない）。
  - Five matrices generateするunital F7-algebra rank **1225=35²=M35(F7)**
    をrandom group words1378個のspanで到達（`full_matrix_algebra_proved`）。
    これはquotient moduleが既約（nontrivial invariant submoduleなし）で
    End_F7(V)全体を生成する強いcomputational証拠。Absolute irreducibility
    の用語はfield extension未計算のため避け、F7上full matrix algebraと記載。
  
  **(4) 意味・限界**
  K3555のF7 rank欠落codim35は単なる偶然でなく、PSp(4,7)のcharacteristic7
  unipotent module dim35（Jordan型5,4²,3³,2⁴,1⁵、full End algebra）として
  構造化。Dual側は35次元fingerprintでsampled known covers全てを分離し、
  w25はconstant part6+35 fingerprint成分に分解。整数lattice SNF/indexは
  未計算のまま。Fingerprintは有限sample上のdistinct性でglobal injectivityや
  newcover非存在/構成の証拠でない。K3550三件がfingerprint上sample外でも
  known orbitに属するため、fingerprintはorbit membership判定に不十分。
  New trade/coverは得ていない。Exact F7 computation、Lean formal proofなし。
  Tracked `w37-f7-module-round34-20261227`results(bases,dual,quotient,logs)/
  scripts/README/REPORT。
---

## 要約

F7特異性をPSp(4,7)加群として構造化しました。`E` exchange span dim140⊂
`K=kerN` dim175、dual `E⊥` dim260⊃`imN^T` dim225、商はdim35。
全`w∈E⊥`は全spreads上constant（c rank1, kernel259）。w25は`imN^T`に
liftせず、support158のlift部分とD成分に分解され、任意2coverで
`w25·C=coeff·F(C)+6`。D座標の**35 fingerprint**はliteral10080全10080件・
orbit39000の38996 distinct occurrencesを各集合内で全件分離、K3550三件も
sample既知と別fingerprintでした（orbit membership判定ではない）。
Five transvectionsのK/E上作用は全てorder7 unipotent trace0、Jordan型
`{5¹,4²,3³,2⁴,1⁵}`、invariants/coinvariants/dual invariants0、sampled
cyclic vectors全35、生成algebraはdim1225=M35(F7) full End。F7 codim35が
characteristic7の既約unipotent moduleであることを明示しました。
新cover/trade構成やSNF/lattice equalityは未主張・未計算です。
