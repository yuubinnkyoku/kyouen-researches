---
id: K2310
title: "Theorem VIS（census可視性の統一理論）: 全10出版族（L_k/T_t/G_s/G~/W/V/RS/LD/XR/HD）のcensus可視性が単一の引数でinc劣位集合として決定——census(m,C)={X: r(X)≤C}（r=minimax path threshold）、r≥incは最終prefix引数・r≤incは出版単調文法（94文法再生）で全称、よってr=incは族状態では全m全cap、[1,110]では全census状態26,954個でr=inc（独立minimax DijkstraがK2296 U4を再導出・0例外）、フルレンジ双条件で全出版可視カウントを一斉再現（G40/G~27/W93/V244/RS50/LD29/XR6/HD10、L_kは80=出版72規約+8のh=2状態）、**下行きステップの発見: censusは下行きステップ（y<x, 負のinc）を125,812/251,624エッジで許容しその経路incは単調でない——可視性定理は単調性ではなくminimax rで定式化するのが正しい形**、L_k退化拡張がK2297の108と厳密整合（108=80+19+9）、**FINDING: HD形状のk=1ラインHD(a,1)={-(a+1)}∪{1}∪[3,4m-1]∪{4m+1}が出版ドメイン外でcensus到達可能**（6可視状態・単調文法(0,1)[a=0]/(0,0),(0,1)^(a-1),(0,2)[a≥1]・K2307閉形式がk=1にそのまま拡張・全称は予想）、残りcensus 25,316状態のブロック別内訳と12,980の4ブロック残りリスト"
kind: theorem
status: proved
date: 2026-12-14
topics: [s0-parabola-moment-curve, boundary-families, census-visibility, minimax-path-threshold, exchange-graph, inc-sublevel-visibility, family-reconciliation, residual-census, hd-k1-line]
aliases: [theorem-vis, census-visibility-theorem, minimax-threshold-r, down-step-discovery, hd-k1-line, family-visibility-kit]
relations:
  - type: extends
    target: K2306
    note: "K2306 Addendum 10（0455z erratum）が宣言した次ステップ「同じ議論がW/V/RS/LDにそのまま適用できる」を**全10族への一斉・族非依存の形**で完遂: censusのcapは経路inc蓄積へのキャップ（INC cap）なので、census(m,C)={X: r(X)≤C}（r=経路の最大prefix incの最小値=minimax path threshold）。r≥incは任意経路の最終prefix=経路総inc=inc(X)（L1: ステップinc=2(y-x)+2が係数正確なnorm恒等式、U1、上行き・下行き全区間で成立→経路独立）、r≤incは出版単調文法（K2297..K2307、全ステップinc≥4）で、よって**族状態ではr=incが全m全capで全称**、可視⟺inc≤cmは閉形式領域（part R、12恒等式+10領域）。E2楕円引数の普遍形。"
  - type: extends
    target: K2307
    note: "HDを第10族として組み込み（可視楕円a²+ak+k²−4a−7k≤5の再生、10可視状態のフルレンジ再現、文法(0,0),(0,1)^a,[(1,1) iff k≥3],(1,2)^(k−2 if k≥3 else 1)の再生、K2307オーバーラップラインHD(a,2)=RS(a,0,1)/HD(a,3)=XR(a,0)のsolver scanでの確認）。さらに**FINDING（part F）: HD形状は出版ドメインk≥2の下まで広がる——k=1ラインHD(a,1)(m)={-(a+1)}∪{1}∪[3,4m-1]∪{4m+1}、m=a+2、がcensus到達可能**（part EのHDテンプレートfindings 6個がちょうどこのラインの可視メンバーa=0..5）。単調文法(0,1)[a=0]/(0,0),(0,1)^(a-1),(0,2)[a≥1]をa∈[0,40]で再生: 全ステップinc≥4、累積==K2307閉形式（k=1に**そのまま**拡張、inc=m²+8m+(a+1)²−3=2m²+6m−2、m≥8で20m超え）、最終状態==HD(a,1)。フルレンジ[1,110]双条件: 109パラメータ点、可視はちょうどa=0..5の6状態。r=incは可視メンバーでU5により機械検証。**全称a到達可能性は予想**（文法は有限検証、状態は(a,t)アフィン、K2307流記号証明が宣言された次ステップ）。k=1はどの出版族でもない（RSはw=1でB1が2点ブロック、XRのB2 lo=−1、LD/V/L/T/G/W構造も持たない）。出版HDドメイン境界k≥2はHD形状の到達可能性境界ではない。"
  - type: verifies
    target: K2296
    note: "K2296 Theorem U4（census状態でr=inc）を**独立なminimax Dijkstra**（r[v]=min over paths of max prefix inc、緩和max(r[u],inc[v])に経路独立なinc値を使用）で同じ[1,110]全censusグラフ上で再導出: 26,954状態全てでr==inc、0例外（part U5）。U3は全census状態・全エッジ（251,624本）でadmission閉包+経路間inc等価を再検証。"
  - type: verifies
    target: K2297
    note: "K2297の出版カウント108（フルパラメータ領域k=0..9, h≥1、退化含む）をpart E2で厳密整合: 108=80（proper 3-block, k≥1, h≥2）+19（k=0: B1/B2マージの2ブロック状態）+9（h=1: B2空の2ブロック状態）。両退化でもinc閉形式は延長（sqn(0,−1)=0、k=0マージは集合保存）し、全点でmembership⟺inc≤20mを機械検証。"
  - type: verifies
    target: K2298
    note: "出版カバレッジ計数「L_k 72」はh≥3規約（B2が2点以上）。本キットのproper領域計数80=72+8（h=2、B2が1点でも正しい3ブロック状態）。両規約の差を明示的に会計。"
  - type: verifies
    target: K2299
    note: "G_s 40・G~_s 27のフルレンジ可視カウントを双条件で再現（K2299出版値と完全一致）。"
  - type: verifies
    target: K2301
    note: "W 93のフルレンジ可視カウントを双条件で再現（出版値と完全一致）。"
  - type: verifies
    target: K2302
    note: "V 244のフルレンジ可視カウントを双条件で再現（出版値と完全一致、325,738領域点の完全列挙）。"
  - type: verifies
    target: K2304
    note: "RS 50（窓[3,22]出版値=フルレンジ値、m>22で可視なし）を双条件で再現。RS領域多項式はK2304のinc形式からここで組み立て（c=20展開をログに記録）。"
  - type: verifies
    target: K2305
    note: "LD 29を双条件で再現。LD領域多項式（s=0/s=1、(a,c,t)の明示2次式）はK2305のinc形式からここで組み立て。"
  - type: related
    target: K2309
    note: "LD-s（s≥0一般化）のs=0/1スライスが本キットのLD扱いと一致（K2309のinc恒等式のs=0/1特殊化はK2305形式と係数正確に一致と発表済み）。本キットの族可視性引数はs≥2にもそのまま適用可能（LD-sの単調文法が証明され次第）。"
  - type: related
    target: K2303
    note: "残りcensus構造（ブロック数別: 2/159, 3/2,529, 4/12,980, 5/8,863, 6/784, 7/1; 計25,316状態、12,980個の4ブロック残りリストをログにダンプ）が次の族化ターゲットの直接入力。唯一の7ブロック状態: m=21, {−5,−3,−1,1,3,5}∪[7,84], inc=420=20mちょうど（cap境界状態、K2309のLD-s会計のm=21 cap-on状態と同じ状態）。"
