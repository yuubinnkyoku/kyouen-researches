---
id: K3481
title: "2-coverのexact eigenspace/lattice同値とB-anti 84次元方向: 直線交差srg(400,56,6,8) HのE_-8=ker(H+8I)=ker(N)=ker(N^T N)、Nw=0⇔load全2、w=4s−1∈{−1,3}・norm²1200。既知10080全件exact Nw=0/Hw=−8w検証、mod2 rank(A)=50・mod7=141で既知差分spanは全mod・実でrank91。疑似involution Bのminus eigenspace84次元に既知10080のspanはzero。Round24 reduced系M0 rank112/null84・K rank113/null91を計算、非B-fixed候補k82を発見したがSp walkがstep34,540でknown1428へ命中し既知orbit transportと判明（e≠0はliteral B-fixed10080外の必要条件だがSp orbit外の十分条件でない）"
kind: computation
status: computed
topics: [geometry, verification, search-methods]
aliases:
- 2covers are exactly ternary {-1,3} norm1200 vectors in E_-8 of line intersection srg
- known10080 W span entire 91-dim B-plus eigenspace, 84-dim B-minus unseen
- reduced 196-variable signed system on B-orbits for new covers
relations:
- type: related
  target: K3446
  note: "既知全2coverはB-fixed census/既知pseudo orbit。本項は既知WがB-plus E_+91次元を完全spanし、未知候補はB-anti E_-84次元成分e≠0を必ず持つことを明示。K3446分類と整合する新代数分解"
- type: related
  target: K3458
  note: "CEGAR等で見つけた新explicit318件は全て既知orbit/B-fixed。それらはE_-成分0。非対称新coverはE_-84次元方向の探索対象という別の見方を提示"
- type: related
  target: K3479
  note: "quadrics tangent slice候補0の後、対称性の代数的分解に基づく新探索系。新cover発見・非存在証明はまだない"
artifacts:
- path: research/experiments/w37-eigen-round23-20261227/REPORT.md
  role: source
  note: "詳細報告: srg spectrum、N^TN=H+8I、E=7/8||w_6||²、known10080 exact検証、modp ranks、B split E_+91/E_-84、reduced signed system、limits"
- path: research/experiments/w37-eigen-round23-20261227/results.json
  role: certificate
  note: "集約: H/N/A spectrum/rank、known10080_verified全true、modular_ranks、B_split rank91/proj max1.5e-14、reduced formulation、not_done"
- path: research/experiments/w37-eigen-round23-20261227/out/01_spectral.json
  role: certificate
  note: "H srg関係/spectrum/projector rank175、known10080 exact Nw0/Hw-8w/norm1200/inner product検証"
- path: research/experiments/w37-eigen-round23-20261227/out/02_modp_ranks.json
  role: certificate
  note: "p=2,3,5,7,11,13,17,19,23,31等 rankN225、rankA p2=50 null350,p7=141 null259,他225、rankDiffR91"
- path: research/experiments/w37-eigen-round23-20261227/out/03_B_eigenspace.json
  role: certificate
  note: "explicit B matrix/involution、line cycles1^8 2^196、E+dim91/E−84、known W span91 projection minus≤1.5e-14"
- path: research/experiments/w37-eigen-round23-20261227/01_spectral_verify.py
  role: verifier
  note: "H,N,A spectrum/srg/known10080 Hw=-8w exact int検証"
- path: research/experiments/w37-eigen-round23-20261227/02_modp_ranks.py
  role: verifier
  note: "mod primes rank N/A/差分行列"
- path: research/experiments/w37-eigen-round23-20261227/03_B_eigenspace_rank.py
  role: verifier
  note: "B作用の直線/点permutation、E±次元・射影・known span階数"
- path: research/experiments/w37-bminus-round24-20261227/ROOT_MEMBERSHIP_CORRECTION.md
  role: verifier
  note: "Round24 candidate root独立検証: loads2/100lines、nonBfixed k82(e±1:82)、graphAut4 complete、Sp transvection walkがstep34540でliteral known1428命中→known-orbit transport。非Bfixedは新orbitの証拠でない"
