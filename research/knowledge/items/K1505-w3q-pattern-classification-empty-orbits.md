---
id: K1505
title: "W(3,q) pencil族の空軌道のパターン分類定理: 直交パターン6分類で空軌道⊆{P1,P2}が全称証明され、P3–P6全ペアに明示的witness（定理B）、パターンサイズ閉形式（定理C）。q=11,13の軌道表を新規実測し空軌道=2個を確認"
kind: proposition
status: proved
topics: [geometry, search-methods, verification, certificates]
aliases: []
relations:
  - {type: extends, target: K1499, note: "K1499の未解決課題「q≥4で空軌道はちょうど2つの全称化は未証明、q=11,13追加検証が次課題」を解決。(i) 定理A'（全称）: パターンP1（片方⊥0・a⊥b）/P2（両方⊥0・a∤b）のペアは族のどのインスタンスにも0と同時に出現しない。K1499の定理（{e2,e1},{e2,e0}）はP1/P2の具体インスタンスで、パターンレベルへの全称一般化。補題1（パターン純粋性）と合わせ空軌道⊆P1∪P2内軌道が全称証明された。(ii) 定理B（全称）: q≥4でP3/P4/P5/P6の全ペアに明示的witness構成（P3のq≥4要件はK1502系Bのt.i.交叉≤q−1<3と同一機構）。(iii) q=11,13の軌道表を新規実測（15/17軌道、空はP1/P2軌道の(1,12),(1,133)/(1,14),(1,183)ちょうど2個）。残る条件はG0のP1/P2上推移性のみ（q=2..13の9値で実証、Stab版は補題2で全称証明）"}
  - {type: extends, target: K1502, note: "K1502系B（q≤3ではt.i.直線の3点交叉が不可能→q=3の追加空軌道{z,z±p}の空性）と定理BのP3構成要件（line(0,a)∖{0,a,b}にr,x0の2点が必要→q≥4）が同一視点から導かれることを明示。q=3でP3ペア12個が全て構成不能なことを全ペア走査で実測"}
  - {type: related, target: K1500, note: "q=9軌道表（13軌道・空は(1,10),(1,91)）とREP行完全一致。本kitの軌道計算はw39gf.jsと同一のcanonical transvection生成元"}
  - {type: related, target: K1490, note: "族membershipはK1490公式 B=(Π_r∖∪T_i∖{r})∪(∪T_i^⊥∖{r})をそのまま使用。定理A'/Bは族の性質の全称証明で分類予想を前提としない"}
  - {type: extended_by, target: K1507, note: "主系の残条件「G0のP1/P2上推移性」をK1507が全称証明（補題1: Nの点軌道3個の厳密ベクトル2段構成、補題2: G_K=⟨τ_u: u∈⟨e2,p0⟩⟩の平方和推移性、定理1/2）し、q≥4の全素数冪で空軌道=2が定理化。次候補(d)「軌道数の一般式」もK1507が解決（q+4/2q+3・分類key (pattern,t-class,collinear)・軌道サイズ閉形式・q=16,17,19軌道表の新規実測）"}
