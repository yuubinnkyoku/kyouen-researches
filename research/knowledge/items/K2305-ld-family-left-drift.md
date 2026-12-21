---
id: K2305
title: "LD(a,c,s,t)左ドリフト族（sufficiency proved）: 25非V 4ブロックチェーンの群B（左ドリフト1/2文法・6チェーン20メンバー18状態）が4パラメータ族LD(a,c,s,t)に完全統一——到達可能性文法が記号証明で全称機械検証（健全な正確下界プローバ・場合分割はt=0/t>=1のみ・1729チェック）、inc恒等式は厳密代数、cap-20窓[3,22]で29状態biconditional、census B 18状態byte-exact"
kind: theorem
status: proved
date: 2026-12-14
topics: [s0-parabola-moment-curve, boundary-families, ld-left-drift-family, exchange-graph, census-reconciliation, reachability-grammar, inc-closed-form, ld-lattice-geometry]
aliases: [ld-family, theorem-ld, left-drift-family, group-b-family, ld-window-biconditional, ld-lattice-asymmetry]
relations:
  - type: extends
    target: K2304
    note: "K2304残課題（群B=左ドリフト1/2文法・6チェーンの族化）の**完全回答（sufficiency側）**。群Bの全状態（census 20メンバー・18ユニーク）が4パラメータ族 LD(a,c,s,t)(m) = {−(a+1)}∪[−c,−c+s]∪[s,s+t]∪[4+s+t,4m]、ドメイン a>c≥2, s∈{0,1}, t≥0、関係式 s=0: m=a+c+7+3t / s=1: m=a+2c+9+3t に帰着し、**到達可能性文法 (0,0),(0,1)^a,(1,1),(1,2)^c,(2,2),(2,3),[s=1: (2,3)^(c−1),(2,2),(2,3)],[(3,3),(3,4)]^t が記号証明（ld_symbolic.py）でドメイン全点について全称機械検証**された（状態形式は関係式代入後 (a,c,t,u) アフィン、全合法性/マージ/非マージ/空性決定が正確アフィン比較、プローバは逐変数正確最小化でfの正確な下界のみを出す健全設計、場合分割はP5/C2の余り空性がちょうどt=0で反転するt=0/t≥1のみ、c=2はextrasループu∈[0,c−3]の空範囲として無場合分割で吸収）。全ステップ合法かつinc=2(y−x)+2≥4単調、ゆえに **r(LD)=inc(LD)= s=0: m²+(a+1)²+c²−3t²−12t−14 / s=1: m²+(a+1)²+c²+(c−1)²−3t²−18t−29**（inc恒等式 inc=Σ(state)−Σ(W(m)) はld_groundwork.pyで厳密代数証明済み・経路独立）。census側会計: 6 Bチェーン全メンバーbyte-exact再現、inc三重一致、cap-20窓[3,22]で29予測状態（18 census+11新規）のbiconditional、type II walkのs=1非対称（m+1）"
  - type: extends
    target: K2303
    note: "K2303次課題「25非V 4ブロックチェーンの族化」の群B側を閉じた（群AはK2304 Theorem RS）。25チェーンのうち10本がLD状態を含む（idx 7,8,15,17,18,19,20,21,22,24）。これで群A+群Bの族化チェーンは完了し、残るは個別文法11本"
  - type: related
    target: K2302
    note: "Theorem V（K2302）・Theorem RS（K2304）と同じ手法のLD版: アフィン状態形式の記号全称検証。LD版で確定した設計原則: ①プローバは逐変数の**正確最小化**のみ（負係数の変数を下界代入する設計は非有界ドメインで不健全——2a−3cが偽の有限下界で通る——採用不可）、②ループの上界がパラメータに依存するならu最小化を最初に（その後のa:=c+1等で上界式が失われる）、③t:=T+kの再パラメータ化はT≥0がプローバのt最小値0と一致する限り正確、④空範囲のループ証明はvacuousに健全（c=2のextras）、⑤種(0,0)ステップを入れ忘れない（旧ドラフトはpost-(0,0)状態から開始していた）"
