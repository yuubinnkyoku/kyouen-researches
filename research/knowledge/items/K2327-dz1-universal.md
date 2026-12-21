id: K2327
title: "命題（DZ族q=1スライスの全称記号証明）: K2319/K2320でCOMPUTEDだった **DZ(w,p)=(0,0),(0,1)^p,[(1,1),(1,2)^p]^(w-1),(1,1)** のq=1スライス（w≥1, p≥1、対角線 m*=w(p+2)+2、状態 [−(p+1),w−p−2]∪{w−1}∪[w+2,4m]）の到達可能性・状態式・inc閉形式が全称的にPROVED。q=0スライス（m=w(p+2)−1・4ブロック状態）はCOMPUTEDのまま（本項目のスコープ外・T9で600点グリッドreplayのcomputed証拠のみ開示）。構造: seed相（S0+Smid、DX/MASTER/TB1*と同一）→ cycle相（C11+C12mid+C12end、c∈[1,w−1]、同一補題・q=1対角線上のdomain marginはG2=p+1, G3=1, G4=1）→ 最終(1,1)（新補題DZ11・対角線上）: 直前のC12end post（c=w−1）のblock1がちょうど2点ブロック[w,w+1]に縮んでおり、(1,1)で消滅、{w−1}誕生（block0とのgap p+1≥2でmergeなし）・{w+2}が[w+3,4m]へmerge → 公開q=1状態。w=1はcycleゼロでseed post（m:=m*）がそのままDZ11 pre（seam検証）。inc閉形式: **m²+G3(w−p−2)−G3(−p−2)+(w−1)²−G3(w+1)**（norm_state(dz_state(q=1))−NORM_Wの多項式恒等式として機械検証）。対角線inc≥4はcorner oracleが決定（fallback不要）。"
kind: proposition
status: proved
date: 2026-12-14
topics: [s0-parabola-moment-curve, grammar-family, symbolic-proof, reachability, oracle-complete, inc-closed-form, dz, residue67-closure]
aliases: [dz1-universal, dz-q1-slice, dz11-final-lemma]
relations:
  - type: extends
    target: K2319
    note: "K2319のDZ schema fit+replay（COMPUTED）のq=1側を全称記号証明に昇格。q=0側は引き続きcomputed。"
  - type: extends
    target: K2320
    note: "K2320のDZ状態式（q=1: [−(p+1),w−p−2]∪{w−1}∪[w+2,4m]）への到達が証明され、inc閉形式が多項式恒等式として確定。残余67会計のDZ1 4メンバーのうちq=1側が証明済みwitnessに。"
  - type: extends
    target: K2318
    note: "MP7 ring/Dom7/Oracle/sym_apply_poly機構とseed/cycle補題（S0/Smid/C11/C12mid/C12end）を再利用。DZ q=1固有部は最終(1,1)のDZ11補題と2本のentry seam（cycle経由とw=1 seed直行）のみ。"
  - type: extends
    target: K2326
    note: "TB1*証明（K2326）と同じ機構・同じseed/cycle補題ファミリー。TB1*の最終cycle（TFC11族）がblock死滅を伴う複数補題だったのに対し、DZ q=1は単一のDZ11で完結するのが構造的な差分。"
artifacts:
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-dz1-universal-1230z-20261214/scripts/l3_dz1_proof.py
    role: verifier
    note: "DZ q=1証明スクリプト（DZ1PROOF_OK checks=36、2回実行byte-identical）。T1: seed補題+seam 3（DX/MASTER/TB1*と同一）。T2: cycle補題+seam 4（同一、c∈[1,w−1]）。T3: DZ11新補題+seam 3（C12endpost(c=w−1,m:=m*)==DZ11pre、seed(m:=m*,w:=1)==DZ11pre(w:=1)、DZ11post==q=1状態対角線上）。T5: domain含意10 nonneg check（margin G2=p+1, G3=1, G4=1）。T6: inc恒等式+対角線inc≥4 oracle決定。T7: 広グリッド221点+大規模15点（m最大1042）リプレイ0 bad。T8: census biconditional（m≤110、366メンバー、visible=23、0失敗）。T9: q=0スライスのcomputed証拠開示（600点replay一致・証明ではない旨明記）。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-dz1-universal-1230z-20261214/README.md
    role: document
    note: "証明構造・検証状況・依存キットpin（0930z q20_extract/l3_cover/l3_dxe_core、1000z l3_master）。"
