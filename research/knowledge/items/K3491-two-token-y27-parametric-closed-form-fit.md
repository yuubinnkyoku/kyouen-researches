---
id: K3491
title: "2トークン残余ゲーム y=27族のパラメトリック閉形式（proved・cand27≡bodyFor(27)テキスト完全一致+K3502で全称確定・予言テスト完結・元fit電池68,494点 bad 0）"
kind: proposition
status: proved
topics: [grundy, residual-games]
aliases:
  - "two-token y=27 parametric closed-form fit, P27-fit"
  - "cand27 fitting verification (observed, NOT universal; odd-y body Y=27; PREDICTION-TESTED: the body was fixed in advance by the general-y conjecture K3490 and its spot-check passed BEFORE any y=27-specific exploration (strongest discovery record of the fit chain); engine-vs-cand27 68,494 points bad 0 (box1 z=0..14 x=27..40 R<=x+z+50 / box2 z=15..30 x=27..46 R<=x+z+40 / merge box3 z=52..63 x=27..35 R<=x+z+30 with 5,445 single_token merge comparisons / far LCG seeds 20261236+20261237 4,373 points 4 modes); mex-identity vs opts27 19,215 points bad 0; tail asserts 6,505 points bad 0; pin classes follow the K3490 uniform rule d≡Y/d≡Y+2 (mod 4))"
relations:
- type: depends_on
  target: K0832
  note: 単一トークン全z閉形式。merge行5,445点のsingle_token(x+27,z,R)比較に使用
- type: extends
  target: K3490
  note: 一般y予想。本項のボディは予想が事前に確定したもの (予言テスト)。y=27は予想の証拠目録に予言スポットチェックとして記録済み
- type: extends
  target: K3489
  note: y=26 fit。y=27のB子はcand26(z,x,R-1)・x=27のA子もcand26(z,27,R-1)に合流し、fit-on-fit依存レベル4
- type: depends_on
  target: K3508
  note: 全称昇格の証明書 (2026-12-27)。cand_yとK3507ボディbodyFor(y)の完全一致（y=23は正規化AST構造一致・y=24..28はテキスト恒等 incl. wrapper・ガード付きpin除算等価は発火2回・改ざん電池検知）+ K3502（H=bodyFor(y)全y>=1全称・proved）によりcand_y=Hが全称確定。observed→proved昇格
artifacts:
- path: research/experiments/vertical-fiber-two-token-y27-parametric-fit-20261226/report.md
  role: proof
  note: fit段階の正本記録 (予言テストの経緯・電池表・正直記録・次段階)
- path: research/experiments/vertical-fiber-two-token-y27-parametric-fit-20261226/cand27.js
  role: verifier
  note: 閉形式cand27 (奇数y系ボディ Y=27)・cand26依存・生エンジン・恒等式電池のnode移植版。公開時点でネイティブ未実行 (TSサンドボックスで同一ロジック実行・実測値はaudit.json)
- path: research/experiments/vertical-fiber-two-token-y27-parametric-fit-20261226/output/audit.json
  role: data
  note: TSサンドボックス実測値の正本 (68,494点エンジン照合・19,215点恒等式・5,445点merge・6,505点tail・予言テスト記録を含む)
- path: research/log/2026-12-26-two-token-y27-parametric-fit.md
  role: log
  note: 発見・検証・出版の実行記録
scope: >-
  κ=1残余ゲームH(R;X;z)の2トークン族X=(x,27)について、奇数y型パラメトリックT/P集合表
  （閉形式cand27・奇数y系ボディのY=27転写）がGrundy値0/1/2を分類するというfitレベルの命題
  （observed・有限範囲で確定）。証拠は生エンジンとの照合68,494点・不一致0、再帰恒等式
  19,215点・不一致0、merge 5,445点・tail 6,505点。全z>=0・全x>=27・全R>=0の全称はK3508（cand27≡bodyFor(27)テキスト完全一致証明・
  wrapper含む）とK3502（H=bodyFor(y)全称）により2026-12-27に確定し、本項は
  observed→proved昇格済み（一般y予想K3490もK3502の系としてproved昇格済み）。
evidence: >-
  予言テスト: 一般y予想（K3490）を先に立て、y=27固有の探索をせずに奇数y系ボディ Y=27
  （B子=cand26）を構成・テストし、予言スポットチェック（box1 19,215点+far LCG seed
  20261236 1,936点、すべてbad 0・K3490 audit.jsonに記録）が的中した後、完全電池を完了
  （完全電池の事前宣言はなし・正直記録）。電池: (1) box1 z=0..14・x=27..40・R<=x+z+50で
  生エンジン vs cand27 19,215点・mex(opts27) vs cand27 19,215点・tail 4,830点、すべて
  不一致0。(2) box2 z=15..30・x=27..46・R<=x+z+40で32,000点 不一致0。(3) box3 z=52..63・
  x=27..35・R<=x+z+30で12,906点 不一致0・うちmerge行5,445点はsingle_token(x+27,z,R)と一致
  （z=52..57と58..63に分割実行・merge検査はa<=62のためエンジンメモAS=63が必要）。
  (4) far LCG seed 20261236（2,000引数・1,936点）とseed 20261237（2,500引数・2,437点）・
  4モード・不一致0・tail 1,675点。opts27構成: A子=(x==27 ? cand26(z,27,R-1) :
  cand27(z,x-1,R-1))・B子=cand26(z,x,R-1)・C子=1 xor cand27(z-1,x,R-1)。
  pin クラスはK3490の均一則どおり（z奇 d≡3 / z偶 d≡1）。環境: lightweight (Python不可)・
  TSサンドボックス。cand27.jsは同ロジックのnode移植版で公開時点ではネイティブ未実行。
  機械翻訳・逆rename byte同一検証は未実施（ネイティブ課題）。fit-on-fit依存レベル4
  （B子がK3489 fitに依存）。
---

# 2トークン残余ゲーム y=27族のパラメトリック閉形式fit（observed→proved昇格済み・2026-12-27・予言テスト完結）

## 主張（fitレベル・有限確定）

残余ゲーム H(R;(x,27);z) のGrundy値は、奇数y系ボディ（全定数を Y=27 に置換）が与える。
ボディの正本は cand27.js。tail: R≥x+z+28 → (x+27) mod 2。merge: x≤z-28 → single_token(x+27,z,R)。

## 予言テストとしての意義

本項のボディは探索で発見したものではなく、一般y予想 (K3490) が事前に確定したもの。
スポットチェック (box1 + far LCG) が探索前に的中し、その後完全電池も bad 0。
fit鎖 (23→24→25→26→27) で最も強い発見記録となる。

## 証拠

生エンジン照合 68,494点・恒等式 19,215点・merge 5,445点・tail 6,505点、すべて bad 0。
詳細は artifacts の report.md と audit.json。

## 限界と昇格（2026-12-27）

全称はK3508（cand27≡bodyFor(27)テキスト完全一致・P1/P1b/P2/P3/P4電池）とK3502により確定、
observed→proved昇格済み（K3490もK3502の系としてproved）。ネイティブ再実行はK3508電池
（node v22・全PASS）で完了。11×11 root は UNKNOWNのまま。
