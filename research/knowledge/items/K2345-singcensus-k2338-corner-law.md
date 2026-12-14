---
id: K2345
title: "命題（b4 census 26 singletonの全会計とK2338オフ格子コーナー法則・エッジレジーム（computed））: published b4-logの26 singletonグループ（n=1・m<=110・cap 20m）が互斥3類に完全分解されること: (1) 証明済み定理族メンバー9点——K2334×2 ((4,10)@29 inc576・(1,15)@36 inc720)・K2336×2 ((8,2)@15 inc300・(6,5)@16 inc320)・K2337×3 ((1,10)@32 inc634・(2,6)@27 inc540・(3,2)@22 inc438)・K2344-OL×2 ((3,2,1)@17 inc286・(4,2,1)@19 inc374)——全9点で族文法replayがpublished閉形式の状態・incとbyte-equalかつpublished canonが族文法pathそのもの、(2) K2338オフ格子コーナー4点（(4,3,2)@15 inc246・(5,3,2)@16 inc288・(6,3,2)@17 inc334・(5,4,2)@17 inc328——下記コーナー法則のf=2可視点）、(3) 未主張shape 13点（sporadic small 3: @2 inc40・@3 inc60・@5 inc100／tail-(3,4) 2: @19 inc366・@20 inc376／loop-(2,3) 4: @20 inc370・@21 inc420・@22 inc440・@26 inc520／alt-chain 3: @23 inc452・@23 inc456・@27 inc534／mixed 1: @21 inc416）で26=9+4+13。各singletonについてbfs(m,20m)をスクラッチ再導入しcensus所属・canon parent-tree整合・累積inc==記録incを検証（S1・26/26）。コーナー法則（computed・220点）: K2338文法 (0,0),(0,1)^b,(1,1),(1,2)^d,(2,2),(2,3)^f はくさび b>=d+1>=2・1<=f<=d-1・m_corner=b+d+f+6<=110 の全220格子点でコーナーm_cornerにおいて完走（0停滞）し4ブロック状態 ((-1-b,-1-b),(-d,-d),(1-f,1-f),(4,4m)) に到達、総incはm非依存の二次形式 QF(b,d,f)=2(b^2+d^2+f^2+bd+bf+df)+14b+12d+10f+24（220/220 byte-equal・正規方程式fitは220点全てでrank飽和・不一致0）。可視性（cap差 20*m_corner-QF>=0）はちょうど14点でf値による完全分割: f=2の4点がちょうどpublished K2338 singleton（状態・inc・canon==文法pathすべてbyte-equal）、f=1の10点 ((3,2,1)@12 gap90・(4,2,1)@13 gap76・(4,3,1)@14 gap64・(5,2,1)@14 gap58・(5,3,1)@15 gap44・(5,4,1)@16 gap26・(6,2,1)@15 gap36・(6,3,1)@16 gap20・(6,4,1)@17 gap0・(7,2,1)@16 gap10) はsingletonではなく、そのcanonは文法pathそのもので、かつそのcanonは255 leftover canon集合の外側（＝published b4分解の証明済み側——K2310テンプレート被覆または6ラダー族被覆のいずれかに位置するcomputed fact）、(6,4,1)@17はgap=0（inc==capの厳密一致）。エッジレジーム（computed・220点）: m_corner-1では全pushが発火しpre-corner状態 ((-1-b,-1-b),(-d,-d),(1-f,1-f),(4,4m-5),(4m-3,4m-3)) に到達（総inc QF+6(m_corner-1)）、m_corner+k（k=1..5検証）では開放状態 ((-1-b,-1-b),(-d,-d),(1-f,1-f),(3,2+k),(4+k,4m)) に到達（総inc QF+2(m_corner-3)k——文法は傾き2(m_corner-3)のrayとしてコーナーを超えて継続）、m_corner-2未満は不規則（(3,2,1)はm=10=m_corner-2で停滞するがm=9では完走するなど）で本項は主張しない。grade: computed（有限census/grid事実の機械検証・普遍主張なし）。コーナー法則の全称昇格（K2344 OL1-OL3機構——MP多項式環・コーナーオラクル・d_minus_s系リンク——によるK2338-OL定理）が次課題。"
kind: proposition
status: computed
date: 2026-12-14
topics: [s0-parabola-moment-curve, b4-leftover, singleton-structure, census-visibility, off-lattice-corner-law, family-template, closed-form-derivation, census-edge-law, quadratic-inc-form, edge-regime, open-ray-slope]
aliases: [singcensus, singleton-census, k2338-corner-law, l3-singcensus-1715z]
relations:
  - type: extends
    target: K2338
    note: "K2338がstep 10で族外開示した4オフ格子singleton (4,3,2)@15・(5,3,2)@16・(6,3,2)@17・(5,4,2)@17が、K2338文法のオフ格子スライス 1<=f<=d-1 のコーナー法則（m_corner=b+d+f+6・状態((-1-b,-1-b),(-d,-d),(1-f,1-f),(4,4m))・QF二次形式）のf=2可視点としてcomputed gradeで説明された。f=dに戻すとE1/E1b（3ブロック状態・Y収束）が再現され、コーナー法則とオン格子定理はf<d/f=dの格子関係で分割（K2344のOL/オン格子がf=e/f<=e-1で分割したのと同型）。全称昇格（K2338-OL）が次課題。"
  - type: extends
    target: K2331
    note: "step 17: 26 singletonの全会計（26=9証明済み+4 K2338コーナー+13未主張shape）。13点のshape分類（sporadic 3・tail-34 2・loop-23 4・alt-chain 3・mixed 1）は次期テンプレート証明の自然な標的リスト。"
  - type: related
    target: K2344
    note: "K2344のOL1-OL3（系列初のオフ格子singleton定理）の直接類似: K2344では可視コーナー2点がV(b,e,f)の単調性で全称決定されたのに対し、本項はK2338側コーナーのcomputed版（220点・可視14点・f分割）。S2の9点検証にK2344-OL×2を含む。全称昇格に使うべき機構（MP環・コーナーオラクル・d_minus_s）はK2344で確立済み。"
  - type: related
    target: K2342
    note: "26 singletonのうちquasi rayのanomalous prefixに携帯される点はなく（26全てがsingletonグループ）、quasi側との会計境界は本項で再確認（S1のparent-tree整合がb4-logの26グループと独立に一致）。"
  - type: depends_on
    target: K2310
    note: "census意味論（inc=状態量 norm(X)-norm(W)・可視⟺inc<=cap 20m）の上でS1/S5のcensus再導入とleftover canon照合を実行。f=1可視コーナー10点の『leftover外＝証明済み側』はK2310テンプレート被覆と6ラダー族被覆の和集合がleftoverの補集合であるというpublished分解の定義に基づくcomputed fact。"
  - type: depends_on
    target: K2314
    note: "b4-log.json（255グループ・leftover 10,419・census 26,954）をpin済み入力として使用（sha256 c32c178b...）。S0でchecks=273・census_total=26,954・sum n=10,419を再検証。"
