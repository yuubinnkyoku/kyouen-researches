id: K2326
title: "命題（TB1*族の全称記号証明）: K2319/K2320でCOMPUTEDだった **TB1*(w,p)=(0,0),(0,1)^p,[(1,1),(1,2)^p]^(w-2)**（w≥2, p≥1、対角線 m*=pw+2w−p−3、状態 [−(p+1),w−p−3]∪[w,4m−1]∪{4m+1}）の到達可能性・状態式・inc閉形式が全称的にPROVED。これにより残余67会計の「TB1*」側が証明済みwitnessとなり、残るcomputed schemaは**DZ(w,p)のみ**。構造: seed相（S0+Smid、DX/MASTERと同一）→ cycle相（C11+C12mid+C12end、c∈[1,w−3]、同一補題）→ 最終cycle（c=w−2、対角線上の新補題）: TFC11が(1,1)、TFmidが(1,2)をb∈[1,p−2]、TFvanishがb=p−1でblock [w−1,w+p−2−b]が点に縮んで死滅、TFlastがb=pで点が左ブロックへmergeして終端状態（=tb1s_state対角線上）、p=1はTF11p1でTFC11→TFlast直行。w=2退化スライス（m=p+1）: S0deg（p=1定数seed）+Smidlast（s=p−2でblock [1,m−p]死滅）+Slast（s=p−1終端）、標準Smid鎖はs∈[0,p−3]をm=p+1でカバー（corner s=p−3でdomain m≥s+4はtight）。inc閉形式: **m²+G3(w−p−3)−G3(−p−2)+G3(4m−1)−G3(w−1)+(4m+1)²−G3(4m)**（norm_state(tb1s_state)−NORM_Wの多項式恒等式として機械検証）。対角線inc≥4はcorner oracleが決定（MASTER証明と違いfallback不要）。T5 domain含意のmargin: G2=2p, G3=p+1, G4=w。T9: K2319誤対角線 m_K2319=3(w+p+1)−10 との差は多項式恒等式 m_K2319−m* = −(p−1)(w−4)、一致軸はちょうど{p=1}∪{w=4}、公開TB1 fit (4,1),(4,2),(5,1),(6,1) は全て一致軸上。"
kind: proposition
status: proved
date: 2026-12-14
topics: [s0-parabola-moment-curve, grammar-family, symbolic-proof, reachability, oracle-complete, inc-closed-form, tb1s, residue67-closure]
aliases: [tb1s-universal, tb1s-final-cycle, residue67-tb1s-side]
relations:
  - type: extends
    target: K2319
    note: "K2319のTB1 schema fit+replay（COMPUTED、誤対角線m_K2319を含む）を全称記号証明に昇格。誤差の構造はT9で多項式恒等式として確定。"
  - type: extends
    target: K2320
    note: "K2320のTB1*状態式[−(p+1),w−p−3]∪[w,4m−1]∪{4m+1}への到達が証明され、inc閉形式が多項式恒等式として確定。残余67会計のTB1*側が証明済みwitnessに。残るcomputed schemaはDZ(w,p)のみ（TB2はK2325、MASTERはK2323、DX/DsはK2318、9 sporadicはK2322+K2324）。"
  - type: extends
    target: K2318
    note: "MP7 ring/Dom7/Oracle/sym_apply_poly機構とseed/cycle補題（S0/Smid/C11/C12mid/C12end）を再利用。TB1*固有部は最終cycle（TFC11/TFmid/TFvanish/TFlast/TF11p1）とw=2退化スライス（S0deg/Smidlast/Slast）のみ。"
artifacts:
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-tb1s-universal-1130z-20261214/scripts/l3_tb1s_proof.py
    role: verifier
    note: "TB1*族証明スクリプト（TB1SPROOF_OK checks=61、2回実行byte-identical）。T1: seed補題+seam 3（DX/MASTERと同一）。T2: cycle補題+seam 4（同一、c∈[1,w−3]）。T3: 最終cycle新補題5本+seam 7（終端状態=tb1s_state対角線上のseamを含む）。T4: w=2退化スライス補題3本+seam 6。T5: domain含意11 nonneg check（margin G2=2p, G3=p+1, G4=w）。T6: inc恒等式+対角線inc≥4 oracle決定。T7: 広グリッド208点+大規模15点（m最大994）リプレイ0 bad。T8: census biconditional（m≤110、376パラメータ点、visible=12、0失敗）。T9: K2319誤差の多項式恒等式+一致軸+fit位置。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-tb1s-universal-1130z-20261214/README.md
    role: document
    note: "証明構造・検証状況・依存キットpin（0930z q20_extract/l3_cover/l3_dxe_core、1000z l3_master）。"
