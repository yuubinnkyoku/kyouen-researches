---
id: K2296
title: "s0モーメント曲線 cap別到達可能集合のsharp閾値曲線と純粋値フィルタ構造（Theorem U3: 全cap形式κm・14m−70・14m−14のtight閾値M(C)を完全決定——M(κm)=2κ−1 [κ∈2..13]・⌊220/(22−κ)⌋+1 [κ∈14..20]・M(14m−70)=19・M(14m−14)=26。Theorem U4: r(X)=inc(X)が全在庫状態・全m∈[1,110]で0例外——capは全m≥1で純粋な値フィルタ。境界エントリースペクトルρ(m)の閉形式と、最初の非アフィン（二次inc）状態族Q/Q̃の発見。S41/S54同一視がTheorem Q/Q′の全レンジに拡大）"
kind: proposition
status: proved
date: 2026-12-13
topics: [s0-parabola-moment-curve, mu-spectrum, exchange-graph, reachable-set, cap-threshold, boundary-families]
aliases: [theorem-u3, cap-threshold-curve, theorem-u4, pure-value-filter, rho-boundary-entry-spectrum, family-q-quadratic, family-qt-quadratic]
relations:
  - type: extends
    target: K2295
    note: "U2がopenとして残した「per-cap tight 閾値」（cap 16m を含む）を全23 cap形式（κm・κ∈[0,20]・14m−70・14m−14）で完全決定。m≥111側はU2でproved、[M(C),111)帯は有限完全列挙、sharpnessはM(C)−1のbinding witnessで確定。さらにU4（r(X)=inc(X)・全m∈[1,110]・全状態・0例外）により、U2の「capは値フィルタ」構造が**全m≥1**に拡大し、閾値111の正体が境界状態の消滅（B(m)=∅）だけであることが確定した"
  - type: extends
    target: K2284
    note: "S41/S54とフィルタ済S20の同一視（K2295系U1）がTheorem Q/Q′の閾値レンジまで拡大: M(14m−70)=19≤22・M(14m−14)=26≤50 なので、S41(m)=S20(m)∩{inc≤14m−70} は全m≥22で、S54(m)=S20(m)∩{inc≤14m−14} は全m≥50で成立（Q/Q′の到達可能集合とU3の閾値帯の交差で従う）"
  - type: extends
    target: K2288
    note: "境界分解（426族+833ワンオフ）をverbatim再生成・全m検証（0 phantom）した上で、ワンオフ・プールに**非アフィン（二次inc）状態族Q/Q̃が潜んでいた**ことを発見: Q(m)={−1}∪[0,m/2−2]∪[m/2+1,4m]（偶数m・inc=m(m+2)/2・正準チェーン(0,0)+(1,1)×(m/2−1)・全偶数m∈[2,38]で存在・m≥40でinc>capにより不在は証明）とQ̃(m)={−2}∪[0,(m−5)/2]∪[(m+1)/2,4m]（奇数m・inc=(m+1)(m+3)/2）。アフィンpair-fitは(m,m+1)ロックステップ依存なので片側パリティ族は絶対にfitされずワンオフに分類される——833ワンオフのうち少なくとも36個（Q 19+Q̃ 17）はこの2族のメンバー。またB415（inc 22m−220・区間[23,110]・状態((-1,9),(11,m-12),(m-10,4m))）が[33,111)在庫のB119と同一族で、**m∈[23,110]全域で唯一の境界最小型**であることを確定"
  - type: related
    target: K2293
    note: "2150zレーンの「cap適合≠到達可能性」のシャドーイング教訓と対照的に、状態レベルでは**全m≥1で上方シャドーイングが存在しない**ことがminimax解析（Dijkstra・r(X)=最小到達cap）で確定: r(X)=inc(X)が全在庫状態で厳密成立（0例外）し、任意cap Cでreachable(m,C)={X∈reachable(m,20m): inc(X)≤C}。cap適合=到達可能性が状態レベルでは常に成り立つ"
  - type: related
    target: K2289
    note: "偶数性補題と整合: ρ(m)の全値（m(m+2)/2・(m+1)(m+3)/2・22m−220・10）は偶数（Q: m(m+2)/2は偶数mで偶数・Q̃: (m+1)(m+3)/2は奇数mで偶数・B415: c,dとも偶数）"
artifacts:
  - path: research/experiments/parabola-ddim-moment-curve-s0-cap-threshold-curve-2259z-20261213/scripts/cap_threshold_curve.py
    role: verifier
    note: "S1-S6全チェック（2回実行byte-identical・sha256 9644977b...）。S3閾値曲線23形式×[1,112]、S5 minimax r==inc（0例外）+ρ閉形式assert+曲線のρ再現、S6 Q/Q̃/B415の全assert"
  - path: research/experiments/parabola-ddim-moment-curve-s0-cap-threshold-curve-2259z-20261213/output/cap-threshold-curve.json
    role: experiment-output
    note: "閾値曲線全データ（M(C)・mismatch m・binding witness・ρ(m)テーブル・Lemma M統計）"
  - path: research/experiments/parabola-ddim-moment-curve-s0-cap-threshold-curve-2259z-20261213/output/cap-threshold-run1.log
    role: experiment-output
    note: "検証ログ（run1 == run2・byte-identical）"
