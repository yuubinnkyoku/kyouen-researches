---
id: K3488
title: "2トークン残余ゲーム y=25族のパラメトリック閉形式（proved・cand25≡bodyFor(25)テキスト完全一致+K3502で全称確定・元fit電池81,706点 bad 0）"
kind: proposition
status: proved
topics: [grundy, residual-games]
aliases:
  - "two-token y=25 parametric closed-form fit, P25-fit"
  - "cand25 fitting verification (observed, NOT universal; odd-y body Y=23→25 parametric transplant; SECOND family beyond the y=23 fit frontier; discovered exploratively via family alternation with NO pre-declared battery and NO separate base-point probe (honest record); engine-vs-cand25 81,706 points bad 0 (box1 z=0..14 x=25..40 R<=x+z+50 / box2 z=15..30 x=25..46 R<=x+z+40 / merge box3 z=50..61 x=25..35 R<=x+z+30 with 7,722 single_token merge comparisons / far LCG seed 20261234 9,760 points 4 modes); mex-identity vs opts25 21,720 points bad 0; tail asserts 10,613 points bad 0; pin mod-4 alternation continues (y=25: d≡1 z-odd / d≡3 z-even))"
relations:
- type: depends_on
  target: K0832
  note: 単一トークン全z閉形式。merge行7,722点のsingle_token(x+25,z,R)比較に使用
- type: extends
  target: K1258
  note: seed。y=23 fit（published cand23）。cand25は奇数y系ボディのY=23→25パラメトリック転写 (奇数y機械翻訳連鎖の第7リンク候補・機械翻訳byte同一検証はネイティブ段階の課題)
- type: extends
  target: K3487
  note: y=24 fit。y=25のB子はcand24(z,x,R-1)・x=25のA子もcand24(z,25,R-1)に合流し、fit-on-fit依存レベル2の最初の項目 (y=24のB子はpublished cand23だった)
- type: depends_on
  target: K3508
  note: 全称昇格の証明書 (2026-12-27)。cand_yとK3507ボディbodyFor(y)の完全一致（y=23は正規化AST構造一致・y=24..28はテキスト恒等 incl. wrapper・ガード付きpin除算等価は発火2回・改ざん電池検知）+ K3502（H=bodyFor(y)全y>=1全称・proved）によりcand_y=Hが全称確定。observed→proved昇格
artifacts:
- path: research/experiments/vertical-fiber-two-token-y25-parametric-fit-20261226/report.md
  role: proof
  note: fit段階の正本記録 (族交代則による特定・電池表・正直記録・次段階)
- path: research/experiments/vertical-fiber-two-token-y25-parametric-fit-20261226/cand25.js
  role: verifier
  note: 閉形式cand25 (奇数y系ボディ Y=25)・cand24依存・生エンジン・恒等式電池のnode移植版。公開時点でネイティブ未実行 (TSサンドボックスで同一ロジック実行・実測値はaudit.json)
- path: research/experiments/vertical-fiber-two-token-y25-parametric-fit-20261226/output/audit.json
  role: data
  note: TSサンドボックス実測値の正本 (81,706点エンジン照合・21,720点恒等式・7,722点merge・10,613点tail・pin交代・fit鎖を含む)
- path: research/log/2026-12-26-two-token-y25-parametric-fit.md
  role: log
  note: 発見・検証・出版の実行記録
scope: >-
  κ=1残余ゲームH(R;X;z)の2トークン族X=(x,25)について、奇数y型パラメトリックT/P集合表
  （閉形式cand25・奇数y系ボディのY=25転写）がGrundy値0/1/2を分類するというfitレベルの命題
  （observed・有限範囲で確定）。証拠は生エンジンとの照合81,706点・不一致0、再帰恒等式
  21,720点・不一致0、merge 7,722点・tail 10,613点。全z>=0・全x>=25・全R>=0の全称はK3508（cand25≡bodyFor(25)テキスト完全一致証明・
  wrapper含む）とK3502（H=bodyFor(y)全称）により2026-12-27に確定し、本項は
  observed→proved昇格済み。
  標準11×11の空盤・二石rootは範囲外かつUNKNOWNのまま。
