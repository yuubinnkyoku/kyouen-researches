id: K2328
title: "命題（DZ族q=0スライスの全称記号証明・残余67会計の最後のcomputed schemaクローズ）: K2319/K2320でCOMPUTEDだった **DZ(w,p)=(0,0),(0,1)^p,[(1,1),(1,2)^p]^(w-1),(1,1)** のq=0スライス（w≥1, p≥1、対角線 m*=w(p+2)−1、状態 [−(p+1),w−p−2]∪{w}∪[w+2,4m−2]∪[4m,4m+1]）の到達可能性・状態式・inc閉形式が全称的にPROVED。**これで残余67会計の全grammar witnessが証明済み**（DX/Ds K2318、MASTER K2323、TB2 K2325、9族 K2322+K2324、TB1* K2326、DZ q=1 K2327、DZ q=0 本項目）。構造: T1a seed相（w≥2: S0+Smid、DX/MASTER/TB1*と同一）+ T1b w=1退化スライス（m:=p+1: S0deg+Smidlast+Slast+6 seam、TB1* w=2と同一スライス、Smidはs∈[0,p−3]をカバーしs=p−3でdomain m≥s+4がtight）→ T2 cycle相（c∈[1,w−2]: C11+C12mid+C12end、同一補題。q=0対角線上でC12midのworst corner (c,b)=(w−2,p−1)はmargin 0でtight、C12end(c=w−2)はmargin p）→ T3 tail相（新補題4本・対角線上）: C11V（p=1: 標準C11(c=w−1)はdomainに1足りず、変種のpost block2は死滅、{w−2}分離・{w+1}が[w+2,4m]へmerge、4m*はp非依存の定数12w−4）→ C12midV（p≥2: 最後のC12mid(b=p−1)が1足りずpost block2死滅、p=1とp≥2が統一tail形式 [−(p+1),w−p−3]∪{w−p−1}∪[w+1,4m] に合流）→ C12endV（C12end(c=w−1)は2足りずPRE block2死滅、変種preが統一形式そのもの、(1,2)で{w−p−2}がblock0へmergeし{4m+1}誕生: [−(p+1),w−p−2]∪[w+1,4m−1]∪{4m+1}）→ DZq0F（最終(1,1)・全w≥1: block1が[w+2,4m−2]へ縮小、{w}は分離（gap p+1≥2）、{4m}が{4m+1}とmergeし[4m,4m+1] → 公開q=0状態。w=1はseed post Slast（m:=p+1）がそのままDZq0F pre（seam検証））+ 8 seam。inc閉形式: **G3(w−p−2)−G3(−p−2)+w²−G3(w+1)+16m+m²**（norm_state(dz_state(q=0))−NORM_Wの多項式恒等式として機械検証）。対角線inc≥4はcorner oracleが決定（fallback不要）。"
kind: proposition
status: proved
date: 2026-12-14
topics: [s0-parabola-moment-curve, grammar-family, symbolic-proof, reachability, oracle-complete, inc-closed-form, dz, residue67-closure]
aliases: [dz0-universal, dz-q0-slice, residue67-final-closure]
relations:
  - type: extends
    target: K2319
    note: "K2319のDZ schema fit+replay（COMPUTED）のq=0側を全称記号証明に昇格。これでK2319のDZ両スライス（q=0・q=1）がともに証明済み。"
  - type: extends
    target: K2320
    note: "K2320のDZ状態式（q=0: [−(p+1),w−p−2]∪{w}∪[w+2,4m−2]∪[4m,4m+1]）への到達が証明され、inc閉形式が多項式恒等式として確定。残余67会計のDZ1 4メンバーのうち残っていたq=0側が証明済みwitnessとなり、残余67の全schemaがproved到達でクローズ。"
  - type: extends
    target: K2318
    note: "MP7 ring/Dom7/Oracle/sym_apply_poly機構とseed/cycle補題（S0/Smid/C11/C12mid/C12end）を再利用。DZ q=0固有部はtail相の4新補題（C11V/C12midV/C12endV/DZq0F）とw=1退化スライス、8本のtail seam。"
  - type: extends
    target: K2326
    note: "TB1*証明（K2326）と同じ機構。w=1退化スライス（S0deg/Smidlast/Slast）はTB1*のw=2スライスと同一。TB1*は最終cycle族がblock死滅を伴う複数補題だったのと同様に、DZ q=0もtail相4補題+退化スライスを要するのが構造的な共通点（対角線上のblock縮約が標準補題のdomainを侵すため）。"
  - type: extends
    target: K2327
    note: "DZ q=1証明（K2327）と同日対の証明。q=1が単一DZ11補題で完結したのに対し、q=0は対角線上で標準補題のdomainが3箇所（C11@w−1、C12mid@w−1、C12end@w−1）侵されるため変種補題3本+最終1本が必要。T9でq=1スライスのgrid replay tie-in（221点一致）も検証。"
artifacts:
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-dz0-universal-1330z-20261214/scripts/l3_dz0_proof.py
    role: verifier
    note: "DZ q=0証明スクリプト（DZ0PROOF_OK checks=59、2回実行byte-identical）。T1a: seed補題+seam 3（w≥2、DX/MASTER/TB1*と同一）。T1b: w=1退化スライス S0deg+Smidlast+Slast+seam 6（TB1* w=2と同一スライス）。T2: cycle補題+seam 4+entry seam（c∈[1,w−2]、C12mid worst corner margin 0 tight）。T3: tail新補題4本（C11V/C12midV/C12endV/DZq0F）+seam 8（p=1とp≥2がC12endV preで統一形式に合流、w=1はSlast postがDZq0F pre）。T5: domain含意12 nonneg check（margin G2=2p, G3=0 tight, G4=p, G11=p−2, G12=p−b−2）。T6: inc恒等式+対角線inc≥4 oracle決定（fallback不要）。T7: 広グリッド221点+大規模15点（m最大1039）リプレイ0 bad。T8: census biconditional（m≤110、376メンバー、visible=2、0失敗）。T9: q=1 tie-in（221点、K2327証明のcomputed再確認のみ）。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-dz0-universal-1330z-20261214/README.md
    role: document
    note: "証明構造・検証状況・依存キットpin（0930z q20_extract/l3_cover/l3_dxe_core、1000z l3_master、TB1*/DZ q=1の兄弟補題資産）。残余67会計の最終クローズである旨を冒頭に明記。"