---

# cap別sharp閾値曲線・純粋値フィルタ構造・二次族Q/Q̃（Theorem U3/U4）

## 1. 対象と主張

d=2m・W=((0,m−1),(m+1,4m))（相対座標・単位交換はブロック底x→x−1×頂y→y+1・和保存・incは状態関数・累積inc≤capの状態を保持）。S20はTheorem Q20の207パターン閉形式（K2288・m≥111でproved・tight）。

- **Theorem U3（per-cap sharp閾値曲線）**: cap形式C(m)に対し
  **M(C) = min{M: ∀m≥M, 0≤C(m)≤20m で reachable(m,C(m)) = S20(m)∩{inc≤C(m)}}**
  を全23形式で完全決定:
  - κm (κ∈[0,1]): M=1（全m≥1で成立）
  - κm (κ∈[2,13]): **M=2κ−1**（binding: m=2κ−2で二次族Qのinc=m(m+2)/2=κmちょうど）
  - κm (κ∈[14,20]): **M=⌊220/(22−κ)⌋+1**（binding: 族B415=22m−220がcapに触れる最後のm）
  - 14m−70: **M=19**（binding: m=18・Q(18) inc 180≤182）
  - 14m−14: **M=26**（binding: m=25・B415 inc 330・B417 inc 336）
  - 検証: M(20m)=111はQ20のtight閾値を再現。
- **系（K2295 U1の全レンジ拡大）**: M(14m−70)=19≤22・M(14m−14)=26≤50なので、Theorem Q/Q′と組み合わせて **S41(m)=S20(m)∩{inc≤14m−70} は全m≥22で・S54(m)=S20(m)∩{inc≤14m−14} は全m≥50で成立**（同一視の有効域がm≥111からQ/Q′の閾値レンジまで拡大）。
- **Theorem U4（純粋値フィルタ・全m≥1）**: r(X):=Xが到達可能な最小cap（minimax path値・cap 20m状態グラフ上のDijkstraで緩和 r[v]=min(r[v],max(r[u],inc[v]))）。**r(X)=inc(X) が全m∈[1,110]・reachable(m,20m)の全状態（S20・境界とも）で0例外**。よって**全m∈[1,110]・全cap C∈[0,20m]で reachable(m,C)={X∈reachable(m,20m): inc(X)≤C}**（23形式だけでなく全capに一括で成立）。m≥111ではU2で同一の式（在庫=S20）。**capはどのmでも到達可能状態集合を再構成しない——U2の閾値111は境界状態の消滅だけで決まる**。特に包含側 S20(m)∩{inc≤C}⊆reachable(m,C) は全スキャンで0欠落（missing状態ゼロ）。
- **ρ（境界エントリースペクトル）の閉形式**: ρ(m):=min inc over B(m)=reachable(m,20m)\S20(m)（U4によりmin rと一致）:
  - ρ(1)=10（sporadic状態((-1,-1),(2,3),(5,5))）
  - ρ(m)=m(m+2)/2（偶数m∈[2,22]・族Q・唯一）
  - ρ(m)=(m+1)(m+3)/2（奇数m∈[3,21]・族Q̃・唯一）
  - ρ(m)=22m−220（m∈[23,110]・族B415・唯一）
  - ρ(m)=∞（m≥111・境界状態なし）
  そして **M(C)=1+max{m∈[1,110]: C(m)≥ρ(m)}** が曲線全体を再現（23形式全てでassert）。
- **二次族Q/Q̃（最初の非アフィン状態族）**:
  - **Q(m)** = {−1}∪[0,m/2−2]∪[m/2+1,4m]（偶数m）。inc=m(m+2)/2（代数: inc=1+m²−(h−1)²−h², h=m/2——二項和テレスコープ、定義域全mで厳密機械検証）。正準チェーン **(0,0)+(1,1)×(m/2−1)**（一様）。**全偶数m∈[2,38]で存在・境界（S20外）・published分解ではワンオフ**。偶数m≥40で不在（inc=m(m+2)/2>20m・incは状態関数なので証明、BFSでm∈{40,42,60,110}を交差確認）。
  - **Q̃(m)** = {−2}∪[0,(m−5)/2]∪[(m+1)/2,4m]（奇数m・h=(m−1)/2）。inc=(m+1)(m+3)/2（代数: inc=4+(2h+1)²−(h−1)²−h²）。正準チェーン **(0,0),(0,1),(1,1),(2,2)×(h−2)**。**全奇数m∈[3,35]で存在・境界・ワンオフ**。奇数m≥37で不在（証明+交差確認）。
  - 833ワンオフのうち**36個（Q 19+Q̃ 17）はこの2族のメンバー**——ワンオフ・プールは完全 sporadic ではない。pair-fitが(m,m+1)ロックステップ依存のため片側パリティ族は構造的にfit不可能、という分解の限界を実例化。
