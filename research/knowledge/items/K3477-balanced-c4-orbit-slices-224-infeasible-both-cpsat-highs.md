---
id: K3477
title: "Semiregular-balanced C4 sliceも完全負: 明示point-semireg projective order4 8元素（points4^100、lines2^4 4^98）各98 size4 orbitsから1本×98＋short pool8本から2本の全28 choices = 224/224 CP-SAT INFEASIBLE（max2.511秒）・独立HiGHS MILPも224/224 INFEASIBLE。各元素で既知10080 balanced0/10080（old1428も0）・deviant long orbits最小29–38。C4の新規候補なし"
kind: computation
status: computed
topics: [geometry, verification, search-methods]
aliases:
- all224 C4 balanced slice cases infeasible in both CP-SAT and HiGHS
- known10080 covers none balanced across eight order4 elements
- eight semiregular order4 elements points4^100 lines2^4 4^98
relations:
- type: related
  target: K3474
  note: "round19 C8 balanced slice 140負・known balanced0に続くround21 C4版。8明示order4元素で224負・cross-solver一致。両sliceとも既知censusと交わらず新explicit候補0"
- type: related
  target: K3446
  note: "既知対称2cover10080のcalibrationは各C4元素でbalanced0。もしC4 balanced解があれば新規explicitだったが全負。非対称2cover非存在は意味しない"
- type: related
  target: K3476
  note: "同じround21の独立進展: a20 nonpartial compact350負。balanced C4負は新2cover非存在を意味しない"
artifacts:
- path: research/experiments/w37-balanced-c4-round21-20261227/README.md
  role: source
  note: "C4 balanced完全負の要約:8元素type、224/224両solver、calibration0、short geometry"
- path: research/experiments/w37-balanced-c4-round21-20261227/REPORT.md
  role: source
  note: "詳細報告: 明示行列検算、orbit構造、weight histogram、CP-SAT/HiGHS per-case、限界"
- path: research/experiments/w37-balanced-c4-round21-20261227/output/results_summary.json
  role: certificate
  note: "全8元素×28=224両solver集計、calibration0/10080 each、old1428 0、dev counts、sha manifest"
- path: research/experiments/w37-balanced-c4-round21-20261227/output/elements_verified.json
  role: certificate
  note: "8 explicit order4 matrices検算: point4^100,line2^4 4^98,orbits一致"
- path: research/experiments/w37-balanced-c4-round21-20261227/output/calibration.json
  role: certificate
  note: "各元素known10080 balanced_all_98_long_weights_equal_1=0、deviant long orbits hist、weight patterns"
- path: research/experiments/w37-balanced-c4-round21-20261227/output/c4_e0_direct_results.json
  role: certificate
  note: "element0全28 choices CP-SAT INFEASIBLE。e1..e7各同dir28 INF"
- path: research/experiments/w37-balanced-c4-round21-20261227/output/crosscheck_milp_e0.json
  role: certificate
  note: "element0独立HiGHS MILP28/28 INFEASIBLE。e1..e7も各28/28 crosscheck"
- path: research/experiments/w37-balanced-c4-round21-20261227/output/sha256_manifest.txt
  role: log
  note: "27 output artifacts hash manifest、mismatch0"
- path: research/experiments/w37-balanced-c4-round21-20261227/src/solve_c4.py
  role: solver
  note: "C4 balanced CP-SAT:392 long binaries,98 orbit sum1,400 point residual=2−shortload"
- path: research/experiments/w37-balanced-c4-round21-20261227/src/crosscheck_milp.py
  role: solver
  note: "独立SciPy milp/HiGHS crosscheck"
- path: research/experiments/w37-balanced-c4-round21-20261227/src/verify_elements_and_calibrate.py
  role: verifier
  note: "order4 element orbit再計算・known10080 weights calibration"
