---
id: K3487
title: "2トークン残余ゲーム y=24族のパラメトリック閉形式（proved・cand24≡bodyFor(24)テキスト完全一致+K3502で全称確定・元fit電池85,560点 bad 0）"
kind: proposition
status: proved
topics: [grundy, residual-games]
aliases:
  - "two-token y=24 parametric closed-form fit, P24-fit"
  - "cand24 fitting verification (observed, NOT universal; even-y body Y=22→24 parametric transplant; FIRST family beyond the y=23 fit frontier; discovered exploratively during general-y conjecture testing with NO pre-declared battery (honest record); engine-vs-cand24 85,560 points bad 0 (box1 z=0..14 x=24..40 R<=x+z+50 / box2 z=15..30 x=24..46 R<=x+z+40 / merge box3 z=49..60 x=24..35 R<=x+z+30 with 8,970 single_token merge comparisons / far LCG seed 20261233 9,802 points 4 modes); mex-identity vs opts24 22,950 points bad 0 (x=24 A-child confluences to cand23(z,24,R-1)); tail asserts 11,331 points bad 0; base-point probe 14 rows exact match incl. pin holes and I-row th 40/41/39)"
relations:
- type: depends_on
  target: K0832
  note: 単一トークン全z閉形式。merge行8,970点のsingle_token(x+24,z,R)比較に使用
- type: extends
  target: K1257
  note: seed。y=22全称機体。cand24は偶数y系ボディのY=22→24パラメトリック転写 (偶数y機械翻訳連鎖の第6リンク候補・機械翻訳byte同一検証はネイティブ段階の課題)
- type: extends
  target: K1258
  note: y=23 fit。y=24のB子はcand23(z,x,R-1)・x=24のA子はcand23(z,24,R-1)に合流し、y=23 fitが最初のfitレベル依存。cand23は本日のy=23 preflightで生エンジン両型と131,028点×2・不一致0で照合済み
- type: depends_on
  target: K3508
  note: 全称昇格の証明書 (2026-12-27)。cand_yとK3507ボディbodyFor(y)の完全一致（y=23は正規化AST構造一致・y=24..28はテキスト恒等 incl. wrapper・ガード付きpin除算等価は発火2回・改ざん電池検知）+ K3502（H=bodyFor(y)全y>=1全称・proved）によりcand_y=Hが全称確定。observed→proved昇格
artifacts:
- path: research/experiments/vertical-fiber-two-token-y24-parametric-fit-20261226/report.md
  role: proof
  note: fit段階の正本記録 (探索的発見の経緯・電池表・正直記録・次段階)
- path: research/experiments/vertical-fiber-two-token-y24-parametric-fit-20261226/cand24.js
  role: verifier
  note: 閉形式cand24 (偶数y系ボディ Y=24)・生エンジン・恒等式電池のnode移植版。公開時点でネイティブ未実行 (TSサンドボックスで同一ロジック実行・実測値はaudit.json)
- path: research/experiments/vertical-fiber-two-token-y24-parametric-fit-20261226/output/audit.json
  role: data
  note: TSサンドボックス実測値の正本 (85,560点エンジン照合・22,950点恒等式・tail・merge・基底点探査・一般y予想証拠を含む)
- path: research/log/2026-12-26-two-token-y24-parametric-fit.md
  role: log
  note: 発見・検証・出版の実行記録
scope: >-
  κ=1残余ゲームH(R;X;z)の2トークン族X=(x,24)について、偶数y型パラメトリックT/P集合表
  （閉形式cand24・偶数y系ボディのY=24転写）がGrundy値0/1/2を分類するというfitレベルの命題
  （observed・有限範囲で確定）。証拠は生エンジンとの照合85,560点・不一致0、再帰恒等式
  22,950点・不一致0、tail・merge asserts・基底点探査。全z>=0・全x>=24・全R>=0の全称はK3508（cand24≡bodyFor(24)テキスト完全一致証明・
  wrapper含む）とK3502（H=bodyFor(y)全称）により2026-12-27に確定し、本項は
  observed→proved昇格済み。
  標準11×11の空盤・二石rootは範囲外かつUNKNOWNのまま。
evidence: >-
  探索的発見: 一般y予想（tail R>=x+z+y+1→(x+y) mod 2・merge x<=z-y-1→single_token(x+y,z,R)）を
  y=24..28の生エンジンで検証中（tail 263,655点・merge 117,360点・不一致0・merge境界の鋭敏性は
  y=24で5つのzすべてx=z-y-1と厳密一致）、y=24の値1構造の探査14行が偶数y系ボディのY=24転写と
  完全一致したことからcand24を特定。電池: (1) box1 z=0..14・x=24..40・R<=x+z+50で生エンジン vs
  cand24 22,950点・mex(opts24) vs cand24 22,950点・tail 6,630点、すべて不一致0。(2) box2 z=15..30・
  x=24..46・R<=x+z+40で36,248点 不一致0。(3) box3 z=49..60・x=24..35・R<=x+z+30で16,560点 不一致0・
  うちmerge行8,970点はsingle_token(x+24,z,R)と一致。(4) far LCG (seed 20261233) 9,802点・
  4モード・不一致0・tail 4,701点。opts24構成: A子=(x==24 ? cand23(z,24,R-1) : cand24(z,x-1,R-1))・
  B子=cand23(z,x,R-1)・C子=1 xor cand24(z-1,x,R-1)。環境: lightweight (Python不可)・TSサンドボックス。
  cand24.jsは同ロジックのnode移植版で公開時点ではネイティブ未実行。published cand22.pyからの
  機械翻訳・逆rename byte同一検証は未実施（ネイティブ課題）。事前宣言なし・一発性の主張なしの
  探索的fitであることを正直に記録する。
---
