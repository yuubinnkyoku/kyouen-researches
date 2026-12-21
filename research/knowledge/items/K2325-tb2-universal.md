id: K2325
title: "定理（TB2族の記号証明）: K2319/K2320でCOMPUTEDだった **TB2(B)=(0,0),(1,1)^(B-1),(1,2),(1,3)**（B≥1、m=2B+2、状態 (-1,B)∪(B+3,4m−1)∪{4m+2}、B=0は(0,0),(1,1),(1,3)でm=2）の到達可能性・状態式・inc閉形式 **m²/2+15m+4** が全称的にPROVED。TB2が証明済みwitnessになったことで、残余67会計の「2（TB2小m）」側と「17会計のTB2 2」側の両方が証明済みとなり、残るcomputed schemaは**TB1\*(w,p)とDZ(w,p)のみ**。構造: seed(0,0)で seedA=(-1,−1)∪(1,m−2)∪(m,4m)、(1,1)をt回でループ不変式 S(t)=(-1,t−1)∪(t+1,m−t−2)∪(m−t,4m)（block1が両端から縮み、{x−1}はblock0へ、{y+1}はblock2へmerge、gap 2と2、domain m≥2t+5でpre/post block1生存）。t=B−1（m=2B+2）で(1,2)（x=B、y=4m）→ (-1,B−1)∪(B+1,B+1)∪(B+3,4m−1)∪{4m+1}、最終(1,3)（x=B+1、y=4m+1）で両singleton死滅・{B}がblock0へmerge・{4m+2}誕生→公開TB2状態。B=0（m=2）は退化2ブロックseed（block0がseedで死滅）の具象証明。inc内訳: seed 2m + Σ_{t=0}^{B−2}(2m−4t−4) + (7m+4) + (7m+4) = m²/2+15m+4（norm_state(tb2_state)−NORM_Wの多項式恒等式として機械検証）。検証: l3_tb2.py TB2_OK checks=16（U1補題4本: seed/loop/step12/step13、U2 seam 7（B∈{1,2,3,4,5,10}のfinal==tb2_state+B=0具象）、U3 inc恒等式、U4 domain含意（loop域t=0..B−2がm≥2t+5をslack 1で満たす）、U5具象リプレイB=0..60 61ケース0 bad+inc grid 61ケース0 bad）、2回実行byte-identical"
kind: theorem
status: proved
date: 2026-12-14
topics: [s0-parabola-moment-curve, grammar-family, symbolic-proof, reachability, oracle-complete, inc-closed-form, tb2, residue67-closure]
aliases: [tb2-universal, tb2-loop-invariant, residue67-tb2-side]
relations:
  - type: extends
    target: K2319
    note: "K2319のschema fit+replay（COMPUTED）を全称記号証明に昇格。"
  - type: extends
    target: K2320
    note: "K2320のTB2状態式(-1,B)∪(B+3,4m−1)∪{4m+2}への到達が証明され、inc閉形式m²/2+15m+4が多項式恒等式として確定。残余67会計の「2（TB2小m）」側と「17会計のTB2 2」側の両方が証明済みwitnessに。残るcomputed schemaはTB1*(w,p)とDZ(w,p)のみ。"
  - type: extends
    target: K2318
    note: "pair_push_family.pyのMP/Dom/Oracle/sym_apply_poly機構を再利用。分数係数は対角代入t=m/2−2（B=m/2−1）のみで、m偶数上で全ブロック境界は整数。"
artifacts:
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-tb2-universal-1130z-20261214/scripts/l3_tb2.py
    role: verifier
    note: "TB2族証明スクリプト（TB2_OK checks=16、2回実行byte-identical）。U1: seed/loop(1,1)/step12(1,2)/step13(1,3)補題（全ステップvalid・sym_apply精確・inc≥4・oracle決定domain）。U2: seam 7。U3: inc恒等式m²/2+15m+4。U4: domain含意。U5: B=0..60リプレイ61ケース+inc grid 61ケース 0 bad。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-tb2-universal-1130z-20261214/README.md
    role: document
    note: "証明構造・検証状況・依存キットpin（0930z pair_push_family/q20_extract、1000z l3_master）。"