artifacts:
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-singcensus-1715z-20261214/scripts/singleton_census.py
    role: verifier
    note: "SINGCENSUS_OK checks=4,946、2回実行byte-identical（stdout/stderr/output JSON）、<1秒。S0 pin+b4-log不変量・S1 26 singletonのbfsスクラッチ再導入・S2 9証明済みメンバーの閉形式byte-equal・S3 コーナー法則220点・S4 K2338 4 singleton byte-equal・S5 可視14点のf分割（f=1の10点はcanon==文法pathかつleftover 255 canon外）・S6 13点shape分類（3/2/4/3/1）・S7 会計26=9+4+13・S8 エッジレジーム220点（X'+開放ray）。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-singcensus-1715z-20261214/output/singcensus_output.json
    role: output
    note: "機械ログ（stage毎サマリ・S5のf=1可視10点のgap表・S6の13点shape表込み）。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-singcensus-1715z-20261214/README.md
    role: documentation
    note: "3 headline構成: 26 singleton全会計・K2338コーナー法則（computed）・エッジレジーム。gradeと次課題（K2338-OL全称証明）を明記。"
---

## 命題

冒頭titleのとおり。対象はpublished b4 census（1145z kit）の255 leftover canonグループのうち26 singletonグループ（n=1・mlo==mhi・kind=singleton）の全accountingと、K2338が族外開示した4オフ格子singletonを説明するコーナー法則のcomputed検証。

## 検証ステージ（singleton_census.py・SINGCENSUS_OK checks=4,946・2回実行byte-identical・<1秒）