evidence: >-
  探索的発見: 族の交代則（奇数y→奇数y系ボディ）により、published cand23（Y=23）の全定数を
  Y=25に機械転写したcand25を構成し、基底点探査を経ずに電池で直接検証した（事前宣言なし・
  正直記録）。pin mod-4クラスは交代則どおり z奇 d≡1 / z偶 d≡3（周期4列
  y=21:1/3, y=22:2/0, y=23:3/1, y=24:0/2, y=25:1/3）。電池: (1) box1 z=0..14・x=25..40・
  R<=x+z+50で生エンジン vs cand25 21,720点・mex(opts25) vs cand25 21,720点・tail 6,000点、
  すべて不一致0。(2) box2 z=15..30・x=25..46・R<=x+z+40で34,848点 不一致0。(3) box3 z=50..61・
  x=25..35・R<=x+z+30で15,378点 不一致0・うちmerge行7,722点はsingle_token(x+25,z,R)と一致
  （z=50..55と56..61に分割実行・merge検査はa<=60のためエンジンメモAS=61が必要）。
  (4) far LCG (seed 20261234) 9,760点・4モード・不一致0・tail 4,613点。opts25構成:
  A子=(x==25 ? cand24(z,25,R-1) : cand25(z,x-1,R-1))・B子=cand24(z,x,R-1)・
  C子=1 xor cand25(z-1,x,R-1)。x=25でA・Bともcand24(z,25,R-1)に合流 (sort(24,25)=(25,24))。
  環境: lightweight (Python不可)・TSサンドボックス。cand25.jsは同ロジックのnode移植版で
  公開時点ではネイティブ未実行。published cand23.pyからの機械翻訳・逆rename byte同一検証は
  未実施（ネイティブ課題）。fit-on-fit依存レベル2（B子がK3487 fitに依存）。
---

# 2トークン残余ゲーム y=25族のパラメトリック閉形式fit（observed→proved昇格済み・2026-12-27）

## 主張（fitレベル・有限確定）

残余ゲーム H(R;(x,25);z)（下トークン高x・隙間25・z・残り手数R）のGrundy値は、
奇数y系ボディ（K1258 published cand23 の全定数を Y=25 に置換）が次の規則で与える:

- 値2 (T): merge行 x≤z-26 は S=x+25 の奇ラダー R≤qOdd(S)・R奇。対角 d=x-z=-25 は
  cap = z+24 (z奇) / z+25 (z偶)、o=R-z 偶 2≤o≤cap-z (z奇) / o奇 1≤o≤cap-z (z偶)。
  pin: (d+75)%4==0 (z奇) / ==2 (z偶)、op=(d+75)/2∈[26,50]、R=z+op。
  d=26: z奇 o偶∈[50,x+25] / z偶 o奇∈[51,x+25]。d≥27: R==z+50 (z奇) / R==z+51 (z偶)。
  ladder: R奇≤z (z奇) / R奇≤z-1 (z偶)。
- 値1 (P): bY=bk(off,25)、band 2*25+2≤off≤x+25 (偶)、tail x偶 R≥x+z+26、
  I行 th=2k+1 (k=floor((d+75±1)/4))、等。詳細は cand25.js が正本。
- tail: R≥x+z+26 → 値 (x+25) mod 2。merge: x≤z-26 → single_token(x+25,z,R)。

## 証拠

生エンジン照合 81,706点・恒等式 21,720点・merge 7,722点・tail 10,613点、すべて bad 0。
詳細は artifacts の report.md と audit.json。

## 限界と昇格（2026-12-27）

全称はK3508（cand25≡bodyFor(25)テキスト完全一致・P1/P1b/P2/P3/P4電池）とK3502により確定、
observed→proved昇格済み。ネイティブ再実行はK3508電池（node v22・全PASS）で完了。
11×11 root は UNKNOWNのまま。
