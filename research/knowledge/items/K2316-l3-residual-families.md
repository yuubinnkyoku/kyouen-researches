id: K2316
title: "THEOREM（L3残余族8族）: K2315残り173状態の第3波族化。2ステップ文法族F0/F1a/F1a0/F1b/Godd/Geven/F2/F2pを全称証明し106/173を被覆、F3は対角線上の計算結果。F0(m)={-m}∪[2,4m-1]∪{4m+1}（文法(0,0),(0,1)^(m-1)、inc=2m²+8m、窓m≤6）、F1a(m,u)={-(m-3-u)}∪{-u}∪[3,4m]（u≥1, m≥2u+5、inc=m²+(m-3-u)²+u²-5）、F1a0(m)={-(m-3)}∪{0}∪[3,4m]（inc=2m²-6m+4、窓m≤12）、F1b(m,u)=[-(u+2),-(u+1)]∪[3,4m-1]∪{4m+1}（対角線m=2u+5のみ、inc=6u²+42u+66、窓u≤2）、Godd(m,r)=[-1,r]∪[r+3,4m-1]∪{4m+1}（m=2r+3、inc=2r²+22r+30、窓r≤10）、Geven(m,r)=[-1,r+1]∪[r+4,4m-2]∪[4m,4m+1]（m=2r+4、inc=2r²+38r+68、窓r≤3）、F2(m,u)={-(m-7-2u)}∪[-u-1,-u]∪[4,4m]（u≥0, m≥3u+10、inc=m²+(m-7-2u)²+(u+1)²+u²-14）、F2p(m,c)=[-(c+1),-c]∪{0}∪[4,4m]（m=2c+7、inc=6c²+30c+36、窓c≤5）。全ステップinc≥4→VIS（K2310）でr=inc、可視は閉形式{inc≤20m}。**エラッタム2件を機械検査が捕捉・修正**: (1) ST3列のj式は旧j=(m-8a-6)/2がa=1ラダーの誤フィットで、正しくはj=(m-4a-10)/2、(2) F1bの対角線外(m>2u+5)状態はcensus biconditionalが失敗（vis=True, in_c=False、m=6,7,8で検出）=到達不能、F1bは対角線のみに制限。被覆106/173（F0:5, F1a:21, F1a0:0, F1b:3, F2:12, F2p:4, F3:7, Geven:3, Godd:10, STK:41、STK分はK2317）。族可視メンバーのcensus外8個は全てL_kラダー分類済み（矛盾なし、10,353点biconditional 0失敗）"
kind: theorem
status: proved
date: 2026-12-14
topics: [s0-parabola-moment-curve, residual-census, ladder-families, census-reachability, closed-form-visibility, two-step-grammar, staircase-family]
aliases: [l3-residual-families, theorem-l3-8f, F0-F2p-families]
relations:
  - type: extends
    target: K2315
    note: "K2315の残り173状態（R3=2,529、K2313ラダー被覆1,473、P(r,d)被覆883後）の第3波族化。本定理の8族+F3+K2317 STKで106/173を被覆、残り67（m≤4の16個+51個、51個は全てm∈[6,26]で[27,110]は零、inc/cap比≥0.70が44/51、cap端3個）。l3_resid.pyのR2で、証明済み全文法（10,568リプレイ、240,778中間状態）に67状態の中間状態は0個=「族中間状態」説明は反証され、オフパス状態と確定。"
  - type: extends
    target: K2310
    note: "Theorem VISの消費: 8族全ての全ステップinc≥4を記号証明→r=inc→可視メンバーはcap 20mでちょうど{inc≤20m}。窓閉形式はF0/F1a0/F1b/Godd/Geven/F2pの6族に対し二次式の根で閉形式計算（l3_prove.py quad_window）。"
  - type: related
    target: K2313
    note: "族可視メンバーのcensus外8状態は全てclassify==L_kのラダー状態（被覆と分類の整合確認、T6）。"
  - type: related
    target: K2317
    note: "STK(a,k)（K2317）は本キットのl3_stk.pyで証明。STK単独で41/173（旧ST/ST3の26+新規15）。本K項目の被覆計数106/173はSTKを含む。"
artifacts:
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-residual-families-0846z-20261214/scripts/l3_prove.py
    role: verifier
    note: "8族+F3の証明スクリプト（68チェック、2回実行byte-identical）。T1: 補題の有効性・apply厳密性・inc≥4（アフィン端点+Fraction）。T2: Faulhaber inc恒等式。T3: 窓閉形式（二次式の根）。T5: 具体リプレイ（全11文法、修正後ST3列を含む）。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-residual-families-0846z-20261214/scripts/l3_cover.py
    role: verifier
    note: "被覆計算（106/173、10,353族点生成、census biconditional 0失敗、未被覆67のcanonパス付きリスト）。F1b対角線制限とST3修正後のFAMILIESテーブルを反映。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-residual-families-0846z-20261214/scripts/l3_trace.py
    role: verifier
    note: "未被覆51状態（m≥5）のcanonパストレース・RLEクラスタリング。uncovered-traces.json出力。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-residual-families-0846z-20261214/scripts/l3_resid.py
    role: verifier
    note: "残差構造分析R1-R6。R2: 証明済み全文法の中間状態240,778個と未被覆67の交わり0（族中間状態説明の反証）。R6: 統一schema DX(w,A,t)（m=3t-wA+9-2w、1,881有効メンバー、可視50、biconditional 0失敗）とDs(t)（m=3t+5、34有効、可視6、0失敗）で残差51中34を説明（計算観察、全称証明は次回課題）。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-residual-families-0846z-20261214/scripts/l3_stk.py
    role: verifier
    note: "THEOREM STKの証明（K2317参照、21チェック、2回実行byte-identical）。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-residual-families-0846z-20261214/scripts/q20_extract.py
    role: verifier
    note: "出版pin（sha256 de8329e2...、K2306/K2315キットとbyte-exact）。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-residual-families-0846z-20261214/scripts/pair_push_family.py
    role: verifier
    note: "出版pin（sha256 f2cee9c7...、K2315キットとbyte-exact）。MP/Dom/Oracle/sym_apply_poly機構をl3_stk.pyが使用。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-residual-families-0846z-20261214/scripts/anchor_ladders.py
    role: verifier
    note: "出版pin（sha256 1ade95ab...、K2313/K2315キットとbyte-exact）。classify/dom/st関数をl3_cover/l3_residが使用。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-residual-families-0846z-20261214/scripts/family_visibility.py
    role: verifier
    note: "出版pin（sha256 7dd6ffac...、K2310/K2315キットとbyte-exact）。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-residual-families-0846z-20261214/output/stk-log.json
    role: log
    note: "STK機械ログ（21チェック、by_(k,a)被覆内訳、biconditional 4,197点0失敗、リプレイ86点0 bad）。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-residual-families-0846z-20261214/output/uncovered-traces.json
    role: log
    note: "未被覆51状態のフルトレース（m・final・path・rle・seq・incs）。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-residual-families-0846z-20261214/README.md
    role: manifest
    note: "キットREADME（定理・文法・エラッタム2件・被覆・残差構造R1-R6・機械チェック・再現手順・認識状態）。MANIFEST-sha256同梱。"