- **S0**: 依存pin（q20_extract.py de8329e2...・b4-log.json c32c178b...）とb4-log不変量（singleton 26・グループ255・sum n=10,419・census_total 26,954・checks 273・全singletonがmlo==mhi）。
- **S1**: 26 singleton各点についてbfs(m,20m)をスクラッチ実行し、published canonをW(m)からfollow、(a) 完走、(b) 累積inc==記録inc、(c) 到達状態がcensus内、(d) BFS parent-treeのcanon==published canon、を検証（26/26）。
- **S2**: 9証明済みメンバー。族文法（K2334: (0,0),(0,1)^b,(1,1),(2,2)^d／K2336: (0,0),(0,1)^b,(1,1),(1,2)^d／K2337: (0,0),(0,1)^b,(1,1),(1,2)^b,(1,1),(1,2)^b,(1,1),(2,2)^e／K2344-OL: (0,0),(0,1)^b,(1,1),(1,2)^b,(1,1),(1,2)^e,(2,2),(2,3)^f）をsingletonのmでreplayし、published閉形式F・incとbyte-equal、b4-log記録のcanon follow状態・incともbyte-equal（9/9・全点でpublished canon==族文法path）。
- **S3**: K2338コーナー法則。格子 b∈[2,12]・d∈[1,min(b-1,11)]・f∈[1,d-1]・m_corner=b+d+f+6<=110（220点）で文法 (0,0),(0,1)^b,(1,1),(1,2)^d,(2,2),(2,3)^f をm_cornerでreplay: 完走220/220・状態((-1-b,-1-b),(-d,-d),(1-f,1-f),(4,4m)) byte-equal 220/220・総inc==QF(b,d,f)=2(b^2+d^2+f^2+bd+bf+df)+14b+12d+10f+24 220/220。QFは基底[1,b,d,f,b^2,d^2,f^2,bd,bf,df]の正規方程式（Fraction・Gauss消去）で一意決定し220点全てで厳密一致（rank飽和・fit不一致0）。コーナースライスでincがm非依存（二次形式のみ）なのは系列でK2344 OL2（これもm非依存二次形式）に続く2例目。
- **S4**: K2338 4 singleton (4,3,2)@15・(5,3,2)@16・(6,3,2)@17・(5,4,2)@17: コーナー法則の予言（m_corner・状態・QF）とpublished b4-log記録が状態・inc・canon（==文法path）すべてbyte-equal（4/4）。
- **S5**: 可視コーナー分類。20*m_corner-QF>=0はちょうど14点。f=2の4点==S4の4 singleton（集合として一致）。f=1の10点: bfs(m,20m)でcorner状態のcensus所属・BFS inc==文法inc・parent-tree canon==文法pathを検証し、そのcanonが255 leftover canon集合に含まれないことを確認（10/10）——これらの状態はpublished分解の証明済み側（K2310テンプレート被覆または6ラダー族被覆）に位置する。gapは90/76/64/58/44/26/36/20/0/10で、(6,4,1)@17はinc==cap厳密一致。
- **S6**: 残り13点のshape分類（記述的分類・族所属は主張しない）: m<=5のsporadic small 3点（@2 inc40・@3 inc60・@5 inc100）・canonが(3,4)を含むtail-34 2点（@19 inc366・@20 inc376）・最初の(2,3)以降に(2,2)を2回以上含むloop-23 4点（@20 inc370・@21 inc420・@22 inc440・@26 inc520）・(1,1)が4回以上のalt-chain 3点（@23 inc452・@23 inc456・@27 inc534）・その他mixed 1点（@21 inc416）。分類規則はcanonの形状素性のみで決定（決定性・2回実行で同一）。
- **S7**: 会計 26=9+4+13。
- **S8**: エッジレジーム220点: m_corner-1でpre-corner状態 ((-1-b,-1-b),(-d,-d),(1-f,1-f),(4,4m-5),(4m-3,4m-3))（総inc QF+6(m_corner-1)）、m_corner+k（k=1..5）で開放状態 ((-1-b,-1-b),(-d,-d),(1-f,1-f),(3,2+k),(4+k,4m))（総inc QF+2(m_corner-3)k）。開放rayの傾き2(m_corner-3)はm依存（K2344 OLの傾き0（不滅）と対照的）。m_corner-2未満は不規則（sporadic停滞。例: (3,2,1)はm=10で停滞・m=9で完走）で主張しない。

## 意義

1. **26 singleton問題のcomputed閉鎖**: K2331分解の最後の未accounting要素だった26 singletonが、9（証明済み定理の構造的帰結）+4（K2338コーナー法則のf=2可視点）+13（未主張・次期標的）に完全分解された。13点のshape分類は、45族テンプレートのうち未証明36テンプレートの優先順位づけに直接使える標的リスト。
2. **K2338オフ格子singletonの説明**: K2338が「族外」として開示した4点が、K2344 OL1-OL3と同型のコーナー機構（f<dスライスがm_corner=b+d+f+6で4ブロック状態に完走）で説明された。可視コーナーがちょうど14点でf値による完全分割（f=2→singleton・f=1→証明済み側）を成すのは、K2344のV(b,e,f)単調性による2点決定と対をなすcomputed事実。
3. **エッジレジームの3層構造**: pre-corner X'（tot=QF+6(m_corner-1)）→コーナー（QF）→開放ray（傾き2(m_corner-3)）という、K2338 E1/E1b（オン格子のm0-1/m0-2層）のオフ格子版にあたる3層が220点で確認された。オン格子E1bのX状態（((−1−b,−1−b),(−d,1−d),(4,4m−1),(4m+1,4m+1))型）とX'（((−1−b,−1−b),(−d,−d),(1−f,1−f),(4,4m−5),(4m−3,4m−3))）の対応は、merge恒等式がf=dで発火することのもう一つの現れ。

## gradeと次課題

本項はcomputed grade（220点grid+26点censusの有限機械検証）であり、コーナー法則・エッジレジームのm・b・d・fに関する普遍性は主張しない。次課題はK2338-OL全称定理: K2344のOL1-OL3機構（MP多項式環・Dom/Oracleコーナー置換・d_minus_s系no-mergeリンク・可視性関数の単調性kill）をK2338文法に適用し、(a) 完走+コーナー状態到達の全称証明、(b) QFの多項式恒等式化、(c) 可視性関数 20(b+d+f+6)-QF のb・d・f単調性と可視14点の全称決定、(d) X'/開放rayレジームの全称化、を目指す。S3/S5/S8の220点がその有限証拠基盤。

11x11空盤: UNKNOWN。verdicts不消費。check.py/build.py未実行（repo checkoutなし・fast-lane慣例）。