scope: "8個の明示point-semireg projective order4元素（全てpoints4^100,lines2^4 4^98）各実際の28 short choicesのbalanced sliceのみ。未標本/別type order4元素や非balanced重み選択は対象外。全候補0でprofile/Aut/orbit解析なし。新2cover・非対称2cover・固定Y0非存在の証明ではない。DRATなし。"
evidence: |
  **(1) 明示order4元素の再検算とshort geometry**
  Round19 `order4_elements.json`の8明示行列を再計算。全8/8で
  400点上 **4^100**（100 orbits size4）、400直線上 **2^4 4^98**
  （98 size4 orbits=392 long lines、4 size2 orbits=8 short lines）。
  Round19要約の「1^8 4^98もあり得る」はartifact実態には無く全件2^4 4^98。
  CP-SAT choicesはC(8,2)=**28 per element**（16 short lineではなく8）。
  各元素の8 short linesはpairwise skewで64点=16 full point orbitsを覆う。
  従ってどのshort pairでもlong linesへのresidual loadは16点で1、384点で2。
  全short choicesが残差非負でbound pruning0。

  **(2) 既知10080 calibration: 各元素balanced0**
  tracked known orbit全10,080 masksを各元素の98 size4 orbitsで重み付け。
  98 orbit weightsが全て1（long98本）でshort寄与2本が補うbalanced条件は
  **8元素すべてで0/10080**、old1428 subsetも0/1428。
  Deviant long orbits数（weight≠1）の範囲は元素別に最小29–38・最大76–98、
  distinct weight-multiset patternsは783–1816/element。全histogram保存。
  Round19 C8と同様、C4 balanced sliceは既知censusと交わらない新規領域。

  **(3) C4 balanced CP-SAT: 224/224 INFEASIBLE**
  各長orbit4本からちょうど1本選択、98 orbit sum=1、short pool8本から2本固定。
  392 binary long lines、98 cardinality等式、400点load等式（short寄与を引いた
  residual）。8元素×28 choices=224 cases。
  - **224/224 INFEASIBLE、0 FEASIBLE、0 UNKNOWN/timeout、0 solutions**
  - per-case wall **0.149–2.511秒**、15秒limit未到達、main symbreakなし。
  - element別driver elapsed: e0 21.6,e1 66.19,e2 45.78,e3 37.47,e4 95.66,
    e5 99.01,e6 85.98,e7 31.9秒（round19/21 shared load）。

  **(4) 独立HiGHS MILP: 224/224 INFEASIBLE**
  同じ224 casesをSciPy `milp`/HiGHSで独立encode。
  **224/224 INFEASIBLE（SciPy status2）**、feasible0/timeout0。
  Round19はe0のみだったがround21でe0–e7全件crosscheck完了。
  両solver stackが全224で一致。出力manifest27 artifacts hash mismatch0。

  **(5) 限界**
  8 explicit elementsはround19 random sampleの全保存分。point type4^100・
  line type2^4 4^98が全件だったが、この型の全order4元素/全共役類を網羅した
  分類ではない。balanced重み条件はt-invarianceでなく、非balanced選択や
  別隠れ対称性解を排除しない。feasible0なので新profile/Aut/orbit候補なし。
  新2cover・非対称2cover・固定Y0非存在の証明ではない。DRATなし。
  tracked `w37-balanced-c4-round21-20261227`6.46MB scripts/output/calibration/
  224 CP+MILP results/reports。
---

## 要約

Round19で未実行だったC4 balanced sliceを完了しました。8個の明示order4元素は
全てpoints4^100・lines2^4 4^98で、各98 long orbitsから1本＋short pool8本から2本。
全8元素で既知10080のbalanced coverは0（old1428も0、deviant long orbits最小29–38）。
CP-SATは **224/224 INFEASIBLE**（最大2.511秒）、独立HiGHS MILPも
**224/224 INFEASIBLE**で完全一致しました。C8と合わせbalanced C8/C4 sliceは
既知census外の新規領域でしたが有効解はなく、新profile・非対称2cover候補は
得られていません。8明示元素のsliceに限られ、新2cover非存在の証明ではありません。