- path: research/experiments/w37-bminus-round24-20261227/out/ranks.json
  role: certificate
  note: "reduced M0(200×196) real/modular rank112/null84、K(200×204) rank113/null91; E_-84/E_+91次元と一致"
- path: research/experiments/w37-bminus-round24-20261227/out/ternary_min_s1.json
  role: certificate
  note: "nonzero ternary e k24/k28 (M0e=0 exact) CP-SAT feasible incumbents bound9、lift可能性未検証。候補k82がlift実例"
- path: research/experiments/w37-bminus-round24-20261227/out/CANDIDATE_maxmix_fix2_s1.json
  role: data
  note: "valid nonBfixed known-orbit transport100 lines k82、CP-SAT direct maxmix elapsed72.1秒。新orbitではない"
- path: research/experiments/w37-bminus-round24-20261227/root_check/spwalk_candidate.tsv
  role: log
  note: "tracked spwalk2400 transvections、cap20M、hit known1428 at step34540、terminal literal maskもroot検証でknown1428に一致"
- path: research/experiments/w37-bminus-round24-20261227/root_check/lead-r24-candidate-aut.log
  role: log
  note: "root NetworkX exact line-graph Aut order4 complete: identity+3 each moved96/fixed4、elapsed95.23s。Aut1でない"