artifacts:
  - path: research/experiments/parabola-ddim-moment-curve-s0-ld-family-groundwork-0337z-20261214/scripts/ld_symbolic.py
    role: verifier
    note: "Theorem LDの記号sufficiency証明（LD_SYMBOLIC_OK・1729チェック・3回実行byte-identical）。正確アフィンプローバ（_min_sub: u→a→c→t逐変数正確最小化、非有界はNone=loud FAIL）、マージは正確等式（merge-lo/merge-hi）か厳密分離（below/above）、決定不能はエラーで場合分割要求。位相: P0種(0,0)→P1 (0,1)^a→P2 (1,1)→P3 (1,2)^c→P4 (2,2)→P5 (2,3)→s=0: rounds / s=1: extras+close+rounds、各ループ=entry form+generic保存+明示的last step。8具体点（a≤40, t≤12 / a≤30, t≤9）を出版sym_applyでリプレイし記号最終形式と完全一致"
  - path: research/experiments/parabola-ddim-moment-curve-s0-ld-family-groundwork-0337z-20261214/scripts/ld_groundwork.py
    role: verifier
    note: "グラウンドワーク検証器（parts S1-S6・LD_GROUNDWORK_OK・63072チェック・2回byte-identical）。S1: cap-20窓[3,22]完全(a,c,s,t)走査→29予測状態のbiconditional（1,960到達可能4ブロック状態走査・1,931非LD）。S2: census B 20メンバーbyte-exact再現・格子交差（chain 3∩4がm=18、chain 1∩4がm=20で状態共有=grouping非partition）。S3/S6: 文法の有限検証（29窓状態+20,352点ボックス+6遠点）。S4: inc恒等式+閉形式（1,710点関係グリッド）。S5: 格子幾何（type I/+2m、type II s=0:+2m s=1:+1m非対称、9 walk成分）"
  - path: research/experiments/parabola-ddim-moment-curve-s0-ld-family-groundwork-0337z-20261214/output/ld-symbolic-log.json
    role: data
    note: "1,730機械チェック行（checks: 1729）"
  - path: research/experiments/parabola-ddim-moment-curve-s0-ld-family-groundwork-0337z-20261214/output/ld-groundwork-log.json
    role: data
    note: "68機械チェック要約行（checks: 63072）"
---

# LD(a,c,s,t)左ドリフト族: 群Bの完全統一（sufficiency proved）

## 1. 対象と主張

K2304が残課題とした「25非V 4ブロックチェーンの族化」のうち、群B（左ドリフト1/2文法・6チェーン・census 20メンバー18ユニーク状態）を閉じた。

- **主張（PROVED・全称・sufficiency）**: 群Bの全状態は4パラメータ族
  LD(a,c,s,t)(m) = {−(a+1)} ∪ [−c,−c+s] ∪ [s,s+t] ∪ [4+s+t,4m]、
  ドメイン a>c≥2, s∈{0,1}, t≥0、関係式 s=0: m=a+c+7+3t / s=1: m=a+2c+9+3t
  の状態形式であり、W(m)から文法
  (0,0), (0,1)^a, (1,1), (1,2)^c, (2,2), (2,3),
  [s=1: (2,3)^(c−1), (2,2), (2,3)], [(3,3),(3,4)]^t
  で到達可能（**記号証明・ドメイン全点**）。全ステップが合法（y−x≥1、x≠y+2、inc=2(y−x)+2≥4単調）で、全マージ/非マージ/空性決定が正確アフィン比較で無条件。ゆえに
  **r(LD(a,c,s,t)(m)) = inc(LD) = s=0: m²+(a+1)²+c²−3t²−12t−14 / s=1: m²+(a+1)²+c²+(c−1)²−3t²−18t−29**
  （inc恒等式 inc=Σ(state)−Σ(W(m)) は厳密代数、経路独立は自明に従う）。任意のcap cに対する存在域はこの二次不等式と関係式のパリティ領域で決まる（Theorem V/RSと同型）。
