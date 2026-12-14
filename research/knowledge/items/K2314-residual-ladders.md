---
id: K2314
title: "THEOREM（残りラダー6族）: K2310 4ブロック残りダンプ（12,978状態）の第2族化パス。6つの2パラメータ無限族が明示単調文法で全称証明: X_K={-K}∪[1,m-1]∪[m+1,4m-1]∪{4m+K}（文法(0,1),(0,3)^(K-1)、inc=8Km+2K²）、A_k={-(k+2)}∪[1,m-k-2]∪[m-k,4m-1]∪{4m+1}（(0,0),(0,1)^k,(0,2)、inc=(2k+10)m+2k+4）、B_k=[-1,k]∪[k+2,m-k-2]∪[m-k,4m-1]∪{4m+1}（(0,0),(1,1)^k,(1,2)、inc=(2k+10)m-2k²-4k）、C_k={-1}∪[1,m+k-1]∪[m+k+1,4m-k-1]∪[4m-k+1,4m+1]（(0,1),(2,2)^k、inc=(6k+8)m-2k²+2）、D_k={-(k+1)}∪{0}∪[2,m-k-3]∪[m-k-1,4m]（(0,0),(0,1)^k,(1,1)、inc=(2k+4)(m-1)）、E_j=[0,m+j]∪[m+j+2,4m-j]∪[4m-j+2,4m]∪{4m+2}（(1,1)^j,(1,2)、inc=(6j+6)m-2j²+2）。全ステップinc≥4（単調）→VIS（K2310）でr=inc、可視領域は閉形式（cap-20mでX_K:K≤2、A_k:k≤4、B_k:k≤10、C_k:k≤2、D_k:k≤8、E_j:j=2全m+j=3はm∈[3,4]）。B_k k=6..10とE_3は**窓付き可視族**（inc傾きがcap傾き20を超え、可視m区間が有限: B_6:[16,48]…B_10:{24}、閉形式m≤(k²+2k)/(k-5)）で、4ブロックダンプでは初記録。X_K=S(K-1,K-1)、A_k=S(k+1,0)=L_{k+1}、B_0=TR_0、C_0=X_1、C_1=BL_0はK2313系との既知対応（inc閉形式はweb公式と切片上厳密一致、独立交叉検証）、**新規はB_{k≥1}（区間第1ブロック）、C_{k≥2}（区間最終ブロック）、D_k（{0}単点ブロック）、E_j（長第1ブロック）の4族で、いずれもアンカープッシュwebと5ラダーの外**。完全2ステップ層（L2）は38文法の機械完備列挙（12恒等スキップ、26記号形式）で、T7によりdistinct replay状態集合はm∈[5,110]でK2313シェル16ラインと**集合として厳密一致**（m∈[2,4]は有効ライン全到達+7個のbelow-m0マージ縮退を記録）——H1分類の独立再現。6族でダンプ2,559状態（19.7%）を被覆（T4全状態ダンプ所属、T3 canon agreement 218/530/670/327/812/111全100%）、うち**1,595状態がK2313 4ブロックラダー被覆外の新規**（union 3,097=23.9%）、残り10,419状態は255正準グループ（トップは([0,1],[0,2]) n=109等の3ステップ文法経路→L3族化の直接入力）"
kind: theorem
status: proved
date: 2026-12-14
topics: [s0-parabola-moment-curve, residual-census, ladder-families, census-reachability, closed-form-visibility, windowed-visibility, two-step-stratum, shell-reproduction]
aliases: [residual-ladders, six-ladder-families, theorem-l2, windowed-rungs]
relations:
  - type: extends
    target: K2312
    note: "第2族化パスの起点。X(m)=X_1=C_0は6族のうち2族（X_K対角・C_kのk=0切片）のrung。1ステップラインXの文法(0,1)がX_Kの入口ステップであり、X_Kは(0,3)^(K-1)の繰り返しで両アンカーを外に押す族。"
  - type: extends
    target: K2310
    note: "Theorem VISの消費: 全6族の各ステップinc≥4（T2で記号証明）→r=inc→可視メンバーはcap c·mでちょうど{inc≤c·m}。T3: [2,110]で予測メンバーは全て出版BFS censusに所属しincが厳密一致、biconditional成立、per-kのメンバーm集合==BFS正準グループm集合（canon agreement 218/218, 530/530, 670/670, 327/327, 812/812, 111/111）。T4: 全windowメンバー（2,559状態）は出版4ブロック残りダンプ（12,978）に所属。"
  - type: related
    target: K2313
    note: "三重の関係。(1) 既知対応: X_K=S(K-1,K-1)（両アンカー対角、K2313明記）、A_k=S(k+1,0)=Lラダー行（A_0..A_4=L_1..L_5）、B_0=TR_0、C_1=BL_0、C_0=X_1。inc閉形式はweb公式inc=(2a+6b+8)m+2ab+2a+2b+2の切片上で厳密一致（a=b=K-1→8Km+2K²、a=k+1,b=0→(2k+10)m+2k+4）。本キットの証明機械（canon-path文法・アフィン形式・LPオラクル）はK2313のプッシュ補題連鎖と独立なので、一致は双方の交叉検証。(2) 新規: B_{k≥1}（第1ブロックが区間[-1,k]）、C_{k≥2}（最終ブロックが区間[4m-k+1,4m+1]）、D_k（{0}単点ブロック）、E_j（長第1ブロック[0,m+j]）はwebの不変量（単点アンカー・単点終端）を破り、5ラダー（TL/TR/BJ/BJp/BL）のいずれのrungでもない。B_k k=6..10・E_3の窓付き可視は4ブロックダンプ初（0610z調査のR3窓付きVラインの4ブロック対応物）。(3) T7: 完全2ステップ層のdistinct replay状態集合がm∈[5,110]でK2313 H1シェル16ライン（W・S(0,0)/S(1,0)/S(0,1)/S(1,1)・TR_0/TR_1・BL_0/BL_1・Y・TL_0・BJ_0/BJ_1/BJp_1・T_tメンバーT_0/Tt）と集合として厳密一致、m∈[2,4]は有効ライン全到達+7個のbelow-m0マージ縮退（文法つきで記録）——H1「紛れラインなし」の独立再現。被覆: 6族2,559状態のうち964がK2313 4ブロックラダー点と重複、1,595が新規、union 3,097/12,978=23.9%（K2313 P7の1,500との2点差は定義域端で未解決、いずれの主張にも影響なし、READMEに開示）。"
