---
id: K3489
title: "2トークン残余ゲーム y=26族のパラメトリック閉形式（proved・cand26≡bodyFor(26)テキスト完全一致+K3502で全称確定・元fit電池77,812点 bad 0）"
kind: proposition
status: proved
topics: [grundy, residual-games]
aliases:
  - "two-token y=26 parametric closed-form fit, P26-fit"
  - "cand26 fitting verification (observed, NOT universal; even-y body Y=26 parametric transplant; THIRD consecutive family beyond the y=23 fit frontier after K3487 (y=24) and K3488 (y=25); discovered exploratively via family alternation with NO pre-declared battery and NO separate base-point probe (honest record); engine-vs-cand26 77,812 points bad 0 (box1 z=0..14 x=26..40 R<=x+z+50 / box2 z=15..30 x=26..46 R<=x+z+40 / merge box3 z=51..62 x=26..35 R<=x+z+30 with 6,545 single_token merge comparisons / far LCG seed 20261235 9,745 points 4 modes); mex-identity vs opts26 20,475 points bad 0; tail asserts 9,490 points bad 0; pin mod-4 alternation continues (y=26: d≡2 z-odd / d≡0 z-even))"
relations:
- type: depends_on
  target: K0832
  note: 単一トークン全z閉形式。merge行6,545点のsingle_token(x+26,z,R)比較に使用
- type: extends
  target: K1257
  note: seed。y=22全称機体（偶数y系ボディ）。cand26は偶数y系ボディのY=26パラメトリック転写 (偶数y機械翻訳連鎖のリンク候補・機械翻訳byte同一検証はネイティブ段階の課題)
- type: extends
  target: K3488
  note: y=25 fit。y=26のB子はcand25(z,x,R-1)・x=26のA子もcand25(z,26,R-1)に合流し、fit-on-fit依存レベル3 (y=25のB子はcand24、y=24のB子はpublished cand23)
- type: depends_on
  target: K3508
  note: 全称昇格の証明書 (2026-12-27)。cand_yとK3507ボディbodyFor(y)の完全一致（y=23は正規化AST構造一致・y=24..28はテキスト恒等 incl. wrapper・ガード付きpin除算等価は発火2回・改ざん電池検知）+ K3502（H=bodyFor(y)全y>=1全称・proved）によりcand_y=Hが全称確定。observed→proved昇格
artifacts:
- path: research/experiments/vertical-fiber-two-token-y26-parametric-fit-20261226/report.md
  role: proof
  note: fit段階の正本記録 (族交代則による特定・電池表・メモsizing教訓2件・正直記録・次段階)
- path: research/experiments/vertical-fiber-two-token-y26-parametric-fit-20261226/cand26.js
  role: verifier
  note: 閉形式cand26 (偶数y系ボディ Y=26)・cand25依存・生エンジン・恒等式電池のnode移植版。公開時点でネイティブ未実行 (TSサンドボックスで同一ロジック実行・実測値はaudit.json)
- path: research/experiments/vertical-fiber-two-token-y26-parametric-fit-20261226/output/audit.json
  role: data
  note: TSサンドボックス実測値の正本 (77,812点エンジン照合・20,475点恒等式・6,545点merge・9,490点tail・pin交代・fit鎖・メモsizing教訓を含む)
- path: research/log/2026-12-26-two-token-y26-parametric-fit.md
  role: log
  note: 発見・検証・出版の実行記録
scope: >-
  κ=1残余ゲームH(R;X;z)の2トークン族X=(x,26)について、偶数y型パラメトリックT/P集合表
  （閉形式cand26・偶数y系ボディのY=26転写）がGrundy値0/1/2を分類するというfitレベルの命題
  （observed・有限範囲で確定）。証拠は生エンジンとの照合77,812点・不一致0、再帰恒等式
  20,475点・不一致0、merge 6,545点・tail 9,490点。全z>=0・全x>=26・全R>=0の全称はK3508（cand26≡bodyFor(26)テキスト完全一致証明・
  wrapper含む）とK3502（H=bodyFor(y)全称）により2026-12-27に確定し、本項は
  observed→proved昇格済み。
  標準11×11の空盤・二石rootは範囲外かつUNKNOWNのまま。