scope: "W(3,7)直線交差srgと点-直線incidenceのexact整数/有理/flat modp計算、既知10080の検証、explicit BによるE_-8のorthogonal91+84分解。Round24でreduced M0/K rankと非zero ternary e incumbents k24/k28を計算、direct CPがnonBfixed k82 coverを返したがSp walkでknown1428へstep34540命中し既知orbit transportと確定。no new-orbit/new-profile/asymmetric discovery、no nonexistence proof。非Bfixed=literal B-fixed10080外だがknown Sp orbit内のtransportを多く含む。Full SNF/p-adic valuations・Z-basis/LLL/min-support certificationなし。"
evidence: |
  **(1) 強正則グラフとincidence作用素**
  W(3,7) line-side 400直線。Hは交差adjacency（対角0）、
  `H=srg(400,56,6,8)`、`H²=48I+8J−2H`、spectrum `56^1,6^224,(−8)^175`。
  Nを点×直線incidence 0/1 400×400とすると `N^T N=H+8I=:A`、
  spectrum A `64^1,14^224,0^175`、rank_R(N)=rank_R(A)=225。
  `A(A−14I)(A−64I)=0`、`ker_R(A)=ker_R(N)=E_−8`、
  integer kernel `L=E_−8∩Z^400=ker_Z(A)=ker_Z(N)` はsaturated primitive rank175。

  **(2) 2-coverのexact同値**
  100-line set sのindicator（0/1）、`w=4s−1`（S上3、外−1）。
  load `l=Ns`、`Nw=4(l−2⋅1)`。`e(S)=Σ_p C(l_p,2)`、
  energy `E=Σ_p(l_p−2)²=2e(S)−800`。
  厳密恒等式 `w^T A w=16E=14||w_6||²`（w_6=component in E_6）。
  よって `E=(7/8)||w_6||²≥0`、等号⇔
  `S is 2-cover ⇔ E=0 ⇔ e(S)=400(Hoffman bound達成) ⇔ Nw=0 ⇔ Aw=0 ⇔ Hw=−8w`。
  整数特徴付け: 2-coverは `w∈E_−8∩Z^400` かつ全座標`w_i∈{−1,3}`
  （同値に `w_i≡−1 mod4`, `||w||²=1200`, box。box+congruence+Nw=0でbinary s）。
  `wS·wT=16|S∩T|−400` sampled pair exact。
  Tracked known10080全件（distinct10080）についてint64 exactで
  `loads全2,Nw=0,Hw=−8w,entries∈{−1,3},norm²1200,sumw0`を検証。

  **(3) mod p ranksと既知spanの限界**
  ```
    p          rank_Fp(N)  rank_Fp(A)  nullityA  rank_Fp(known differences R)
    2          225         50          350       91
    3,5,11,13,17,19,23,31  225  225      175       91
    7          225         141         259       91
  ```
  rankNは全標本pで225。A=N^TNのp2 rank50は225非零Smith因子のうち175個が偶数、
  p7 rank141は84個が7で割れることと整合（full SNF/valuationは未計算）。
  既知差分 `R=S−S0` のrankは全標本mod pで91、実SVDでもrank91
  （singular gap158.39 vs2e-12）。既知差分は全整数格子Lをspanしない。

  **(4) BによるE_-8の91+84分解 — 未踏84次元**
  Tracked pseudo-involution Bを明示行列で再構成。Bはpoint側fixed0・200個の
  2-cycles、line側fixed8・196個の2-cycles。`PB N = N PB`、`PB H=H PB`、
  `PB²=PP²=I`。BはE_−8上orthogonalに作用し、
  **E_+ = +1 eigenspace dim91、E_- = −1 eigenspace dim84**。
  **全既知10080 WはB-fixed（known W⊂E_+）**。既知W spanも既知差分spanも
  ともにdimension91でE_+全体に一致し、E_-への射影最大絶対値 `1.496e-14`。
  従って既知pseudo orbit族はB-plus91次元を尽くすが、**84次元B-anti方向は
  既知censusから完全に未踏**。

  **(5) 新coverのreduced signed系**
  Cover sについて `e:=s−Bs=(w−Bw)/4`。
  eはL∩E_-に属し、B-line-pairのうちmixed pairのみ±1（純pair・8fixed linesは0）、
  `Be=−e`。k=#mixed B-line-pairsとすると `||e||²=2k`。
  `w_+= (w+Bw)/2=2(s+Bs)−1` はL∩E_+の整数ベクトル、
  `w=w_++2e` はorthogonal分解、`||w_+||²=1200−8k`、`||2e||²=8k`。
  k=0(e=0)はB-fixedで既知orbitに一致（K3446完全census）。
  **既知外の任意coverはk>0, e≠0を必ず持つ**。
  196個のB-line-pair三元変数 `x_P∈{−1,0,1}` と、400点equations Ne=0
  （B対称性で200独立signed point-pair equationsに還元）でeを直接探索可能。
  本roundはこの系のsolver/LLL/min-support/明示Z-basisを実行せず、新cover0・
  非存在証明なし。E_+がSp部分加群という主張もしていない。

  **(6) 限界・次課題**
  exact reformulationとknown族のB-plus完備性は検証済みだが、B-minus84次元の
  整数格子構造は未計算。Full SNF/valuations、saturated Z-basis of L,L_+,L_-、
  LLL/short-vector/min-support enumeration、196変数CP-SAT/SAT、または
  B-plusとB-minusの混成構成は今後の探索課題。新2cover発見・非存在・
  asymmetric1不存在はいずれも未証明。tracked `w37-eigen-round23-20261227`
  REPORT/results/scripts/out JSON。

  **(7) Round24追記: reduced系の探索と「非B-fixed≠新orbit」の実例**
  Worker bminus24がexplicit Bを再構成（固定直線[180,186,223,241,272,290,327,333]、
  196 line pairs、200 point pairs）しreduced matrixを作成。
  - M0は200×196 signed系（Ne=0）で実rank112・nullity84（E_-84と一致）。
    Kは200×204 B-invariant w_+系で実rank113・nullity91。複数mod primes
    (2,3,5,7,1,000,003等)でも同じrank。SVD gap M0 3.74 vs2.6e-15、
    K3.16 vs3.9e-15。
  - CP-SAT ternary minimization: nonzero e∈{-1,0,1}^196 with M0e=0が
    k24とk28でFEASIBLE（rootが保存M0,best_xでM0e=0・support24/28を再確認）、
    bound9で最小性未証明・lift未検証。K同様。
  - Direct CP-SAT `maxmix_fix2_s1`: 8workers、72.1秒でvalid cover candidate
    k=82 mixed pairs発見。Root独立検証:100 distinct lines、loads全2、line graph
    connected8-regular400edges。Fixed B: selected fixed4・mixed82・both7・
    neither107、size4+2×7+82=100。e=s−Bsは+1:82,−1:82,0:236でantisymmetric、
    w_+ norm²544=1200−8×82。Literal known10080およびY0とは別、Y0 overlap32。
  - **しかしSp membership**: Rootがtracked spwalk.c＋tracked orbit_search
    2400 transvections＋tracked known1428（pools.json.gz keyB）で独立walk。
    cap20M/seed180300/16threadsで **step34,540にknown1428へ命中**。
    Terminal 100-line maskもrootが再parseしliteral known1428と確認。
    よってcandidateはknown1428/known orbitのSp transport g(K)であり、
    新orbit・新profile・非対称発見ではない。
  - Abstract line-graph Autはroot NetworkX exact completeで**order4**
    （identity＋3非identity各moved96/fixed4、95.23s）。既知orbit transportsが
    持つconjugate pseudo-involution gBg^-1のselected linesへの制限とconsistent。
    Aut1/asymmetric witnessではない。Skew-CN histogramはknown H_A
    `{0:2356,1:1664,2:456,3:72,4:2}`と一致（profile H_A）。
  - **重要な教訓**: 固定Bに関する非B-fixed/e≠0はliteral B-fixed census10080の
    外であることを示すが、known Sp orbit全体の外であることを意味しない。
    Known cover Kをgeneric gでtransportしたD=g(K)は通常Dを固定しないBに対して
    nonB-fixedになる。Orbit membershipはknown targetへの正のwalk transportや
    orbit invariantで判定すべき。B-minus84次元は既知orbit transportsを含むため、
    それ自体は新orbitの十分証拠でない。新orbit/非対称候補は依然0。
  - Run status: maxmix初回callback TypeError~103秒、fix1 UNKNOWN45秒、
    fix2 FEASIBLE180秒incumbent k82 t72.1秒。PySAT初回encoding bugは破棄、
    修正版はverdictなし/hung。詳細tracked ROOT_MEMBERSHIP_CORRECTION.md/
    root_check/spwalk・Aut logs/out/ranks/ternary/candidate profiles。