artifacts:
  - path: research/experiments/parabola-ddim-moment-curve-s0-residual-ladders-0545z-20261214/scripts/residual_ladders.py
    role: verifier
    note: "検証キット本体（20,620チェック、2回実行byte-identical、約40秒）。T1: 出版sym_applyのAff（Fractions係数3項アフィン）上への逐語ミラー+LP符号オラクル（定義域ボックス上の全比較が確定、不定はProofFailで中断）で6族のentry/loop/exit補題を全称証明。T2: Faulhaber望遠鏡==norm差==閉形式の2変数多項式恒等式。T3: census biconditional+canon agreement。T4: 出版ダンプ所属。T5: L2完備列挙（38文法、12恒等スキップ、26記号形式、concrete replay [2,110]で1,740個のcensus内状態、2,817形式再現チェック）。T6: 被覆集計+leftover調査。T7: K2313シェル16ラインとの集合一致（m≥5厳密、m∈[2,4]縮退7個記録）。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-residual-ladders-0545z-20261214/scripts/q20_extract.py
    role: verifier
    note: "出版pin（sha256 de8329e2...、K2306 XRキットMANIFESTとbyte-exact）。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-residual-ladders-0545z-20261214/output/residual-ladders-log.json
    role: log
    note: "機械ログ（全note・族ごとのform/grammar/inc/member_list/window集計・L2テーブル（38文法の記号形式とm0）・T7縮退7状態の文法つきリスト・leftoverトップグループ）。2回実行byte-identical。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-residual-ladders-0545z-20261214/README.md
    role: manifest
    note: "キットREADME（6族と文法・K2313との対応と新規の構造的不両立・L2とT7・機械チェックT1-T7・被覆とleftover・再現手順・認識状態）。MANIFEST-sha256同梱。"
