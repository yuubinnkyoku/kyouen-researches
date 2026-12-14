id: K2317
title: "THEOREM STK（統合階段族）: 前回セッションの2つの計算スライスST(a)（k=2列）とST3(a)（k=3列）は単一2パラメータ族の列だったと判明し全称証明。STK(a,k)(m)=[-(a+1), k-a-1]∪[k, k+j]∪[k+j+3, 4m]、j=(m-(k+1)a-2k-4)/2、a≥1、k≥2、j≥1、m=2j+(k+1)a+2k+4（対角線）、m≥(k+1)a+2k+6。統一文法: seed (0,0),(0,1)^a → B_1、cycle [(1,1),(1,2)^a]^k → B_{c+1}（c=1..k）、final (1,1),(2,2)^j → STK(a,k)(m)。全ステップ合法・全中間状態有効・各inc≥4。中間形式: B_c=[-(a+1),c-a-2]|[c,m-1-(a+1)c]|[m+1-(a+1)c,4m]、I(c,b)=4ブロック（b=0..a-1）、F(t)=4ブロック（t=0..j-1）、最終(2,2)で2点中間ブロック[k+1+j,k+j+2]が対角線上ちょうど消滅。inc(STK)=m²+G3(k-a-1)-G3(-a-2)+G3(k+j)-G3(k-1)-G3(k+j+2)（4変数多項式恒等式、G3=Faulhaber、norm差と厳密一致）。全ステップinc≥4→VIS（K2310）でr=inc。**統合で15新規状態を獲得**: (k=3,a=2)×3、(k=4,a=1)×6、(k=5,a=1)×4、(k=6,a=1)×2、計41/173被覆（旧ST/ST3の26+新規15）。**エラッタム**: 旧ST3のj=(m-8a-6)/2はa=1ラダーの誤フィットで、正しくはj=(m-4a-10)/2（a=1:(m-14)/2、a=2:(m-18)/2、両方=(m-4a-10)/2）。証明法: 出版sym_applyの多変数多項式端点ミラー+コーナー代入オラクル（pair_push_family機構）、8ステップ補題（S0/Smid/C11/C12mid/C12end/F1/F2mid/F2last）+seam+大域含意G1-G5（counter shift c:=k-c', b:=a-2-b', t:=j-2-t'で非負orthantへ写像し係数展開を厳密判定、不定はProofFailで即中断、全比較確定）"
kind: theorem
status: proved
date: 2026-12-14
topics: [s0-parabola-moment-curve, residual-census, staircase-family, census-reachability, closed-form-visibility, multivariate-symbolic-proof, family-unification]
aliases: [theorem-stk, unified-staircase-family, stk-a-k]
relations:
  - type: generalizes
    target: K2316
    note: "K2316のL3パスで計算スライスだったST(a)/ST3(a)を単一2パラメータ族へ統合。ST(a)=STK(a,2)、ST3(a)=STK(a,3)（状態形式・inc形式とも厳密一致）。被覆計上はK2316の106/173に含まれる（STK分41）。"
  - type: extends
    target: K2310
    note: "Theorem VISの消費: 全ステップinc≥4を記号証明→r=inc→可視メンバーはcap 20mでちょうど{inc≤20m}。T5: [1,110]の4,197個の(a,k,m)点でcensus所属⟺inc≤20m・BFS inc==閉形式が0不一致。"
  - type: extends
    target: K2315
    note: "K2315残り173状態のうち41を被覆（26旧来+15新規）。l3_resid.py R6の残差構造分析（DX/Ds schema、34/51説明）と合わせ、173の内訳: 族被覆106+DX/Ds計算説明34（うち族被覆と重複なし）+未分類17+sporadic 16。"
  - type: related
    target: K2314
    note: "4ブロック側の窓付き族B_k/E_3やK2315の窓付きP(r,d)と同様、STKも inc の対角線制約（m=2j+(k+1)a+2k+4）の下で可視窓が決まる。ただしSTKのincはm²主項で窓はmの増大とともに閉じる（census [1,110]で可視メンバーはm∈[13,31]）。"
artifacts:
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-residual-families-0846z-20261214/scripts/l3_stk.py
    role: verifier
    note: "THEOREM STKの証明本体（21チェック、2回実行byte-identical）。T1: 8ステップ補題（多項式端点+コーナー代入オラクル、ProofFail中断）。T2: 大域含意G1-G5（counter shift で非負orthant係数検査）。T3: inc 4変数恒等式+対角線特化+inc≥4。T4: 具体リプレイ86点（グリッド+censusメンバー全41、中間状態全有効、累積inc==形式）。T5: census biconditional 4,197点0失敗。T6: 被覆41/173（by_(k,a)内訳）+他9族との非交差。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-residual-families-0846z-20261214/scripts/pair_push_family.py
    role: verifier
    note: "出版pin（sha256 f2cee9c7...、K2315キットとbyte-exact）。MP/Mv/Rv/Dv/Sv/C/mpow/subst/Dom/Oracle/ProofFail/sym_apply_poly/check_valid/step_inc機構をl3_stk.pyが使用。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-residual-families-0846z-20261214/output/stk-log.json
    role: log
    note: "機械ログ（21チェック全文、by_(k,a)被覆内訳{(2,1):10,(2,2):6,(2,3):2,(3,1):8,(3,2):3,(4,1):6,(5,1):4,(6,1):2}、biconditional 4,197点0失敗、リプレイ86点0 bad、incスポットチェック41点0 bad）。2回実行byte-identical。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-residual-families-0846z-20261214/README.md
    role: manifest
    note: "キットREADME（定理STKの宣言・文法・中間形式・inc恒等式・証明法・被覆・機械チェック・再現手順・認識状態）。MANIFEST-sha256同梱。"