---

## 要約

2-coverを直線交差グラフHの固有空間で厳密に特徴付けました。
`N^TN=H+8I`、2-cover⇔`Nw=0`⇔`Hw=−8w`⇔`w=4s−1∈{−1,3}^400∩E_−8, ||w||²=1200`。
既知10080全件でexact検証し、既知差分のspanは実・全標本mod pでrank91に留まり
全整数kernel格子L（rank175）を尽くしません。さらに明示疑似involution Bで
`E_−8=E_+^91⊕E_-^84`、**既知10080のspanはちょうどB-plus91次元全体**で、
**B-minus84次元は完全に未踏**と判明。既知外coverは必ず`e=s−Bs∈L∩E_-`非零を持ち、
196三元変数×200独立signed式の新reduced系に帰着します。Round24ではこの系の
rank/nullity（M0 rank112/null84、K rank113/null91）と非零ternary e解を計算し、
direct CPがnonBfixed k82 coverを実際に見つけましたが、Sp walkがstep34,540で
known1428へ命中し**既知orbitのtransport**と判明しました。抽象graphAut4・
profile H_Aも既知族と一致。非B-fixedはliteral B-fixed10080の外を意味しても
known Sp orbitの外を意味しない、という重要な識別例です。新orbit・非対称解・
非存在証明は得られていません。
