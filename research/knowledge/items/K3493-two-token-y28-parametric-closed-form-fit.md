---
id: K3493
title: "2トークン残余ゲーム y=28族のパラメトリック閉形式（proved・cand28≡bodyFor(28)テキスト完全一致+K3502で全称確定・予言テスト#2的中・元fit電池62,046点 bad 0）"
kind: proposition
status: proved
topics: [grundy, residual-games]
aliases:
  - "two-token y=28 parametric closed-form fit, P28-fit"
  - "cand28 fitting verification (observed, NOT universal; even-y body Y=28; PREDICTION-TESTED #2: the body was fixed in advance by the general-y conjecture K3490 (B-child = cand27) and the full battery passed with bad 0 without any y=28-specific exploration; engine-vs-cand28 62,046 points bad 0 (box1 z=0..14 x=28..40 R<=x+z+50 / box2 z=15..30 x=28..46 R<=x+z+40 / merge box3 z=53..64 x=28..35 R<=x+z+30 with 4,428 single_token merge comparisons / far LCG seed 20261238 1,938 points 4 modes); mex-identity vs opts28 17,940 points bad 0; tail asserts 4,915 points bad 0; pin classes follow the K3490 uniform rule (K3492: d-range restrictions vacuous); fit chain level 5)"
relations:
- type: depends_on
  target: K0832
  note: 単一トークン全z閉形式。merge行4,428点のsingle_token(x+28,z,R)比較に使用
- type: extends
  target: K3490
  note: 一般y予想。本項のボディは予想が事前に確定したもの (予言テスト#2、#1はy=27/K3491)
- type: extends
  target: K3491
  note: y=27 fit。y=28のB子はcand27(z,x,R-1)・x=28のA子もcand27(z,28,R-1)に合流し、fit-on-fit依存レベル5
- type: related
  target: K3492
  note: 統一pin規則補題。本項のpinは均一則どおりでd範囲制限のvacuityは既証明
- type: depends_on
  target: K3508
  note: 全称昇格の証明書 (2026-12-27)。cand_yとK3507ボディbodyFor(y)の完全一致（y=23は正規化AST構造一致・y=24..28はテキスト恒等 incl. wrapper・ガード付きpin除算等価は発火2回・改ざん電池検知）+ K3502（H=bodyFor(y)全y>=1全称・proved）によりcand_y=Hが全称確定。observed→proved昇格
artifacts:
- path: research/experiments/vertical-fiber-two-token-y28-parametric-fit-20261226/report.md
  role: proof
  note: fit段階の正本記録 (予言テスト#2の経緯・電池表・正直記録)
- path: research/experiments/vertical-fiber-two-token-y28-parametric-fit-20261226/cand28.js
  role: verifier
  note: 閉形式cand28 (偶数y系ボディ Y=28)・cand27依存・生エンジン・恒等式電池のnode移植版。公開時点でネイティブ未実行
- path: research/experiments/vertical-fiber-two-token-y28-parametric-fit-20261226/output/audit.json
  role: data
  note: TSサンドボックス実測値の正本 (62,046点エンジン照合・17,940点恒等式・4,428点merge・4,915点tail)
- path: research/log/2026-12-26-two-token-y28-parametric-fit.md
  role: log
  note: 発見・検証・出版の実行記録
scope: >-
  κ=1残余ゲームH(R;X;z)の2トークン族X=(x,28)について、偶数y型パラメトリックT/P集合表
  （閉形式cand28・偶数y系ボディのY=28転写）がGrundy値0/1/2を分類するというfitレベルの命題
  （observed・有限範囲で確定）。証拠は生エンジンとの照合62,046点・不一致0、再帰恒等式
  17,940点・不一致0、merge 4,428点・tail 4,915点。全z>=0・全x>=28・全R>=0の全称はK3508（cand28≡bodyFor(28)テキスト完全一致証明・
  wrapper含む）とK3502（H=bodyFor(y)全称）により2026-12-27に確定し、本項は
  observed→proved昇格済み（一般y予想K3490もK3502の系としてproved昇格済み）。
evidence: >-
  予言テスト#2: 一般y予想（K3490）が事前確定したボディ（偶数y系ボディ Y=28・B子=cand27）を
  y=28固有の探索なしに全電池で検証し、すべてbad 0（完全電池の事前宣言はなし・正直記録）。
  電池: (1) box1 z=0..14・x=28..40・R<=x+z+50で生エンジン vs cand28 17,940点・
  mex(opts28) vs cand28 17,940点・tail 4,290点、すべて不一致0。(2) box2 z=15..30・
  x=28..46・R<=x+z+40で30,552点 不一致0。(3) box3 z=53..64・x=28..35・R<=x+z+30で
  11,616点 不一致0・うちmerge行4,428点はsingle_token(x+28,z,R)と一致（z=53..58と
  59..64に分割実行・merge検査はa<=63のためエンジンメモAS=64が必要）。
  (4) far LCG (seed 20261238・2,000引数) 1,938点・4モード・不一致0・tail 625点。
  opts28構成: A子=(x==28 ? cand27(z,28,R-1) : cand28(z,x-1,R-1))・B子=cand27(z,x,R-1)・
  C子=1 xor cand28(z-1,x,R-1)。pin クラスはK3490均一則どおり（z奇 d≡0 / z偶 d≡2・
  K3492によりd範囲制限はvacuous）。環境: lightweight (Python不可)・TSサンドボックス。
  cand28.jsは同ロジックのnode移植版で公開時点ではネイティブ未実行。機械翻訳・逆rename
  byte同一検証は未実施（ネイティブ課題）。fit-on-fit依存レベル5（B子がK3491 fitに依存）。
---

# 2トークン残余ゲーム y=28族のパラメトリック閉形式fit（observed→proved昇格済み・2026-12-27・予言テスト#2）

## 主張（fitレベル・有限確定）

残余ゲーム H(R;(x,28);z) のGrundy値は、偶数y系ボディ（全定数を Y=28 に置換）が与える。
ボディの正本は cand28.js。tail: R≥x+z+29 → (x+28) mod 2。merge: x≤z-29 → single_token(x+28,z,R)。

## 予言テストとしての意義

一般y予想 (K3490) の予言テスト#2 (y=27/K3491 に続く)。ボディは予想が事前確定し、
y=28 固有の探索なしに全電池 bad 0。予言テストは2連続で的中。

## 証拠

生エンジン照合 62,046点・恒等式 17,940点・merge 4,428点・tail 4,915点、すべて bad 0。
詳細は artifacts の report.md と audit.json。

## 限界と昇格（2026-12-27）

全称はK3508（cand28≡bodyFor(28)テキスト完全一致・P1/P1b/P2/P3/P4電池）とK3502により確定、
observed→proved昇格済み（K3490もK3502の系としてproved）。ネイティブ再実行はK3508電池
（node v22・全PASS）で完了。11×11 root は UNKNOWNのまま。