evidence: >-
  探索的発見: 族の交代則（偶数y→偶数y系ボディ）により、偶数y系ボディ（cand22系統）の
  全定数をY=26に機械転写したcand26を構成し、基底点探査を経ずに電池で直接検証した
  （事前宣言なし・正直記録）。pin mod-4クラスは交代則どおり z奇 d≡2 / z偶 d≡0
  （周期4列 y=21:1/3, y=22:2/0, y=23:3/1, y=24:0/2, y=25:1/3, y=26:2/0）。
  電池: (1) box1 z=0..14・x=26..40・R<=x+z+50で生エンジン vs cand26 20,475点・
  mex(opts26) vs cand26 20,475点・tail 5,400点、すべて不一致0。(2) box2 z=15..30・
  x=26..46・R<=x+z+40で33,432点 不一致0。(3) box3 z=51..62・x=26..35・R<=x+z+30で
  14,160点 不一致0・うちmerge行6,545点はsingle_token(x+26,z,R)と一致（z=51..56と
  57..62に分割実行・merge検査はa<=61のためエンジンメモAS=62が必要）。
  (4) far LCG (seed 20261235) 9,745点・4モード・不一致0・tail 4,090点（2分割実行）。
  opts26構成: A子=(x==26 ? cand25(z,26,R-1) : cand26(z,x-1,R-1))・B子=cand25(z,x,R-1)・
  C子=1 xor cand26(z-1,x,R-1)。環境: lightweight (Python不可)・TSサンドボックス。
  cand26.jsは同ロジックのnode移植版で公開時点ではネイティブ未実行。
  機械翻訳・逆rename byte同一検証は未実施（ネイティブ課題）。fit-on-fit依存レベル3
  （B子がK3488 fitに依存）。メモsizing教訓: far LCGのx=52に対しAS=52では範囲外読みで
  メモ化が黙って無効化され指数爆発する（AS=53で解消・y=25 box3のmergeと同型の2件目）。
---

# 2トークン残余ゲーム y=26族のパラメトリック閉形式fit（observed→proved昇格済み・2026-12-27）

## 主張（fitレベル・有限確定）

残余ゲーム H(R;(x,26);z)（下トークン高x・隙間26・z・残り手数R）のGrundy値は、
偶数y系ボディ（K1257 cand22 系統の全定数を Y=26 に置換）が次の規則で与える:

- 値2 (T): merge行 x≤z-27 は S=x+26 の奇ラダー R≤qOdd(S)・R奇。対角 d=x-z=-26 は
  o=R-z 偶 2≤o≤26 (z奇) / o奇 1≤o≤25 (z偶) + 奇ラダー。
  pin: (d+78)%4==0 (z奇, d∈[-22,26]) / ==2 (z偶, d∈[-24,24])、R=z+(d+78)/2。
  d=27: z奇 o偶∈[52,x+26] / z偶 o奇∈[53,x+26]。d≥28: R==z+52 (z奇) / R==z+53 (z偶)。
  ladder: R奇≤z (z奇) / R奇≤z-1 (z偶)。
- 値1 (P): bY=bk(off,26)、band 54≤off≤x+26 (偶)、tail x奇 R≥x+z+27、
  I行 th=2k+((d+78)%4==0?1:0) 等。詳細は cand26.js が正本。
- tail: R≥x+z+27 → 値 (x+26) mod 2。merge: x≤z-27 → single_token(x+26,z,R)。

## 証拠

生エンジン照合 77,812点・恒等式 20,475点・merge 6,545点・tail 9,490点、すべて bad 0。
詳細は artifacts の report.md と audit.json。

## 限界と昇格（2026-12-27）

全称はK3508（cand26≡bodyFor(26)テキスト完全一致・P1/P1b/P2/P3/P4電池）とK3502により確定、
observed→proved昇格済み。ネイティブ再実行はK3508電池（node v22・全PASS）で完了。
11×11 root は UNKNOWNのまま。