- **Lemma M（単調チェーン）**: 207正準チェーンの1,409ステップinc形式は全m≥18で非負（m_mono=18・m=111での最小ステップ値186=K2295 G1再現）・テレスコープ恒等式206/206（G2相当）。具体スキャン[1,112]: **全チェーンがm≥21でvalidかつ単調**（悪チェーンはm≤20のみ: m=1で205個・m=12で85個等）。よってm≥21では任意capで S20∩{inc≤C}⊆reachable が従う（U4はこれがm=1から成り立つことを示す強結果）。

## 2. 構造の意味

- 閾値曲線の2つの閉形式レギームは**境界在庫の2つの支配族の交代**で説明される: 低κでは二次族Qの対角線（m=2κ−2でinc=κmちょうど）、高κではアフィン族B415=22m−220（22−κで割って220）。κ=13で両者が同じm=24で交差し、κ=14でB415が支配。
- ρ(m)は「境界状態が最初に入ってくるcap」= **capを上げたときにS20閉形式が最初に破れる瞬間**の完全な表であり、閾値曲線はその単一関数からの射影になっている。
- U4はK2293のシャドーイングの教訓（値レベルではcap適合≠到達可能性）の状態レベルでの最終回答: **状態レベルではシャドーイングはm≥111だけでなく全m≥1で存在しない**。値レベルの非シャドーイング問題は高c証人の話（K2293の対象）であり、本項と矛盾しない。

## 3. 機械検証（cap_threshold_curve.py・全PASS・2回実行byte-identical）

- S1: ステップ形式1,409・m_mono=18・min-at-111=186・具体チェーンスキャン[1,112]・Lemma M bound 21。
- S2: 境界分解verbatim再生成（q20_smallm.fit(1)）: 426族+833ワンオフ・0 phantom・全m検証（K2288 §3b再現）。
- S3: 閾値曲線23形式×m∈[1,112]: BFS vs フィルタ済S20・全cap形式でm=111,112のU2交差確認・全extraの族/ワンオフ帰属・全missing（発生なし）は自身のパターンのチェーンが悪いmでのみ起こり得ることをper-state assert。
- S4: M(20m)=111再現・S41/S54拡大系・missing 0。
- S5: minimax r(X)=inc(X) 全状態全m（0例外）・Dijkstra vs BFSの集合等式スポット検査（23形式×8標本m）・ρ閉形式の全域assert・ρからの曲線再現23形式。
- S6: Q（偶数[2,38]）・Q̃（奇数[3,35]）: 存在・境界性・厳密inc（代数検証込み）・一様正準チェーン・ワンオフ性・死亡域の証明+交差確認。ρ達成状態の一意性と同一性（[2,22]でQ/Q̃・[23,110]でB415・状態形式((-1,9),(11,m-12),(m-10,4m))を全mでassert）。閉形式 M(κm)=2κ−1 [2,13]・⌊220/(22−κ)⌋+1 [14,20] をassert。

## 4. エピステミック状態

- U3のm≥111側: **proved**（U2による）。[M(C),111)帯とsharpness: **computed**（有限完全列挙・byte-exact published機械・帯は有限で全m検証）。閉形式のレギーム構造（Q対角・B415支配）は列挙で確定。
- U4: [1,110]で**computed**（全状態の完全列挙・全capに一括成立）・m≥111はU2で**proved**。
- ρ閉形式: [1,110]で**computed**（全域assert・達成状態の一意性込み）。
- Q/Q̃のinc公式: **proved**（代数・定義域全mで厳密検証）。存在域: **computed-complete**（有限域の全列挙）・域外不在: **proved**（inc>cap）。
- B415の[23,110]支配: **computed**（全mで唯一達成状態assert）。
- Lemma M: published記号チェーン検証（再実行）+M_forms=26超の形式定常性に依存（[1,112]で具体交差）。
- 依存: q20-patterns.json（published pin 1900c3ea...）・q20 2035zキットの4スクリプト（byte-exact・pin一致）。
- 11×11空盤はUNKNOWNのまま・verdicts不消費・n11レーン不接触・generated領域不接触・check.py/build.py未実行（repo checkoutなし・fast-lane慣例・開示）・パソコン到達不可（scheduled task実行）。

## 5. 残課題・次の接続

1. ワンオフ・プールの残り797個の構造化（Q/Q̃以外の非アフィン族・値レベルでの m(m+2)/2 族の値スペクトルへの挿入位置）。
2. Q/Q̃の記号的一般化: 中間ブロック端点がm/2（傾き1/2）を含むため、(m,m+2)ロックステップ×傾き1/2アフィン形式の記号機械でQ/Q̃を全称証明する拡張（現状は有限域computed+代数）。
3. cap >20m（例: 24m）でのU2類似の閉形式（在庫がS20を超えるか・ρ̃(m)=min inc over reachable(m,24m)\S20 の構造）。
4. μスペクトルへの接続: m∈[2,38]の値 m(m+2)/2 と m∈[3,35]の値 (m+1)(m+3)/2 は小mの値空間における二次値族であり、K2286 §6のblock-sporadicモデルとの関係。