- **census側の帰結（computed・機械検証）**:
  1. census B 6チェーン全20メンバーがパラメータ化・byte-exact再現・canon path一致・inc三重一致（閉形式==BFS inc==経路inc）。census Bは18ユニーク状態（chain 3∩4がLD(5,3,0,1)@18、chain 1∩4がLD(5,2,0,2)@20で交差=grouping非partition、RSスライスと同様）。
  2. cap-20窓[3,22]完全走査: 29予測LD状態（18 census+11新規 (3,2,0,0)@12, (4,2,0,0)@13, (4,3,0,0)@14, (3,2,0,1)@15, (5,3,0,0)@15, (3,2,1,0)@16, (4,3,0,1)@17, (4,2,1,0)@17, (6,4,0,0)@17, (3,2,1,1)@19, (4,3,1,0)@19）の双方向biconditional（1,960到達可能4ブロック状態走査・1,931非LD）。
  3. 格子幾何: type I walk (a,t)→(a−1,t+1) は+2m、type II walk (c,t)→(c−1,t+1) はs=0で+2m・**s=1で+1m（非対称）**。29窓状態は9 walk成分（サイズ1,1,1,2,2,4,4,6,8）。出版25チェーン中10本がLD状態を含む（idx 7,8,15,17,18,19,20,21,22,24）、6状態がcensus不可視（s=1部分族とそのs=0小m周縁）。
- **明示的にNOT proved（necessity）**: 到達可能なLD形状状態が関係式を満たし族に属するという**必要性方向はcap-20窓[3,22]の有限完全列挙のみ**（ld_groundwork S1）。窓外のLD網羅性（到達可能4ブロック状態のLD説明可能性）も同様に窓計算のみ（rs_family Part E類推が残課題）。

## 2. 方法

Theorem V（K2302）/Theorem RS（K2304）のcomposite座標決定手続きのLD版。関係式代入後、文法に沿う全状態形式が (a,c,t,u)（u=ループ変数）アフィンになるので、全決定（合法性/マージ/非マージ/空性）を正確アフィン比較で証明。プローバ _min_sub は**逐変数の正確最小化のみ**（u→a→c→tの順、uはそのアフィン上下界での代入、aは係数正のときc+1、cは2、tは0、非有界係数はNone=loud FAIL）で、負係数変数を下界代入する旧設計（非有界ドメインで不健全、例: 2a−3c）を排している。マージは正確等式（merge-lo: p==lo−1、merge-hi: p==hi+1）か厳密分離（below: p≤lo−2、above: p≥hi+2）で決定、決定不能はエラーで場合分割を要求。場合分割はt=0/t≥1のみ（P5/C2余り空性がちょうどt=0で反転、t≥1はt:=T+1再パラメータ化でT≥0がプローバのt最小値0と正確一致）。**c=2/c≥3の分割は不要**: s=1のextrasループu∈[0,c−3]はc=2で空範囲（vacuousに健全）、最終extra u=c−2で歩くシードがB2に正確等式で合流。種(0,0)ステップからW(m)まで遡って証明。ld_symbolic.py 3回実行byte-identical（1729チェック）、8具体点を出版sym_applyでリプレイし記号最終形式と完全一致。ld_groundwork.py 2回byte-identical（63072チェック、有限側の補強）。

## 3. 未解決・次課題

- **必要性方向（Part E類推）**: 窓外での「到達可能LD形状状態⇒関係式・族所属」の全称証明がTheorem LDの残り半分。rs_family.py Part Eのbiconditional手続きのLD版。
- 25非Vチェーンのうち残る**個別文法11本**の族化（群A=RS 8本+格子直線4本+交差2本はK2304、群B=LD 6本は本項目で完了）。
- LD格子の方向分類の一般則（type IIのs=1非対称+1mを含む、どの方向がcap-20で可視長≥3になるか）。
- census不可視6状態の構造的位置づけ（すべてs=1部分族またはs=0小m周縁）。