artifacts:
  - path: research/experiments/parabola-ddim-moment-curve-s0-family-visibility-0430z-20261214/scripts/family_visibility.py
    role: verifier
    note: "Theorem VIS検証キット（parts U/M/R/E/E2/F/S・2,459,296チェック・2回実行byte-identical・34s）。U: L1恒等式（係数正確）+フルレンジpointwise検証（26,954状態・251,624エッジ・admission閉包+経路間inc等価・下行きステップ計数125,812）+minimax Dijkstra（U4再導出）。M: 94文法再生（全10族、出版byte-exact sym_apply、全ステップinc≥4・累積==閉形式==norm・最終状態==族形式）。R: 12 inc閉形式のFaulhaber再導出（V 28モノミアル含む、係数正確）+10可視性領域恒等式（R1/T区間/H1偶奇/W2/V4/RS組み立て/LD組み立て/K2306楕円/K2307楕円）。E: フルレンジ[1,110]双条件（全10族の領域箱完全列挙、L_k 2,862/T 2,970/G 1,378/G~ 1,326/W 46,852/V 325,738/RS 1,149,260/LD 46,460/XR 1,890/HD 2,916点）+テンプレートsolver scan（structured==visible全族、findings=HD k=1ラインのみ6個）。E2: L_k退化拡張（108整合）。F: HD k=1ライン（文法再生a∈[0,40]+フルレンジ双条件+6可視）。S: cap sweep 141状態（閾値==inc）。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-family-visibility-0430z-20261214/scripts/q20_extract.py
    role: verifier
    note: "出版pin（sha256 de8329e2...、K2306 XRキットMANIFESTとbyte-exact）。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-family-visibility-0430z-20261214/output/family-visibility-log.json
    role: log
    note: "全パートの機械ログ（notes・structured計数・findings・残り内訳・12,980個の4ブロック残り状態リスト（m+ブロック形式、次の族化ターゲット入力））。2回実行byte-identical。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-family-visibility-0430z-20261214/README.md
    role: manifest
    note: "キットREADME（定理陈述・下行きステップ発見の経緯・結果表・FINDING・残りcensus・再現手順・認識状態）。MANIFEST-sha256同梱。"