artifacts:
  - {path: research/experiments/w44-empty-orbit-universality-20261201/w44-PROOF.md, role: proof, note: "定理A'（P1/P2禁制・場合分け完全: L1/L2補題+全A/M所属列挙+商根基論法）、定理B（P3/P4/P5/P6の明示witness構成・標数非依存）、定理C（パターンサイズ閉形式の数え上げ証明）、補題1（パターン純粋性）、補題2（Stab推移性・構成的）、主系（空軌道分類）"}
  - {path: research/experiments/w44-empty-orbit-universality-20261201/README.md, role: manifest, note: "結果サマリ表（q=2..13全ペア走査・bug全0・軌道数・空軌道実測）、published照合、開示（全称証明と実証の区別）"}
  - {path: research/experiments/w44-empty-orbit-universality-20261201/w44.js, role: verifier, note: "GF(q) q∈{2..13,16,25,27}（GF(16)=F2[x]/(x4+x+1), GF(25)=F5[x]/(x2+2), GF(27)=F3[x]/(x3+2x+1)）。族membership・パターン分類・constructWitness・deepCheck（サイズ・blocking・T妥当性・0,a,b∈B）・G0軌道BFS・buildG（補題2構成の数値検証）"}
  - {path: research/experiments/w44-empty-orbit-universality-20261201/outputs/w44_q11_orbits.txt, role: data, note: "q=11 新規実測: NP=1464、15軌道、P1 rep(1,12) size15972・P2 rep(1,133) size7986が空軌道、P3–P6全ペアwitness（bugs=0）、P1/P2 single-orbit、impure=0"}
  - {path: research/experiments/w44-empty-orbit-universality-20261201/outputs/w44_q13_orbits.txt, role: data, note: "q=13 新規実測: NP=2380、17軌道、P1 rep(1,14) size30758・P2 rep(1,183) size15379が空軌道、P3–P6全ペアwitness 2782494件（bugs=0）、single-orbit"}
  - {path: research/experiments/w44-empty-orbit-universality-20261201/outputs/w44_q3_orbits.txt, role: data, note: "q=3: P3ペア12個が全て構成不能（定理Bのq≥4要件どおり）で空軌道3個（K1499/K1502どおり）、P4/P5/P6は全ペアwitness、published 7軌道とREP一致"}
  - {path: research/experiments/w44-empty-orbit-universality-20261201/outputs/w44_q2_orbits.txt, role: data, note: "q=2: P6は16ペア中12ペアのみwitness（共線型）、P3/P4/P5は構成不能、空軌道6個（K1490分類どおり）"}
  - {path: research/experiments/w44-empty-orbit-universality-20261201/outputs/w44_q5_orbits.txt, role: data, note: "q=5: published 9軌道とREP完全一致（targets の n_i=0 軌道=(1,6),(1,31) が P1/P2 軌道と一致）、impure=0・補題2 40/40"}
  - {path: research/experiments/w44-empty-orbit-universality-20261201/outputs/w44_q7_orbits.txt, role: data, note: "q=7: published 11軌道とREP完全一致、空は(1,8),(1,57)=P1/P2軌道（published n_i=0と整合）"}
  - {path: research/experiments/w44-empty-orbit-universality-20261201/outputs/w44_q16_sample.txt, role: data, note: "GF(16) サンプル: P3サンプル99+P4/P5/P6各300ペアでwitness全成功・deepCheck bad=0"}
  - {path: research/experiments/w44-empty-orbit-universality-20261201/outputs/w44_q25_sample.txt, role: data, note: "GF(25) サンプル: P3サンプル17+P4/P5/P6各300ペアでwitness全成功"}
  - {path: research/experiments/w44-empty-orbit-universality-20261201/outputs/w44_q27_sample.txt, role: data, note: "GF(27) サンプル: P3サンプル16+P4/P5/P6各300ペアでwitness全成功"}
---

# W(3,q) pencil族の空軌道のパターン分類定理

## 命題

W(3,q)（K1490 pencil族、記号はw39 kit）において、点0（=e3）と異なるペア{a,b}を
点0に関する**直交パターン**で6分類する:

- **P1**: 片方だけ⊥0 かつ a⊥b
- **P2**: 両方⊥0 かつ a∤b
- **P3**: 両方⊥0 かつ a⊥b（⟺ 0,a,b 共線）
- **P4**: 片方だけ⊥0 かつ a∤b
- **P5**: どちらも∤0 かつ a⊥b
- **P6**: どちらも∤0 かつ a∤b

**(1) 定理A'（全称・PROVED）**: いかなる素数冪qでも、族のどのインスタンスBも
点0を含むとき、P1/P2パターンのペア{a,b}を0と同時に含まない。
証明はK1499のw39 PROOFの場合分けをパターン性質のみに一般化:
L1（A側の点がM側の点に直交→T_i経由で矛盾）、L2（0,a∈M側→j=hなら
t.i.直線line(0,a)∋rがT=rを生み、j≠hならx0=λ0+μa（λ,μ≠0）が
全M側点vの⊥x0強制と衝突）、全A所属は商Π_0/span{0}の根基論法で矛盾。
K1499の{e2,e1}（P1）・{e2,e0}（P2）は特別な場合として回収。

**(2) 補題1（全称）**: パターンはG0不変で、各G0軌道は単一パターンに含まれる。
よって**空軌道⊆P1∪P2内の軌道**（定理A'と合わせ全称）。

**(3) 定理B（全称・明示構成）**: q≥4でP3–P6の全ペアに明示的witness
(r,x0,{T_i})がある（P3はq≥4、P4/P5/P6はq≥3で構成、標数非依存の閉形式）。
P3のq≥4要件はK1502系B（t.i.直線交叉|ℓ∩B|≤q−1<3で3点交叉不可能）と
同一機構。実機ではq=3,4,5,7,8,9,11,13の全ペア走査でnowitness=0（q=3のP3
12ペアのみ構成不能・publishedと整合）。

**(4) 定理C（全称・数え上げ証明）**: |P1|=q³(q+1)、|P2|=q³(q+1)/2、
|P3|=q(q²−1)/2、|P4|=q³(q²−1)、|P5|=q³(q²−1)/2、|P6|=q⁵(q−1)/2
（和=C(q³+q²+q,2)、P1=2·P2、P4=2·P5）。q=2..13の9値で実測一致。
空ペア総数はちょうど(3/2)q³(q+1)。

**(5) 補題2（全称・構成的）**: Stab_{Sp(4,q)}(0)はP1上・P2上で各々推移的
（W=span{p0,b}⊕W^⊥分解によるWitt拡張不要の明示構成、buildGで全q数値検証）。

**(6) 主系（q=2..13実証、q≥14条件付き）**: G0がP1/P2上で推移的なら
（q=2,3,4,5,7,8,9,11,13でBFS実証）、**空軌道はちょうど2個**。【K1507で全称確定: 条件「G0のP1/P2上推移性」がK1507定理1・2で全称証明され、q≥4の全素数冪で空軌道=2が定理化（K1507系）。さらに軌道数公式 q+4/2q+3 と分類定理が確定】
q=11（15軌道・空は(1,12),(1,133)）とq=13（17軌道・空は(1,14),(1,183)）は
本項の新規実測でpublishedなし。q=2は空6個、q=3は空3個（K1490分類・
K1502系Bどおり）。

## 対象範囲

- 族: K1490 pencil構成の全インスタンス。定理A'/B/C・補題1/2は全称証明で、
  分類予想（W(3,q)全最小blocking set=族）を前提としない。
- 主系の「ちょうど2個」の条件「G0推移性」は【K1507で解決済み・全称証明】
  （G0=Heisenberg transvection群自体のP1/P2推移性が証明され、Stab版との差は解消）。
  軌道数・軌道サイズはK1507の公式 q+4/2q+3・定理5で全確定（q≥4、P3–P6分類部分はq≤19機械検証）。

## 現在の根拠

- w44-PROOF.md: 定理A'（L1/L2+全場合列挙）、定理B（P3平面/P4 radical/
  P5 radical/P6共線・radicalの4ルート閉形式構成）、定理C（数え上げ）、
  補題2（構成）の完全証明。
- w44.js（独立実装）: q=2..13の全ペア走査（bugs=0、nowitnessはP1/P2全ペア
  とq≤3の構成不能ペアのみ）、witness全件deepCheck（サイズ・blocking・
  T非t.i.・r回避・0,a,b∈B）、軌道BFSとpublished REP照合（q=2..8はw39、
  q=9はK1500と完全一致）、published targets の n_i=0 軌道との突合せ（q=5,7）、補題2構成40/40。
- q=16,25,27（GF(16)=F₂[x]/(x⁴+x+1), GF(25)=F₅[x]/(x²+2),
  GF(27)=F₃[x]/(x³+2x+1)）: P3サンプル+P4/P5/P6各300ペアサンプルで
  witness全成功・bad=0。

## 限界・未検証

- G0のP1/P2上推移性: 【K1507で解決済み・全称証明】（q≥16での分裂可能性は解消。軌道数公式q+4/2q+3も全12値で一致）。
- P3–P6の軌道分類のkey内推移性はq≤19の有限機械検証（K1507。全称証明は今後課題）。
- q=16,25,27はサンプル検証（うちq=16はK1507で軌道計算・全key検証を実施済み、25,27は軌道計算未実施）。
- 定理BのP6非共線型はx0/Tの選択が実装探索に依存する部分がある
  （存在性は構成で保証）。
- q=11,13のn_i（軌道別目標値）は未計算（全インスタンス列挙はq=11で
  約395M件、長期レーン規模。K1504のX(q)閉式から0含有distinct集合数の
  理論値は計算可能）。

## 接続

- K1499の「q≥4で空軌道はちょうど2つ」の未解決課題を解決
  （空⊆P1∪P2は全称、ちょうど2個も【K1507で全称確定】）。
- 定理A'はq=7 census（K=55）の空枝{0,1,8}・{0,1,57}の一般化された
  禁制配置を与える: census枝刈りで「P1/P2パターンの枝」を
  パターン判定のみ（列挙なし）で刈れる。
- 定理Cの閉形式は軌道数の下界（≥6+分裂数）やn_i照合の
  相互検証に使える。
- K1507: 次候補(d)「軌道数の一般式」を解決（q+4/2q+3・分類定理・軌道サイズ閉形式・
  q=16,17,19軌道表の新規実測）。(b)のcensus枝刈り応用はP1/P2の全称空性により強化される。
- q=11,13のn_i計算はK1507の軌道サイズ閉形式と組み合わせて長期レーンで実施可能。